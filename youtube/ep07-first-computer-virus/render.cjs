// Renders scene.html (1080x1920, 30 fps) with Playwright and ffmpeg.
//   node render.cjs [out.mp4]                    whole video, with audio/mix.wav (else the bare narration)
//   node render.cjs --stills <dir> 1.5 8 12.3    PNG stills at those seconds
//   node render.cjs --cues audio/cues.json       sound cues for audio/mix.py
//   node render.cjs --serve                      local preview in a browser (click the video for sound)
const http = require('http');
const fs = require('fs');
const path = require('path');
const { spawn, execFileSync } = require('child_process');

const ROOT = __dirname;
const FPS = 30;
const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json',
  '.woff2': 'font/woff2', '.wav': 'audio/wav',
};

// Fonts load reliably over http, so serve this folder locally.
function serve(port = 0) {
  return new Promise(resolve => {
    const server = http.createServer((req, res) => {
      const file = path.join(ROOT, decodeURIComponent(new URL(req.url, 'http://local').pathname));
      if (!file.startsWith(ROOT + path.sep) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
        res.writeHead(404); res.end(); return;
      }
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(file)] || 'application/octet-stream' });
      fs.createReadStream(file).pipe(res);
    });
    server.listen(port, '127.0.0.1', () => resolve(server));
  });
}

(async () => {
  const args = process.argv.slice(2);
  if (args[0] === '--serve') {
    const server = await serve(8017);
    console.log(`open http://127.0.0.1:${server.address().port}/scene.html`);
    return;
  }
  const { chromium } = require('playwright');
  const server = await serve();
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 540, height: 960 } });
  page.on('pageerror', e => { console.error('page error:', e.message); process.exitCode = 1; });
  page.on('console', m => { if (m.type() === 'error') console.error('console:', m.text()); });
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
      const file = path.join(dir, `t${t.toFixed(2).padStart(5, '0')}.png`);
      fs.writeFileSync(file, await grab(t));
      console.log('wrote ' + file);
    }
  } else if (args[0] === '--cues') {
    const out = path.resolve(args[1] || path.join(ROOT, 'audio', 'cues.json'));
    fs.writeFileSync(out, JSON.stringify(await page.evaluate(() => window.cues()), null, 1));
    console.log('wrote ' + out);
  } else {
    const out = path.resolve(args[0] || path.join(ROOT, 'first-computer-virus.mp4'));
    const audio = ['mix.wav', 'narration.wav'].map(f => path.join(ROOT, 'audio', f)).find(f => fs.existsSync(f));
    const silent = out.replace(/\.mp4$/, '') + '.video.mp4';
    const frames = Math.round((await page.evaluate(() => window.DURATION)) * FPS);
    const ff = spawn('ffmpeg', [
      '-y', '-loglevel', 'error',
      '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
      silent,
    ], { stdio: ['pipe', 'inherit', 'inherit'] });
    const done = new Promise((resolve, reject) =>
      ff.on('close', code => (code === 0 ? resolve() : reject(new Error('ffmpeg exited with ' + code)))));
    for (let i = 0; i < frames; i++) {
      if (!ff.stdin.write(await grab(i / FPS))) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 150 === 0) console.log(`frame ${i}/${frames}`);
    }
    ff.stdin.end();
    await done;
    // add the soundtrack without re-encoding the picture
    execFileSync('ffmpeg', [
      '-y', '-loglevel', 'error', '-i', silent, '-i', audio, '-map', '0:v', '-map', '1:a',
      '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out,
    ], { stdio: 'inherit' });
    fs.unlinkSync(silent);
    console.log(`wrote ${out} (sound: ${path.relative(ROOT, audio)})`);
  }
  await browser.close();
  server.close();
})().catch(e => { console.error(e); process.exit(1); });
