# Conferência · R1 · Allyvia · "Seu fornecedor sabe explicar o que ele te vende?"

Reels de 30 s para @alvpepie · feito em 10/12/2026 · Norte Digital

---

## Antes de postar: 4 pontos que precisam de uma pessoa

1. **Logo provisório.** Não veio arquivo da logo (o briefing fala em "arquivo anexado", mas nada foi anexado, e o dossiê do cliente diz que a logo ainda não existe). No fecho está escrito "Allyvia" na fonte da marca (Newsreader, pérola). Quando a logo chegar, a troca leva cerca de 5 minutos (ver "Como trocar o logo" no fim).
2. **Uma frase para o responsável técnico da Allyvia confirmar:** "A mesma molécula pode entrar em três categorias: cosmético, insumo ou suplemento." É uma simplificação: na prática, cada categoria tem lista própria do que é permitido e documentação própria, e nem toda molécula pode estar nas três. Não é item da lista de proibidos, mas precisa do OK de quem responde tecnicamente pela empresa.
3. **Ouvir uma vez no celular** (com fone e sem fone). Eu não consigo ouvir: conferi o áudio por medição e pela transcrição (detalhes no item 9). O ponto principal: se os três toques e o carimbo estão audíveis e discretos.
4. **Posição da legenda: 640 ou 672 px?** O briefing pede a base da legenda a 640 px do pé, mas também manda deixar 672 px livres no pé. As duas coisas não cabem juntas. Usei 672 (a legenda fica 32 px mais alta, dentro da área livre). Se preferirem 640, é a mudança de um número e uma nova renderização.

---

## Arquivos entregues

| Arquivo | O que é |
|---|---|
| `reel-r1-peptideos-9x16.mp4` | Vídeo final: 1080 × 1920, 30 fps, H.264 High (yuv420p, BT.709), CRF 18, AAC 48 kHz estéreo 256 kb/s, +faststart. 29,900 s. 70,5 MB. |
| `reel-r1-capa-3x4.png` | Capa 1080 × 1440 (recorte 3:4 da grade), mesma composição da cena 1, com o mesmo grão e a mesma vinheta. |
| `reel-r1-legendas.srt` | 23 blocos, tirados dos tempos reais da fala. São os mesmos blocos e tempos da legenda queimada. |
| `audio/locucao-r1.mp3` | Locução editada (só pausas alongadas; nenhuma palavra cortada ou acelerada), já na linha do tempo do vídeo. |
| `audio/efeito-toque-cartao.mp3` | Toque dos três cartões (usado 3 vezes). |
| `audio/efeito-carimbo-fecho.mp3` | Carimbo do corte para o fecho. |
| `audio/fundo-instrumental-r1.mp3` | Fundo instrumental já recortado e com a saída suave. |
| `audio/originais-elevenlabs/` | Os 4 áudios como saíram do ElevenLabs, sem edição. |
| `legenda-do-post-r1.txt` | Legenda do post, exatamente como veio no briefing (sem alteração). |
| `conferencia/area-segura-cena-*.jpg` | Prova da área segura: um quadro de cada cena, tirado do MP4 final, com a área marcada. |
| `conferencia/quadros-do-mp4-final.jpg` | 8 quadros espalhados pelo MP4 final. |
| `build/` | Tudo o que gera o vídeo (animação, áudio, legenda, conferência). Refaz o vídeo do zero. |

---

## Lista de aceite

### 1. Duração real medida com ffprobe, até 30,0 s — [x] OK
- `ffprobe`: formato **29,900000 s**; vídeo 29,900 s com **897 quadros**; áudio 29,900 s.
- A locução editada vai de 0,10 s até 29,386 s (fim de "chama."). Sobram 0,51 s de fecho parado depois da última palavra.

