# Conferência · Allyvia · R2 · Laudo (Reels narrado, 29 s)

Cliente: Allyvia (@alvpepie) · Peptídeos para profissionais
Peça: R2 · Laudo · formato Narrado, marca sem rosto, locução por IA
Montagem e conferência: 11/12/2026 · **versão 3, sem legenda queimada** (parte visual refeita do zero, em nível de estúdio de motion; o áudio, a locução e a duração são os mesmos da versão 1). A legenda queimada foi tirada do vídeo inteiro a pedido, em 11/12/2026

---

## 1. O que tem na pasta de entrega

| Arquivo | O que é |
|---|---|
| `reel-r2-laudo-9x16.mp4` | O vídeo final (1080×1920, 29,0 s, áudio mixado, **sem legenda queimada**) |
| `reel-r2-capa-3x4.png` | Capa 1080×1440, título dentro do recorte 3:4 |
| `reel-r2-legendas.srt` | Legenda em arquivo, com os tempos tirados da transcrição real da voz. Não aparece mais no vídeo. Fica guardada caso queiram a legenda de volta |
| `legenda-do-post-r2.md` | Texto do post, exatamente como veio no briefing |
| `audio/locucao-r2.mp3` | Só a voz, já cortada e posicionada no tempo do vídeo |
| `audio/sfx-01-papel-virando.mp3` | Efeito do papel virando (cena 2) |
| `audio/sfx-02-toque-campo.mp3` | Toque dos campos (usado 3 vezes na cena 3) |
| `audio/sfx-03-carimbo.mp3` | Carimbo do fecho |
| `audio/fundo-instrumental-r2.mp3` | Fundo instrumental, no volume da mixagem |
| `../prova/` | 12 quadros de prova (versão 3), um por plano, com a área segura marcada em verde tracejado |

---

## 2. Avisos antes de postar (precisam de decisão)

1. **Logo provisório.** O arquivo 02 diz que a logo da Allyvia ainda não existe, e não achei nenhum arquivo de logo no Drive. No fecho usei o nome "Allyvia" escrito em Newsreader, na cor pérola, sem sombra e sem contorno. Quando a logo oficial chegar, troco só o último plano (27,4 s a 29,0 s) e gero o vídeo de novo.
2. **Paleta diferente do arquivo 02.** O briefing do R2 pede vinho, pérola, névoa, latão e bordô. O `02-identidade-visual.md` (25/11) traz outra paleta: Petróleo #0F3438, Porcelana #F4F2ED, Vidro #DDE6E4, Âmbar #C8822F e Grafite #172022. Segui o briefing. **João: qual das duas é a oficial?** Se for a do 02, o vídeo precisa ser refeito nas cores dele, e a troca é rápida.
3. **Faltam dois arquivos do projeto:** `04-calendario` (do mês) e `05-o-que-funcionou`. O calendário de dezembro existe na planilha "Planejamento Allyvia · Dezembro 2026" e no doc "Allyvia · Roteiros de dezembro", mas não como arquivo 04 do projeto.
4. **A confirmar com o cliente:** se a Allyvia emite laudo por lote. O doc de roteiros deixa isso marcado como "[CONFERIR]". O vídeo ensina a conferir o laudo por lote, então a Allyvia precisa entregar o que o vídeo cobra.
5. **Aval técnico e jurídico.** O doc de roteiros alerta para as resoluções da Anvisa RE 4.035/2026 e RE 4.622/2026. O vídeo é só educativo: não tem produto, molécula, preço, dose nem promessa. Mesmo assim, quem responde tecnicamente pela Allyvia deve aprovar antes de postar.
6. **Alguém precisa ouvir o áudio inteiro antes de postar.** Eu não consigo ouvir. Conferi o áudio por transcrição, volume, espectro e posição de cada som (detalhes na seção 6). Peço que a Iasmin ou o João ouçam uma vez no celular, com e sem fone.
7. No doc de roteiros, o R2 estava marcado para **08/12**. Ste, atualize a data na planilha.
8. **Vídeo sem legenda queimada.** Foi tirada a pedido. A regra da casa pede legenda em todo vídeo com fala, porque muita gente assiste sem som. Se quiserem, dá para ligar a legenda automática do próprio Instagram na hora de postar.

---

## 3. Lista de aceite

