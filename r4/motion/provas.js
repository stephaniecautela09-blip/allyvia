// Quadros de prova por cena (com guias da área segura) + checagem automática das caixas de texto
const { chromium } = require('playwright');
const path = require('path');
const out = process.argv[2];
const PROVAS = { c1: 75, c2: 262, c3i: 325, c3a: 430, c3b: 525, c3c: 635, c4: 770, c5: 885 };
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(__dirname, 'index.html'));
  await p.evaluate(() => window.pronto);
  const rel = {};
  for (const [cena, f] of Object.entries(PROVAS)) {
    await p.evaluate(f => { window.renderFrame(f); window.mostrarGuias(true); }, f);
    await p.screenshot({ path: `${out}/prova-${cena}-q${f}.png` });
    rel[cena] = await p.evaluate(() => {
      const vis = n => { for (let e = n; e && e !== document.body; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none') return false; } return true; };
      const nodes = [...document.querySelectorAll('.a, svg.g *:not(g), #legtxt')].filter(vis);
      const fora = []; let n = 0;
      for (const e of nodes) { let r = e.getBoundingClientRect(); if (e.classList && e.classList.contains('a') && e.textContent.trim()) { const g = document.createRange(); g.selectNodeContents(e); r = g.getBoundingClientRect(); } if (!r.width && !r.height) continue; n++;
        if (r.left < 65 || r.right > 1015 || r.top < 270 || r.bottom > 1248) fora.push({ id: e.id || e.tagName + ':' + (e.textContent || '').slice(0, 20), l: Math.round(r.left), r: Math.round(r.right), t: Math.round(r.top), b: Math.round(r.bottom) }); }
      const lg = document.getElementById('legtxt'); const lr = lg.getBoundingClientRect();
      return { elementos: n, fora, legenda: vis(lg) ? { l: Math.round(lr.left), r: Math.round(lr.right), t: Math.round(lr.top), b: Math.round(lr.bottom), linhas: Math.round((lr.height - 20) / 66) } : null };
    });
  }
  // larguras de texto (para checar quebra e margem)
  rel.larguras = await p.evaluate(() => Object.fromEntries(['c1n2','c1fr','c2t1','c2t2','c2rot','credtxt','c3a2','c3b1','c3cl3','c3cfrase','c4t2','logo','assin','chamada'].map(id => { const e = document.getElementById(id); const r = document.createRange(); r.selectNodeContents(e); const q = r.getBoundingClientRect(); return [id, Math.round(q.left) + '→' + Math.round(q.right)]; })));
  // largura máxima de cada legenda
  rel.legendas = await p.evaluate(() => window.LEG.map(([a, b, tx]) => { document.getElementById('leg').style.display = 'block'; const s = document.getElementById('legtxt'); s.innerHTML = tx; const r = s.getBoundingClientRect(); return `${a.toFixed(2)} ${Math.round(r.left)}→${Math.round(r.right)} (${Math.round(r.width)} px, ${Math.round((r.height - 20) / 66)} linha/s)`; }));
  console.log(JSON.stringify(rel, null, 1));
  await b.close();
})();
