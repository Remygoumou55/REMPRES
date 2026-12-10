// Maquette du livre 6 : HTML -> PDF (A4 et téléphone) + aperçus PNG.
// Usage : node e-book/06-360-dans-les-mines/maquette/build.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const ROOT = dirname(fileURLToPath(import.meta.url));
const src = readFileSync(join(ROOT, 'maquette.html'), 'utf8');
writeFileSync(join(ROOT, 'maquette-phone.html'), src.replace('<!--PHONE-->', '<link rel="stylesheet" href="styles/mine-phone.css">'));
const browser = await chromium.launch();
for (const [html, out] of [['maquette.html', 'Maquette-360-dans-les-mines-A4.pdf'], ['maquette-phone.html', 'Maquette-360-dans-les-mines-telephone.pdf']]) {
  const page = await browser.newPage();
  await page.goto('file://' + join(ROOT, html), { waitUntil: 'networkidle' });
  await page.pdf({ path: join(ROOT, 'dist', out), preferCSSPageSize: true, printBackground: true });
  await page.close();
  console.log('ok', out);
}
await browser.close();
