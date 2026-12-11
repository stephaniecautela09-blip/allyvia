# Conferência · R1 · Allyvia · "Seu fornecedor sabe explicar o que ele te vende?"

Reels de 30 s para @alvpepie · versão 2 em 11/12/2026 (versão 1 em 10/12/2026) · Norte Digital

---

## O que mudou da versão 1 para a versão 2

A voz, a música, os efeitos e as legendas continuam os mesmos. A parte visual foi refeita do zero:

- **Mais cortes, ritmo de vídeo profissional.** Eram 7 cenas, duas delas paradas por 7 segundos. Agora são **12 tomadas**, com um corte a cada 1,5 a 3 segundos, sempre no tempo da fala.
- **Nada fica parado.** Em todas as tomadas a imagem se aproxima devagar, como uma câmera.
- **Os desenhos se constroem na tela.** Cartões, colunas, a corrente e as linhas se desenham enquanto a voz fala.
- **Elementos maiores e com profundidade.** Os cartões, as colunas e a lista final ganham uma placa bordô que acende quando cada item é falado. A corrente e o diagrama ocupam a tela.
- **Cada palavra importante aparece quando é dita**, e o destaque latão acompanha a voz.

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
| `reel-r1-peptideos-9x16.mp4` | Vídeo final: 1080 × 1920, 30 fps, H.264 High (yuv420p, BT.709), CRF 18, AAC 48 kHz estéreo 256 kb/s, +faststart. 29,900 s. 73,0 MB. |
| `reel-r1-capa-3x4.png` | Capa 1080 × 1440 (recorte 3:4 da grade), mesma composição da tomada 1 ("explicar" sozinho na linha do meio), com o mesmo grão e a mesma vinheta. |
| `reel-r1-legendas.srt` | 23 blocos, tirados dos tempos reais da fala. São os mesmos blocos e tempos da legenda queimada. |
| `audio/locucao-r1.mp3` | Locução editada (só pausas alongadas; nenhuma palavra cortada ou acelerada), já na linha do tempo do vídeo. |
| `audio/efeito-toque-cartao.mp3` | Toque dos três cartões (usado 3 vezes). |
| `audio/efeito-carimbo-fecho.mp3` | Carimbo do corte para o fecho. |
| `audio/fundo-instrumental-r1.mp3` | Fundo instrumental já recortado e com a saída suave. |
| `audio/originais-elevenlabs/` | Os 4 áudios como saíram do ElevenLabs, sem edição. |
| `legenda-do-post-r1.txt` | Legenda do post, exatamente como veio no briefing (sem alteração). |
| `conferencia/area-segura-tomada-01.jpg` a `-12.jpg` | Prova da área segura: um quadro de cada tomada, tirado do MP4 final, com a área marcada. |
| `conferencia/quadros-do-mp4-final.jpg` | 12 quadros do MP4 final, um de cada tomada. |
| `build/` | Tudo o que gera o vídeo (animação, áudio, legenda, conferência). Refaz o vídeo do zero. |

---

## Lista de aceite

### 1. Duração real medida com ffprobe, até 30,0 s — [x] OK
- `ffprobe`: formato **29,900000 s**; vídeo 29,900 s com **897 quadros**; áudio 29,900 s.
- A locução editada vai de 0,10 s até 29,386 s (fim de "chama."). Sobram 0,51 s de fecho depois da última palavra.

### 2. Nenhum texto fora da área segura — [x] OK
Área segura: 270 px livres no topo, 672 px no pé, 65 px de cada lado (texto entre x 65–1015 e y 270–1248).
- **Por caixa de texto, nos 897 quadros** (já com a aproximação de câmera de cada tomada): todas as caixas de texto visíveis foram medidas quadro a quadro. **0 violações.** Menor folga: 2,1 px nas laterais ("afinal, o que é?" e "Um pedaço de proteína" no fim da aproximação), 122 px no topo, 0 px no pé (a caixa da legenda encosta exatamente na linha dos 672 px, por decisão — ver ponto 4 acima).
- **Por pixel, nos 897 quadros:** comparei cada quadro com o fundo puro. **0 pixels** de qualquer elemento (texto, linha, placa ou círculo) fora da área segura, em todos os quadros.
- **Provas (um quadro de cada tomada, do MP4 final):** `conferencia/area-segura-tomada-01.jpg` a `-12.jpg`. Azul = limite da área segura; verde = caixa de cada texto; amarelo = linha dos 640 px pedida para a legenda.

