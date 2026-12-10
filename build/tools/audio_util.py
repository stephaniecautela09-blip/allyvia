import subprocess, numpy as np, json, sys

def load(path, sr=48000, mono=True):
    ch = 1 if mono else 2
    out = subprocess.run(["ffmpeg","-v","error","-i",path,"-f","f32le","-ac",str(ch),"-ar",str(sr),"-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(out, dtype=np.float32)
    if not mono: a = a.reshape(-1,2)
    return a, sr

def save_wav(path, a, sr=48000):
    a = np.asarray(a, dtype=np.float32)
    ch = 1 if a.ndim==1 else a.shape[1]
    p = subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac",str(ch),"-ar",str(sr),"-i","-",
                        "-c:a","pcm_s24le",path], input=a.tobytes(), check=True)

def rms_env(a, sr, win=0.01):
    n = int(sr*win)
    m = len(a)//n
    x = a[:m*n].reshape(m,n)
    return np.sqrt((x**2).mean(axis=1)+1e-12), win

def db(x): return 20*np.log10(np.maximum(x,1e-9))

def silences(a, sr, thr_db=-45, min_len=0.06, win=0.01):
    e, w = rms_env(a, sr, win)
    ref = np.percentile(e, 95)
    s = db(e/ref) < thr_db
    regs=[]; i=0
    while i < len(s):
        if s[i]:
            j=i
            while j < len(s) and s[j]: j+=1
            if (j-i)*w >= min_len: regs.append((i*w, j*w))
            i=j
        else: i+=1
    return regs
