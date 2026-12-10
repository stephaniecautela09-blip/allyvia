// Confere, quadro a quadro, se algum texto visível sai da área segura
// (270 px no topo, 672 px no pé, 65 px nas laterais). Uso: node src/checa_area_segura.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(__dirname, 'reel.html'));
  await page.evaluate(() => document.fonts.ready);
  const total = await page.evaluate(() => Math.round(window.CUES.end * 30));
  const SAFE = { x0: 65, y0: 270, x1: 1080 - 65, y1: 1920 - 672 };
  let piores = {}, falhas = 0;
  for (let f = 0; f < total; f++) {
    const caixas = await page.evaluate((f) => {
      window.renderFrame(f);
      const out = [];
      const visivel = el => { for (let e = el; e && e !== document.body; e = e.parentElement || e.parentNode) {
        const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) return false; } return true; };
      const w = document.createTreeWalker(document.getElementById('stage'), NodeFilter.SHOW_TEXT);
      let n; while ((n = w.nextNode())) {
        if (!n.textContent.trim()) continue;
        const el = n.parentElement; if (!el || el.id === 'safe' || !visivel(el)) continue;
        const r = document.createRange(); r.selectNodeContents(n);
        for (const b of r.getClientRects()) if (b.width > 0) out.push({ t: n.textContent.trim().slice(0, 30), x0: b.left, y0: b.top, x1: b.right, y1: b.bottom });
      }
      return out;
    }, f);
    for (const b of caixas) {
      const fora = Math.max(SAFE.x0 - b.x0, SAFE.y0 - b.y0, b.x1 - SAFE.x1, b.y1 - SAFE.y1);
      if (fora > 0.5) { falhas++; if (!piores[b.t] || piores[b.t].fora < fora) piores[b.t] = { fora: +fora.toFixed(1), quadro: f }; }
    }
  }
  await browser.close();
  console.log(`quadros: ${total} | textos fora da área segura: ${falhas}`);
  console.log(JSON.stringify(piores, null, 1));
})();
