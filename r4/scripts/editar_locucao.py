"""Edita a locução (take 2): leve aceleração com tom preservado e pausas desenhadas.
Gera audio/locucao-r4 (wav intermediário), tempos de palavra mapeados e relatório."""
import json, subprocess, sys, numpy as np, wave, os
R4 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BR = os.path.join(R4, 'brutos'); TMP = sys.argv[1]
T = float(sys.argv[2]) if len(sys.argv) > 2 else 1.045
SR = 48000; LEAD = 0.10

def run(c): return subprocess.run(c, shell=True, check=True, capture_output=True, text=True)
def read_wav(p):
    with wave.open(p) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return a
def silences(p, n=-42, d=0.10):
    out = subprocess.run(f"ffmpeg -hide_banner -nostats -i {p} -af silencedetect=n={n}dB:d={d} -f null -", shell=True, capture_output=True, text=True).stderr
    st = [float(l.split('silence_start: ')[1].split()[0]) for l in out.splitlines() if 'silence_start' in l]
    en = [float(l.split('silence_end: ')[1].split()[0]) for l in out.splitlines() if 'silence_end' in l]
    return list(zip(st, en))

src = os.path.join(BR, 'tts-take2.mp3')
st_wav = os.path.join(TMP, 'take2-acelerada.wav')
run(f"ffmpeg -y -hide_banner -loglevel error -i {src} -af aresample={SR}:resampler=soxr,rubberband=tempo={T}:pitchq=quality:transients=mixed -ac 1 -c:a pcm_s16le {st_wav}")
x = read_wav(st_wav)
words = json.load(open(os.path.join(BR, 'transcricao-scribe-take2-palavras.json')))['words']
words = [w for w in words if w['type'] == 'word']

# pausas desenhadas (s), pela palavra que vem ANTES da pausa (índice na lista)
alvo = {  # fim-de-palavra -> pausa nova (medida a -42 dB)
    'irregular': 0.30, 'apreensão.': 0.74, 'jogo.': 0.40, 'pedido.': 0.42, 'você.': 0.50,
    'fiscal.': 0.48, 'chegou,': 0.30, 'marca.': 0.48, 'notificação.': 0.50, 'preço.': 0.52,
    'revendedor.': 0.60,
}
sil = [s for s in silences(st_wav) if s[0] > 0.05 and s[1] < len(x)/SR - 0.05]
edits = []  # (ponto no tempo acelerado, delta s)
log = []
for i, w in enumerate(words[:-1]):
    if w['text'] not in alvo: continue
    a, b = w['end']/T, words[i+1]['start']/T  # janela estimada da pausa no tempo acelerado
    cand = [s for s in sil if s[0] < b + 0.15 and s[1] > a - 0.15]
    s0, s1 = max(cand, key=lambda s: s[1]-s[0])
    g = s1 - s0
    # ponto mais quieto (janela 20 ms) no miolo da pausa
    i0, i1 = int((s0 + 0.25*g)*SR), int((s1 - 0.25*g)*SR)
    seg = x[i0:i1]; win = int(0.02*SR)
    e = np.convolve(seg**2, np.ones(win)/win, mode='valid')
    p = (i0 + int(np.argmin(e)) + win//2) / SR
    d = alvo[w['text']] - g
    edits.append((p, d)); log.append((w['text'], words[i+1]['text'], round(s0,3), round(s1,3), round(g,3), alvo[w['text']], round(d,3), round(p,3)))

# aplica edições (da última para a primeira, para não deslocar índices)
y = x.copy(); fade = int(0.010*SR)
for p, d in sorted(edits, reverse=True):
    k = int(p*SR); n = int(round(abs(d)*SR))
    if d < 0:
        c1 = k - n//2; a = y[:c1 + fade]; b = y[c1 + n:]
        r = np.linspace(1, 0, fade); xf = a[-fade:]*r + b[:fade]*(1-r)
        y = np.concatenate([a[:-fade], xf, b[fade:]])
    else:
        a = y[:k].copy(); b = y[k:].copy()
        a[-fade:] *= np.linspace(1, 0, fade); b[:fade] *= np.linspace(0, 1, fade)
        y = np.concatenate([a, np.zeros(n, np.float32), b])
y = np.concatenate([np.zeros(int(LEAD*SR), np.float32), y])

def mapear(t):
    ts = t / T; off = LEAD
    for p, d in edits:
        if ts > p: off += d
    return ts + off
mw = [{'text': w['text'], 'start': round(mapear(w['start']), 3), 'end': round(mapear(w['end']), 3)} for w in words]
out_wav = os.path.join(TMP, 'locucao-editada.wav')
with wave.open(out_wav, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(y, -1, 1)*32767).astype(np.int16).tobytes())
json.dump({'tempo': T, 'lead': LEAD, 'edicoes': [{'ponto_s': round(p,4), 'delta_s': round(d,4)} for p, d in edits],
           'pausas': [dict(zip(['antes','depois','ini','fim','pausa_orig','pausa_nova','delta','corte'], l)) for l in log],
           'palavras': mw}, open(os.path.join(TMP, 'locucao-mapa.json'), 'w'), ensure_ascii=False, indent=1)
print('T', T, 'dur final', round(len(y)/SR, 3), 'ultima palavra termina', mw[-1]['end'])
for l in log: print(l)
