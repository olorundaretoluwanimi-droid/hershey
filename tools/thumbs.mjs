// node tools/thumbs.mjs → out/Hershey_thumb_{A,B,C}_*.jpg (1280×720) + ink boxes for the overlap and alignment check
import path from 'path'; import fs from 'fs'; import { fileURLToPath, pathToFileURL } from 'url';
const LIB = process.env.LIB || 'C:/Users/HP/lemo-opuscar';
const { chromium } = await import(pathToFileURL(path.join(LIB, 'node_modules/playwright-core/index.mjs')).href);
const D = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const N = { A: 'Hershey_thumb_A_PERFECT_TOWN', B: 'Hershey_thumb_B_BITTER_STRIKE', C: 'Hershey_thumb_C_12_5_BILLION' };
const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
for (const v of 'ABC') { await p.goto(pathToFileURL(path.join(D, 'thumbs/index.html')).href + '?v=' + v); await p.waitForFunction(() => window.READY);
  const bx = await p.evaluate(() => window.BOX); const bad = [];
  for (let i = 0; i < bx.length; i++) { const a = bx[i]; if (a.x0 < 0 || a.x1 > 1280 || a.y0 < 0 || a.y1 > 720) bad.push('off ' + a.s);
    for (let j = i + 1; j < bx.length; j++) { const c = bx[j]; if (a.x0 < c.x1 && c.x0 < a.x1 && a.y0 < c.y1 && c.y0 < a.y1) bad.push(a.s + ' × ' + c.s); } }
  await p.screenshot({ path: path.join(D, `out/${N[v]}.jpg`), type: 'jpeg', quality: 92 });
  console.log(v, Math.round(fs.statSync(path.join(D, `out/${N[v]}.jpg`)).size / 1024), 'KB', bad.length ? bad.join('; ') : 'no overlaps', JSON.stringify(await p.evaluate(() => window.INFO)), bx.map(q => q.s.slice(0, 14) + ' x' + Math.round(q.x0) + '-' + Math.round(q.x1) + ' y' + Math.round(q.y0) + '-' + Math.round(q.y1)).join(' | ')); }
await b.close();
