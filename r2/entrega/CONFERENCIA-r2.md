# Conferência · Allyvia · R2 · Laudo (Reels narrado, 29 s)

Cliente: Allyvia (@alvpepie) · Peptídeos para profissionais
Peça: R2 · Laudo · formato Narrado, marca sem rosto, locução por IA
Montagem e conferência: 10/12/2026 · **versão 2** (animação refeita com acabamento de editor; o áudio é o mesmo da versão 1)

---

## 1. O que tem na pasta de entrega

| Arquivo | O que é |
|---|---|
| `reel-r2-laudo-9x16.mp4` | O vídeo final (1080×1920, 29,0 s, legenda queimada, áudio mixado) |
| `reel-r2-capa-3x4.png` | Capa 1080×1440, título dentro do recorte 3:4 |
| `reel-r2-legendas.srt` | Legenda em arquivo, com os tempos tirados da transcrição real da voz |
| `legenda-do-post-r2.md` | Texto do post, exatamente como veio no briefing |
| `audio/locucao-r2.mp3` | Só a voz, já cortada e posicionada no tempo do vídeo |
| `audio/sfx-01-papel-virando.mp3` | Efeito do papel virando (cena 2) |
| `audio/sfx-02-toque-campo.mp3` | Toque dos campos (usado 3 vezes na cena 3) |
| `audio/sfx-03-carimbo.mp3` | Carimbo do fecho |
| `audio/fundo-instrumental-r2.mp3` | Fundo instrumental, no volume da mixagem |
| `../prova/` | 11 quadros de prova (versão 2), um por plano, com a área segura marcada em verde tracejado |

---

## 2. Avisos antes de postar (precisam de decisão)

1. **Logo provisório.** O arquivo 02 diz que a logo da Allyvia ainda não existe, e não achei nenhum arquivo de logo no Drive. No fecho usei o nome "Allyvia" escrito em Newsreader, na cor pérola, sem sombra e sem contorno. Quando a logo oficial chegar, troco só o último plano (27,4 s a 29,0 s) e gero o vídeo de novo.
2. **Paleta diferente do arquivo 02.** O briefing do R2 pede vinho, pérola, névoa, latão e bordô. O `02-identidade-visual.md` (25/11) traz outra paleta: Petróleo #0F3438, Porcelana #F4F2ED, Vidro #DDE6E4, Âmbar #C8822F e Grafite #172022. Segui o briefing. **João: qual das duas é a oficial?** Se for a do 02, o vídeo precisa ser refeito nas cores dele, e a troca é rápida.
3. **Faltam dois arquivos do projeto:** `04-calendario` (do mês) e `05-o-que-funcionou`. O calendário de dezembro existe na planilha "Planejamento Allyvia · Dezembro 2026" e no doc "Allyvia · Roteiros de dezembro", mas não como arquivo 04 do projeto.
4. **A confirmar com o cliente:** se a Allyvia emite laudo por lote. O doc de roteiros deixa isso marcado como "[CONFERIR]". O vídeo ensina a conferir o laudo por lote, então a Allyvia precisa entregar o que o vídeo cobra.
5. **Aval técnico e jurídico.** O doc de roteiros alerta para as resoluções da Anvisa RE 4.035/2026 e RE 4.622/2026. O vídeo é só educativo: não tem produto, molécula, preço, dose nem promessa. Mesmo assim, quem responde tecnicamente pela Allyvia deve aprovar antes de postar.
6. **Alguém precisa ouvir o áudio inteiro antes de postar.** Eu não consigo ouvir. Conferi o áudio por transcrição, volume, espectro e posição de cada som (detalhes na seção 6). Peço que a Iasmin ou o João ouçam uma vez no celular, com e sem fone.
7. No doc de roteiros, o R2 estava marcado para **08/12**. Ste, atualize a data na planilha.

---

## 3. Lista de aceite