### 3. Legenda queimada na especificação e .srt batendo com a transcrição — [x] OK, com uma ressalva (base 672 em vez de 640)
Medido no navegador que renderizou o vídeo:

| Item | Pedido | Medido |
|---|---|---|
| Fonte | Manrope 600 | Manrope, peso 600 |
| Tamanho | 56 px | 56 px (entrelinha 67,2 px) |
| Cor | #F7F2F0 | rgb(247, 242, 240) = #F7F2F0 |
| Destaque | #D9A24E | latão #D9A24E (só "explicar", "sinal", "categoria", "nome" e "grupo", sempre a mesma palavra que está em destaque na tomada) |
| Caixa | vinho 82% com 10 px de folga | rgba(30, 4, 8, 0,82), folga 10 px |
| Alinhamento | centralizada | centralizada |
| Caixa alta | não | não (text-transform: none) |
| Linhas | no máximo 2 | todos os 23 blocos têm 1 linha (caixa de 87,2 px; a mais larga tem 840,5 px) |
| Base | 640 px do pé | **672 px do pé** em todos os 880 quadros com legenda (ver ponto 4) |

- **.srt × transcrição real:** a locução foi transcrita no ElevenLabs (Scribe, eleven_scribe_v1, no take usado). As 87 palavras do .srt são **iguais, palavra por palavra**, às 87 da transcrição. Todos os 23 blocos cobrem a fala inteira do seu trecho.
- **Tempos conferidos no próprio áudio:** todas as 15 pausas de 0,12 s ou mais entre palavras são silêncio de verdade (entre −67 e −82 dB) e não existe silêncio no meio de nenhuma palavra.
- A legenda segue a fala. Onde o corte cai numa pausa, a legenda troca no mesmo quadro do corte. Em dois cortes (2,83 s, logo no começo de "nome", e 7,40 s, entre "é" e "cosmético") o corte cai no meio da frase, de propósito, para a imagem nova chegar junto com a palavra; ali o bloco da legenda continua do outro lado do corte.

### 4. Só as cores da lista; um único destaque de latão por cena — [x] OK
- **Cores (medido pixel a pixel nos 897 quadros):** tudo o que aparece é vinho, pérola, névoa, latão ou bordô, ou a borda suavizada entre duas delas. Fora disso, só aparecem tons de passagem em 319 quadros, sempre de três tipos:
  - as trocas de destaque de 0,3 s pedidas pelo briefing (pérola ↔ latão em "explicar", nas opções da tomada 4, em "sinal", "categoria", "nome", "grupo"; latão → névoa na linha da tomada 3; latão → bordô no elo);
  - o texto entrando por cima da placa bordô que está acendendo (cartões, colunas e lista final);
  - a ponta latão passando sobre a placa bordô.
- Todos esses tons são mistura de cores da paleta. O que **nem é mistura da paleta** soma **134 pixels no vídeo inteiro** (no máximo 74 num quadro, e quase sempre 1 ou 2), sempre num canto onde o filete latão encosta na placa bordô e no contorno ao mesmo tempo. Não se vê.

- **Contraste (WCAG):** pérola sobre vinho **17,6 : 1** · névoa sobre vinho **15,0 : 1** · latão sobre vinho **8,6 : 1** (todos acima de 7 : 1, o nível mais alto). Bordô sobre vinho 1,65 : 1, por isso bordô aparece só como grafismo (o elo e as placas atrás dos cartões, colunas e lista), nunca como cor de texto. Sobre a placa bordô o texto é pérola (10,7 : 1). A legenda é pérola sobre caixa vinho: 17,6 : 1.
- **Destaque latão (medido: quantas regiões latão aparecem na área da cena, quadro a quadro):**

