"""Edição da locução, preparo dos efeitos e do fundo, linha do tempo e mixagem final.

Tudo determinístico. Gera:
  build/timeline.json            -> tempos de palavras (já na linha do tempo do vídeo), cortes e efeitos
  ../audio/locucao-r1.mp3         -> locução editada (só pausas alongadas, nenhuma palavra mexida)
  ../audio/efeito-toque-cartao.mp3
  ../audio/efeito-carimbo-fecho.mp3
  ../audio/fundo-instrumental-r1.mp3
  build/mix/mix-final.wav         -> mistura final normalizada (-14 LUFS)
"""
import json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.dirname(HERE)
ROOT = os.path.dirname(BUILD)
sys.path.insert(0, HERE)
from audio_util import load, save_wav, rms_env, db

SR = 48000
FPS = 30
TOTAL_FRAMES = 897              # 29,900 s
TOTAL = TOTAL_FRAMES / FPS
LEAD = 0.10                     # respiro antes da primeira palavra

RAW = os.path.join(BUILD, 'raw')
AUD = os.path.join(ROOT, 'audio')
MIX = os.path.join(BUILD, 'mix')
os.makedirs(AUD, exist_ok=True)
os.makedirs(MIX, exist_ok=True)


def mp3(wav, out, br='192k', ch=None):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', wav]
    if ch:
        cmd += ['-ac', str(ch)]
    cmd += ['-c:a', 'libmp3lame', '-b:a', br, '-ar', str(SR), out]
    subprocess.run(cmd, check=True)