| Item | Resultado | Como conferi |
|---|---|---|
| Duração até 30,0 s | **OK: 29,000 s** | ffprobe: vídeo 29,000 s (870 quadros), áudio 29,000 s |
| Nenhum texto fora da área segura | **OK: 0 textos fora em 870 quadros** | Checagem automática quadro a quadro de todo texto visível (`src/checa_area_segura.js`). Ela agora desconta o que está escondido pela máscara de entrada. Foram 7.400 caixas de texto conferidas. Também gerei 12 quadros de prova com a área marcada (pasta `prova/`) |
| Legenda queimada | **RETIRADA a pedido (11/12/2026)** | O briefing e a regra da casa pedem legenda queimada em todo vídeo com fala. A pedido, ela saiu do vídeo inteiro (ver aviso 8). Para voltar, basta trocar `window.LEGENDA` para `true` em `src/reel.html` e gravar de novo |
| .srt batendo com a transcrição real | **OK** | Não mudou: 17 blocos, tempos tirados das palavras transcritas (Scribe v1) |
| Só as cores da lista | **OK** | No código só entram #1E0408, #F7F2F0, #E9E0DC, #D9A24E, #6E1222. Tons intermediários só aparecem nas bordas: suavização das letras, desfoque de movimento e as falhas de tinta do carimbo |
| Um único latão por plano | **OK** | Tabela de planos na seção 5 |
| Nenhum fade | **OK** | Toda troca de plano é corte seco, no quadro exato. O desfoque de movimento nunca atravessa um corte |
| Nenhum dado real | **OK** | Tudo esquemático: lote AB-1234, datas 03/2026 e 03/2028, "NOME DO LAB.", método HPLC. O laudo da cena 1 e o carimbo dizem "MODELO ILUSTRATIVO". Tirei a "pureza XX,X %" da versão 2, para não parecer promessa de pureza |
| Nenhum item proibido | **OK** | Sem seringa, agulha, aplicação, frasco desenhado, rosto, corpo, antes e depois, azul hospitalar, dourado metálico (o latão é chapado, sem degradê), emoji, foto de banco, sombra ou 3D. Sem preço, oferta, dose, protocolo, molécula, selo, comparação com remédio ou injetável |
| Logo com área de proteção, sem sombra, sem contorno | **OK (logo provisório)** | Nome "Allyvia" em Newsreader pérola, com a corrente de três elos (elo do meio em latão) acima, sem sombra e sem contorno |
| Ter visto 6 quadros do MP4 | **OK: 16 quadros vistos (versão 3)** | Quadros tirados do MP4 final em 0,4 · 2,6 · 3,9 · 5,6 · 7,8 · 9,25 · 9,9 · 12,2 · 15,6 · 16,95 · 19,0 · 20,9 · 22,9 · 24,6 · 26,6 · 28,5 s. Os quadros 2,6 e 9,25 foram pegos no meio do movimento, para conferir o desfoque. Também conferi os quadros logo depois de cada corte, para nenhum começar vazio |
| Ter ouvido o áudio inteiro | **NÃO CUMPRIDO de ouvido** | Não consigo ouvir. O áudio é o mesmo da versão 1, conferido por transcrição, volume, espectrograma e emendas. Falta uma pessoa ouvir (aviso 6) |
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
| Volume final | -14 LUFS | **-14,0 LUFS**, pico real -1,7 dBTP |
| Fundo instrumental | -24 a -20 dB | **-23,6 LUFS** (o mesmo da versão 1) |
| Tamanho | não pedido | 60 MB |
| Grão | 2 a 3% | Mesmo grão da versão 2 (cerca de 3 px, renovado 15 vezes por segundo). Desvio medido: 2,93 níveis em fundo vinho liso (1,1%) |
| Vinheta | muito leve | Mais leve que na versão 2: os cantos ficam cerca de 5% mais escuros que o centro (na versão 2 eram 16%, e nos fundos claros os cantos ficavam cinzentos) |
| Desfoque de movimento | não pedido | Cada quadro é a média de 8 instantes dentro de meio quadro (obturador de 180°, como numa câmera de cinema) |

---

## 5. Linha do tempo (planos) · versão 3

Cada troca é corte seco. O "latão do plano" é o único elemento em #D9A24E naquele plano.

O que mudou da versão 2 para a 3 (o João achou a 2 igual à 1, com cara de amador):
- **Escala.** Os títulos passaram de 88 px para 124 a 220 px. O "3" da cena 3 tem 880 px. Os dados (lote, data, laboratório, método) aparecem em 96 a 176 px.
- **Blocos de cor em tela cheia.** Cinco planos são em fundo pérola (cena 1, a folha de perto, lote, laboratório e o "Comente"), intercalados com os de fundo vinho. O laudo ocupa a tela inteira, em vez de um desenho pequeno de linha fina.
- **Grafismo da marca em grande.** Os anéis da corrente ficam ao fundo, grandes e grossos, saindo do quadro (bordô sobre vinho, névoa sobre pérola), com um leve movimento de profundidade. Na cena 4, a própria corrente conta a história: no "não fecha", o elo 02 se abre e fica bordô.
- **Entrada por máscara.** Cada linha nasce de baixo de uma régua invisível, em 0,4 s, sem deslizar de lado. É a entrada usada em títulos de cinema e de marca.
- **Cada plano já começa em movimento.** Nenhum corte cai num quadro vazio.
- **Carimbo com textura de tinta**, assinatura desenhada à mão e uma ficha de "Entrada no estoque" com "você" no campo de quem confere.
- **Desfoque de movimento** em tudo o que se move, como numa câmera de cinema.
- **Acentos certos** em todos os rótulos: EMISSÃO, RÓTULO, LABORATÓRIO, MÉTODO, RESPONSÁVEL TÉCNICO.

