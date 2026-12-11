const { chromium } = require('playwright'); const { spawn } = require('child_process');
(async () => {
  const FPS = 30, DUR = 48.5, N = Math.round(FPS * DUR);
  const ff = spawn('ffmpeg', ['-y', '-hide_banner', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '../video_muette.mp4']);
  ff.stderr.on('data', d => process.stderr.write(d));
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + process.cwd() + '/index.html'); await p.evaluate(() => init());
  const t0 = Date.now();
  for (let f = 0; f < N; f++) {
    const d = await p.evaluate(t => { render(t); return cv.toDataURL('image/jpeg', .93); }, f / FPS);
    const buf = Buffer.from(d.split(',')[1], 'base64');
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 150 === 0) console.log(f, ((Date.now() - t0) / 1000).toFixed(0) + 's');
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('fini');
})();
