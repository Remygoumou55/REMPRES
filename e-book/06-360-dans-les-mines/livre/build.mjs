// Livre 6 « 360° dans les mines » : fragments HTML (src/) -> PDF A4 et téléphone.
// Usage : node e-book/06-360-dans-les-mines/livre/build.mjs          (A4)
//         PHONE=1 node e-book/06-360-dans-les-mines/livre/build.mjs  (téléphone)
// Le sommaire est rempli en 2 passes : on cherche « CHAPITRE NN » dans le PDF.
import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const ROOT = dirname(fileURLToPath(import.meta.url));
const PHONE = process.env.PHONE === '1';
const OUT = join(ROOT, 'dist', `360-dans-les-mines-blocs-1-6${PHONE ? '-telephone' : '-A4'}.pdf`);
mkdirSync(join(ROOT, 'dist'), { recursive: true });

const body = readdirSync(join(ROOT, 'src')).filter((f) => f.endsWith('.html')).sort()
  .map((f) => readFileSync(join(ROOT, 'src', f), 'utf8')).join('\n');

function html(pages = {}) {
  const b = body.replace(/<span class="p" data-ch="(\d\d)">[^<]*<\/span>/g,
    (m, ch) => `<span class="p" data-ch="${ch}">${pages[ch] ?? '…'}</span>`);
  return `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>360° dans les mines</title>
<link rel="stylesheet" href="styles/mine.css">${PHONE ? '<link rel="stylesheet" href="styles/mine-phone.css">' : ''}</head><body>${b}</body></html>`;
}

async function render(content) {
  const tmp = join(ROOT, PHONE ? '_build-phone.html' : '_build.html');
  writeFileSync(tmp, content);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + tmp, { waitUntil: 'networkidle' });
  await page.pdf({ path: OUT, preferCSSPageSize: true, printBackground: true });
  await browser.close();
}

function findPages() {
  const n = Number(/Pages:\s+(\d+)/.exec(execFileSync('pdfinfo', [OUT]).toString())[1]);
  const found = {};
  for (let p = 1; p <= n; p++) {
    const t = execFileSync('pdftotext', ['-f', String(p), '-l', String(p), OUT, '-']).toString();
    for (const m of t.matchAll(/CHAPITRE (\d\d)/g)) if (!found[m[1]]) found[m[1]] = p;
  }
  return { n, found };
}

await render(html());
const { found } = findPages();
await render(html(found));
const { n } = findPages();
console.log(`ok ${OUT} — ${n} pages`, found);