| Tomada | Destaque | Regiões latão |
|---|---|---|
| 1 | "explicar" (a legenda repete a mesma palavra) | 1 (1 quadro com 2–3 enquanto a palavra muda de cor) |
| 2 | nenhum (os cartões acendem em bordô) | 0 |
| 3 | a linha embaixo dos cartões passa o destaque para "afinal, o que é?" | 1 |
| 4 | a opção que está sendo dita (cosmético → insumo → suplemento) | 1 (2 em 2 quadros soltos, nas passagens) |
| 5 | o 5º elo da corrente | 1 |
| 6 | o elo passa o destaque para "sinal" (o elo fica bordô); a legenda repete "sinal" | 1 |
| 7 | a molécula (círculo cheio) | 1 |
| 8 | o filete na base da coluna que está sendo dita | 1 (2 em 6 quadros = 0,2 s, enquanto um filete sai e o outro entra) |
| 9 | "categoria" (a legenda repete) | 1 |
| 10 | o risco sobre "nome" (a legenda repete "nome") | 1 |
| 11 | a ponta do filete de dado | 1 |
| 12 (fecho) | "Comente GRUPO" (a legenda repete "grupo") | 1 |

### 5. Nenhuma transição com fade; todos os cortes secos — [x] OK
Cada troca de tomada acontece em um único quadro (a anterior some e a nova aparece; nunca as duas ao mesmo tempo). Medido: nos 2 quadros antes de cada corte a imagem quase não muda (só a aproximação lenta da câmera), e a mudança inteira acontece no quadro do corte.

| Corte | Quadro | Tempo | Onde cai na fala |
|---|---|---|---|
| 1 → 2 | 85 | 2,833 s | no começo de "nome" (a voz de "O" chega um instante antes da imagem) |
| 2 → 3 | 175 | 5,833 s | logo depois do toque do cartão GRUPO, antes de "E fica a dúvida" |
| 3 → 4 | 222 | 7,400 s | entre "isso é" e "cosmético" |
| 4 → 5 | 305 | 10,167 s | na pausa depois de "suplemento?", antes de "Peptídeo" |
| 5 → 6 | 393 | 13,100 s | na pausa do travessão, antes de "um pedaço" |
| 6 → 7 | 470 | 15,667 s | na pausa depois de "sinal.", antes de "A mesma" |
| 7 → 8 | 534 | 17,800 s | entre "categorias:" e "cosmético" |
| 8 → 9 | 608 | 20,267 s | na pausa depois de "suplemento.", antes de "E a categoria" |
| 9 → 10 | 679 | 22,633 s | na pausa depois de "junto.", antes de "Peptídeo" |
| 10 → 11 | 744 | 24,800 s | na pausa depois de "nome.", antes de "Se compra" |
| 11 → 12 | 812 | 27,067 s | na pausa depois de "laudo.", com o carimbo |

Em cada corte, a tomada nova já está entrando no próprio quadro do corte (nenhum quadro vazio). Todas as tomadas ficam entre 1,5 e 3,0 s no ar (ver a linha do tempo).

### 6. Nenhum item proibido do nicho em imagem, fala ou texto — [x] OK, com 1 frase para conferir
- **Busca automática** em todos os textos que aparecem nos 897 quadros, na locução e no .srt por: preço, R$, oferta, promoção, desconto, últimas unidades, emagrece, rejuvenesce, trata, cura, dose, protocolo, ciclo, aplicação, injetável, injeção, seringa, agulha, antes e depois, aprovado, selo, registro, remédio, medicamento, garantia e nomes de moléculas vendidas como produto. **Nada encontrado.**
- **Imagem:** só tipografia, contornos, placas lisas de bordô, a corrente, um diagrama de círculos e filetes. Nenhuma seringa, agulha, corpo, rosto, foto, 3D, sombra, emoji, azul de hospital ou dourado metálico.
- **Para o responsável técnico conferir antes de postar** (o briefing pede para apontar, não decidir sozinho):
  - "A mesma molécula pode entrar em três categorias: cosmético, insumo ou suplemento." (ver ponto 2 no topo). O arquivo 01 do projeto registra que "peptídeo não é uma categoria regulatória" (fonte ICTQ, citada no relatório de 15/11/2026).
  - "Comente GRUPO que a equipe te chama." leva para uma conversa comercial. O vídeo deixa o público claro no fecho ("Peptídeos para profissionais") e o post diz "Uso profissional". Se um dia esse vídeo for impulsionado como anúncio, conferir antes a política da Meta para peptídeos.

