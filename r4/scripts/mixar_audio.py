"""Mixagem R4: locução editada + fundo instrumental + 3 efeitos nomeados.
Exporta as faixas em audio/ e a mistura final (wav) para o vídeo."""
import subprocess, numpy as np, os, sys, json
R4 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BR = os.path.join(R4, 'brutos'); AU = os.path.join(R4, 'audio'); TMP = sys.argv[1]
SR = 48000; DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 29.8
N = int(round(DUR*SR))

def dec(p, ss=None, t=None, ch=2):
    a = (f"-ss {ss} " if ss is not None else "") + (f"-t {t} " if t is not None else "")
    raw = subprocess.run(f"ffmpeg -hide_banner -loglevel error {a}-i '{p}' -f f32le -ac {ch} -ar {SR} -af aresample=resampler=soxr -", shell=True, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy()
def fades(x, fi, fo):
    n1, n2 = int(fi*SR), int(fo*SR)
    if n1: x[:n1] *= np.linspace(0, 1, n1)[:, None]
    if n2: x[-n2:] *= np.linspace(1, 0, n2)[:, None]**2
    return x
def db(g): return 10**(g/20)
def place(buf, x, t):
    k = int(round(t*SR)); buf[k:k+len(x)] += x[:max(0, len(buf)-k)]

# --- fontes ---
voz = dec(os.path.join(TMP, 'locucao-editada.wav'), ch=2)
voz = np.vstack([voz, np.zeros((N-len(voz), 2), np.float32)])[:N]
musica = dec(os.path.join(BR, 'fundo-musica.mp3'), ss=1.2, t=DUR)
musica = np.vstack([musica, np.zeros((N-len(musica), 2), np.float32)])[:N]
fita = fades(dec(os.path.join(BR, 'fita-4.mp3'), ss=0.60, t=0.54), 0.015, 0.08)
toque = fades(dec(os.path.join(BR, 'toque-1.mp3'), ss=0.31, t=0.15), 0.004, 0.05)
carimbo = fades(dec(os.path.join(BR, 'carimbo-3.mp3'), ss=0.38, t=0.22), 0.004, 0.06)

# nivela o fundo: a 2a metade da trilha sobe ~2 dB; rampa de 1 s compensa
t = np.arange(N)/SR
env = np.where(t < 13.4, 0.0, np.where(t > 14.4, -2.0, -2.0*(t-13.4)))
musica *= db(env)[:, None]

G = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
gv, gm, gf, gt, gc = G.get('voz', -0.6), G.get('fundo', -7.0), G.get('fita', 0.0), G.get('toque', 4.0), G.get('carimbo', -7.0)
EF = {  # efeito: (arquivo, sinal, ganho, [instantes])
 'sfx-fita-embalagem': (fita, gf, [4.00]),
 'sfx-toque-protecao': (toque, gt, [11.18, 14.647, 17.647]),
 'sfx-carimbo-fecho': (carimbo, gc, [26.37]),
}
pistas = {'locucao-r4': voz*db(gv), 'fundo-instrumental': musica*db(gm)}
for nome, (sig, g, ts) in EF.items():
    b = np.zeros((N, 2), np.float32)
    for x in ts: place(b, sig*db(g), x)
    pistas[nome] = b
mix = sum(pistas.values())
np.save(os.path.join(TMP, 'pistas.npy'), {k: v for k, v in pistas.items()}, allow_pickle=True)

def wav(p, x):
    subprocess.run(f"ffmpeg -hide_banner -loglevel error -y -f f32le -ac 2 -ar {SR} -i - -c:a pcm_f32le '{p}'", shell=True, input=x.astype(np.float32).tobytes(), check=True)
wav(os.path.join(TMP, 'mix-pre.wav'), mix)
for k, v in pistas.items(): wav(os.path.join(TMP, f'pista-{k}.wav'), v)
# efeitos isolados (cada um no seu arquivo, sem silêncio)
for nome, (sig, g, ts) in EF.items(): wav(os.path.join(TMP, f'{nome}-isolado.wav'), sig*db(g))
print('ok', N/SR)