### 2. Nenhum texto fora da área segura — [x] OK
Área segura: 270 px livres no topo, 672 px no pé, 65 px de cada lado (texto entre x 65–1015 e y 270–1248).
- **Por caixa de texto, nos 897 quadros:** todas as caixas de texto visíveis foram medidas quadro a quadro. **0 violações.** Menor folga: 15 px nas laterais (título da cena 1 e da cena 3b), 176 px no topo, 0 px no pé (a caixa da legenda encosta exatamente na linha dos 672 px, por decisão — ver ponto 4 acima).
- **Por pixel, nos 897 quadros:** comparei cada quadro com o fundo puro. **0 pixels** de qualquer elemento fora da área segura, em todos os quadros.
- **Provas (um quadro de cada cena, do MP4 final):** `conferencia/area-segura-cena-1.jpg`, `-2`, `-3a`, `-3b`, `-3c`, `-4`, `-5` (fecho). Azul = limite da área segura; verde = caixa de cada texto; amarelo = linha dos 640 px pedida para a legenda.

### 3. Legenda queimada na especificação e .srt batendo com a transcrição — [x] OK, com uma ressalva (base 672 em vez de 640)
Medido no navegador que renderizou o vídeo:

| Item | Pedido | Medido |
|---|---|---|
| Fonte | Manrope 600 | Manrope, peso 600 |
| Tamanho | 56 px | 56 px (entrelinha 67,2 px) |
| Cor | #F7F2F0 | rgb(247, 242, 240) = #F7F2F0 |
| Destaque | #D9A24E | latão #D9A24E (só "explicar", "sinal" e "grupo", sempre a mesma palavra que está em destaque na cena) |
| Caixa | vinho 82% com 10 px de folga | rgba(30, 4, 8, 0,82), folga 10 px |
| Alinhamento | centralizada | centralizada |
| Caixa alta | não | não (text-transform: none) |
| Linhas | no máximo 2 | todos os 23 blocos têm 1 linha (caixa de 87,2 px; a mais larga tem 840,5 px) |
| Base | 640 px do pé | **672 px do pé** em todos os 880 quadros com legenda (ver ponto 4) |

- **.srt × transcrição real:** a locução foi transcrita no ElevenLabs (Scribe, eleven_scribe_v1, no take usado). As 87 palavras do .srt são **iguais, palavra por palavra**, às 87 da transcrição. Todos os 23 blocos cobrem a fala inteira do seu trecho.
- **Tempos conferidos no próprio áudio:** todas as 15 pausas de 0,12 s ou mais entre palavras são silêncio de verdade (entre −67 e −82 dB) e não existe silêncio no meio de nenhuma palavra.
- A legenda nunca atravessa um corte: troca no mesmo quadro do corte.

### 4. Só as cores da lista; um único destaque de latão por cena — [x] OK
- **Cores (medido pixel a pixel nos 897 quadros):** tudo o que aparece é vinho, pérola, névoa, latão ou bordô (ou a borda suavizada entre eles). Os únicos tons intermediários aparecem nas trocas de destaque de 0,3 s pedidas pelo briefing e em bordas de até 11 pixels:

| Quadros | Tempo | Motivo |
|---|---|---|
| 5–8 | 0,17–0,30 s | "explicar" da legenda passando de pérola para latão |
| 219–220 | 7,30–7,37 s | linha da cena 2 passando de latão para névoa |
| 394–405 | 13,1–13,5 s | 1 a 4 pixels na corrente encolhendo |
| 448–451 | 14,9–15,1 s | elo passando de latão para bordô e "sinal" de pérola para latão |
| 538–677 | 17,9–22,6 s | até 11 pixels onde o filete latão encosta no contorno névoa |
| 828–831 | 27,6–27,7 s | "grupo" da legenda passando de pérola para latão |

- **Contraste (WCAG):** pérola sobre vinho **17,6 : 1** · névoa sobre vinho **15,0 : 1** · latão sobre vinho **8,6 : 1** (todos acima de 7 : 1, o nível mais alto). Bordô sobre vinho 1,65 : 1, por isso bordô aparece só como grafismo (o elo), nunca em texto. A legenda é pérola sobre caixa vinho: 17,6 : 1.
- **Destaque latão (medido: quantas regiões latão aparecem na área da cena, quadro a quadro):**