### 7. Nenhum número ou afirmação de mercado sem fonte na tela — [x] OK
Não há nenhum número, dado de mercado ou comparação na tela (os "01, 02, 03" são só a numeração dos itens). Os textos das colunas da tomada 8 (quem compra e a primeira pergunta de cada comprador) vêm do arquivo 01-marca-e-publico do projeto (manual da marca, slide 23): Clínica de estética · "Qual o ativo?"; Farmácia de manipulação · "Cadê o laudo deste lote?"; Consultório · "De onde vem?".

### 8. Logo com a área de proteção respeitada, sem sombra e sem contorno — [x] OK (logo provisório)
- Medido no último quadro: a altura da letra "A" do logo é **x = 101 px**. O elemento mais próximo ("Peptídeos para profissionais") está a **128 px** da tinta do logo (128 ≥ 101: respeita). Folga até as bordas do quadro: 328 px à esquerda, 327 px à direita, 462 px no topo.
- Sem sombra, sem contorno, pérola sobre vinho, centralizado.
- Entrada de 0,6 s começando no corte (27,07 s); depois fica no ar 2,27 s até o fim (pedido: 1,5 s), com a mesma aproximação lenta das outras tomadas.
- **É um logo provisório tipográfico** (ver ponto 1). Quando o arquivo da logo chegar, a medida da área de proteção precisa ser refeita com o monograma real.

### 9. Abri o MP4, vi 6 quadros espalhados e ouvi o áudio do começo ao fim — [x] quadros OK · [ ] ouvir: feito por medição, falta uma pessoa ouvir
- **Quadros:** vi 12 quadros do MP4 final, um de cada tomada, em `conferencia/quadros-do-mp4-final.jpg`, mais os 12 quadros de prova da área segura, também tirados do MP4 final. Conferi também sequências quadro a quadro do movimento (entrada do gancho, cartões pousando com o toque, a corrente indo para o canto, as colunas) e o quadro antes e depois de cada corte.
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

Em todas as tomadas a imagem se aproxima devagar (2,8 % ao longo da tomada), sem girar e sem nada entrar de lado. Texto entra em 0,4 s subindo poucos pixels, uma linha a cada 0,15 s no mínimo, e cada linha entra quando a voz chega nela.