| Item | Resultado | Como conferi |
|---|---|---|
| Duração até 30,0 s | **OK: 29,000 s** | ffprobe: vídeo 29,000 s (870 quadros), áudio 29,000 s, arquivo 29,000 s |
| Nenhum texto fora da área segura | **OK: 0 textos fora em 870 quadros** | Checagem automática quadro a quadro de todo texto visível (`src/checa_area_segura.js`), mais 11 quadros de prova com a área marcada (pasta `prova/`) |
| Legenda na especificação | **OK, com 1 ajuste (ver seção 7)** | Manrope 600, 56 px, #F7F2F0, destaque #D9A24E, caixa vinho a 82% com 10 px de folga, centralizada, sempre 1 linha (máximo pedido: 2). A borda de baixo da caixa fica a 672 px do pé, e não a 640 px |
| .srt batendo com a transcrição real | **OK** | Transcrição do ElevenLabs (Scribe v1): 75 palavras, iguais ao roteiro. Os tempos do .srt saem das palavras transcritas, levadas para a linha do tempo final. São 17 blocos, sem sobreposição |
| Só as cores da lista | **OK** | No vídeo só entram #1E0408, #F7F2F0, #E9E0DC, #D9A24E, #6E1222 e o vinho a 82% da caixa de legenda. O verde #00FF66 aparece só na grade dos quadros de prova, nunca no vídeo |
| Um único latão por cena | **OK, com uma leitura explicada (ver seção 7)** | Tabela de planos na seção 5 |
| Nenhum fade | **OK na imagem** | Toda troca de plano é corte seco, no quadro exato. As entradas sobem em 0,4 s, como pede o briefing. No áudio há só micro-transições de 8 a 12 milésimos nas emendas da voz (para não estalar) e 0,7 s de saída da música no último segundo |
| Nenhum dado real | **OK** | Tudo esquemático: lote AB-1234, datas 03/2026 e 03/2028, "NOME DO LAB.", método HPLC, pureza "XX,X %". O laudo da cena 1 tem a etiqueta "MODELO ILUSTRATIVO" |
| Nenhum item proibido | **OK** | Sem seringa, agulha, aplicação, rosto, corpo, antes e depois, azul hospitalar, dourado metálico, emoji, foto de banco, sombra ou 3D. Sem preço, oferta, dose, protocolo, molécula, selo, comparação com remédio ou injetável |
| Logo com área de proteção, sem sombra, sem contorno | **OK (logo provisório)** | O elemento mais perto ("Comente LAUDO") fica 150 px abaixo do slogan, mais que a altura das letras do nome |
| Ter visto 6 quadros do MP4 | **OK: 12 quadros vistos (versão 2)** | Quadros tirados do MP4 final em 0,4 · 2,3 · 3,9 · 5,3 · 7,8 · 9,6 · 12,2 · 16,8 · 20,6 · 23,2 · 26,6 · 28,5 s, mais os quadros no meio de cada movimento |
| Ter ouvido o áudio inteiro | **NÃO CUMPRIDO de ouvido** | Não consigo ouvir. Conferi por transcrição, volume (EBU R128), espectrograma, envelope de cada som e procura de estalos nas emendas. Falta uma pessoa ouvir (aviso 6) |
| Voz, parâmetros e nomes dos efeitos registrados | **OK** | Seção 6 |

---

## 4. Medidas técnicas do MP4

| Medida | Pedido | Entregue |
|---|---|---|
| Resolução | 1080×1920 | 1080×1920 |
| Quadros por segundo | 30 | 30 (870 quadros) |
| Vídeo | H.264, yuv420p, CRF 18 | H.264 High, yuv420p, CRF 18 (preset slow), cor BT.709 |
| Início rápido na web | +faststart | sim (índice no começo do arquivo) |
| Áudio | AAC 48 kHz estéreo | AAC LC 48 kHz estéreo, 192 kbps |
| Volume final | -14 LUFS | **-14,0 LUFS**, pico real -1,7 dBTP, variação 1,9 LU |
| Fundo instrumental | -24 a -20 dB | **-23,6 LUFS** (pico -7,6) |
| Tamanho | não pedido | 56 MB (cerca de 16 Mbps) |
| Grão | 2 a 3% | Grão de cerca de 3 px, renovado 15 vezes por segundo. Desvio de 3,1 níveis (1,2%), com variação típica de ±2,4% |
| Vinheta | muito leve | Os cantos ficam cerca de 16% mais escuros que o centro |
| Cor medida no vídeo | vinho #1E0408 | centro do quadro: 28,3,6 (diferença de 2 a 3 níveis, normal da compressão em fundo muito escuro) |

