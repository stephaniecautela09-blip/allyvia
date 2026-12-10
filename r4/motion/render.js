// Captura quadro a quadro (tempo = quadro/30), 1080x1920, em paralelo
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const [out, total, workers] = [process.argv[2], +process.argv[3] || 894, +process.argv[4] || 4];
fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const t0 = Date.now();
  await Promise.all([...Array(workers).keys()].map(async w => {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.resolve(__dirname, 'index.html'));
    await p.evaluate(() => window.pronto);
    for (let f = w; f < total; f += workers) {
      await p.evaluate(f => window.renderFrame(f), f);
      await p.screenshot({ path: `${out}/q${String(f).padStart(4, '0')}.png` });
    }
  }));
  console.log('quadros', total, 'em', ((Date.now() - t0) / 1000).toFixed(1), 's');
  await b.close();
})();