| Cena | Destaque | Regiões latão |
|---|---|---|
| 1 | "explicar" (a legenda repete a mesma palavra) | 1 |
| 2 | a linha embaixo dos cartões passa o destaque para "afinal, o que é?" | 1 (2 em 1 quadro, durante a passagem de 0,3 s) |
| 3a | o 5º elo da corrente | 1 |
| 3b | o elo passa o destaque para "sinal" (o elo fica bordô); a legenda repete "sinal" | 1 |
| 3c | o filete na base de uma coluna | 1 (2 em 6 quadros = 0,2 s, enquanto um filete sai e o outro entra) |
| 4 | a ponta do filete de dado | 1 |
| Fecho | "Comente GRUPO" (a legenda repete "grupo") | 1 |

### 5. Nenhuma transição com fade; todos os cortes secos — [x] OK
Cada troca de cena acontece em um único quadro (a cena anterior some e a nova aparece; nunca as duas ao mesmo tempo). Medido: nos 2 quadros antes de cada corte a imagem não muda nada (diferença 0,00), e a mudança inteira acontece no quadro do corte.

| Corte | Quadro | Tempo | Onde cai na fala |
|---|---|---|---|
| Cena 1 → Cena 2 | 77 | 2,567 s | na pausa depois de "vende?", antes de "O nome" |
| Cena 2 → Cena 3a | 305 | 10,167 s | na pausa depois de "suplemento?", antes de "Peptídeo" |
| Cena 3a → Cena 3b | 393 | 13,100 s | na pausa do travessão, antes de "um pedaço" |
| Cena 3b → Cena 3c | 470 | 15,667 s | na pausa depois de "sinal.", antes de "A mesma" |
| Cena 3c → Cena 4 | 678 | 22,600 s | na pausa depois de "junto.", antes de "Peptídeo" |
| Cena 4 → Fecho | 812 | 27,067 s | na pausa depois de "laudo.", com o carimbo |

Em cada corte, a cena nova já está entrando no próprio quadro do corte (nenhum quadro vazio).

### 6. Nenhum item proibido do nicho em imagem, fala ou texto — [x] OK, com 1 frase para conferir
- **Busca automática** em todos os textos que aparecem nos 897 quadros, na locução e no .srt por: preço, R$, oferta, promoção, desconto, últimas unidades, emagrece, rejuvenesce, trata, cura, dose, protocolo, ciclo, aplicação, injetável, injeção, seringa, agulha, antes e depois, aprovado, selo, registro, remédio, medicamento, garantia e nomes de moléculas vendidas como produto. **Nada encontrado.**
- **Imagem:** só tipografia, contornos, a corrente e filetes. Nenhuma seringa, agulha, corpo, rosto, foto, 3D, sombra, emoji, azul de hospital ou dourado metálico.
- **Para o responsável técnico conferir antes de postar** (o briefing pede para apontar, não decidir sozinho):
  - "A mesma molécula pode entrar em três categorias: cosmético, insumo ou suplemento." (ver ponto 2 no topo). O arquivo 01 do projeto registra que "peptídeo não é uma categoria regulatória" (fonte ICTQ, citada no relatório de 15/11/2026).
  - "Comente GRUPO que a equipe te chama." leva para uma conversa comercial. O vídeo deixa o público claro no fecho ("Peptídeos para profissionais") e o post diz "Uso profissional". Se um dia esse vídeo for impulsionado como anúncio, conferir antes a política da Meta para peptídeos.

### 7. Nenhum número ou afirmação de mercado sem fonte na tela — [x] OK
Não há nenhum número, dado de mercado ou comparação na tela. Os textos das colunas da cena 3c (quem compra e a primeira pergunta de cada comprador) vêm do arquivo 01-marca-e-publico do projeto (manual da marca, slide 23): Clínica de estética · "Qual o ativo?"; Farmácia de manipulação · "Cadê o laudo deste lote?"; Consultório · "De onde vem?".

### 8. Logo com a área de proteção respeitada, sem sombra e sem contorno — [x] OK (logo provisório)
- Medido no último quadro: a altura da letra "A" do logo é **x = 98 px**. O elemento mais próximo ("Peptídeos para profissionais") está a **124 px** da tinta do logo (124 ≥ 98: respeita). Folga até as bordas do quadro: 334 px à esquerda, 332 px à direita, 469 px no topo.
- Sem sombra, sem contorno, pérola sobre vinho, centralizado.
- Entrada de 0,6 s começando no corte (27,07 s) e logo parado por 2,27 s até o fim (pedido: 1,5 s).
- **É um logo provisório tipográfico** (ver ponto 1). Quando o arquivo da logo chegar, a medida da área de proteção precisa ser refeita com o monograma real.