def ebur(path):
    """Loudness integrada e true peak medidos pelo ffmpeg (EBU R128)."""
    r = subprocess.run(['ffmpeg', '-nostats', '-i', path, '-filter_complex', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True)
    txt = r.stderr
    summ = txt[txt.rfind('Summary:'):]
    I = float(summ.split('I:')[1].split('LUFS')[0])
    LRA = float(summ.split('LRA:')[1].split('LU')[0])
    tp = float(summ.split('Peak:')[1].split('dBFS')[0])
    return I, LRA, tp


# ---------------------------------------------------------------- 1. locução
voice, _ = load(os.path.join(RAW, 'locucao_takeC_speed120.mp3'), SR)
words = [w for w in json.load(open(os.path.join(RAW, 'takeC_scribe_words.json')))['words'] if w['type'] == 'word']


def wi(text, nth=1):
    k = 0
    for i, w in enumerate(words):
        if w['text'] == text:
            k += 1
            if k == nth:
                return i
    raise KeyError(text)


# pausas que alongamos (depois de qual palavra, quanto inserir em s)
INSERTS = [
    (wi('vende?'), 0.146),      # gancho respira: pausa vai a ~0,32 s
    (wi('rótulo,'), 0.130),     # espaço para o toque do 1º cartão
    (wi('tabela'), 0.130),      # espaço para o toque do 2º cartão
    (wi('laudo.'), 0.180),      # espaço para o corte seco + carimbo do fecho
]

env, win = rms_env(voice, SR, 0.002)
ins_points = []
for idx, dur in INSERTS:
    g0, g1 = words[idx]['end'], words[idx + 1]['start']
    i0, i1 = int((g0 + 0.02) / win), int((g1 - 0.02) / win)
    k = i0 + int(np.argmin(env[i0:i1]))
    t = (k + 0.5) * win
    ins_points.append((t, dur, words[idx]['text']))

pieces, last = [np.zeros(int(LEAD * SR), np.float32)], 0
for t, dur, _ in ins_points:
    s = int(round(t * SR))
    pieces.append(voice[last:s])
    pieces.append(np.zeros(int(round(dur * SR)), np.float32))
    last = s
pieces.append(voice[last:])
voice_ed = np.concatenate(pieces)


def remap(t):
    return t + LEAD + sum(d for p, d, _ in ins_points if p < t)


W = [{'text': w['text'], 'start': round(remap(w['start']), 3), 'end': round(remap(w['end']), 3)} for w in words]
assert len(voice_ed) / SR < TOTAL, 'locução maior que o vídeo'

# ---------------------------------------------------------------- 2. cortes de cena (em quadros)


def word_t(text, nth=1, key='start'):
    k = 0
    for w in W:
        if w['text'] == text:
            k += 1
            if k == nth:
                return w[key]
    raise KeyError(text)


def cut_before(next_text, nth=1, prev_text=None, prev_nth=1, margin=0.07):
    """Corte 2 a 3 quadros antes da primeira palavra da frase seguinte, sempre no silêncio."""
    t_next = word_t(next_text, nth)
    f = int(np.floor((t_next - margin) * FPS))
    if prev_text:
        t_prev = word_t(prev_text, prev_nth, 'end')
        assert f / FPS > t_prev + 0.02, (next_text, f / FPS, t_prev)
    return f


cuts = {
    'c1_c2': cut_before('O', 1, 'vende?'),
    'c2_c3a': cut_before('Peptídeo', 1, 'suplemento?'),
    'c3a_c3b': cut_before('um', 1, 'aminoácidos', margin=0.10),
    'c3b_c3c': cut_before('A', 1, 'sinal.'),
    'c3c_c4': cut_before('Peptídeo', 2, 'junto.'),
    'c4_fecho': None,
}
# fecho: corte logo depois de "laudo." para o carimbo caber no silêncio antes de "Comente"
t_laudo = word_t('laudo.', 1, 'end')
cuts['c4_fecho'] = int(np.ceil((t_laudo + 0.05) * FPS))

# ---------------------------------------------------------------- 3. efeitos
toque_raw, _ = load(os.path.join(RAW, 'toque_v3a.mp3'), SR)
carimbo_raw, _ = load(os.path.join(RAW, 'carimbo_v3b.mp3'), SR)


def onset(a, thr_rel_db=-20):
    e, w = rms_env(a, SR, 0.001)
    d = db(e / e.max())
    return int(np.argmax(d > thr_rel_db)) * w


def cut_fx(a, start, length, fade_out=0.04, fade_in=0.003):
    s = int(start * SR)
    x = a[s:s + int(length * SR)].copy()
    fi, fo = int(fade_in * SR), int(fade_out * SR)
    x[:fi] *= np.linspace(0, 1, fi)
    x[-fo:] *= np.linspace(1, 0, fo) ** 2
    return x


t_on_toque = onset(toque_raw)
toque = cut_fx(toque_raw, max(0, t_on_toque - 0.008), 0.17, fade_out=0.06)
TOQUE_PRE = min(0.008, t_on_toque)            # tempo do início do arquivo até o ataque
_e, _w = rms_env(carimbo_raw, SR, 0.002)
t_pk_carimbo = int(np.argmax(_e)) * _w                # batida principal do carimbo
carimbo = cut_fx(carimbo_raw, t_pk_carimbo - 0.025, 0.30, fade_out=0.10, fade_in=0.006)
CARIMBO_PRE = 0.025 - 0.008                         # batida 8 ms depois do quadro do corte

# toques: o ataque cai no silêncio logo depois da palavra do cartão (o cartão pousa junto)
fx_events = []
for label, word, nxt in [('cartão RÓTULO', 'rótulo,', 'na'), ('cartão TABELA', 'tabela', 'e'), ('cartão GRUPO', 'grupo.', 'E')]:
    t_end = word_t(word, 1, 'end')
    t_nx = word_t(nxt, 1)
    hit = t_end + 0.035
    f_start = hit - TOQUE_PRE
    f_end = f_start + len(toque) / SR
    assert f_end <= t_nx - 0.005, (label, f_end, t_nx)
    fx_events.append({'efeito': 'toque', 'quando': label, 'ataque': round(hit, 3),
                      'inicio': round(f_start, 3), 'fim': round(f_end, 3),
                      'silencio': [round(t_end, 3), round(t_nx, 3)]})

hit = cuts['c4_fecho'] / FPS
f_start = hit - CARIMBO_PRE
f_end = f_start + len(carimbo) / SR
t_com = word_t('Comente')
assert f_start >= t_laudo and f_end <= t_com - 0.005, (f_start, f_end, t_laudo, t_com)
fx_events.append({'efeito': 'carimbo', 'quando': 'corte para o fecho', 'ataque': round(hit, 3),
                  'inicio': round(f_start, 3), 'fim': round(f_end, 3),
                  'silencio': [round(t_laudo, 3), round(t_com, 3)]})

# ---------------------------------------------------------------- 4. fundo instrumental
music, _ = load(os.path.join(RAW, 'fundo_v1.mp3'), SR, mono=False)
mono_m = music.mean(axis=1)
m_on = onset(mono_m, -30)
m_start = max(0.0, m_on - 0.02)
mus = music[int(m_start * SR):int(m_start * SR) + int(TOTAL * SR)].copy()
fo = int(0.9 * SR)
mus[-fo:] *= (np.linspace(1, 0, fo) ** 2)[:, None]
fi = int(0.01 * SR)
mus[:fi] *= np.linspace(0, 1, fi)[:, None]

# ---------------------------------------------------------------- 5. níveis e mistura
N = int(TOTAL * SR)
v = np.zeros(N, np.float32)
v[:len(voice_ed)] = voice_ed
save_wav(os.path.join(MIX, 'stem-voz.wav'), np.stack([v, v], 1), SR)
save_wav(os.path.join(MIX, 'stem-fundo-bruto.wav'), mus, SR)
I_v, _, _ = ebur(os.path.join(MIX, 'stem-voz.wav'))
I_m, _, _ = ebur(os.path.join(MIX, 'stem-fundo-bruto.wav'))
MUSIC_REL = -22.0                                  # fundo 22 dB abaixo da locução (faixa pedida: -24 a -20)
g_m = 10 ** ((I_v + MUSIC_REL - I_m) / 20)
mus_l = mus * g_m
save_wav(os.path.join(MIX, 'stem-fundo.wav'), mus_l, SR)
I_m2, _, _ = ebur(os.path.join(MIX, 'stem-fundo.wav'))

# efeitos: baixos. pico do toque 14 dB abaixo do pico da voz, carimbo 10 dB abaixo
vpk = np.abs(voice_ed).max()
toque_l = toque * (vpk * 10 ** (-14 / 20) / np.abs(toque).max())
carimbo_l = carimbo * (vpk * 10 ** (-10 / 20) / np.abs(carimbo).max())
fx = np.zeros(N, np.float32)
for ev in fx_events:
    src = toque_l if ev['efeito'] == 'toque' else carimbo_l
    s = int(round(ev['inicio'] * SR))
    fx[s:s + len(src)] += src[:max(0, N - s)]
save_wav(os.path.join(MIX, 'stem-efeitos.wav'), np.stack([fx, fx], 1), SR)

mix = np.stack([v, v], 1) + mus_l + np.stack([fx, fx], 1)
save_wav(os.path.join(MIX, 'mix-pre.wav'), mix, SR)
I_mix, _, tp_mix = ebur(os.path.join(MIX, 'mix-pre.wav'))
gain = -14.0 - I_mix
mix_n = mix * 10 ** (gain / 20)
save_wav(os.path.join(MIX, 'mix-norm.wav'), mix_n, SR)
I_n, LRA_n, tp_n = ebur(os.path.join(MIX, 'mix-norm.wav'))
limited = False
if tp_n > -1.0:
    # limitador suave só nos picos, com sobreamostragem, para ficar abaixo de -1 dBTP
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(MIX, 'mix-norm.wav'), '-af',
                    'aresample=192000,alimiter=limit=0.79:attack=1:release=50:level=disabled,aresample=48000',
                    '-c:a', 'pcm_s24le', os.path.join(MIX, 'mix-final.wav')], check=True)
    limited = True