Observação sobre o tamanho: a primeira versão, com grão de pixel único trocando a cada quadro, ficou com 192 MB (o grão quase não comprime). Troquei por um grão um pouco maior e mais "de filme". Com isso o arquivo caiu para 56 MB, mantendo o CRF 18 pedido.

---

## 5. Linha do tempo (planos) · versão 2

Cada troca é corte seco. O "latão da cena" é o único elemento em #D9A24E naquele plano. Quando a legenda destaca uma palavra em latão, é sempre a mesma palavra que está em latão na tela.

O que mudou da versão 1 para a 2:
- **Movimento preso à fala.** Cada elemento entra na palavra exata da locução (tempos tirados da transcrição).
- **Dados "digitados".** Os dados (lote, datas, laboratório, método) aparecem letra por letra, com cursor, como num sistema.
- **Câmera viva.** Cada plano tem uma aproximação lenta (2%), para nenhum quadro ficar parado. A exceção é a cena 1, em que a folha fica parada, como pede o roteiro.
- **Entrada com foco.** O texto sobe 16 px e entra em foco em 0,4 s, sem lateral, sem giro e sem quique.
- **Gráficos que explicam.** Linha do tempo da validade, gráfico esquemático do método, código de barras genérico no rótulo e o filete que se parte no "não fecha".
- **Marcas de canto em bordô** emoldurando a área útil, como uma folha de documento.

| Plano | Tempo | Dura | O que acontece | Latão |
|---|---|---|---|---|
| 1 · Gancho | 0,00–2,53 | 2,53 s | Laudo parado, inclinado 2°, com o campo LOTE. O título sobe em foco. No "seu" da fala, "*seu lote?*" vira latão e ganha um sublinhado | "seu lote?" e o sublinhado (e "seu lote" na legenda) |
| 2a · PDF | 2,53–4,90 | 2,37 s | As linhas do laudo "carregam" em cascata. No "PDF" o cabeçalho se desenha. Rótulos CABECALHO e PDF · PAG 1/1 | nenhum |
| 2b · Carimbo e assinatura | 4,90–6,43 | 1,53 s | Laudo mais perto. O carimbo "bate" no "carimbo" (chega 8% maior e assenta) e a assinatura é desenhada no "assinatura" | nenhum |
| 2c · Nada disso é prova | 6,43–9,20 | 2,77 s | Close no carimbo. O filete latão passa por baixo e "nada disso é prova" entra colado nele. No "assina", o carimbo perde a força (pérola vira bordô) | filete + frase (uma peça só) |
| 3 · Três campos | 9,20–10,70 | 1,50 s | "CONFIRA ANTES DE FECHAR". Os três elos da corrente se desenham. No "campos", o elo 01 enche de latão | elo 01 |
| 3a · Lote | 10,70–13,90 | 3,20 s | Indicador "01 / 03 · LOTE" com mini corrente. O lote do laudo é digitado no "lote" e o do rótulo no "mesmo", cada campo com moldura de foco. O colchete liga os dois no "rótulo" | colchete de ligação |
| 3b · Emissão | 13,90–17,40 | 3,50 s | As datas são digitadas no "data". Linha do tempo 2026–2028: a faixa de validade se abre no "cobre" e o lote cai dentro dela no "lote". "laudo antigo não cobre lote novo" | traço do filete (eixo) |
| 3c · Laboratório e método | 17,40–21,40 | 4,00 s | "NOME DO LAB." é digitado no "laboratório" e a assinatura desenhada no "assinou". Gráfico esquemático do método (um pico) desenhado no "por qual método". "HPLC" é digitado e PUREZA "XX,X %" aparece ao lado do pico, como dado | traço do filete |
| 4 · Resumo | 21,40–25,30 | 3,90 s | Três filetes empilhados. No "fecha", o filete 02 se parte (abre um vão), o traço dele vira bordô e o item é riscado. "Se um dos três / não fecha, / é *papel.*" | "papel." (e na legenda) |
| Fecho 1 · Chamada | 25,30–27,40 | 2,10 s | "Comente" e um campo de comentário chegam junto com a pancada do carimbo. No "laudo" da fala, "*LAUDO*" é digitado dentro do campo | "LAUDO" (e na legenda) |
| Fecho 2 · Logo | 27,40–29,00 | 1,60 s | "Allyvia" + "Peptídeos para profissionais" + "Comente *LAUDO*" pequeno, parados | "LAUDO" |