| Plano | Tempo | Dura | O que acontece | Latão |
|---|---|---|---|---|
| 1 · Gancho | 0,00–2,53 | 2,53 s | A folha do laudo ocupa a tela, inclinada 2°, parada. O título gigante "Esse laudo / não é do / *seu lote?*" nasce linha a linha, no ritmo da voz. No "seu", o marca-texto latão corre por trás de "*seu lote?*" | marca-texto |
| 2a · O PDF chega | 2,53–4,90 | 2,37 s | Fundo vinho com os anéis. O "Certificado de análise" sobe junto com o som do papel e "carrega" as linhas. No "PDF", a etiqueta PDF bate no canto. No "bonito", a moldura se desenha | etiqueta "PDF" |
| 2b · Carimbo e assinatura | 4,90–6,43 | 1,53 s | A folha de perto, ocupando a tela. O carimbo bate no "carimbo" (com tranco de câmera) e a assinatura é desenhada no "assinatura". Etiquetas CARIMBO e ASSINATURA | nenhum |
| 2c · Nada disso é prova | 6,43–9,20 | 2,77 s | "*Nada* disso / é prova." em 200 px. A ficha "Entrada no estoque" sobe. No "você", entra "*você*" no campo "Conferido por". No "assina", a assinatura é desenhada | "Nada" |
| 3 · Três campos | 9,20–10,70 | 1,50 s | O "3" gigante em itálico ocupa a tela. "Para conferir no laudo" e "campos" entram no "campos". A corrente de três elos ao fundo | o "3" |
| 3a · Lote | 10,70–13,90 | 3,20 s | Fundo pérola. "Campo 01 / 03 · Lote". Bloco "No laudo": o lote é digitado no "lote". No "é o mesmo", a câmera desce e mostra o bloco "No rótulo do frasco", digitado no "mesmo". No "rótulo", o colchete com o sinal de igual liga os dois | colchete com "=" |
| 3b · Emissão | 13,90–17,40 | 3,50 s | "03/2026" em 176 px, digitado no "data". Linha do tempo de borda a borda. No "cobre", a faixa de cobertura do laudo se abre. No "lote", o pino "Seu lote" cai dentro dela. "Laudo antigo não cobre lote novo." | faixa de cobertura |
| 3c · Laboratório e método | 17,40–21,40 | 4,00 s | Fundo pérola. Bloco "Laboratório · Quem assinou": "NOME DO LAB." é digitado no "qual laboratório" e a assinatura desenhada no "assinou". No "e por qual método", a câmera sobe: "MÉTODO · HPLC" e o gráfico esquemático do ensaio, desenhado de borda a borda | ponto no pico |
| 4a · Não fecha | 21,40–23,40 | 2,00 s | "Se um dos três / *não fecha,*" sobre a corrente 01 · 02 · 03 (Lote, Emissão, Lab. e método). No "fecha", o elo 02 se abre e fica bordô | nenhum |
| 4b · É papel | 23,40–25,30 | 1,90 s | "Não é laudo." e, no "é papel", "É *papel.*" em 220 px. O laudo abaixo se apaga linha a linha até ficar em branco e cai para fora do quadro | "papel." |
| Fecho 1 · Chamada | 25,30–27,40 | 2,10 s | Fundo pérola. O campo de comentário bate junto com o carimbo. "Comente" entra no "comente". No "laudo", o campo se enche de latão e "LAUDO" é digitado. "A equipe te chama no grupo" | campo com "LAUDO" |
| Fecho 2 · Logo | 27,40–29,00 | 1,60 s | Corrente de três elos, "Allyvia", "Peptídeos para profissionais" e "Conteúdo educativo · Uso profissional". Parado | elo do meio |

Sons, todos fora da fala (iguais à versão 1):
- papel em 2,53 s (o laudo sobe junto);
- toques em 10,70, 13,90 e 17,40 s (os cortes dos três campos);
- carimbo em 25,25 s (o campo de comentário bate no corte de 25,30).

---

## 6. Áudio (ElevenLabs)

