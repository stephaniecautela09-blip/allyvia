// Renderiza reel.html quadro a quadro (tempo = quadro / 30) com Playwright 1080x1920, deviceScaleFactor 1.
// Uso:
//   node render.js video <saida.mkv>                       -> todos os quadros, sem perdas (FFV1)
//   node render.js stills <dir> <quadros separados por vírgula> [--guides] [--novignette]
//   node render.js probe <quadros...>                      -> JSON com as caixas de texto visíveis
//   node render.js cover <saida.png>                       -> capa 1080x1440 (capa.html)
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const { chromium } = require('playwright');

const ROOT = __dirname;
const TYPES = { '.html': 'text/html; charset=utf-8', '.json': 'application/json', '.woff2': 'font/woff2', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png' };

function serve() {
  // servidor só na máquina local (127.0.0.1): fontes e arquivos saem do disco, nada da internet
  return new Promise(res => {
    const srv = http.createServer((req, rsp) => {
      const p = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
      if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { rsp.writeHead(404); return rsp.end(); }
      rsp.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' });
      fs.createReadStream(p).pipe(rsp);
    });
    srv.listen(0, '127.0.0.1', () => res(srv));
  });
}

async function openPage(file, size = { width: 1080, height: 1920 }) {
  const srv = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: size, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const external = [];
  page.on('request', r => { if (!r.url().startsWith('http://127.0.0.1')) external.push(r.url()); });
  await page.goto(`http://127.0.0.1:${srv.address().port}/${file}`);
  await page.evaluate(() => document.fonts.ready);
  const TL = JSON.parse(fs.readFileSync(path.join(ROOT, 'timeline.json')));
  const CAPS = JSON.parse(fs.readFileSync(path.join(ROOT, 'captions.json')));
  // logo oficial: basta colocar o arquivo em build/assets/ e renderizar de novo
  const logo = ['assets/logo-perola.svg', 'assets/logo-perola.png'].find(f => fs.existsSync(path.join(ROOT, f)));
  if (file === 'reel.html') await page.evaluate(([a, b, c]) => window.setup(a, b, c), [TL, CAPS, { logoSrc: logo ? '/' + logo : null }]);
  if (logo) await page.waitForFunction(() => { const i = document.querySelector('#logo img'); return i && i.complete; });
  // garante que as cinco faces estão carregadas antes de capturar
  const fonts = await page.evaluate(async () => {
    const specs = ['400 88px Newsreader', 'italic 400 48px Newsreader', '300 34px Manrope', '400 34px Manrope', '600 56px Manrope', '500 24px "DM Mono"'];
    for (const s of specs) await document.fonts.load(s, 'Áéíóúãçê');
    return specs.map(s => [s, document.fonts.check(s, 'Áéíóúãçê')]);
  });
  const bad = fonts.filter(f => !f[1]);
  if (bad.length) throw new Error('fonte não carregou: ' + JSON.stringify(bad));
  return { srv, browser, page, TL, external };
}

async function main() {
  const [mode, ...args] = process.argv.slice(2);
  const flags = args.filter(a => a.startsWith('--'));
  const pos = args.filter(a => !a.startsWith('--'));

  if (mode === 'cover') {
    const { srv, browser, page, external } = await openPage('capa.html', { width: 1080, height: 1440 });
    await page.screenshot({ path: pos[0], type: 'png' });
    console.log(JSON.stringify({ ok: true, external }));
    await browser.close(); srv.close(); return;
  }

  const { srv, browser, page, TL, external } = await openPage('reel.html');
  if (flags.includes('--guides')) await page.evaluate(() => document.body.classList.add('guides'));
  if (flags.includes('--novignette')) await page.evaluate(() => document.body.classList.add('novignette'));

  if (mode === 'video') {
    const out = pos[0];
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(TL.fps), '-c:v', 'png', '-i', '-',
      '-c:v', 'ffv1', '-level', '3', '-pix_fmt', 'bgr0', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    const t0 = Date.now();
    for (let f = 0; f < TL.total_frames; f++) {
      await page.evaluate(t => window.renderAt(t), f / TL.fps);
      const buf = await page.screenshot({ type: 'png' });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (f % 60 === 0) process.stderr.write(`quadro ${f}/${TL.total_frames} (${((Date.now() - t0) / 1000).toFixed(0)} s)\n`);
    }
    ff.stdin.end();
    await new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg ' + c))));
    console.log(JSON.stringify({ ok: true, frames: TL.total_frames, external }));
  } else if (mode === 'stills') {
    const dir = pos[0];
    fs.mkdirSync(dir, { recursive: true });
    for (const f of pos[1].split(',').map(Number)) {
      await page.evaluate(t => window.renderAt(t), f / TL.fps);
      await page.screenshot({ path: path.join(dir, `quadro-${String(f).padStart(3, '0')}.png`), type: 'png' });
    }
    console.log(JSON.stringify({ ok: true, external }));
  } else if (mode === 'bgref') {
    // fundo puro (vinheta incluída), sem nenhuma cena nem legenda: referência para a conferência por pixel
    await page.evaluate(() => window.renderAt(0));
    await page.evaluate(() => { document.querySelectorAll('.scene, #cap').forEach(e => e.style.visibility = 'hidden'); });
    await page.screenshot({ path: pos[0], type: 'png' });
    console.log(JSON.stringify({ ok: true, external }));
  } else if (mode === 'capstyle') {
    await page.evaluate(() => window.renderAt(5.0));
    const st = await page.evaluate(() => {
      const b = document.getElementById('capbox'), cs = getComputedStyle(b), r = b.getBoundingClientRect();
      return { fontFamily: cs.fontFamily, fontWeight: cs.fontWeight, fontSize: cs.fontSize, lineHeight: cs.lineHeight, color: cs.color,
        background: cs.backgroundColor, padding: cs.padding, textTransform: cs.textTransform, textAlign: cs.textAlign,
        box: { left: r.left, top: r.top, right: r.right, bottom: r.bottom, height: r.height } };
    });
    console.log(JSON.stringify(st));
  } else if (mode === 'probe') {
    const frames = pos[0] === 'all' ? [...Array(TL.total_frames).keys()] : pos[0].split(',').map(Number);
    const res = [];
    for (const f of frames) {
      await page.evaluate(t => window.renderAt(t), f / TL.fps);
      res.push({ f, scene: await page.evaluate(() => document.body.dataset.scene), rects: await page.evaluate(() => window.visibleTextRects()) });
    }
    fs.writeFileSync(pos[1] || '/dev/stdout', JSON.stringify({ external, frames: res }));
  }
  await browser.close(); srv.close();
}
main().catch(e => { console.error(e); process.exit(1); });