### 9. Abri o MP4, vi 6 quadros espalhados e ouvi o áudio do começo ao fim — [x] quadros OK · [ ] ouvir: feito por medição, falta uma pessoa ouvir
- **Quadros:** vi 8 quadros do MP4 final (0; 4,0; 8,7; 12,0; 15,0; 18,7; 24,0 e 28,3 s), em `conferencia/quadros-do-mp4-final.jpg`, mais os 7 quadros de prova da área segura (um por cena), também tirados do MP4 final.
- **Áudio:** eu não tenho como ouvir. O que medi no áudio do MP4 final, do começo ao fim:
  - volume da mistura: **−14,0 LUFS** (pedido −14); pico real **−2,6 dBTP**; nenhuma amostra estourada; variação de volume (LRA) 3,3 LU;
  - o áudio do MP4 bate com a mistura em 0 ms (sem atraso entre som e imagem);
  - fundo instrumental **22,0 dB abaixo da locução** (pedido: 20 a 24);
  - nos trechos dos 4 efeitos, a voz está entre −57 e −80 dB (silêncio): nenhum efeito cai em cima de palavra;
  - a transcrição da fala bate 100% com o texto do roteiro.
- Por isso o ponto 3 lá no topo: alguém precisa ouvir uma vez no celular antes de postar.

### 10. Voz, parâmetros e nomes dos arquivos de efeito registrados — [x] OK
**Locução** (fluxo no ElevenLabs: "Allyvia · R1 Peptídeos · Locução")
- Voz do catálogo: **Karine Janiques – Firm, Serious** (voice_id `JGtej6zmb7gr7TwbIdRU`): feminina, adulta (aparenta uns 40 anos), firme e séria, sem sorriso na voz.
- Modelo Eleven Multilingual v2 · idioma português · estabilidade 0,62 · semelhança 0,80 · estilo 0 · reforço de voz ligado · **velocidade 1,2**.
- 3 tomadas: duas na velocidade 1,1 deram 33,1 s e 34,0 s (passavam de 30 s); a terceira, na 1,2, deu 28,70 s e foi a usada.
- Edição (só pausas, para os efeitos caberem no silêncio e o gancho respirar): +0,15 s depois de "vende?", +0,13 s depois de "rótulo,", +0,13 s depois de "tabela", +0,18 s depois de "laudo.", e 0,10 s de respiro antes da primeira palavra.
- Texto enviado: o da coluna "locução", com "grupo" em minúscula para a voz não soletrar a palavra.

**Efeitos** (cada um no seu fluxo, com nome próprio)

| Arquivo | Fluxo no ElevenLabs | Como foi feito | Onde entra |
|---|---|---|---|
| `audio/efeito-toque-cartao.mp3` | "Allyvia · R1 Peptídeos · Efeito toque dos cartões" | Sound Effects v3, 0,5 s, influência do texto 0,75 ("um clique suave de bloquinho de madeira com a ponta de um lápis, seco, sem eco"). Recortado para 0,17 s. | 4,043 s (RÓTULO) · 4,904 s (TABELA) · 5,824 s (GRUPO), cada um no silêncio logo depois da palavra, no mesmo quadro em que o nome pousa no cartão |
| `audio/efeito-carimbo-fecho.mp3` | "Allyvia · R1 Peptídeos · Efeito carimbo do fecho" | Sound Effects v3, 0,6 s, influência 0,75 ("um carimbo de borracha batendo uma vez no papel sobre a mesa, seco, sem estrondo"). Recortado para 0,30 s. | 27,067 s, no quadro do corte para o fecho, entre "laudo." e "Comente" |

- A primeira rodada de efeitos (modelo v2) foi descartada: a energia ficou quase toda abaixo de 150 Hz (o carimbo tinha pico em 24 Hz), o que não se ouve em celular. Das duas variações novas de cada efeito, ficaram as que tinham uma batida só (as outras tinham batida dupla).

