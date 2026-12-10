// Renderiza quadros de prova: node src/prova.js <pasta_saida> <seg1> <seg2> ... [--grade]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const args = process.argv.slice(2);
  const grade = args.includes('--grade');
  const nums = args.filter(a => !a.startsWith('--'));
  const out = nums.shift();
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(__dirname, 'reel.html'));
  await page.evaluate(() => document.fonts.ready);
  if (grade) await page.evaluate(() => document.body.classList.add('prova'));
  for (const s of nums) {
    const t = parseFloat(s);
    await page.evaluate(t => window.render(t), t);
    const nome = path.join(out, `prova-${String(t.toFixed(2)).replace('.', '_')}s.png`);
    await page.screenshot({ path: nome });
    console.log(nome);
  }
  await browser.close();
})();
