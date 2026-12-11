// Confere, quadro a quadro, se algum texto visível sai da área segura
// (270 px no topo, 672 px no pé, 65 px nas laterais). Uso: node src/checa_area_segura.js
// Considera o que está escondido por máscara (clip-path inset) ou por recorte (overflow),
// porque na versão 3 as linhas nascem de baixo de uma máscara.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(__dirname, 'reel.html'));
  await page.evaluate(() => window.pronto);
  const total = await page.evaluate(() => Math.round(window.CUES.end * 30));
  const SAFE = { x0: 65, y0: 270, x1: 1080 - 65, y1: 1920 - 672 };
  let piores = {}, falhas = 0, vistos = 0;
  for (let f = 0; f < total; f++) {
    const caixas = await page.evaluate((f) => {
      window.renderFrame(f);
      const out = [];
      const visivel = el => { for (let e = el; e && e !== document.body; e = e.parentElement || e.parentNode) {
        const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) return false; } return true; };
      // converte um valor do inset() em px
      const px = (v, base, fs) => v.endsWith('%') ? parseFloat(v) / 100 * base : v.endsWith('em') ? parseFloat(v) * fs : parseFloat(v) || 0;
      // recorta a caixa pelas máscaras e recortes de todos os ancestrais
      function recorta(b, el) {
        let r = { x0: b.left, y0: b.top, x1: b.right, y1: b.bottom };
        for (let e = el; e && e !== document.body; e = e.parentElement) {
          const cs = getComputedStyle(e), q = e.getBoundingClientRect(), fs = parseFloat(cs.fontSize);
          if (cs.clipPath && cs.clipPath.startsWith('inset(')) {
            const v = cs.clipPath.slice(6, -1).split(/\s+/);
            const [t, rr, bb, l] = v.length === 1 ? [v[0], v[0], v[0], v[0]] : v.length === 2 ? [v[0], v[1], v[0], v[1]] : v.length === 3 ? [v[0], v[1], v[2], v[1]] : v;
            r = { x0: Math.max(r.x0, q.left + px(l, q.width, fs)), y0: Math.max(r.y0, q.top + px(t, q.height, fs)),
                  x1: Math.min(r.x1, q.right - px(rr, q.width, fs)), y1: Math.min(r.y1, q.bottom - px(bb, q.height, fs)) };
          }
          if (cs.overflow !== 'visible') r = { x0: Math.max(r.x0, q.left), y0: Math.max(r.y0, q.top), x1: Math.min(r.x1, q.right), y1: Math.min(r.y1, q.bottom) };
        }
        return r;
      }
      const w = document.createTreeWalker(document.getElementById('stage'), NodeFilter.SHOW_TEXT);
      let n; while ((n = w.nextNode())) {
        if (!n.textContent.trim()) continue;
        const el = n.parentElement; if (!el || el.id === 'safe' || !visivel(el)) continue;
        const rg = document.createRange(); rg.selectNodeContents(n);
        for (const b of rg.getClientRects()) {
          if (b.width <= 0) continue;
          const r = recorta(b, el);
          if (r.x1 - r.x0 > 0.5 && r.y1 - r.y0 > 0.5) out.push({ t: n.textContent.trim().slice(0, 30), ...r });
        }
      }
      return out;
    }, f);
    vistos += caixas.length;
    for (const b of caixas) {
      const fora = Math.max(SAFE.x0 - b.x0, SAFE.y0 - b.y0, b.x1 - SAFE.x1, b.y1 - SAFE.y1);
      if (fora > 0.5) { falhas++; if (!piores[b.t] || piores[b.t].fora < fora) piores[b.t] = { fora: +fora.toFixed(1), quadro: f, caixa: [b.x0, b.y0, b.x1, b.y1].map(v => Math.round(v)) }; }
    }
  }
  await browser.close();
  console.log(`quadros: ${total} | caixas de texto visíveis conferidas: ${vistos} | textos fora da área segura: ${falhas}`);
  console.log(JSON.stringify(piores, null, 1));
})();