**Fundo instrumental** (fluxo "Allyvia · R1 Peptídeos · Fundo instrumental"): Eleven Music v2.5, 32 s, instrumental, calmo, cerca de 70 batidas por minuto: piano abafado com poucas notas, cordas suaves e violoncelo grave. Sem bateria, sem batida eletrônica, sem whoosh, sem riser. Recortado no início (0,84 s) para a primeira nota cair no primeiro quadro, com saída suave de 0,9 s no fim.

**Créditos do ElevenLabs:** este trabalho usou cerca de 4.730 créditos. Restam **1.122** até a renovação em 13/12/2026 às 14h20. Isso dá para pouca coisa: uma nova locução de 30 s consome cerca de 500.

---

## Linha do tempo (a imagem segue a fala)

| Cena | No ar | Duração | Fala | O que acontece na tela |
|---|---|---|---|---|
| 1 | 0,000–2,567 s | 2,57 s | "Seu fornecedor sabe explicar o que ele te vende?" | Título em 2 linhas, à esquerda, já entrando no primeiro quadro; depois fica parado. "explicar" em itálico latão. |
| 2 | 2,567–10,167 s | 7,60 s | "O nome aparece no rótulo, na tabela e no grupo. E fica a dúvida: isso é cosmético, insumo ou suplemento?" | Três cartões (contorno névoa) entram no corte; cada nome (RÓTULO, TABELA, GRUPO) pousa no cartão com o seu toque, logo depois de ser dito. Em "E fica a dúvida" a linha latão se desenha; em "isso é" entra "afinal, o que é?" em latão e a linha passa para névoa. |
| 3a | 10,167–13,100 s | 2,93 s | "Peptídeo é uma sequência curta de aminoácidos —" | A corrente se desenha elo por elo, da esquerda para a direita, 8 círculos, o 5º cheio em latão. Em "sequência" entra "SEQUÊNCIA CURTA DE AMINOÁCIDOS". |
| 3b | 13,100–15,667 s | 2,57 s | "um pedaço de proteína que funciona como sinal." | A corrente diminui e vai para o canto superior esquerdo; entra a frase centralizada. Em "sinal" o latão passa do elo para a palavra. |
| 3c | 15,667–22,600 s | 6,93 s | "A mesma molécula pode entrar em três categorias: cosmético, insumo ou suplemento. E a categoria define o papel que vem junto." | Três colunas (COSMÉTICO · INSUMO · SUPLEMENTO) com quem compra e a pergunta do comprador. O filete latão acompanha cada palavra falada e para na primeira em "E a categoria". Entra "o que muda é a categoria". |
| 4 | 22,600–27,067 s | 4,47 s | "Peptídeo não se compra pelo nome. Se compra pela categoria, pelo lote e pelo laudo." | "Não se compra / pelo nome." entra no corte; "Se compra / pelo papel." entra em "Se compra". O filete de dado se desenha com a ponta latão; CATEGORIA, LOTE e LAUDO aparecem quando são ditos. |
| Fecho | 27,067–29,900 s | 2,83 s | "Comente grupo que a equipe te chama." | Logo (0,6 s de entrada), "Peptídeos para profissionais" e, em "Comente", "Comente GRUPO" em latão, parado. |

As cenas 2 e 3c ficam mais de 3 s no ar porque a fala delas é longa e não tem pausa para corte. Dentro delas, algo novo acontece no máximo a cada 2,6 s.

---

## O que mudei em relação ao briefing (para aprovar)

