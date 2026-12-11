// Quadros de prova por cena (com guias da área segura) + checagem automática.
// A regra da área segura vale para TEXTO e é medida pela tinta real das letras: cada texto é fotografado sozinho
// e a caixa é tirada dos pixels acesos (com a câmera, a máscara e o tamanho reais do quadro).
const { chromium } = require('playwright');
const path = require('path');
const out = process.argv[2];
const PROVAS = { 'c1-inicio': 0, c1: 118, c2: 275, c3i: 334, c3a: 438, c3b: 528, c3c: 643, c4: 790, c5: 892 };
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(__dirname, 'index.html'));
  await p.evaluate(() => window.pronto);
  await p.addStyleTag({ content: 'body.so #tela *{visibility:hidden!important} body.so #tela .ver, body.so #tela .ver *{visibility:visible!important}' });
  const rel = {};
  for (const [cena, f] of Object.entries(PROVAS)) {
    await p.evaluate(f => { window.renderFrame(f); window.mostrarGuias(true); }, f);
    await p.screenshot({ path: `${out}/prova-${cena}-q${f}.png` });
    await p.evaluate(() => window.mostrarGuias(false));
    const n = await p.evaluate(() => {
      const vis = n => { for (let e = n; e && e !== document.body; e = e.parentElement) { if (getComputedStyle(e).display === 'none') return false; } return true; };
      const nodes = [...document.querySelectorAll('.a, svg.g text, #legtxt')].filter(vis).filter(e => e.textContent.trim());
      nodes.forEach((e, i) => e.dataset.prova = i); window.__nos = nodes; return nodes.length; });
    const itens = [];
    for (let i = 0; i < n; i++) {
      const nome = await p.evaluate(i => { const e = window.__nos[i]; document.body.classList.add('so'); e.classList.add('ver'); return (e.id || e.tagName) + ': ' + e.textContent.trim().slice(0, 28); }, i);
      const png = (await p.screenshot({ type: 'png' })).toString('base64');
      const r = await p.evaluate(async ([i, png]) => {
        const e = window.__nos[i]; e.classList.remove('ver'); document.body.classList.remove('so');
        const img = new Image(); img.src = 'data:image/png;base64,' + png; await img.decode();
        const cv = document.createElement('canvas'); cv.width = 1080; cv.height = 1920; const cx = cv.getContext('2d'); cx.drawImage(img, 0, 0);
        const d = cx.getImageData(0, 0, 1080, 1920).data; let l = 1e9, r = -1, t = 1e9, bb = -1;
        for (let y = 0; y < 1920; y++) for (let x = 0; x < 1080; x++) { const k = (y * 1080 + x) * 4;
          if (Math.abs(d[k] - 30) + Math.abs(d[k + 1] - 4) + Math.abs(d[k + 2] - 8) > 90) { if (x < l) l = x; if (x > r) r = x; if (y < t) t = y; if (y > bb) bb = y; } }
        return r < 0 ? null : { l, r, t, b: bb };
      }, [i, png]);
      if (r) itens.push({ nome, ...r });
    }
    const fora = itens.filter(r => r.l < 65 || r.r > 1015 || r.t < 270 || r.b > 1248);
    rel[cena] = { quadro: f, textos: itens.length, fora, tinta: itens.map(r => `${r.nome} → x ${r.l}–${r.r}, y ${r.t}–${r.b}`) };
  }
  // largura máxima de cada legenda
  rel.legendas = await p.evaluate(() => window.LEG.map(([a, b, tx]) => { document.getElementById('leg').style.display = 'block'; const s = document.getElementById('legtxt'); s.innerHTML = tx; const r = s.getBoundingClientRect(); return `${a.toFixed(2)} ${Math.round(r.left)}→${Math.round(r.right)} (${Math.round(r.width)} px, ${Math.round((r.height - 20) / 66)} linha/s)`; }));
  console.log(JSON.stringify(rel, null, 1));
  await b.close();
})();
