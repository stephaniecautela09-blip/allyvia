# Allyvia · R4 Procedência · conferência

Reels de 30 s para @alvpepie, postagem prevista para 12/12/2026 (planilha "Planejamento Allyvia · Dezembro 2026", linha R4).
Conferência feita em 11/12/2026, **versão 3**. O João reprovou as versões 1 e 2 por parecerem amadoras ("como se fosse uma criança... tem que ser como o melhor profissional da área"). A parte visual foi refeita do zero, com outra linguagem. O áudio é o mesmo.

**Ajuste de 11/12/2026, a pedido do João: a legenda de baixo (legenda queimada) saiu do vídeo todo.** O texto grande da tela continua entrando no tempo da fala. Com a parte de baixo livre, o conteúdo desceu 56 px para ficar no centro da área segura. O arquivo `.srt` continua entregue.

## Entregas

| Arquivo | O que é |
|---|---|
| `reel-r4-procedencia-9x16.mp4` | Vídeo final: 1080×1920, 30 quadros/s, H.264 High, yuv420p, CRF 18, faststart, AAC 48 kHz estéreo |
| `reel-r4-capa-3x4.png` | Capa 1080×1440: o "1" gigante, "TONELADA" em latão, "de peptídeo irregular" e a fonte, tudo dentro do recorte 3:4 |
| `reel-r4-legendas.srt` | Legenda em arquivo, sincronizada com a fala. Não está mais queimada no vídeo, a pedido do João. |
| `audio/locucao-r4.mp3` | Locução editada, na posição exata do vídeo (mono, 48 kHz) |
| `audio/sfx-fita-embalagem.mp3` | Efeito: fita de embalagem (cena 2) |
| `audio/sfx-toque-protecao.mp3` | Efeito: toque baixo (usado 3 vezes, na entrada de cada proteção da cena 3) |
| `audio/sfx-carimbo-fecho.mp3` | Efeito: carimbo curto (corte para o fecho) |
| `audio/fundo-instrumental.mp3` | Fundo instrumental, já cortado e no volume da mistura |
| `legenda-post-r4.md` | Legenda do post, sem alteração |
| `provas/antes-e-agora.jpg` | Os mesmos 6 momentos da versão 2 e da versão 3 (já sem a legenda de baixo), lado a lado |
| `provas/` | Um quadro de prova por cena com as guias da área segura, a checagem automática e 6 quadros tirados do MP4 final |
| `motion/`, `scripts/`, `fontes/` | Animação, captura e montagem (refazem tudo de novo, igual) |
| `brutos/` | Gravações originais do ElevenLabs e a transcrição |

As faixas de `audio/` estão no volume em que entram na mistura. A mistura final ainda passa por um limitador de pico.

## O que mudou da versão 2 para a 3

| Antes (v2) | Agora (v3) |
|---|---|
| Letras pequenas num fundo escuro e vazio | Letra que ocupa a tela: o "1" tem cerca de 460 px de altura; os títulos vão de 96 a 184 px |
| Frases inteiras entrando de uma vez | Cada palavra aparece no instante em que a voz fala, saindo de trás de uma linha invisível |
| Desenho em linha fina, com cara de rascunho | Formas cheias: caixas bordô com fita, nota fiscal e laudo em papel névoa, prateleiras cheias |
| Destaque latão só em palavras | Destaque latão como marca-texto passando no papel: CNPJ e lote |
| Movimento "seco", sem rastro | Desfoque de movimento de cinema: cada quadro é a média de 10 instantes |
| Corrente de círculos no pé da tela | Barra das três proteções no topo, que acende uma parte por vez |
| Fundo igual em todas as cenas | Chão bordô que sobe em "apreensão" e continua igual na cena 2 (o corte casa) |

## Direção de arte (versão 3)

