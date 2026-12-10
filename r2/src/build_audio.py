# Monta a trilha do R2 a partir da linha do tempo (timeline.json).
import json, subprocess, re, sys, os
import numpy as np
SR = 48000
BASE = os.path.dirname(os.path.abspath(__file__))
RAW = sys.argv[1]            # pasta com os brutos do ElevenLabs
OUT = sys.argv[2]            # pasta de saída (stems e mix)
os.makedirs(OUT, exist_ok=True)
T = json.load(open(os.path.join(BASE, 'timeline.json')))
DUR = T['total_frames'] / T['fps']
N = int(round(DUR * SR))

def load(p, ch=2):
    raw = subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, ch).copy()

def save(p, x):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac',str(x.shape[1]),'-i','-','-c:a','pcm_f32le',p],input=x.astype(np.float32).tobytes(),check=True)

def loud(p):
    r = subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    s = r[r.rfind('Summary:'):]
    I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', s).group(1))
    tp = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', s).group(1))
    return I, tp

def fades(x, fi, fo):
    n = len(x); a = int(fi*SR); b = int(fo*SR)
    if a: x[:a] *= np.linspace(0,1,a)[:,None]
    if b: x[n-b:] *= np.linspace(1,0,b)[:,None]
    return x

def place(buf, x, t):
    i = int(round(t*SR)); j = min(len(buf), i+len(x))
    buf[i:j] += x[:j-i]

def deesser(x, margem_db=6.0, max_db=6.0, n=1024, hop=256):
    # De-esser leve por faixa: quando a energia de 5-11 kHz passa de (corpo da voz - margem),
    # baixa só as frequências acima de ~5 kHz, no máximo max_db. Vogais ficam intactas.
    w = 0.5 - 0.5*np.cos(2*np.pi*np.arange(n)/n)
    f = np.fft.rfftfreq(n, 1/SR)
    lo = (f >= 80) & (f < 4000); hi = (f >= 5000) & (f < 11000)
    shelf = np.clip((f - 4000) / 1000, 0, 1)            # 0 abaixo de 4 kHz, 1 acima de 5 kHz
    mono = x.mean(1); pad = np.concatenate([np.zeros(n), mono, np.zeros(n)])
    idx = range(0, len(pad) - n, hop)
    red = []
    for i in idx:
        X = np.abs(np.fft.rfft(pad[i:i+n]*w))**2
        L = 10*np.log10(X[lo].sum() + 1e-12); H = 10*np.log10(X[hi].sum() + 1e-12)
        red.append(np.clip(H - (L - margem_db), 0, max_db))
    red = np.array(red)
    # suavização: ataque rápido, soltura de ~25 ms
    sm = np.zeros_like(red); a = 0.0; rel = np.exp(-hop/SR/0.025)
    for k, r in enumerate(red):
        a = r if r > a else a*rel + r*(1-rel); sm[k] = a
    out = np.zeros((len(pad), x.shape[1])); norm = np.zeros(len(pad))
    padc = np.vstack([np.zeros((n, x.shape[1])), x, np.zeros((n, x.shape[1]))])
    for k, i in enumerate(idx):
        g = 10**(-sm[k]*shelf/20)
        for c in range(x.shape[1]):
            out[i:i+n, c] += np.fft.irfft(np.fft.rfft(padc[i:i+n, c]*w)*g, n)*w
        norm[i:i+n] += w*w
    out = out / np.maximum(norm, 1e-9)[:, None]
    return out[n:n+len(x)].astype(np.float32), sm

# --- locução
v = load(os.path.join(RAW, T['voice_take']))
v, _red = deesser(v)
print('de-esser: reducao media nos quadros com "s" forte %.1f dB, maxima %.1f dB, %d%% dos quadros tocados' % (
    _red[_red > 0.5].mean() if (_red > 0.5).any() else 0, _red.max(), 100*(_red > 0.5).mean()))
voz = np.zeros((N,2), np.float32)
for s in T['voice_segments']:
    a, b = s['src']; seg = v[int(a*SR):int(b*SR)].copy()
    place(voz, fades(seg, 0.008, 0.012), s['dst'])
# --- efeitos (cada um no seu stem)
fx_all = np.zeros((N,2), np.float32)
stems_fx = {}
for f in T['sfx']:
    x = load(os.path.join(RAW, f['fonte']))
    a, b = f['corte']; seg = x[int(a*SR):int(b*SR)].copy()
    seg = fades(seg, 0.004, f['fade_out'])
    seg *= 10**(f['pico_dbfs']/20) / (np.abs(seg).max()+1e-9)
    stems_fx.setdefault(f['nome'], seg)
    place(fx_all, seg, f['em'])
# --- fundo
m = load(os.path.join(RAW, T['fundo']['fonte']))[:N].copy()
m = fades(m, 0.0, T['fundo']['fade_out'])

save(f'{OUT}/_voz.wav', voz); save(f'{OUT}/_fundo.wav', m); save(f'{OUT}/_fx.wav', fx_all)
Iv, _ = loud(f'{OUT}/_voz.wav'); Im, _ = loud(f'{OUT}/_fundo.wav')
gv = 10**((T['mix_alvo_lufs'] - 0.4 - Iv)/20)
gm = 10**((T['fundo']['alvo_lufs_na_mixagem'] - Im)/20)
mix = voz*gv + m*gm + fx_all
save(f'{OUT}/_mix_pre.wav', mix)
I, tp = loud(f'{OUT}/_mix_pre.wav')
g = 10**((T['mix_alvo_lufs'] - I)/20)
mix *= g; gv*=g; gm*=g
save(f'{OUT}/_mix_ganho.wav', mix)
# limitador suave só nos picos (teto -2 dBFS), para o pico real ficar abaixo de -1 dBTP depois do AAC
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{OUT}/_mix_ganho.wav','-af','alimiter=limit=0.7943:attack=5:release=60:level=false:asc=1:latency=1',
                '-c:a','pcm_f32le',f'{OUT}/mix.wav'],check=True)
I2, tp2 = loud(f'{OUT}/mix.wav')
# stems no nível final da mistura
save(f'{OUT}/voz_final.wav', voz*gv); save(f'{OUT}/fundo_final.wav', m*gm)
Ivf, tpv = loud(f'{OUT}/voz_final.wav'); Imf, tpm = loud(f'{OUT}/fundo_final.wav')
for k, seg in stems_fx.items(): save(f'{OUT}/{k}.wav', seg)
rel = dict(duracao_s=DUR, voz_lufs=Ivf, voz_tp=tpv, fundo_lufs=Imf, fundo_tp=tpm, mix_lufs=I2, mix_true_peak=tp2,
           ganho_voz_db=20*np.log10(gv), ganho_fundo_db=20*np.log10(gm))
json.dump(rel, open(f'{OUT}/medidas_audio.json','w'), indent=2)
print(json.dumps(rel, indent=2))
