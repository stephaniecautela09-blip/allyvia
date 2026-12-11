// Captura quadro a quadro (tempo = quadro/30), 1080x1920, em paralelo, com desfoque de movimento:
// cada quadro é a média de 4 instantes dentro de meio quadro (obturador de 180°, como numa câmera de cinema).
// Os instantes nunca passam do quadro seguinte, então um corte seco continua seco.
// Uso: node render.js <pasta_saida> [total=894] [processos=4] [amostras=4]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path'); const fs = require('fs');
const [out, total, workers, N] = [process.argv[2], +process.argv[3] || 894, +process.argv[4] || 4, +process.argv[5] || 4];
fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const t0 = Date.now();
  const bloco = Math.ceil(total / workers);
  await Promise.all([...Array(workers).keys()].map(async w => {
    const ini = w * bloco, fim = Math.min(total, ini + bloco); if (ini >= fim) return;
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.resolve(__dirname, 'index.html'));
    await p.evaluate(() => window.pronto);
    const ff = spawn('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-c:v', 'png', '-framerate', String(30 * N), '-i', '-',
      '-vf', `format=rgb24,tmix=frames=${N},select='not(mod(n+1\\,${N}))'`, '-fps_mode', 'passthrough',
      '-start_number', String(ini), '-pix_fmt', 'rgb24', `${out}/q%04d.png`], { stdio: ['pipe', 'inherit', 'inherit'] });
    const acabou = new Promise((ok, erro) => ff.on('close', c => c === 0 ? ok() : erro(new Error('ffmpeg ' + c))));
    for (let f = ini; f < fim; f++) {
      for (let s = 0; s < N; s++) {
        await p.evaluate(x => window.renderFrame(x), f + s * (0.5 / N));
        const png = await p.screenshot({ type: 'png' });
        if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r));
      }
    }
    ff.stdin.end(); await acabou; await p.close();
  }));
  console.log('quadros', total, 'em', ((Date.now() - t0) / 1000).toFixed(1), 's', `(${N} amostras por quadro)`);
  await b.close();
})();