- **Tipografia como imagem principal.**
  - Cena 1: um "1" monumental em Newsreader, "*TONELADA*" em itálico latão quase de margem a margem e "de peptídeo irregular" encaixado ao lado do pé do número, como capa de revista.
  - Na cena 3, os assuntos aparecem grandes: "CNPJ" em letra de documento (DM Mono 178 px) ao lado de "*e nota fiscal.*" em itálico.
- **Cada palavra no tempo da voz.** Os tempos vêm da transcrição real da locução (Scribe). A palavra sobe de trás de uma linha invisível em 0,6 a 0,8 s, sem nada de lado, giro ou quique.
- **Formas cheias, não rascunho.**
  - Cena 2: caixas fechadas em bordô, com contorno e fita em névoa, caindo uma a uma até formar a pilha; a cota de altura sobe em "Não perde só…".
  - Cena 3a: nota fiscal desenhada como papel névoa, com tinta vinho e o número do CNPJ em blocos, sem algarismos.
  - Cena 3b: laudo com canto dobrado e rótulo do frasco, os dois com o campo LOTE; o marca-texto latão passa nos dois e uma linha latão liga um ao outro. "marca" é riscada em bordô.
  - Cena 3c: três colunas bordô com prateleiras e caixinhas, uma chave latão embaixo e a quarta vaga tracejada com "fora".
- **Barra das três proteções** no topo da cena 3 ("CNPJ E NOTA · LAUDO DO LOTE · CATEGORIA"): cada parte acende em pérola no corte da sua proteção, junto com o toque.
- **Câmera:** o "1" abre levemente mais perto e assenta em 1 s. Dentro de cada tomada há uma aproximação lenta de 3%. A cena 4 e o fecho ficam parados; o logo só assenta junto com o carimbo.
- **Acabamento:**
  - Desfoque de movimento de cinema: cada quadro é a média de 10 instantes dentro de meio quadro. Nenhum instante passa do quadro seguinte, então os cortes continuam secos.
  - Luz de estúdio bordô suave atrás do assunto, vinheta nos cantos e grão de cerca de 2,7%.
- **Cortes secos nas trocas de cena**, sempre com o primeiro elemento da tomada já em movimento no quadro do corte.

## Lista de aceite

