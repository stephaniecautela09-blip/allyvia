# Allyvia · R4 Procedência · conferência

Reels de 30 s para @alvpepie, postagem prevista para 12/12/2026 (planilha "Planejamento Allyvia · Dezembro 2026", linha R4).
Conferência feita em 10/12/2026.

## Entregas

| Arquivo | O que é |
|---|---|
| `reel-r4-procedencia-9x16.mp4` | Vídeo final: 1080×1920, 30 quadros/s, H.264 High, yuv420p, CRF 18, faststart, AAC 48 kHz estéreo |
| `reel-r4-capa-3x4.png` | Capa 1080×1440 com o cartão da cena 1 (número e fonte dentro do recorte 3:4) |
| `reel-r4-legendas.srt` | Legenda em arquivo, igual à legenda queimada no vídeo |
| `audio/locucao-r4.mp3` | Locução editada, na posição exata do vídeo (mono, 48 kHz) |
| `audio/sfx-fita-embalagem.mp3` | Efeito: fita de embalagem (cena 2) |
| `audio/sfx-toque-protecao.mp3` | Efeito: toque baixo (usado 3 vezes, na entrada de cada proteção da cena 3) |
| `audio/sfx-carimbo-fecho.mp3` | Efeito: carimbo curto (corte para o fecho) |
| `audio/fundo-instrumental.mp3` | Fundo instrumental, já cortado e no volume da mistura |
| `legenda-post-r4.md` | Legenda do post, sem alteração |
| `provas/` | Um quadro de prova por cena com as guias da área segura, a checagem automática e os 6 quadros do MP4 |
| `motion/`, `scripts/`, `fontes/` | Animação, captura e montagem (refazem tudo de novo, igual) |
| `brutos/` | Gravações originais do ElevenLabs e a transcrição |

As faixas de `audio/` estão no volume em que entram na mistura. A mistura final ainda passa por um limitador de pico.

## Lista de aceite

| Item | Resultado | Como foi medido |
|---|---|---|
| Duração ≤ 30,0 s | **OK, 29,800 s** | ffprobe: vídeo com 894 quadros (29,800 s), áudio com 29,800 s e arquivo com 29,800 s |
| Fonte legível nas cenas 1 e 2 | **OK** | "ICTQ · 2026 · 1º TRIMESTRE" em DM Mono 24 px, cor névoa. O contraste sobre o vinho é de 15,0:1 (o mínimo de leitura confortável é 4,5:1). A fonte aparece no quadro 0 junto com o número e fica parada no mesmo lugar até o fim da cena 2 (9,23 s). |
| Nenhum print, logotipo de imprensa ou foto de terceiros | **OK** | Tudo é desenho vetorial e texto. O ICTQ aparece só como crédito escrito. |
| Nenhum texto fora da área segura | **OK** | 8 quadros de prova, um por cena (`provas/prova-*.png`). A checagem automática mediu cada texto e desenho contra os limites de 270 px no topo, 672 px no pé e 65 px nas laterais: zero itens fora (`provas/checagem-area-segura.json`). |
| Legenda na especificação | **OK, com 1 ajuste** | Manrope 600, 56 px, #F7F2F0, destaque #D9A24E, caixa vinho a 82% com 10 px de folga, centralizada, no máximo 2 linhas, sem caixa alta. A base ficou a 672 px do pé, e não a 640 px (ver Desvios). Largura máxima medida: 776 px, dentro da área. |
| .srt batendo com a transcrição real | **OK** | O texto das 13 legendas tem as mesmas 68 palavras da transcrição do Scribe (ElevenLabs), na mesma ordem. Cada legenda entra de 5 a 32 ms antes da primeira palavra, só não a primeira, que já está na tela no quadro 0 junto com o número, 0,1 s antes da fala. |
| Só cores da lista; um latão por cena | **OK** | 149 quadros conferidos pixel a pixel (77 milhões de pixels): 99,9999% são as 5 cores da lista ou misturas delas com o fundo. Os 59 pixels restantes são a borda onde a linha latão encosta numa linha névoa (mistura de duas cores da lista). Latão por cena: C1 "TONELADA" · C2 "assina" · 3a filete · 3b ligação lote↔lote · 3c filete da base · C4 "Procedência" · fecho "PROCEDÊNCIA". Na legenda, o latão só repete a mesma palavra da tela (C1, C4 e fecho). |
| Nenhum fade; cortes secos | **OK** | Diferença entre quadros vizinhos: cada um dos 7 cortes (4,00 · 9,23 · 11,20 · 14,67 · 17,67 · 21,50 · 26,40 s) muda num único quadro, sem rampa nem fusão. O que se mexe são só as entradas de texto (0,4 s, sobem 18 px). |
| Nada da lista de proibidos do nicho; nenhum concorrente | **OK** | Sem preço, oferta, promoção, dose, protocolo, antes e depois, selo, comparação com remédio, nome de molécula ou injetável como item. Nenhuma empresa ou pessoa citada. Nenhuma frase sugere que a Allyvia é fiscalizada ou aprovada por órgão. Sem seringa, agulha, rosto, corpo, azul, dourado metálico, emoji, foto, sombra ou 3D (o único gradiente do arquivo é a vinheta). |
| Logo com área de proteção, sem sombra e sem contorno | **OK, logo provisório** | Nome "Allyvia" em Newsreader pérola, sem sombra e sem contorno. Área livre medida: 91 px até a assinatura, maior que a altura do "x" da marca (87 px). Nada acima nem dos lados. Fica parado na tela por 3,40 s (o pedido é no mínimo 1,5 s). |
| 6 quadros do MP4 vistos | **OK** | Tirados do arquivo final aos 1,5 · 7,0 · 12,5 · 16,9 · 23,0 · 28,5 s (`provas/seis-quadros-do-mp4.jpg`). Também foi visto o quadro 0. |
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
| 1 | 0–119 | 0,00–4,00 s | Cartão de citação: "1 / TONELADA", "de peptídeo irregular" e fonte no pé |
| 2 | 120–276 | 4,00–9,23 s | "Quem compra *assina* / pelo que entra / no estoque.", 5 caixas fechadas entrando uma a uma, "VIRACOPOS · 1º TRIMESTRE DE 2026" e a fonte |
| 3a | 277–335 | 9,23–11,20 s | Corrente de três elos ("Três coisas protegem você.") |
| 3a | 336–439 | 11,20–14,67 s | Cartão "CNPJ / NOTA FISCAL" + filete latão; elo 1 aceso |
| 3b | 440–529 | 14,67–17,67 s | "LAUDO DO LOTE, / NÃO DA MARCA", laudo ligado ao rótulo pelo campo do lote (latão), "MARCA" riscada em bordô; elo 2 |
| 3c | 530–644 | 17,67–21,50 s | COSMÉTICO · INSUMO · SUPLEMENTO + filete latão na base, quarta coluna bordô vazia com "fora", "injetável sem registro fica fora"; elo 3 |
| 4 | 645–791 | 21,50–26,40 s | "*Procedência* / antes do preço." parada |
| Fecho | 792–893 | 26,40–29,80 s | Logo + "Peptídeos para profissionais" + "Comente PROCEDÊNCIA" |

