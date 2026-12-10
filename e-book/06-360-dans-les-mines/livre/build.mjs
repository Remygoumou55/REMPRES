// Livre 6 « 360° dans les mines » : fragments HTML (src/) -> PDF A4 et téléphone.
// Usage : node e-book/06-360-dans-les-mines/livre/build.mjs          (A4)
//         PHONE=1 node e-book/06-360-dans-les-mines/livre/build.mjs  (téléphone)
// Le sommaire est rempli en 2 passes : on cherche « CHAPITRE NN » dans le PDF.
import { readFileSync, writeFileSync, readdirSync, mkdirSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const ROOT = dirname(fileURLToPath(import.meta.url));
const PHONE = process.env.PHONE === '1';
const OUT = join(ROOT, 'dist', `360-dans-les-mines-blocs-1-10${PHONE ? '-telephone' : '-A4'}.pdf`);
mkdirSync(join(ROOT, 'dist'), { recursive: true });

const body = readdirSync(join(ROOT, 'src')).filter((f) => f.endsWith('.html')).sort()
  .map((f) => readFileSync(join(ROOT, 'src', f), 'utf8')).join('\n');

// Images reçues : livre/images/XNN.jpg|png|webp remplace le cadre « Image XNN » (images.py, PROMPTS-IMAGES.md).
const IMGDIR = join(ROOT, 'images');
const imgFile = (id) => ['jpg', 'jpeg', 'png', 'webp'].map((x) => `${id}.${x}`).find((f) => existsSync(join(IMGDIR, f)));
const withImages = (b) => b.replace(/<div class="(ph[^"]*)" data-img="([A-Z]\d\d)">.*?<\/div>/g, (m, cls, id) => {
  const f = imgFile(id);
  return f ? `<div class="${cls} has-img" data-img="${id}"><img src="images/${f}" alt=""></div>` : m;
});

function html(pages = {}) {
  const b = withImages(body).replace(/<span class="p" data-(ch|fi|q)="([^"]+)"( data-from="\d\d")?>[^<]*<\/span>/g,
    (m, k, v, from) => `<span class="p" data-${k}="${v}"${from ?? ''}>${pages[k + ':' + v + (from ?? '')] ?? '…'}</span>`);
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

// Texte réduit aux lettres et chiffres, sans accents : supporte les coupures de mots et les retours à la ligne.
const flat = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/œ/g, 'oe').replace(/[^a-z0-9]/g, '');
const unesc = (s) => s.replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&');

function findPages() {
  const n = Number(/Pages:\s+(\d+)/.exec(execFileSync('pdfinfo', [OUT]).toString())[1]);
  const found = {};
  const texts = [''];
  for (let p = 1; p <= n; p++) {
    const t = execFileSync('pdftotext', ['-f', String(p), '-l', String(p), OUT, '-']).toString();
    texts.push(flat(t));
    for (const m of t.matchAll(/CHAPITRE (\d\d)/g)) if (!found['ch:' + m[1]]) found['ch:' + m[1]] = p;
    for (const m of t.matchAll(/ANNEXE ([A-E])\b/g)) if (!found['ch:' + m[1]]) found['ch:' + m[1]] = p;
    for (const m of t.matchAll(/^FICHE (\d+)$/gm)) if (!found['fi:' + m[1]]) found['fi:' + m[1]] = p;
  }
  // Fiches courtes de l'index : première page, à partir du début du chapitre, qui contient le nom du métier.
  for (const m of body.matchAll(/data-q="([^"]+)" data-from="(\d\d)"/g)) {
    const q = flat(unesc(m[1]));
    let start = found['ch:' + m[2]] ?? 1;
    while (start < n && !texts[start].includes('lesautresmetiersd')) start++;
    // On ne cherche jamais dans les annexes ; si le nom est introuvable (mot coupé), on renvoie au début du tableau.
    const stop = found['ch:A'] ?? n + 1;
    let pg = start;
    for (let p = start; p < stop; p++) if (texts[p].includes(q)) { pg = p; break; }
    found['q:' + m[1] + ` data-from="${m[2]}"`] = pg;
  }
  return { n, found };
}

await render(html());
const { found } = findPages();
await render(html(found));
const { n, found: f2 } = findPages();
const miss = Object.keys(f2).length;
console.log(`ok ${OUT} — ${n} pages ; ${miss} renvois de page trouvés`);
for (const m of body.matchAll(/<span class="p" data-(ch|fi|q)="([^"]+)"( data-from="\d\d")?>/g))
  if (!f2[m[1] + ':' + m[2] + (m[3] ?? '')]) console.log('  page introuvable :', m[1], m[2]);
