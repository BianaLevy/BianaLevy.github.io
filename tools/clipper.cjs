// Records a short clip of whatever animates on the page: CSS animations are slowed 4x through CDP,
// frames are taken as fast as possible with real timestamps, then played back 4x faster as an mp4.
const fs = require('fs'); const path = require('path'); const { execFileSync } = require('child_process');
const RATE = 0.25;
async function slow(page) {
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Animation.enable'); await cdp.send('Animation.setPlaybackRate', { playbackRate: RATE });
  return cdp;
}
async function clip(page, out, seconds, { clipRect } = {}) {
  const dir = out + '.frames'; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const t0 = Date.now(), stamps = []; let i = 0;
  while (Date.now() - t0 < seconds * 1000 / RATE) {
    const f = path.join(dir, String(i).padStart(4, '0') + '.jpg');
    await page.screenshot({ path: f, type: 'jpeg', quality: 88, ...(clipRect ? { clip: clipRect } : {}) });
    stamps.push([f, Date.now()]); i++;
  }
  let list = '';
  for (let k = 0; k < stamps.length; k++) {
    const dt = ((k + 1 < stamps.length ? stamps[k + 1][1] : stamps[k][1] + 120) - stamps[k][1]) / 1000 * RATE;
    list += `file '${stamps[k][0]}'\nduration ${dt.toFixed(4)}\n`;
  }
  list += `file '${stamps[stamps.length - 1][0]}'\n`;
  fs.writeFileSync(dir + '/list.txt', list);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', dir + '/list.txt', '-vf', 'fps=30,scale=780:-2,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '26', '-movflags', '+faststart', '-an', out]);
  fs.rmSync(dir, { recursive: true, force: true });
  return stamps.length;
}
module.exports = { slow, clip };