| Item | Resultado | Como foi medido |
|---|---|---|
| Duração ≤ 30,0 s | **OK, 29,800 s** | ffprobe: vídeo com 894 quadros (29,800 s), áudio e arquivo com 29,800 s |
| Fonte legível nas cenas 1 e 2 | **OK** | "ICTQ · 2026 · 1º TRIMESTRE" em DM Mono 24 px, cor névoa, contraste de 15,0:1 sobre o vinho (o mínimo de leitura confortável é 4,5:1). Aparece no quadro 0 junto com o "1" e fica parada no topo até o fim da cena 2 (9,23 s). |
| Nenhum print, logotipo de imprensa ou foto de terceiros | **OK** | Tudo é desenho vetorial e texto. A nota fiscal, o laudo e o rótulo são desenhos, sem número, nome ou dado real. O ICTQ aparece só como crédito escrito. |
| Nenhum texto fora da área segura | **OK** | Cada texto foi fotografado sozinho no quadro de prova da sua cena, e a caixa foi medida pela tinta real das letras, já com a câmera. São 9 quadros: um por cena e mais o quadro 0, onde o "1" está mais perto. Limites: 270 px no topo, 672 px no pé e 65 px nas laterais. Resultado: zero textos fora (`provas/checagem-area-segura.json`). No pé só há grafismo: o chão bordô das cenas 1 e 2. |
| Legenda queimada | **Retirada a pedido do João (11/12/2026)** | O vídeo não tem mais a legenda de baixo em nenhum quadro. A regra da casa pede legenda queimada em todo vídeo com fala; aqui vale o pedido do João. Quem assiste sem som continua lendo as palavras principais, que aparecem grandes no tempo da fala. |
| .srt batendo com a transcrição real | **OK** | As 13 legendas têm as mesmas 68 palavras da transcrição do Scribe (ElevenLabs), na mesma ordem. Cada legenda entra de 5 a 32 ms antes da primeira palavra; a primeira começa em 0,00 s. |
| Só cores da lista; um latão por cena | **OK** | 60 quadros conferidos (13,8 milhões de pixels de amostra). Todos são as 5 cores da lista ou misturas de duas delas, contando o fundo com a luz e a vinheta. A exceção são 4 pixels isolados, 2 no quadro 480 e 2 no 495, em cantos onde o latão encosta no papel e no fundo ao mesmo tempo (mistura de três cores da lista). Latão por cena: C1 "*TONELADA*" · C2 "*assina*" · abertura da C3 "*você.*" · 3a marca-texto no CNPJ · 3b marca-texto nos dois lotes e a ligação entre eles · 3c chave embaixo das categorias · C4 "*Procedência*" · fecho "PROCEDÊNCIA". |
| Nenhum fade; cortes secos | **OK** | Diferença entre quadros vizinhos no MP4: cada um dos 7 cortes (4,00 · 9,23 · 11,20 · 14,67 · 17,67 · 21,50 · 26,40 s) muda num único quadro, de 8,7 a 35,8 pontos. A maior mudança fora de um corte é 12,5, no quadro logo depois do corte de 11,20 s: é a nota fiscal subindo, não uma fusão. O desfoque de movimento nunca mistura duas cenas, porque os 10 instantes de cada quadro ficam antes do quadro seguinte. |
| Nada da lista de proibidos do nicho; nenhum concorrente | **OK** | Sem preço, oferta, promoção, dose, protocolo, antes e depois, selo, comparação com remédio, nome de molécula ou injetável como item. A nota fiscal desenhada não tem valor nem total. Nenhuma empresa ou pessoa citada. Nenhuma frase sugere que a Allyvia é fiscalizada ou aprovada por órgão. Sem seringa, agulha, rosto, corpo, azul, dourado metálico, emoji, foto, sombra ou 3D. Sem molécula, mapa, sirene, vermelho de alerta ou seta. |
| Logo com área de proteção, sem sombra e sem contorno | **OK, logo provisório** | Nome "Allyvia" em Newsreader pérola 212 px, sem sombra e sem contorno. Da ponta de baixo do "y" até a assinatura há 123 px livres, mais que a altura do "x" da marca (cerca de 98 px). Nada acima nem dos lados. Fica na tela por 3,40 s (o pedido é no mínimo 1,5 s). |
| 6 quadros do MP4 vistos | **OK** | Tirados do arquivo final aos 1,5 · 7,0 · 12,5 · 16,9 · 20,6 · 28,5 s (`provas/seis-quadros-do-mp4.jpg`). Os mesmos instantes da versão 2 estão lado a lado em `provas/antes-e-agora.jpg`. Também foram vistos o quadro 0 e dois quadros em movimento (caixa caindo e "Procedência" subindo), para conferir o desfoque. |
| Áudio inteiro ouvido | **Parcial: precisa de escuta humana** | Eu não consigo ouvir. Conferi por transcrição (texto idêntico ao roteiro), volume, picos, pausas e espectro: nenhum efeito cruza a fala (durante cada efeito a voz está em silêncio, abaixo de -77 dB). **A Iasmin precisa ouvir o vídeo inteiro com fone antes de agendar.** |
| Voz, parâmetros e nomes dos efeitos registrados | **OK** | Seções abaixo. |

## Áudio

**Mistura final (medida no MP4):** -14,0 LUFS integrado, pico real -1,2 dBTP, variação de 2,0 LU.
**Fundo instrumental:** -22,3 LUFS no total. Nível curto entre -20,7 e -24,8 LUFS; o ponto mais baixo é o final natural da trilha, no fecho.

