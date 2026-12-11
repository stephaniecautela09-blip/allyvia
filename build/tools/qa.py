"""Conferência automática do R1. Mede, não supõe. Gera build/qa/qa.json e as provas em ../conferencia/."""
import json, os, re, subprocess, sys, unicodedata
from collections import Counter, defaultdict
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.dirname(HERE)
ROOT = os.path.dirname(BUILD)
QA = os.path.join(BUILD, 'qa')
PROVA = os.path.join(ROOT, 'conferencia')
os.makedirs(QA, exist_ok=True)
os.makedirs(PROVA, exist_ok=True)
sys.path.insert(0, HERE)
from audio_util import load, rms_env, db

W, H = 1080, 1920
SAFE = dict(left=65, right=W - 65, top=270, bottom=H - 672)
PAL = {'vinho': '#1E0408', 'perola': '#F7F2F0', 'nevoa': '#E9E0DC', 'latao': '#D9A24E', 'bordo': '#6E1222'}
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
P = {k: rgb(v) for k, v in PAL.items()}
TL = json.load(open(os.path.join(BUILD, 'timeline.json')))
CAPS = json.load(open(os.path.join(BUILD, 'captions.json')))
FPS, N = TL['fps'], TL['total_frames']
CUTS = TL['cuts']
SCENE_NAMES = {s['id']: f"Tomada {int(s['id'][1:])} ({s['cena']})" for s in TL['shots']}
R = {}


def node(*args):
    r = subprocess.run(['node', os.path.join(BUILD, 'render.js'), *args], capture_output=True, text=True, cwd=BUILD)
    if r.returncode:
        raise RuntimeError(r.stderr)
    return r.stdout


# ------------------------------------------------------------ 1. caixas de texto em TODOS os quadros
probe_path = os.path.join(QA, 'probe.json')
node('probe', 'all', probe_path)
probe = json.load(open(probe_path))
assert not probe['external'], 'houve pedido para fora da máquina: ' + str(probe['external'])
viol, worst = [], {k: None for k in SAFE}
scene_of = {}
for fr in probe['frames']:
    scene_of[fr['f']] = fr['scene']
    for r in fr['rects']:
        for kind in ('box', 'ink'):
            b = r[kind]
            m = dict(left=b['left'] - SAFE['left'], right=SAFE['right'] - b['right'], top=b['top'] - SAFE['top'], bottom=SAFE['bottom'] - b['bottom'])
            for k, v in m.items():
                if worst[k] is None or v < worst[k][0]:
                    worst[k] = (round(v, 1), fr['f'], r['text'])
            if min(m.values()) < -0.5:
                viol.append((fr['f'], r['text'], kind, {k: round(v, 1) for k, v in m.items()}))
R['area_segura_caixas'] = {'quadros_verificados': len(probe['frames']), 'violacoes': viol[:20], 'n_violacoes': len(viol),
                           'menor_folga_px': {k: {'folga': v[0], 'quadro': v[1], 'texto': v[2]} for k, v in worst.items()}}

# cenas por quadro e cortes
seq = [scene_of[f] for f in range(N)]
changes = [(f, seq[f - 1], seq[f]) for f in range(1, N) if seq[f] != seq[f - 1]]
R['cortes'] = [{'quadro': f, 'tempo_s': round(f / FPS, 3), 'de': SCENE_NAMES[a], 'para': SCENE_NAMES[b]} for f, a, b in changes]
dur = Counter(seq)
R['duracao_cenas_s'] = {SCENE_NAMES[k]: round(v / FPS, 3) for k, v in dur.items()}

# ------------------------------------------------------------ 2. pixels (quadros limpos, sem grão)
bg_path = os.path.join(QA, 'bg.png')
node('bgref', bg_path)
BG = np.asarray(Image.open(bg_path).convert('RGB')).astype(np.float32)
segs = []
names = list(P)
for i, a in enumerate(names):
    for b in names[i + 1:]:
        segs.append((a + '-' + b, P[a], P[b]))


def seg_resid(px, a, b):
    d = b - a
    al = np.clip(((px - a) @ d) / (d @ d), 0, 1)
    return np.linalg.norm(px - (a + al[:, None] * d), axis=1), al


