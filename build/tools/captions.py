"""Blocos de legenda a partir dos tempos reais das palavras (timeline.json).
Gera build/captions.json (para a legenda queimada) e ../reel-r1-legendas.srt (mesmos blocos, mesmos tempos)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.dirname(HERE)
ROOT = os.path.dirname(BUILD)
T = json.load(open(os.path.join(BUILD, 'timeline.json')))
words = [w for w in T['words'] if w['text'] != '—']

# blocos na ordem da fala; destaque = palavra que vira latão quando é dita (a mesma do destaque da cena)
CHUNKS = [
    ("Seu fornecedor sabe explicar", "explicar"),
    ("o que ele te vende?", None),
    ("O nome aparece no rótulo,", None),
    ("na tabela e no grupo.", None),
    ("E fica a dúvida:", None),
    ("isso é cosmético,", None),
    ("insumo ou suplemento?", None),
    ("Peptídeo é uma sequência", None),
    ("curta de aminoácidos", None),
    ("um pedaço de proteína", None),
    ("que funciona como sinal.", "sinal."),
    ("A mesma molécula pode entrar", None),
    ("em três categorias:", None),
    ("cosmético, insumo", None),
    ("ou suplemento.", None),
    ("E a categoria define", "categoria"),
    ("o papel que vem junto.", None),
    ("Peptídeo não se compra", None),
    ("pelo nome.", "nome."),
    ("Se compra pela categoria,", None),
    ("pelo lote e pelo laudo.", None),
    ("Comente grupo", "grupo"),
    ("que a equipe te chama.", None),
]

LEAD_IN = 0.05      # o bloco aparece 50 ms antes da primeira palavra
HOLD = 0.35         # depois da última palavra, segura no máximo isto se vier pausa longa
MIN_GAP_JOIN = 0.6  # pausas menores que isto: o bloco fica até o próximo começar

out, k = [], 0
for text, hl in CHUNKS:
    toks = text.split()
    ws = words[k:k + len(toks)]
    got = [w['text'] for w in ws]
    assert got == toks, (text, got)
    k += len(toks)
    # aparece 50 ms antes da 1ª palavra, mas nunca antes de a última palavra do bloco anterior terminar
    st = ws[0]['start'] - LEAD_IN
    if out:
        st = max(st, out[-1]['last_end'])
    # se o bloco apareceria 1–3 quadros antes de um corte e a fala dele só começa depois do corte, entra no corte
    for cut in (f / T['fps'] for f in sorted(T['cuts'].values())):
        if 0 < cut - st < 0.1 and ws[0]['start'] >= cut:
            st = cut
    item = {'text': text, 'start': round(st, 3), 'last_end': ws[-1]['end'],
            'words': [{'t': w['text'], 's': w['start'], 'e': w['end']} for w in ws]}
    if hl:
        hw = [w for w in ws if w['text'] == hl][0]
        item['hl'] = {'word': hl, 'at': hw['start']}
    out.append(item)

# destaque da legenda: entra quando a palavra é dita; se assim ficar menos de 0,5 s visível no bloco,
# entra junto com o bloco (é a mesma palavra que já está em latão na cena: explicar, grupo)
HL_MIN = 0.5
assert k == len(words), 'sobrou palavra sem legenda'

for i, c in enumerate(out):
    if i + 1 < len(out):
        nxt = out[i + 1]['start']
        c['end'] = round(nxt if nxt - c['last_end'] < MIN_GAP_JOIN else c['last_end'] + HOLD, 3)
    else:
        c['end'] = round(min(c['last_end'] + 0.45, T['total_s']), 3)

for c in out:
    if 'hl' in c and c['end'] - (c['hl']['at'] + 0.3) < HL_MIN:
        c['hl']['at'] = c['start']
        c['hl']['regra'] = 'junto com o bloco'
    elif 'hl' in c:
        c['hl']['regra'] = 'quando a palavra é dita'

# legenda não atravessa corte de cena: termina no quadro do corte e a próxima começa nele
cuts = sorted(f / T['fps'] for f in T['cuts'].values())
for c in out:
    for cut in cuts:
        if c['last_end'] <= cut < c['end']:
            c['end'] = round(cut, 3)
        if 0 < c['start'] - cut < 0.15:
            c['start'] = round(cut, 3)

json.dump(out, open(os.path.join(BUILD, 'captions.json'), 'w'), ensure_ascii=False, indent=1)


def ts(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


with open(os.path.join(ROOT, 'reel-r1-legendas.srt'), 'w', encoding='utf-8') as f:
    for i, c in enumerate(out, 1):
        f.write(f"{i}\n{ts(c['start'])} --> {ts(c['end'])}\n{c['text']}\n\n")
print(len(out), 'blocos; último termina em', out[-1]['end'])
for c in out:
    print(f"{c['start']:6.3f}-{c['end']:6.3f}  {c['text']}")