**Fluxo no ElevenLabs:** "Allyvia · R4 Procedência · áudio" (cada som no seu nó nomeado).

### Locução: nó `locucao-r4`
- Voz: **Karine Janiques – Firm, Serious** (voice_id JGtej6zmb7gr7TwbIdRU). Voz feminina adulta, firme, sem tom de propaganda.
- Modelo eleven_multilingual_v2, idioma pt, mp3 44,1 kHz.
- Ajustes: estabilidade 0,72 · semelhança 0,80 · estilo 0 · speaker boost ligado · velocidade 1,0.
- Texto enviado (limpo, um fluxo só): "Uma tonelada de peptídeo irregular numa só apreensão. Quem compra tem registro profissional em jogo. Não perde só o dinheiro do pedido. Três coisas protegem você. Compra com CNPJ e nota fiscal. Laudo do lote que chegou, não da marca. E produto dentro de uma categoria com registro ou notificação. Procedência antes do preço. É o que separa fornecedor de revendedor. Comente PROCEDÊNCIA que a equipe te chama."
- 2 versões geradas: a 1 com 31,11 s e a **2 com 30,88 s (escolhida, geração KsdWLgzcJCCFvBpYQfMD)**.
- Edição, sem regravar:
  - Ritmo 5% mais rápido, com o tom preservado (de 30,88 s para cerca de 29,4 s).
  - Pausas redesenhadas: 0,30 s dentro das frases, cerca de 0,40 a 0,60 s nos cortes e 0,74 s no corte da cena 1 para a cena 2, onde entra a fita.
  - Emendas com transição de 10 ms, sempre no ponto mais silencioso da pausa.
- Transcrição: Scribe (ElevenLabs), sobre a versão 2. O texto saiu idêntico ao roteiro. Os tempos das palavras foram levados para a locução editada e conferidos contra as pausas medidas no áudio final: a maior diferença foi de 68 ms, cerca de 2 quadros.

### Efeitos
Cada efeito tem o seu nó; foram geradas 4 variações de cada.

| Arquivo | Nó / prompt | Versão usada | Onde entra |
|---|---|---|---|
| `sfx-fita-embalagem.mp3` | `sfx-fita-embalagem`: "One short pull of packing tape being stretched and pressed across the top of a closed cardboard box, close and dry studio recording, clean, no music, no voices, no room reverb" (1,2 s) | variação 4 (Ofbev6ifqPCjDZmoTNVe), trecho 0,60–1,14 s | 4,00 s, no corte para a cena 2, com a fita sendo desenhada na primeira caixa. A fala volta aos 4,62 s. |
| `sfx-toque-protecao.mp3` | `sfx-toque-protecao`: "A single soft, clean, low-pitched tick, like a pen tapping once on a thick paper card resting on a wooden desk, very short and subtle, dry, no tail, no music" (0,5 s) | variação 1 (KniUpLI6W0FuBMSPO8NL), trecho 0,31–0,46 s | 11,20 s (proteção 1) · 14,67 s (proteção 2) · 17,67 s (proteção 3), sempre na pausa antes da frase |
| `sfx-carimbo-fecho.mp3` | `sfx-carimbo-fecho`: "One rubber stamp pressed firmly onto a sheet of paper on a wooden desk, a single short dry thud, close and clean studio recording, no music, no voices" (0,6 s) | variação 3 (KcVIbHzO86mEv7BUhqSf), trecho 0,38–0,60 s | 26,40 s, no corte para o fecho. A fala volta aos 26,80 s. |

As variações descartadas tinham chiado sem golpe claro (carimbo 1, 2 e 4), toque abafado (toque 2) ou dois sons na mesma fita (fita 1). A escolha foi feita pela forma de onda e pelo espectro (ver o aviso de escuta acima).

