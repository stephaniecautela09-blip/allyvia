# Leva a transcrição real (Scribe) do take para a linha do tempo final,
# monta os blocos de legenda (vídeo e .srt) e os tempos das animações.
import json, os
BASE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f'{BASE}/timeline.json'))
W = [w for w in json.load(open(f'{BASE}/transcricao-scribe-take1.json'))['words'] if w['type'] == 'word']
fps = T['fps']; cut = {k: v / fps for k, v in T['cuts_frames'].items()}
planos = {k: v / fps for k, v in T.get('planos_frames', {}).items()}
END = T['total_frames'] / fps

def remap(t):
    for s in T['voice_segments']:
        a, b = s['src']
        if a - 0.10 <= t <= b + 0.25:   # o Scribe estende início e fim da palavra pelo silêncio
            return round(s['dst'] + (min(max(t, a), b) - a), 3)
    raise ValueError(f'palavra fora dos trechos: {t}')
words = [dict(txt=w['text'], s=remap(w['start']), e=remap(w['end'])) for w in W]

# blocos de legenda: (nº de palavras, texto exibido, trecho em destaque)
BLOCOS = [
    (3, 'Esse laudo aí', None),
    (6, 'pode não ser do seu lote.', 'seu lote'),
    (4, 'Chega um PDF bonito,', None),
    (4, 'com carimbo e assinatura.', None),
    (5, 'E é você que assina', None),
    (5, 'pelo que entra no estoque.', None),
    (2, 'Três campos.', None),
    (5, 'Um: o lote do laudo', None),
    (5, 'é o mesmo do rótulo?', None),
    (5, 'Dois: a data de emissão', None),
    (3, 'cobre esse lote?', None),
    (3, 'Três: qual laboratório', None),
    (5, 'assinou, e por qual método?', None),
    (6, 'Se um desses três não fecha,', None),
    (5, 'não é laudo: é papel.', 'papel'),
    (2, 'Comente LAUDO', 'LAUDO'),
    (7, 'que a equipe te chama no grupo.', None),
]
assert sum(b[0] for b in BLOCOS) == len(words), (sum(b[0] for b in BLOCOS), len(words))
cuts_sorted = sorted(cut.values())
caps = []; i = 0
for n, txt, dest in BLOCOS:
    ws = words[i:i+n]; i += n
    # confere o texto do bloco com a transcrição (sem caixa e sem pontuação)
    norm = lambda s: ''.join(c for c in s.lower() if c.isalnum() or c == ' ').split()
    assert norm(' '.join(w['txt'] for w in ws)) == norm(txt), (txt, [w['txt'] for w in ws])
    caps.append(dict(s=ws[0]['s'], e=ws[-1]['e'], txt=txt, dest=dest))
for c in caps:
    c['s'] = max(0.0, round(c['s'] - 0.04, 3))
for k, c in enumerate(caps):
    nxt = caps[k+1]['s'] if k + 1 < len(caps) else END
    nxt_cut = min([x for x in cuts_sorted if x > c['s'] + 0.01] + [END])
    c['e'] = round(min(c['e'] + 0.30, nxt - 0.001, nxt_cut - 0.001, END), 3)
    # troca de plano dentro da cena: se a legenda passaria menos de 0,2 s do corte, termina no corte
    for pc in planos.values():
        if c['s'] < pc < c['e'] and c['e'] - pc < 0.2:
            c['e'] = round(pc - 0.001, 3)

def wt(txt, n=1):
    k = 0
    for w in words:
        if w['txt'].strip('.,:?') == txt:
            k += 1
            if k == n: return w['s']
    raise KeyError(txt)
cues = dict(
    end=END, cut={**cut, **planos},
    sfx=[f['em'] for f in T['sfx']],
    pdf=wt('PDF'), carimbo=wt('carimbo'), assinatura=wt('assinatura'), e_voce=wt('E'),
    estoque=wt('estoque'), tres_campos=wt('Três'), um=wt('Um'), mesmo=wt('mesmo'),
    dois=wt('Dois'), emissao=wt('emissão'), lote_s6=wt('lote', 3), tres=wt('Três', 2),
    laboratorio=wt('laboratório'), assinou=wt('assinou'), metodo=wt('método'),
    se=wt('Se'), nao_fecha=wt('não', 2), e_papel=wt('é', 4), papel=wt('papel'), comente=wt('Comente'),
    caps=caps, words=words)
open(f'{BASE}/cues.js', 'w').write('window.CUES = ' + json.dumps(cues, ensure_ascii=False, indent=1) + ';\n')

def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
srt = '\n'.join(f"{k+1}\n{ts(c['s'])} --> {ts(c['e'])}\n{c['txt']}\n" for k, c in enumerate(caps))
open(os.path.join(BASE, '..', 'entrega', 'reel-r2-legendas.srt'), 'w', encoding='utf-8').write(srt)
print(srt)
print({k: v for k, v in cues.items() if k not in ('caps', 'words')})