Os tempos das cenas mudaram um pouco em relação ao briefing (cena 1 até 4,0 s e não 3 s; fecho aos 26,4 s) porque a linha do tempo obedece à fala.

## Desvios e decisões (para o João aprovar)

1. **Legenda subiu 32 px.** O briefing pede a base a 640 px do pé, mas a área segura pede 672 px livres. Fiquei com a área segura: a base da caixa da legenda está a 672 px do pé.
2. **Título da cena 2 em 3 linhas.** A 88 px, "pelo que entra no estoque." mede 1.030 px e não cabe nos 920 px úteis. Mantive o tamanho 88 e quebrei em "pelo que entra / no estoque.". O texto é o mesmo.
3. **"1 TONELADA" a 144 px**, e não a 160 px: "TONELADA" em itálico a 160 px passava da margem (888 px de largura).
4. **Textos de dado técnico da cena 3 a 56 px** (CNPJ, NOTA FISCAL, LAUDO DO LOTE…). Eles são o assunto principal de cada tomada; a 24 px ficariam pequenos demais. Rótulos secundários continuam a 24–26 px.
5. **Acentos e "º" na tela**: "1º TRIMESTRE", "COSMÉTICO", "NÃO DA MARCA", "RÓTULO". O briefing escreveu sem acento ("1o", "COSMETICO", "NAO").
6. **Legenda e .srt em minúsculas** ("Comente procedência"), porque a legenda é sem caixa alta. A locução continua falando "PROCEDÊNCIA".
7. **Locução 5% mais rápida e pausas encurtadas** para caber em 30 s. As duas versões vieram com cerca de 31 s.
8. **Logo provisório.** A Allyvia ainda não tem logo (está no dossiê como próxima etapa). Usei o nome "Allyvia" em Newsreader pérola. Quando o logo oficial chegar, basta trocar no `motion/index.html` e rodar de novo (`motion/render.js` e `scripts/montar_video.sh`).
9. **Corrente usada como marcador das três proteções**: o elo da proteção atual fica aceso em pérola e os outros ficam em contorno névoa. Sem latão extra.
10. **Caixas da cena 2 em vista de frente, só em linha.** Não usei perspectiva, para não parecer 3D.

## Arquivos do projeto (lidos antes)

- 00-dossie, 01-marca-e-publico e 03-estrategia: lidos.
- **02-identidade-visual está desatualizado.** Ainda traz a paleta antiga (Petróleo #0F3438, Porcelana, Âmbar). Este vídeo seguiu a paleta nova do briefing: Vinho, Pérola, Névoa, Latão claro e Bordô. É preciso atualizar o 02 no projeto.
- **04-calendario não existe como arquivo do projeto.** O papel dele está na planilha "Planejamento Allyvia · Dezembro 2026" e no doc "Allyvia · Roteiros de dezembro".
- **05-o-que-funcionou não existe.** É preciso criar no fechamento de dezembro.
- Observação: o doc de roteiros de dezembro ainda fala em prints de notícia para o R4. O briefing novo proíbe prints, e este vídeo segue o briefing.

## Antes de postar

- [ ] Iasmin ouve o vídeo inteiro com fone (voz, fita, três toques, carimbo, fundo).
- [ ] João aprova os desvios 1 a 10.
- [ ] Subir `reel-r4-capa-3x4.png` como capa e colar `legenda-post-r4.md`.
- [ ] Na planilha de dezembro, R4 passa de "A fazer" para "Editando"/"Agendado".