Sons, todos fora da fala:
- papel em 2,53 s;
- toques em 10,70, 13,90 e 17,40 s;
- carimbo em 25,25 s (a pancada cai no corte de 25,30).

---

## 6. Áudio (ElevenLabs)

**Locução**: fluxo "Allyvia R2 Laudo · Locução" (IfHqe0IWUrow01lAdyVL)
- Voz: Karine Janiques (voice_id JGtej6zmb7gr7TwbIdRU), da biblioteca do ElevenLabs. Descrição na biblioteca: "voz feminina, firme e séria, na faixa dos 43 anos", sotaque brasileiro.
- Modelo eleven_multilingual_v2, configuração padrão (sem ajuste manual de estabilidade ou semelhança). Saíram 2 versões; usei a 1, com 28,8 s (a 2 tinha 29,7 s).
- Texto enviado: igual ao roteiro, com "laudo" em minúscula no "Comente laudo" para a voz não soletrar. Na tela e na legenda está "LAUDO".
- Transcrição (Scribe v1) da versão usada: 75 palavras, idênticas ao roteiro.
- Montagem: a fala foi cortada em 9 trechos, sempre no silêncio (abaixo de -60 dB), e reposicionada para encaixar nos cortes.
  - Nenhuma palavra foi cortada.
  - Nas 18 emendas, o maior salto de sinal foi de 0,015, contra 0,21 típico dentro da própria fala: sem estalo.
- Tratamento:
  - de-esser leve: baixa no máximo 6 dB só acima de 5 kHz e só quando o "s" fica forte. O pico do "s" passou de 4 dB para 10 dB abaixo do corpo da voz;
  - limitador de picos com teto de -2 dBFS, com o atraso compensado (zero amostras de diferença).

**Efeitos**: cada um no seu fluxo, modelo eleven_text_to_sound_v3, influência do texto 0,3, 4 variações cada.

| Nome do arquivo | Fluxo | Pedido (resumo) | Escolhido | Uso |
|---|---|---|---|---|
| sfx-01-papel-virando | "Allyvia R2 Laudo · SFX papel virando" (O5JinnIC47g0T0c8wv9i) | Uma folha de papel grosso virada uma vez sobre mesa de madeira, seco, sem whoosh | variação 3, trecho 0,70–1,24 s | 2,53 s, pico -15 dBFS |
| sfx-02-toque-campo | "Allyvia R2 Laudo · SFX toque dos campos" (tnKSiREqVMRPQB5mVPo0) | Um toque baixo e limpo, como ponta de caneta-tinteiro no papel, sem bipe nem notificação | variação 3, só o 1º toque (0–0,17 s) | 10,70 · 13,90 · 17,40 s, pico -20 dBFS |
| sfx-03-carimbo | "Allyvia R2 Laudo · SFX carimbo" (A8ya4cozOmVIZvfWTScK) | Um carimbo de borracha batido uma vez no papel, abafado, sem eco nem impacto | variação 3, uma pancada (0,17–0,62 s) | 25,25 s, pico -9 dBFS |

Distância entre cada efeito e a fala (medida no áudio):

| Efeito | Fala termina antes | Fala volta depois | Voz dentro do efeito |
|---|---|---|---|
| papel | 0,17 s | 0,06 s | nenhuma |
| toques | 0,30 a 0,34 s | 0,06 a 0,07 s | nenhuma |
| carimbo | 0,23 s | 0,14 s | nenhuma |

Variações descartadas:
- carimbo 2: saturava;
- carimbo 4: tinha duas pancadas;
- toques: os arquivos traziam um segundo toque, que cortei.