| Tomada | No ar | Duração | Fala | O que acontece na tela |
|---|---|---|---|---|
| 1 · Cena 1 | 0,000–2,833 s | 2,83 s | "Seu fornecedor sabe explicar o que ele te vende?" | "Ele sabe" já está na tela no 1º quadro, com a imagem assentando (aproxima e volta). "explicar" entra sozinho na linha do meio quando é dito e vira latão; "o que te vende?" entra com a voz. Embaixo, um fio e "PEPTÍDEOS PARA PROFISSIONAIS". |
| 2 · Cena 2 | 2,833–5,833 s | 3,00 s | "O nome aparece no rótulo, na tabela e no grupo." | Três cartões largos se desenham no corte. A cada toque, um cartão acende em bordô e recebe o nome que apareceu ali (RÓTULO, TABELA, GRUPO) e a palavra "Peptídeo" grande: o mesmo nome nos três lugares. |
| 3 · Cena 2 | 5,833–7,400 s | 1,57 s | "E fica a dúvida:" | Os três cartões numa fileira. Em "E" a linha latão sublinha o conjunto; em "dúvida" entra "afinal, o que é?" em latão e a linha passa para névoa. |
| 4 · Cena 2 | 7,400–10,167 s | 2,77 s | "isso é cosmético, insumo ou suplemento?" | "afinal, o que é?" no alto. Cada opção entra quando é dita, numerada e com um fio embaixo; a que está sendo dita fica latão. |
| 5 · Cena 3a | 10,167–13,100 s | 2,93 s | "Peptídeo é uma sequência curta de aminoácidos —" | Título "Peptídeo". A corrente grande se desenha elo por elo em zigue-zague, 8 círculos, o 5º cheio em latão. Um colchete fino mede a corrente e entra "SEQUÊNCIA CURTA DE AMINOÁCIDOS". |
| 6 · Cena 3b | 13,100–15,667 s | 2,57 s | "um pedaço de proteína que funciona como sinal." | A corrente começa exatamente onde estava e sobe para o canto, pequena. A frase entra no centro; em "sinal" o latão passa do elo para a palavra. |
| 7 · Cena 3c | 15,667–17,800 s | 2,13 s | "A mesma molécula pode entrar em três categorias:" | "A mesma molécula" e um círculo latão. Em "pode entrar" saem três fios para três círculos; em "três" aparecem 01, 02, 03. |
| 8 · Cena 3c | 17,800–20,267 s | 2,47 s | "cosmético, insumo ou suplemento." | Três colunas altas, cada uma entra quando é dita, com quem compra e a pergunta do comprador. A coluna da vez acende em bordô com o filete latão embaixo; no fim o filete volta para a primeira e para. |
| 9 · Cena 3c | 20,267–22,633 s | 2,37 s | "E a categoria define o papel que vem junto." | "O que muda / é a categoria", com "categoria" virando latão quando é dita. Embaixo: COSMÉTICO · INSUMO · SUPLEMENTO. |
| 10 · Cena 4 | 22,633–24,800 s | 2,17 s | "Peptídeo não se compra pelo nome." | "Não se compra" no corte, "PEPTÍDEO" em cima, "pelo nome." com a voz. Um risco latão corta "nome". |
| 11 · Cena 4 | 24,800–27,067 s | 2,27 s | "Se compra pela categoria, pelo lote e pelo laudo." | "Se compra / pelo papel." Embaixo, uma ficha: CATEGORIA, LOTE e LAUDO entram quando são ditos; a faixa bordô com a ponta latão desce para a linha que está sendo dita. |
| 12 · Fecho | 27,067–29,900 s | 2,83 s | "Comente grupo que a equipe te chama." | Logo (0,6 s de entrada) com o carimbo, "Peptídeos para profissionais", um fio curto e, em "Comente", "Comente GRUPO" em latão. |

---

## O que mudei em relação ao briefing (para aprovar)

1. **Base da legenda a 672 px** do pé, não 640 (ver ponto 4 no topo).
2. **12 tomadas em vez de 7 cenas.** O briefing pede cada cena de 1,5 a 3 s no ar, mas o roteiro tem trechos de fala de 7 s (cena 2) e 12 s (cena 3). Dividi esses trechos em tomadas, sempre no tempo da fala, e mantive o que o roteiro pede em cada cena.
3. **Textos e grafismos que não estavam no roteiro** (todos com as cores, fontes e tamanhos da marca, para aprovar):
   - "PEPTÍDEOS PARA PROFISSIONAIS" embaixo do gancho;
   - a palavra "Peptídeo" dentro dos três cartões;
   - a lista "cosmético / insumo / suplemento" na tomada 4;
   - o título "Peptídeo" e o colchete na corrente;
   - "A mesma molécula" com o diagrama de três círculos;
   - "O que muda / é a categoria" como título, com COSMÉTICO · INSUMO · SUPLEMENTO embaixo (no briefing, essa frase vinha embaixo das colunas);
   - "PEPTÍDEO" sobre "Não se compra";
   - o risco latão em "nome";
   - a numeração 01, 02, 03;
   - as placas bordô.
