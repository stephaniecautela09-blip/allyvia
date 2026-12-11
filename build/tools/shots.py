"""Montagem v2: 12 tomadas com corte seco, cada uma entre 1,5 s e 3,0 s no ar.
Escreve os cortes em build/timeline.json (chave 'cuts', em quadros) e a lista de tomadas ('shots').
Roda depois de audio_build.py (que reescreve timeline.json)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.dirname(HERE)
P = os.path.join(BUILD, 'timeline.json')
T = json.load(open(P))
FPS, N = T['fps'], T['total_frames']

# (id, quadro de entrada, cena do roteiro, o que mostra)
SHOTS = [
    ('t01', 0,   'Cena 1',  'gancho: Ele sabe explicar / o que te vende?'),
    ('t02', 85,  'Cena 2',  'o nome nos três lugares: rótulo, tabela, grupo (um cartão por toque)'),
    ('t03', 175, 'Cena 2',  'os três cartões, linha de interrogação e "afinal, o que é?"'),
    ('t04', 222, 'Cena 2',  'cosmético, insumo ou suplemento? (cada opção quando é dita)'),
    ('t05', 305, 'Cena 3a', 'a corrente se desenha: sequência curta de aminoácidos'),
    ('t06', 393, 'Cena 3b', 'corrente vai para o canto; "um pedaço de proteína que funciona como sinal"'),
    ('t07', 470, 'Cena 3c', 'a mesma molécula, três categorias'),
    ('t08', 534, 'Cena 3c', 'três colunas com o filete acompanhando a fala'),
    ('t09', 608, 'Cena 3c', 'o que muda é a categoria'),
    ('t10', 679, 'Cena 4',  'não se compra pelo nome (risco latão no "nome")'),
    ('t11', 744, 'Cena 4',  'se compra pelo papel: categoria, lote, laudo'),
    ('t12', 812, 'Fecho',   'logo, assinatura e Comente GRUPO'),
]

words = [w for w in T['words'] if w['text'] != '—']
out = []
for i, (sid, f0, cena, desc) in enumerate(SHOTS):
    f1 = SHOTS[i + 1][1] if i + 1 < len(SHOTS) else N
    dur = (f1 - f0) / FPS
    assert 1.5 - 1e-9 <= dur <= 3.0 + 1e-9, (sid, dur)
    t = f0 / FPS
    inside = [w['text'] for w in words if w['start'] < t < w['end']]
    out.append({'id': sid, 'from': f0, 'to': f1, 'dur_s': round(dur, 3), 'cena': cena, 'mostra': desc,
                'corte_dentro_da_palavra': inside[0] if (inside and f0) else None})

# o carimbo do áudio cai no corte para o fecho (audio_build.py): o corte t11→t12 tem de ser o mesmo quadro
carimbo = [f for f in T['fx'] if f['efeito'] == 'carimbo'][0]
assert round(carimbo['ataque'] * FPS) == SHOTS[-1][1], (carimbo['ataque'], SHOTS[-1][1])

T['shots'] = out
T['cuts'] = {f"{a['id']}_{b['id']}": b['from'] for a, b in zip(out, out[1:])}
T['cuts_s'] = {k: round(f / FPS, 3) for k, f in T['cuts'].items()}
json.dump(T, open(P, 'w'), ensure_ascii=False, indent=1)
for s in out:
    print(f"{s['id']}  {s['from']:3d}-{s['to']:3d}  {s['from']/FPS:6.3f}-{s['to']/FPS:6.3f}  {s['dur_s']:.3f} s  {s['cena']:8s} corte em palavra: {s['corte_dentro_da_palavra']}")