**Fundo instrumental**: fluxo "Allyvia R2 Laudo · Fundo instrumental" (EPD7P7ffzDrqNcTPuvMh), modelo eleven_music_v2_5, 1 geração de 32 s.
- Pedido: piano de feltro calmo sobre cordas suaves, ~70 BPM, sem bateria, sem riser, sem suspense, sem voz, tom de documentário.
- Conferido no espectrograma: sem batida, energia quase toda abaixo de 1 kHz (abaixo da faixa da voz), sem voz.
- Na mixagem: -23,6 LUFS, com saída de 0,7 s no fim.

**Mistura final**: -14,0 LUFS, pico real -1,7 dBTP (medido no MP4).

Nada proibido no áudio: sem whoosh, riser, impacto de trailer, notificação, batida eletrônica, trilha de academia ou de suspense.

---

## 7. Conflitos do briefing e o que decidi

1. **Base da legenda.** "Base a 640 px do pé" entra 32 px na faixa livre de 672 px do pé. Valeu a área segura: a caixa da legenda termina exatamente a 672 px do pé, 32 px acima do pedido.
2. **Duração dos planos (pedido: 1,5 a 3 s).**
   - O roteiro põe a cena 2 com 7 s, então dividi em três enquadramentos com corte seco (2,4 · 1,5 · 2,8 s).
   - Abri a cena 3 com o plano "Três campos" (1,5 s).
   - Dividi o fecho em chamada (2,1 s) e logo (1,6 s).
   - Ficaram acima de 3 s as três tomadas dos campos (3,2 · 3,5 · 4,0 s) e o resumo (3,9 s). O roteiro define uma tomada por campo, e a pergunta falada de cada campo dura cerca de 3 s. Cortar no meio da pergunta atrapalharia a leitura.
3. **Um latão por cena.**
   - Na cena 2, o filete latão e "nada disso é prova" formam uma peça só (a frase fica colada no filete).
   - Na cena 4, os três filetes ficaram em névoa com traço pérola, para "papel" ser o único latão.
   - A legenda só destaca em latão a mesma palavra que já está em latão na tela ("seu lote", "papel", "LAUDO").
4. **Título da cena 4 em 88 px.** Não cabe em 2 linhas na largura útil, então ficou em 3: "Se um dos três / não fecha, / é papel.".
5. **"LAUDO" em caixa alta na legenda.** A regra é legenda sem caixa alta. Mantive só a palavra-chave em maiúsculas, igual à legenda do post, para a pessoa saber exatamente o que comentar.
6. **Paleta e logo.** Ver avisos 1 e 2.
7. **Grafismos novos da versão 2.** O briefing lista como grafismos a corrente e o filete de dado. Para dar acabamento profissional, a versão 2 também usa:
   - a linha do tempo da validade (feita a partir do filete de dado);
   - o gráfico esquemático do método (desenhado sobre o filete);
   - um código de barras genérico no rótulo;
   - o campo de comentário do fecho;
   - marcas de canto.

   Tudo isso é só linha, nas cores da lista: sem molécula, sem DNA, sem partícula, sem 3D e sem sombra. Se a marca quiser só corrente e filete, dá para tirar qualquer um deles e gerar de novo.

---

## 8. Como refazer (arquivos de trabalho, para a equipe)

Tudo está na pasta `r2/`:

| Arquivo | O que faz |
|---|---|
| `src/timeline.json` | Linha do tempo única: cortes, trechos de voz, efeitos e níveis |
| `src/build_audio.py` | Monta a mixagem |
| `src/make_cues.py` | Gera as legendas e os tempos da animação a partir da transcrição |
| `src/reel.html` | A animação (relógio por quadro: tempo = quadro ÷ 30, fontes locais em `fonts/`) |
| `src/render.js` | Grava a matriz sem perda |
| `src/finaliza.sh` | Aplica grão e vinheta, codifica em CRF 18 e junta o áudio |
| `src/capa.js` | Gera a capa |
| `src/prova.js` | Gera os quadros de prova |
| `src/checa_area_segura.js` | Confere a área segura quadro a quadro |

Para trocar o logo, basta mudar o bloco "FECHO 2" em `src/reel.html` e rodar `render.js` e `finaliza.sh` de novo.

As fontes Newsreader, Manrope e DM Mono vêm do Google Fonts, com licença livre (OFL, arquivos em `fonts/`).
