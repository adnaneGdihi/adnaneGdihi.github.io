// Draw the icon files from assets/img/icon.svg (needs puppeteer-core, Chromium and ImageMagick), from the site's folder:
//   node tools/draw_icons.mjs /absolute/folder && magick /absolute/folder/{16,32,48}.png favicon.ico
import p from 'puppeteer-core';
import fs from 'fs';
const out = process.argv[2], svg = fs.readFileSync('assets/img/icon.svg', 'utf8');
const b = await p.launch({ executablePath: process.env.CHROMIUM || '/usr/bin/chromium' });
const g = await b.newPage();
for (const n of [16, 32, 48, 180]) {
  const tile = n === 180;
  await g.setViewport({ width: n, height: n });
  await g.setContent(`<style>*{margin:0}body{${tile ? 'background:#101010' : ''}}svg{display:block;box-sizing:border-box;width:${n}px;height:${n}px;padding:${tile ? 26 : 0}px}</style>` + svg);
  await g.screenshot({ path: tile ? 'assets/img/touch-icon.png' : `${out}/${n}.png`, omitBackground: !tile });
}
await b.close();