### Fundo instrumental: nó `fundo-instrumental`
- Modelo eleven_music_v2_5, instrumental, 31 s, 1 versão (geração TR4xl6HMnTRzl6RpbK9U).
- Prompt: "Calm, minimal instrumental underscore for a serious, institutional news-style video. Sparse soft felt piano notes over a warm, low sustained string pad. Slow, around 66 BPM, steady and neutral, quietly confident, not sad. No drums, no percussion, no beat, no risers, no whooshes, no suspense, no build-up, no dramatic hits. Even dynamics from start to end, documentary background bed."
- Conferido no espectro: sem bateria, sem batida e sem subida de tensão.
- Edição:
  - A trilha começa no seu segundo 1,2, para que o final natural dela coincida com o fecho.
  - A segunda metade foi abaixada 2 dB para o fundo ficar uniforme.

### Créditos do ElevenLabs
- O painel marcava 146.789 créditos usados antes deste trabalho e marca 150.077 agora: **3.288 créditos no período**.
- As estimativas somavam cerca de 1.382 créditos: locução 816, efeitos 101, música 465 e transcrição 0.
- A diferença pode ser o custo real da música ou outro uso da conta no mesmo período. Vale conferir no histórico do ElevenLabs.
- **Restam 1.130 créditos até a renovação de 13/12/2026.** Isso não dá para outra locução completa com duas versões.

## Linha do tempo (segue a fala)

| Cena | Quadros | Tempo | Na tela |
|---|---|---|---|
| 1 | 0–119 | 0,00–4,00 s | "1" gigante já no quadro 0, assentando em 1 s. "*TONELADA*" entra em "tonelada"; "de peptídeo / irregular" entra palavra por palavra ao lado do número. Em "apreensão", o chão bordô sobe e fecha o cartão. |
| 2 | 120–276 | 4,00–9,23 s | No mesmo chão, 7 caixas fechadas caem uma a uma (a primeira com a fita, junto com o som). "Quem compra *assina* / pelo que entra / no estoque." entra com a fala. "VIRACOPOS · 1º TRIMESTRE DE 2026" no chão; a cota de altura sobe em "Não perde só…". |
| 3 abertura | 277–335 | 9,23–11,20 s | A barra das três proteções se desenha no topo; "Três coisas / protegem / *você.*" palavra por palavra |
| 3a | 336–439 | 11,20–14,67 s | 1ª parte da barra acende. Nota fiscal sobe; "Compra com" e "CNPJ" entram com a fala; marca-texto latão passa no campo do CNPJ; "*e nota fiscal.*" ao lado. |
| 3b | 440–529 | 14,67–17,67 s | 2ª parte da barra acende. Laudo e rótulo sobem; "Laudo do lote / que chegou, / *não da marca.*"; marca-texto nos dois lotes e linha latão ligando um ao outro; "marca" riscada em bordô. |
| 3c | 530–644 | 17,67–21,50 s | 3ª parte da barra acende. Três colunas bordô com prateleiras sobem: COSMÉTICO · INSUMO · SUPLEMENTO. "Dentro de uma / categoria." entra; a chave latão se desenha em "registro". Vaga tracejada com "fora" e "injetável sem registro fica fora". |
| 4 | 645–791 | 21,50–26,40 s | "*Procedência*" e "antes do preço." entram com a fala e ficam parados, fundo limpo |
| Fecho | 792–893 | 26,40–29,80 s | Logo assenta junto com o carimbo + "Peptídeos para profissionais" + "Comente PROCEDÊNCIA" entrando com a fala |

Os tempos das cenas mudaram um pouco em relação ao briefing (cena 1 até 4,0 s e não 3 s; fecho aos 26,4 s) porque a linha do tempo obedece à fala.

## Desvios e decisões (para o João aprovar)

1. **Letras maiores que a hierarquia do briefing.** É o que mais faz a peça parecer profissional no celular.
   - O briefing pede título 88, "1 TONELADA" até 160 e dado técnico 24.
   - Usei o "1" a 620 px e "TONELADA" a 172 px.
   - Títulos de 96 a 106 px; "Três coisas protegem você." a 162 px; "CNPJ" a 178 px; "Procedência" a 184 px.
   - Logo a 212 px.