4. **Gancho em 3 linhas:** "Ele sabe / explicar / o que te vende?". O briefing pede 2 linhas; assim "explicar" fica sozinho e maior na tela. O texto é o mesmo.
5. **"Não se compra pelo nome" e "Se compra pelo papel" em tomadas separadas**, cada uma com 2 linhas: cada frase aparece enquanto é dita.
6. **Toques nos cartões da cena 2.** O briefing fala em "cartões da cena 3", mas os cartões estão na cena 2 do roteiro.
7. **Ritmo dos cartões.** Os três contornos se desenham no corte e cada cartão acende com o seu toque logo depois de o nome ser falado (cerca de 0,9 s entre eles). No ritmo de 0,6 s, os toques cairiam em cima das palavras "aparece" e "rótulo", o que o briefing proíbe.
8. **Filete das colunas segue a fala** (cosmético, insumo, suplemento são ditos a cada cerca de 0,8 s) em vez de trocar a cada 0,5 s fixo, e para na primeira coluna.
9. **Acentos** nos textos em caixa alta: SEQUÊNCIA, AMINOÁCIDOS, RÓTULO, COSMÉTICO (no briefing vieram sem acento; tratei como erro de digitação).
10. **Um destaque latão de cada vez.** Onde o roteiro pedia dois latões juntos (linha + "afinal, o que é?"; elo + "sinal"), o destaque passa de um para o outro em 0,3 s.
11. **Corte para o fecho aos 27,07 s** (não aos 26 s), porque "laudo" só termina aos 27,00 s.
12. **Velocidade da voz 1,2.** O texto tem 88 palavras; em ritmo realmente pausado ele não cabe em 30 s (na velocidade 1,1 deu 33–34 s). A leitura ficou firme e sem tom de propaganda, mas menos pausada do que o pedido. Para a próxima versão: cortar umas 12 palavras do texto.
13. **Grão de filme.** Grão de 2 px, só no brilho, renovado 15 vezes por segundo. Medido no MP4 final, numa área lisa: desvio de 1,2% do brilho, ou seja, **amplitude típica de 2,4%**. Com grão de 1 px renovado a cada quadro, o arquivo no CRF 18 passava de 244 MB (65 Mbps); assim ficou com 73,0 MB e o grão resiste melhor à recompressão do Instagram. Vinheta muito leve: escurece no máximo 26% nos cantos, e o centro fica intacto.
14. **Capa 3:4** com a mesma composição do gancho, mais uma assinatura discreta em DM Mono: "ALLYVIA · PEPTÍDEOS PARA PROFISSIONAIS".

---

## Avisos do projeto

- **Faltam arquivos do projeto:** não existe `04-calendario` (só a planilha "Planejamento Allyvia · Dezembro 2026" no Drive) nem `05-o-que-funcionou`.
- **O `02-identidade-visual` (25/11) está diferente do briefing:** ele traz Petróleo, Porcelana e Âmbar; o briefing traz Vinho, Pérola e Latão. Segui o briefing. É preciso atualizar o 02 para não haver duas identidades.
- **Data:** o R1 estava previsto para 05/12 no doc "Allyvia · Roteiros de dezembro". Hoje é 11/12; vale a Ste atualizar a planilha.

---

## Como trocar o logo (quando chegar)

1. Salvar a logo na versão pérola como `build/assets/logo-perola.svg` (ou `.png` com fundo transparente).
2. Rodar, dentro de `build/`: `node render.js video render/video-limpo.mkv`, `node render.js cover render/capa-limpa.png` e `bash tools/encode.sh` (cerca de 3 minutos).
3. Rodar `python3 tools/qa.py` e `python3 tools/provas.py` para refazer a conferência (área de proteção incluída).

Para refazer tudo do zero: `python3 tools/audio_build.py` → `python3 tools/shots.py` (cortes das 12 tomadas) → `python3 tools/captions.py` → os passos 2 e 3 acima. As fontes estão em `build/fonts/` (licença OFL) e nada é carregado da internet na hora de gerar.

---

## Legenda do post (sem alteração; também em `legenda-do-post-r1.txt`)

Peptídeo é uma sequência curta de aminoácidos: um pedaço de proteína que, no corpo, funciona como sinal.

A mesma molécula pode entrar em categorias diferentes — cosmético profissional, insumo para farmácia de manipulação ou suplemento de uso oral. E é a categoria, não o nome no rótulo, que define o que pode ser vendido, para quem e com qual documentação.

Por isso a conversa aqui começa no papel: ficha técnica, laudo do lote, nota fiscal e validade.

Conteúdo para profissionais e empresas. Uso profissional.

Comente GRUPO que a equipe te chama.
