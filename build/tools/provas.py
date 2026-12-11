"""Provas visuais a partir do MP4 FINAL: um quadro de cada cena com a área segura e as caixas de texto marcadas,
e uma prancha com quadros espalhados pelo vídeo."""
import json, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.dirname(HERE)
ROOT = os.path.dirname(BUILD)
PROVA = os.path.join(ROOT, 'conferencia')
MP4 = os.path.join(ROOT, 'reel-r1-peptideos-9x16.mp4')
W, H = 1080, 1920
SAFE = (65, 270, W - 65, H - 672)
TL = json.load(open(os.path.join(BUILD, 'timeline.json')))
FONT = os.path.join(BUILD, 'fonts')


def frame(n):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', MP4, '-vf', f'select=eq(n\\,{n})', '-vsync', '0', '-frames:v', '1',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return Image.frombytes('RGB', (W, H), out)


def probe(frames):
    p = os.path.join(BUILD, 'qa', 'probe-provas.json')
    subprocess.run(['node', os.path.join(BUILD, 'render.js'), 'probe', ','.join(map(str, frames)), p], check=True, cwd=BUILD)
    return {fr['f']: fr['rects'] for fr in json.load(open(p))['frames']}


try:
    lab_font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
except OSError:
    lab_font = small = ImageFont.load_default()

# um quadro de cada tomada, já com tudo o que entra nela visível
CENAS = [(s['id'][1:], f"Tomada {int(s['id'][1:])} · {s['cena']}", f) for s, f in
         zip(TL['shots'], [80, 172, 218, 300, 390, 466, 530, 604, 675, 740, 808, 896])]
for old in os.listdir(PROVA):
    if old.startswith('area-segura-'):
        os.remove(os.path.join(PROVA, old))
rects = probe([f for _, _, f in CENAS])
for key, nome, f in CENAS:
    im = frame(f).convert('RGBA')
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    red = (255, 40, 40, 70)
    d.rectangle([0, 0, W, SAFE[1]], fill=red)
    d.rectangle([0, SAFE[3], W, H], fill=red)
    d.rectangle([0, SAFE[1], SAFE[0], SAFE[3]], fill=red)
    d.rectangle([SAFE[2], SAFE[1], W, SAFE[3]], fill=red)
    d.rectangle(list(SAFE), outline=(0, 229, 255, 255), width=3)
    for x in range(0, W, 24):   # linha pontilhada: base pedida no briefing (640 px do pé)
        d.line([x, H - 640, x + 12, H - 640], fill=(255, 210, 0, 255), width=3)
    worst = 1e9
    for r in rects[f]:
        b = r['ink']
        d.rectangle([b['left'], b['top'], b['right'], b['bottom']], outline=(60, 255, 120, 255), width=2)
        worst = min(worst, b['left'] - SAFE[0], SAFE[2] - b['right'], b['top'] - SAFE[1], SAFE[3] - b['bottom'])
    t = f / TL['fps']
    d.text((20, 20), f'{nome} · quadro {f} · {t:.2f} s', font=lab_font, fill=(255, 255, 255, 255))
    d.text((20, 60), f'Azul: área segura (270 topo · 672 pé · 65 lados). Verde: caixa de cada texto.', font=small, fill=(255, 255, 255, 255))
    d.text((20, 88), f'Menor folga de um texto até a borda da área segura: {worst:.0f} px', font=small, fill=(255, 255, 255, 255))
    d.text((20, H - 640 - 34), 'amarelo: 640 px do pé (base pedida para a legenda)', font=small, fill=(255, 210, 0, 255))
    d.text((20, SAFE[3] + 12), 'azul: 672 px do pé (limite da área segura) = base usada', font=small, fill=(0, 229, 255, 255))
    out = Image.alpha_composite(im, ov).convert('RGB')
    out.save(os.path.join(PROVA, f'area-segura-tomada-{key}.jpg'), quality=88)
    print(nome, f, 'menor folga', round(worst, 1))

# prancha com quadros espalhados pelo MP4 final
spread = [40, 150, 210, 290, 380, 460, 525, 580, 660, 735, 800, 860]
ims = [frame(f) for f in spread]
s = 0.3
th = [im.resize((int(W * s), int(H * s)), Image.LANCZOS) for im in ims]
gap, cols = 10, 6
rows = (len(th) + cols - 1) // cols
sheet = Image.new('RGB', (cols * th[0].width + (cols + 1) * gap, rows * (th[0].height + 40) + gap), (245, 242, 240))
d = ImageDraw.Draw(sheet)
for i, (f, tt) in enumerate(zip(spread, th)):
    x = gap + (i % cols) * (tt.width + gap)
    y = (i // cols) * (tt.height + 40 + gap // 2)
    d.text((x, y + 8), f'quadro {f} · {f / TL["fps"]:.2f} s', font=small, fill=(30, 4, 8))
    sheet.paste(tt, (x, y + 36))
sheet.save(os.path.join(PROVA, 'quadros-do-mp4-final.jpg'), quality=88)
print('prancha', sheet.size)
