// Capa 3:4 (1080x1440): cartão da cena 1 com o número dentro do recorte
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1440 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(__dirname, 'index.html'));
  await p.evaluate(() => window.pronto); await p.evaluate(() => window.modoCapa());
  await p.screenshot({ path: process.argv[2] }); await b.close();
})();