2. **Entrada palavra por palavra, no tempo da fala**, em vez de "uma linha a cada 0,15 s".
   - Cada palavra sobe de trás de uma linha invisível em 0,6 a 0,8 s, com desfoque de movimento.
   - Nada de lado, giro ou quique.
3. **Grafismos novos além da corrente e do filete:**
   - Caixas preenchidas em bordô com contorno névoa de 3 px; o briefing pede linhas finas névoa.
   - Nota fiscal, laudo e rótulo desenhados em papel névoa.
   - Prateleiras, marca-texto latão e a barra das três proteções no topo.
   - A corrente da versão anterior saiu.
4. **Chão bordô a 55% no pé da tela** nas cenas 1 e 2. É só grafismo, sem texto, na faixa que a área segura reserva. O nome do perfil e a legenda do Instagram podem passar por cima dele sem cobrir nada importante.
5. **Câmera:**
   - O "1" abre 4% mais perto e assenta em 1 s.
   - Aproximação lenta de 3% dentro de cada tomada.
   - O logo assenta 5% junto com o carimbo, em 0,35 s.
   - A cena 4 fica parada.
6. **Sem legenda queimada**, a pedido do João (11/12/2026). Com isso, o conteúdo desceu 56 px para ficar no centro da área segura.
7. **Título da cena 2 em 3 linhas** ("Quem compra *assina* / pelo que entra / no estoque."). Numa linha só não caberia na largura útil.
8. **Acentos e "º" na tela**: "1º TRIMESTRE", "COSMÉTICO", "NÃO", "RÓTULO". O briefing escreveu sem acento.
9. **.srt em minúsculas** ("Comente procedência"), porque o briefing pede legenda sem caixa alta. A locução continua falando "PROCEDÊNCIA".
10. **Locução 5% mais rápida e pausas encurtadas** para caber em 30 s. As duas versões vieram com cerca de 31 s.
11. **Logo provisório.** A Allyvia ainda não tem logo (está no dossiê como próxima etapa). Usei o nome "Allyvia" em Newsreader pérola. Quando o logo oficial chegar, basta trocar no `motion/index.html` e rodar de novo (`motion/render.js` e `scripts/montar_video.sh`).

## Arquivos do projeto (lidos antes)

- 00-dossie, 01-marca-e-publico e 03-estrategia: lidos.
- **02-identidade-visual está desatualizado.** Ainda traz a paleta antiga (Petróleo #0F3438, Porcelana, Âmbar). Este vídeo seguiu a paleta nova do briefing: Vinho, Pérola, Névoa, Latão claro e Bordô. É preciso atualizar o 02 no projeto.
- **04-calendario não existe como arquivo do projeto.** O papel dele está na planilha "Planejamento Allyvia · Dezembro 2026" e no doc "Allyvia · Roteiros de dezembro".
- **05-o-que-funcionou não existe.** É preciso criar no fechamento de dezembro. Vale registrar lá: "visual com linha fina e letra pequena foi reprovado duas vezes; o padrão aprovado é letra grande, palavra no tempo da fala e formas cheias", se o João aprovar esta versão.
- Observação: o doc de roteiros de dezembro ainda fala em prints de notícia para o R4. O briefing novo proíbe prints, e este vídeo segue o briefing.

## Antes de postar

- [ ] Iasmin ouve o vídeo inteiro com fone (voz, fita, três toques, carimbo, fundo).
- [ ] João aprova os desvios 1 a 11.
- [ ] Subir `reel-r4-capa-3x4.png` como capa e colar `legenda-post-r4.md`.
- [ ] Na planilha de dezembro, R4 passa de "A fazer" para "Editando"/"Agendado".
