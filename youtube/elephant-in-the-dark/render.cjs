// Renders scene.html to a 1920x1080, 30 fps MP4 with Playwright + ffmpeg.
//   node render.cjs [out.mp4]                    -> whole video
//   node render.cjs --stills <dir> 1.5 8 12.3    -> PNG stills at those seconds
const http = require('http');
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const { chromium } = require('playwright');

const ROOT = __dirname;
const FPS = 30;
const TYPES = { '.html': 'text/html; charset=utf-8', '.ttf': 'font/ttf', '.woff2': 'font/woff2' };

// Fonts load reliably over http, so serve this folder locally.
function serve() {
  return new Promise(resolve => {
    const server = http.createServer((req, res) => {
      const file = path.join(ROOT, decodeURIComponent(new URL(req.url, 'http://local').pathname));
      if (!file.startsWith(ROOT + path.sep) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
        res.writeHead(404); res.end(); return;
      }
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(file)] || 'application/octet-stream' });
      fs.createReadStream(file).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => resolve(server));
  });
}

(async () => {
  const args = process.argv.slice(2);
  const server = await serve();
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  page.on('pageerror', e => { console.error('page error:', e.message); process.exitCode = 1; });
  await page.goto(`http://127.0.0.1:${server.address().port}/scene.html?render`);
  await page.evaluate(() => window.ready);
  const grab = async t => {
    const url = await page.evaluate(time => window.renderFrame(time), t);
    return Buffer.from(url.slice(url.indexOf(',') + 1), 'base64');
  };

  if (args[0] === '--stills') {
    const dir = path.resolve(args[1]);
    fs.mkdirSync(dir, { recursive: true });
    for (const t of args.slice(2).map(Number)) {
      const file = path.join(dir, `t${t.toFixed(2)}.png`);
      fs.writeFileSync(file, await grab(t));
      console.log('wrote ' + file);
    }
  } else {
    const out = path.resolve(args[0] || path.join(ROOT, 'elephant-in-the-dark.mp4'));
    const frames = Math.round((await page.evaluate(() => window.DURATION)) * FPS);
    const ff = spawn('ffmpeg', [
      '-y', '-loglevel', 'error',
      '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
      out,
    ], { stdio: ['pipe', 'inherit', 'inherit'] });
    const done = new Promise((resolve, reject) =>
      ff.on('close', code => (code === 0 ? resolve() : reject(new Error('ffmpeg exited with ' + code)))));
    for (let i = 0; i < frames; i++) {
      if (!ff.stdin.write(await grab(i / FPS))) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 90 === 0) console.log(`frame ${i}/${frames}`);
    }
    ff.stdin.end();
    await done;
    console.log('wrote ' + out);
  }
  await browser.close();
  server.close();
})().catch(e => { console.error(e); process.exit(1); });