def components(mask, cell=8, grow=2):
    """Conta regiões de um tipo de cor (letras de uma mesma palavra viram uma região)."""
    h, w = mask.shape
    g = mask[:h - h % cell, :w - w % cell].reshape(h // cell, cell, w // cell, cell).sum(axis=(1, 3)) >= 3
    gg = g.copy()
    for _ in range(grow):
        p = np.pad(gg, 1)
        gg = p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    seen = np.zeros_like(gg)
    comps = []
    for y, x in zip(*np.nonzero(gg)):
        if seen[y, x]:
            continue
        stack, cells = [(y, x)], []
        seen[y, x] = True
        while stack:
            cy, cx = stack.pop()
            cells.append((cy, cx))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < gg.shape[0] and 0 <= nx < gg.shape[1] and gg[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((ny, nx))
        cs = np.array(cells)
        if g[cs[:, 0], cs[:, 1]].any():
            comps.append((cs[:, 0].min() * cell, cs[:, 1].min() * cell, (cs[:, 0].max() + 1) * cell, (cs[:, 1].max() + 1) * cell))
    return comps


proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', os.path.join(BUILD, 'render', 'video-limpo.mkv'), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                        stdout=subprocess.PIPE)
outside, unexplained, latao, invented = [], [], [], []
colors_used = Counter()
prev = None
diffs = []
CAP_Y = 1150   # acima: conteúdo da cena; abaixo: legenda
for f in range(N):
    buf = proc.stdout.read(W * H * 3)
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32)
    if prev is not None:
        diffs.append(float(np.abs(fr - prev).mean()))
    prev = fr
    d = np.abs(fr - BG).max(axis=2)
    m = d > 6
    out = m.copy()
    out[SAFE['top']:SAFE['bottom'], SAFE['left']:SAFE['right']] = False
    outside.append(int(out.sum()))
    ys, xs = np.nonzero(m)
    px, bgp = fr[ys, xs], BG[ys, xs]
    best = np.full(len(px), 1e9)
    lat = np.zeros(len(px), bool)
    for k, c in P.items():
        dd = c - bgp
        al = np.clip(((px - bgp) * dd).sum(1) / np.maximum((dd * dd).sum(1), 1e-6), 0, 1)
        res = np.linalg.norm(px - (bgp + al[:, None] * dd), axis=1)
        ok = (res < 8) & (al > 0.5)
        colors_used[k] += int(ok.sum())
        if k == 'latao':
            lat = ok
        best = np.minimum(best, res)
    for name, a, b in segs:
        res, _ = seg_resid(px, a, b)
        best = np.minimum(best, res)
    unexplained.append(int((best >= 8).sum()))
    # o que sobra: é mistura de DUAS cores da paleta sobre o fundo (troca de destaque de 0,3 s, placa bordô acendendo
    # sob texto que entra)? Se não for nem isso, é cor inventada.
    rest = best >= 8
    if rest.any():
        q, bq = px[rest], bgp[rest]
        best3 = np.full(len(q), 1e9)
        for _, a, b in segs:
            A = np.stack([a - bq, b - bq], axis=2)            # (n,3,2)
            AtA = np.einsum('nij,nik->njk', A, A) + 1e-6 * np.eye(2)
            Atb = np.einsum('nij,ni->nj', A, q - bq)
            uv = np.clip(np.linalg.solve(AtA, Atb[..., None])[..., 0], 0, 1)
            sc = np.maximum(uv.sum(1, keepdims=True), 1)
            uv = uv / sc
            best3 = np.minimum(best3, np.linalg.norm(q - (bq + np.einsum('nij,nj->ni', A, uv)), axis=1))
        invented.append(int((best3 >= 8).sum()))
    else:
        invented.append(0)
    lm = np.zeros((H, W), bool)
    lm[ys[lat], xs[lat]] = True
    top = components(lm[:CAP_Y])
    bot = components(lm[CAP_Y:])
    latao.append((len(top), len(bot), top))
proc.wait()

R['area_segura_pixels'] = {'quadros': N, 'quadros_com_tinta_fora': int(sum(1 for o in outside if o)), 'pixels_fora_max': max(outside)}
R['cores'] = {'pixels_por_cor_da_paleta': dict(colors_used),
              'pixels_fora_da_paleta_max_por_quadro': max(unexplained),
              'pixels_fora_da_paleta_total': int(sum(unexplained)),
              'quadros_com_pixel_fora_da_paleta': [f for f, u in enumerate(unexplained) if u > 0][:30],
              'quadros_com_pixel_fora_da_paleta_n': sum(1 for u in unexplained if u > 0),
              'pixels_que_nem_sao_mistura_de_cores_da_paleta_total': int(sum(invented)),
              'pixels_que_nem_sao_mistura_de_cores_da_paleta_max_por_quadro': int(max(invented))}

# destaque latão por cena: quantas regiões latão na área da cena (fora a legenda), quadro a quadro
by_scene = defaultdict(list)
for f, (nt, nb, top) in enumerate(latao):
    by_scene[seq[f]].append((f, nt, nb))
lat_rep = {}
for s, rows in by_scene.items():
    multi = [f for f, nt, nb in rows if nt > 1]
    # agrupa quadros consecutivos com mais de uma região (são as passagens de destaque de 0,3 s)
    spans, cur = [], None
    for f in multi:
        if cur and f == cur[1] + 1:
            cur[1] = f
        else:
            cur = [f, f]
            spans.append(cur)
    lat_rep[SCENE_NAMES[s]] = {'max_regioes_latao_na_cena': max(nt for _, nt, _ in rows),
                               'quadros_com_2_regioes': [{'de_quadro': a, 'ate_quadro': b, 'duracao_s': round((b - a + 1) / FPS, 3)} for a, b in spans],
                               'legenda_com_latao_quadros': sum(1 for _, _, nb in rows if nb > 0)}
R['destaque_latao'] = lat_rep

# cortes secos: a diferença entre quadros vizinhos explode num único quadro, sem rampa antes/depois
cut_ev = []
for c in R['cortes']:
    f = c['quadro']
    win = diffs[max(0, f - 4):f + 3]       # diffs[k] = quadro k+1 vs k
    cut_ev.append({'quadro': f, 'mudanca_media_no_corte': round(diffs[f - 1], 2),
                   'mudanca_media_2_quadros_antes': [round(x, 2) for x in diffs[f - 3:f - 1]]})
R['cortes_secos'] = cut_ev

# ------------------------------------------------------------ 3. legenda: estilo e posição
cs = json.loads(node('capstyle'))
cs['linhas'] = round((cs['box']['height'] - 20) / 67.2)
cs['base_da_caixa_ate_o_pe_px'] = H - cs['box']['bottom']
R['legenda_estilo'] = cs
cap_rects = [(fr['f'], r) for fr in probe['frames'] for r in fr['rects'] if r['id'] == 'capbox']
R['legenda_posicao'] = {
    'quadros_com_legenda': len(cap_rects),
    'base_px_do_pe': sorted({round(H - r['box']['bottom'], 1) for _, r in cap_rects}),
    'altura_caixa_px': sorted({round(r['box']['bottom'] - r['box']['top'], 1) for _, r in cap_rects}),
    'largura_max_caixa_px': round(max(r['box']['right'] - r['box']['left'] for _, r in cap_rects), 1),
}

# ------------------------------------------------------------ 4. contraste (WCAG 2)


def lum(c):
    c = c / 255
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def cr(a, b):
    la, lb = sorted([lum(P[a]), lum(P[b])], reverse=True)
    return round((la + 0.05) / (lb + 0.05), 2)


capbg = P['vinho']   # caixa vinho 82% sobre fundo vinho = vinho
R['contraste'] = {'perola_sobre_vinho': cr('perola', 'vinho'), 'nevoa_sobre_vinho': cr('nevoa', 'vinho'),
                  'latao_sobre_vinho': cr('latao', 'vinho'), 'bordo_sobre_vinho': cr('bordo', 'vinho')}

# ------------------------------------------------------------ 5. logo: área de proteção
last = None
proc = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(BUILD, 'render', 'video-limpo.mkv'), '-vf', f'select=eq(n\\,{N - 1})',
                       '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
fr = np.frombuffer(proc.stdout, np.uint8).reshape(H, W, 3).astype(np.float32)
logo_box = [r for r in probe['frames'][-1]['rects'] if r['id'] == 'logo'][0]['box']
ink = np.abs(fr - BG).max(axis=2) > 40
ly0, ly1 = int(logo_box['top']) - 10, int(logo_box['bottom']) + 10
lm = ink[ly0:ly1]
rows, cols = np.nonzero(lm)
logo_ink = dict(top=ly0 + rows.min(), bottom=ly0 + rows.max(), left=cols.min(), right=cols.max())
# altura do "A" (primeira letra): colunas da primeira letra até o primeiro vão
colhas = lm.any(axis=0)
c0 = cols.min()
c1 = c0
while colhas[c1 + 1]:
    c1 += 1
arows = np.nonzero(lm[:, c0:c1 + 1].any(axis=1))[0]
x_cap = int(arows.max() - arows.min() + 1)
others = ink.copy()
others[logo_ink['top']:logo_ink['bottom'] + 1, logo_ink['left']:logo_ink['right'] + 1] = False
oy, ox = np.nonzero(others)
# distância de cada pixel de outra peça até a caixa da tinta do logo
dx = np.maximum.reduce([logo_ink['left'] - ox, ox - logo_ink['right'], np.zeros_like(ox)])
dy = np.maximum.reduce([logo_ink['top'] - oy, oy - logo_ink['bottom'], np.zeros_like(oy)])
dist = np.sqrt(dx.astype(float) ** 2 + dy.astype(float) ** 2)
k = int(np.argmin(dist))
R['logo'] = {'tinta_do_logo_px': {k2: int(v) for k2, v in logo_ink.items()}, 'x_altura_do_A_px': x_cap,
             'menor_distancia_ate_outro_elemento_px': round(float(dist[k]), 1), 'onde': [int(ox[k]), int(oy[k])],
             'folga_ate_bordas_do_quadro_px': {'esq': int(logo_ink['left']), 'dir': int(W - 1 - logo_ink['right']), 'topo': int(logo_ink['top'])},
             'respeita_x': bool(dist[k] >= x_cap)}

# ------------------------------------------------------------ 6. áudio do MP4 final
mp4 = os.path.join(ROOT, 'reel-r1-peptideos-9x16.mp4')
r = subprocess.run(['ffmpeg', '-nostats', '-i', mp4, '-filter_complex', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
s = r[r.rfind('Summary:'):]
R['audio_mp4'] = {'LUFS_integrado': float(s.split('I:')[1].split('LUFS')[0]), 'LRA': float(s.split('LRA:')[1].split('LU')[0]),
                  'true_peak_dBTP': float(s.split('Peak:')[1].split('dBFS')[0])}
a_mp4, sr = load(mp4)
a_ref, _ = load(os.path.join(BUILD, 'mix', 'mix-final.wav'))
n = min(len(a_mp4), len(a_ref))
xc = [float(np.dot(a_mp4[int(sr * 5):int(sr * 15)], a_ref[int(sr * 5) + o:int(sr * 15) + o])) for o in range(-480, 481, 1)]
R['audio_mp4']['defasagem_vs_mix_ms'] = round((int(np.argmax(xc)) - 480) / sr * 1000, 2)
st, _ = load(mp4, mono=False)
R['audio_mp4']['pico_amostra_dBFS'] = round(float(20 * np.log10(np.abs(st).max())), 2)
R['audio_mp4']['amostras_em_0dBFS'] = int((np.abs(st) >= 0.999).sum())

# ------------------------------------------------------------ 7. legenda .srt x transcrição real
srt = open(os.path.join(ROOT, 'reel-r1-legendas.srt'), encoding='utf-8').read()
srt_txt = ' '.join(b.split('\n', 2)[2].strip() for b in srt.strip().split('\n\n'))
norm = lambda x: re.sub(r'[^\wà-ú ]', '', x.lower()).split()
scribe = [w['text'] for w in json.load(open(os.path.join(BUILD, 'raw', 'takeC_scribe_words.json')))['words'] if w['type'] == 'word' and w['text'] != '—']
R['srt_x_transcricao'] = {'palavras_srt': len(norm(srt_txt)), 'palavras_transcricao': len(norm(' '.join(scribe))),
                          'iguais_palavra_por_palavra': norm(srt_txt) == norm(' '.join(scribe))}
tim = []
for c in CAPS:
    tim.append(c['start'] <= c['words'][0]['s'] + 1e-6 and c['end'] >= c['words'][-1]['e'] - 1e-6)
R['srt_x_transcricao']['blocos_cobrem_a_fala'] = all(tim)
R['srt_x_transcricao']['n_blocos'] = len(CAPS)

# ------------------------------------------------------------ 8. termos proibidos do nicho
screen = ' '.join(r['text'] for fr in probe['frames'] for r in fr['rects'])
html = open(os.path.join(BUILD, 'reel.html'), encoding='utf-8').read()
loc = open(os.path.join(BUILD, 'locucao-r1.txt'), encoding='utf-8').read()
blob = unicodedata.normalize('NFC', ' '.join([screen, loc, srt_txt])).lower()
termos = ['preço', 'r$', 'oferta', 'promoç', 'desconto', 'últimas unidades', 'emagre', 'rejuvenesc', 'trata', 'cura', 'dose', 'protocolo',
          'ciclo', 'aplica', 'injet', 'injeç', 'seringa', 'agulha', 'antes e depois', 'aprovad', 'selo', 'registro', 'remédio', 'medicamento',
          'semaglut', 'tirzepat', 'retatrut', 'bpc', 'ghk', 'tb-500', 'ipamorel', 'melanotan', 'compre já', 'garant']
R['termos_proibidos_encontrados'] = sorted({t for t in termos if t in blob})

json.dump(R, open(os.path.join(QA, 'qa.json'), 'w'), ensure_ascii=False, indent=1, default=str)
print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
