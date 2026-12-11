// Render quadro a quadro: tempo = quadro / 30. Os PNG vão direto para o ffmpeg,
// que grava uma matriz limpa sem perda (FFV1, RGB). O acabamento é feito depois (src/finaliza.sh).
// Desfoque de movimento: cada quadro é a média de 4 instantes dentro de meio quadro (obturador de 180°),
// como numa câmera de cinema. Os instantes nunca atravessam um corte: o corte continua seco.
// Uso: node src/render.js <build/master-limpo.mkv> [subamostras=4]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const out = process.argv[2];
  const S = parseInt(process.argv[3] || '4', 10);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(__dirname, 'reel.html'));
  await page.evaluate(() => window.pronto);
  const total = await page.evaluate(() => Math.round(window.CUES.end * 30));
  // instantes que não podem ser atravessados: cortes e trocas de legenda (senão a média misturaria duas legendas)
  const cortes = await page.evaluate(() => [...window.CORTES, ...(window.LEGENDA ? window.CUES.caps.flatMap(c => [c.s, c.e]) : [])].sort((a, b) => a - b));
  const ate = parseInt(process.env.ATE || total, 10);
  const filtro = S > 1
    ? `format=gbrp,tmix=frames=${S}:weights=${Array(S).fill(1).join(' ')},select='eq(mod(n\\,${S})\\,${S - 1})',setpts=N/30/TB`
    : 'format=gbrp';
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(30 * S), '-c:v', 'png', '-i', '-',
    '-vf', filtro, '-c:v', 'ffv1', '-level', '3', '-pix_fmt', 'gbrp', '-r', '30', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = 0; f < ate; f++) {
    const t0 = f / 30;
    const prox = cortes.find(c => c > t0 + 1e-6);            // próximo corte depois deste quadro
    for (let k = 0; k < S; k++) {
      let t = t0 + k * (0.5 / 30) / S;
      if (prox !== undefined && t >= prox - 1e-6) t = prox - 1e-4;
      await page.evaluate(t => window.render(t), t);
      const buf = await page.screenshot({ type: 'png' });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    if (f % 90 === 0) console.log(`quadro ${f}/${total}`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await browser.close();
  console.log('pronto', total, 'quadros,', S, 'subamostras por quadro');
})();