else:
    os.replace(os.path.join(MIX, 'mix-norm.wav'), os.path.join(MIX, 'mix-final.wav'))
I_f, LRA_f, tp_f = ebur(os.path.join(MIX, 'mix-final.wav'))

# ---------------------------------------------------------------- 6. arquivos de entrega em audio/
save_wav(os.path.join(MIX, 'locucao-r1.wav'), voice_ed, SR)
mp3(os.path.join(MIX, 'locucao-r1.wav'), os.path.join(AUD, 'locucao-r1.mp3'))
save_wav(os.path.join(MIX, 'toque.wav'), toque, SR)
mp3(os.path.join(MIX, 'toque.wav'), os.path.join(AUD, 'efeito-toque-cartao.mp3'))
save_wav(os.path.join(MIX, 'carimbo.wav'), carimbo, SR)
mp3(os.path.join(MIX, 'carimbo.wav'), os.path.join(AUD, 'efeito-carimbo-fecho.mp3'))
save_wav(os.path.join(MIX, 'fundo.wav'), mus, SR)
mp3(os.path.join(MIX, 'fundo.wav'), os.path.join(AUD, 'fundo-instrumental-r1.mp3'))

timeline = {
    'fps': FPS, 'total_frames': TOTAL_FRAMES, 'total_s': TOTAL, 'lead_s': LEAD,
    'insercoes_de_pausa': [{'depois_de': w, 'no_original_s': round(t, 3), 'duracao_s': d} for t, d, w in ins_points],
    'words': W,
    'cuts': cuts,
    'cuts_s': {k: round(f / FPS, 3) for k, f in cuts.items()},
    'fx': fx_events,
    'musica': {'corte_inicio_no_original_s': round(m_start, 3), 'fade_out_s': 0.9},
    'niveis': {
        'voz_LUFS_antes': round(I_v, 2), 'fundo_LUFS_ajustado': round(I_m2, 2),
        'fundo_rel_voz_LU': round(I_m2 - I_v, 2),
        'toque_pico_rel_voz_dB': -14, 'carimbo_pico_rel_voz_dB': -10,
        'mix_LUFS_antes': round(I_mix, 2), 'ganho_aplicado_dB': round(gain, 2),
        'final_LUFS': I_f, 'final_LRA': LRA_f, 'final_true_peak_dBTP': tp_f, 'limitador': limited,
    },
}
json.dump(timeline, open(os.path.join(BUILD, 'timeline.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps({k: timeline[k] for k in ['insercoes_de_pausa', 'cuts', 'cuts_s', 'fx', 'musica', 'niveis']}, ensure_ascii=False, indent=1))
print('locução editada:', round(len(voice_ed) / SR, 3), 's | última palavra termina em', W[-1]['end'])