**Locução**: fluxo "Allyvia R2 Laudo · Locução" (IfHqe0IWUrow01lAdyVL)
- Voz: Karine Janiques (voice_id JGtej6zmb7gr7TwbIdRU), da biblioteca do ElevenLabs. Descrição na biblioteca: "voz feminina, firme e séria, na faixa dos 43 anos", sotaque brasileiro.
- Modelo eleven_multilingual_v2, configuração padrão (sem ajuste manual de estabilidade ou semelhança). Saíram 2 versões; usei a 1, com 28,8 s (a 2 tinha 29,7 s).
- Texto enviado: igual ao roteiro, com "laudo" em minúscula no "Comente laudo" para a voz não soletrar. Na tela está "LAUDO".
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

1. **Legenda queimada retirada.** O briefing pede legenda queimada, e a regra da casa também (todo vídeo com fala). Em 11/12/2026 veio o pedido de tirar a legenda do vídeo inteiro, e ela saiu. O .srt continua na entrega.
2. **Duração dos planos (pedido: 1,5 a 3 s).**
   - A cena 2 ficou em três planos (2,4 · 1,5 · 2,8 s) e o resumo em dois (2,0 · 1,9 s). O fecho tem chamada (2,1 s) e logo (1,6 s).
   - Ficaram acima de 3 s as três tomadas dos campos (3,2 · 3,5 · 4,0 s). A pergunta falada de cada campo dura cerca de 3 s, e cortar no meio atrapalharia a leitura. Para não ficarem paradas, cada uma tem um movimento de câmera no meio (no lote e no laboratório, a câmera desce para mostrar a segunda parte).
3. **Um latão por plano.** Ver a tabela da seção 5.
4. **Tamanho dos títulos (pedido: 88 px). Desvio da versão 3, pedido pelo João.** O João avaliou a versão 2 como "igual, com cara de quem está começando". Os títulos foram para 124 a 220 px, e o "3" para 880 px. A hierarquia continua a do briefing: Newsreader 400 nos títulos com a palavra principal em itálico latão, Manrope nos textos e DM Mono em caixa alta nos dados.
5. **Entrada "subindo poucos px". Desvio da versão 3.** As linhas nascem de baixo de uma máscara, em 0,4 s, uma a cada 0,15 s. Continua sem nada entrar de lado, girar ou quicar.
6. **"LAUDO" em caixa alta.** Na tela, a palavra-chave aparece em maiúsculas, igual à legenda do post, para a pessoa saber exatamente o que comentar.
7. **Paleta e logo.** Ver avisos 1 e 2.
8. **Grafismos além da corrente e do filete.** A versão 3 usa:
   - os anéis da corrente em grande, ao fundo;
   - a corrente que se abre na cena 4;
   - a folha do laudo e a ficha de estoque;
   - o carimbo com textura de tinta;
   - a linha do tempo da validade;
   - o gráfico esquemático do método;
   - um código de barras genérico no rótulo;
   - o campo de comentário do fecho.

   Tudo é chapado, nas cores da lista, sem molécula, sem DNA, sem partícula, sem 3D e sem sombra. Não há desenho de frasco: o rótulo aparece só como um bloco com o lote e o código de barras.
9. **Desfoque de movimento.** Não estava no briefing. Entrou porque é o acabamento padrão de motion profissional. Ele não cria fade: é só o rastro do que se move dentro do próprio plano.

---

## 8. Como refazer (arquivos de trabalho, para a equipe)

Tudo está na pasta `r2/`:

| Arquivo | O que faz |
|---|---|
| `src/timeline.json` | Linha do tempo única: cortes, trechos de voz, efeitos e níveis |
| `src/build_audio.py` | Monta a mixagem |
| `src/make_cues.py` | Gera as legendas e os tempos da animação a partir da transcrição |
| `src/reel.html` | A animação da versão 3 (relógio por quadro: tempo = quadro ÷ 30, fontes locais em `fonts/`) |
| `src/render.js` | Grava a matriz sem perda, com desfoque de movimento (`node src/render.js build/master-limpo.mkv 8`) |
| `src/finaliza.sh` | Aplica grão e vinheta, codifica em CRF 18 e junta o áudio |
| `src/capa.js` e `src/finaliza_capa.sh` | Geram a capa e aplicam o mesmo grão e a mesma vinheta |
| `src/prova.js` | Gera os quadros de prova |
| `src/checa_area_segura.js` | Confere a área segura quadro a quadro, descontando o que está escondido pela máscara |

Para trocar o logo, basta mudar o bloco "FECHO 2 · LOGO" em `src/reel.html` e rodar `render.js` e `finaliza.sh` de novo.

As fontes Newsreader, Manrope e DM Mono vêm do Google Fonts, com licença livre (OFL, arquivos em `fonts/`).
