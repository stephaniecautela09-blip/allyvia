// Capa 3:4 (1080x1440) a partir da cena 1, com o mesmo acabamento do vídeo.
// Uso: node src/capa.js <png_bruto>
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1440 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(__dirname, 'reel.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => window.renderCapa());
  await page.screenshot({ path: process.argv[2] });
  await browser.close();
})();