1. **Base da legenda a 672 px** do pé, não 640 (ver ponto 4 no topo).
2. **Toques nos cartões da cena 2.** O briefing fala em "cartões da cena 3", mas os cartões estão na cena 2 do roteiro.
3. **Ritmo dos cartões.** Os três contornos entram no corte (um a cada 0,15 s) e cada nome pousa com o seu toque logo depois de ser falado (cerca de 0,9 s entre eles). No ritmo de 0,6 s, os toques cairiam em cima das palavras "aparece" e "rótulo", o que o briefing proíbe.
4. **Filete da cena 3c segue a fala** (cosmético, insumo, suplemento são ditos a cada cerca de 0,8 s) em vez de trocar a cada 0,5 s fixo, e para na primeira coluna em "E a categoria".
5. **Acentos** nos textos em caixa alta: SEQUÊNCIA, AMINOÁCIDOS, RÓTULO, COSMÉTICO (no briefing vieram sem acento; tratei como erro de digitação).
6. **Títulos longos em mais linhas**, para manter o tamanho de 88 px dentro da margem de 80 px: na cena 3b, "que funciona como sinal" mede 923 px (o limite é 920), então ficou em 3 linhas, com "sinal" sozinho na última; na cena 4, "Não se compra pelo nome." mede 1.007 px, então ficou em 4 linhas.
7. **Um destaque latão de cada vez.** Onde o roteiro pedia dois latões juntos (linha + "afinal, o que é?"; elo + "sinal"), o destaque passa de um para o outro em 0,3 s.
8. **Corte para o fecho aos 27,07 s** (não aos 26 s), porque "laudo" só termina aos 27,00 s.
9. **Velocidade da voz 1,2.** O texto tem 88 palavras; em ritmo realmente pausado ele não cabe em 30 s (na velocidade 1,1 deu 33–34 s). A leitura ficou firme e sem tom de propaganda, mas menos pausada do que o pedido. Para a próxima versão: cortar umas 12 palavras do texto.
10. **Grão de filme.** Grão de 2 px, só no brilho, renovado 15 vezes por segundo. Medido no MP4 final: desvio de 1,35% do brilho, ou seja, **amplitude típica de 2,7%**. Com grão de 1 px renovado a cada quadro, o arquivo no CRF 18 passava de 244 MB (65 Mbps); assim ficou com 70,5 MB e o grão resiste melhor à recompressão do Instagram. Vinheta muito leve: escurece no máximo 26% nos cantos, e o centro fica intacto.
11. **Capa 3:4** com a mesma composição da cena 1, mais uma assinatura discreta em DM Mono no pé: "ALLYVIA · PEPTÍDEOS PARA PROFISSIONAIS".

---

## Avisos do projeto

- **Faltam arquivos do projeto:** não existe `04-calendario` (só a planilha "Planejamento Allyvia · Dezembro 2026" no Drive) nem `05-o-que-funcionou`.
- **O `02-identidade-visual` (25/11) está diferente do briefing:** ele traz Petróleo, Porcelana e Âmbar; o briefing traz Vinho, Pérola e Latão. Segui o briefing. É preciso atualizar o 02 para não haver duas identidades.
- **Data:** o R1 estava previsto para 05/12 no doc "Allyvia · Roteiros de dezembro". Hoje é 10/12; vale a Ste atualizar a planilha.

---

## Como trocar o logo (quando chegar)

1. Salvar a logo na versão pérola como `build/assets/logo-perola.svg` (ou `.png` com fundo transparente).
2. Rodar, dentro de `build/`: `node render.js video render/video-limpo.mkv`, `node render.js cover render/capa-limpa.png` e `bash tools/encode.sh` (cerca de 3 minutos).
3. Rodar `python3 tools/qa.py` e `python3 tools/provas.py` para refazer a conferência (área de proteção incluída).

Para refazer tudo do zero: `python3 tools/audio_build.py` → `python3 tools/captions.py` → os passos 2 e 3 acima. As fontes estão em `build/fonts/` (licença OFL) e nada é carregado da internet na hora de gerar.

---

## Legenda do post (sem alteração; também em `legenda-do-post-r1.txt`)

Peptídeo é uma sequência curta de aminoácidos: um pedaço de proteína que, no corpo, funciona como sinal.

A mesma molécula pode entrar em categorias diferentes — cosmético profissional, insumo para farmácia de manipulação ou suplemento de uso oral. E é a categoria, não o nome no rótulo, que define o que pode ser vendido, para quem e com qual documentação.

Por isso a conversa aqui começa no papel: ficha técnica, laudo do lote, nota fiscal e validade.

Conteúdo para profissionais e empresas. Uso profissional.

Comente GRUPO que a equipe te chama.
