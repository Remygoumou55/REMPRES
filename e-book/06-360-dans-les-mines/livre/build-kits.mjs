// Livre 6 « 360° dans les mines » : kits bonus (src/bonus/kit-*.html) -> un PDF A4 et un PDF téléphone par kit.
// Usage : node e-book/06-360-dans-les-mines/livre/build-kits.mjs
// Les fichiers des kits sont générés par gen-kits.py.
import { readFileSync, writeFileSync, readdirSync, mkdirSync, unlinkSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const ROOT = dirname(fileURLToPath(import.meta.url));
const OUTDIR = join(ROOT, 'dist', 'kits');
mkdirSync(OUTDIR, { recursive: true });

const browser = await chromium.launch();
for (const f of readdirSync(join(ROOT, 'src', 'bonus')).filter((f) => f.endsWith('.html')).sort()) {
  const body = readFileSync(join(ROOT, 'src', 'bonus', f), 'utf8');
  const title = /<!--\s*title:\s*(.*?)\s*-->/.exec(body)?.[1] ?? f;
  for (const phone of [false, true]) {
    const css = ['styles/mine.css', 'styles/kits.css'].concat(phone ? ['styles/mine-phone.css', 'styles/kits-phone.css'] : []);
    const foot = `@page { @bottom-right { content: "${title.replace(/"/g, '')}"; } }` + (phone ? ' @page { @bottom-right { content: none; } }' : '');
    const doc = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>${title}</title>
${css.map((c) => `<link rel="stylesheet" href="${c}">`).join('\n')}<style>${foot}</style></head><body>${body}</body></html>`;
    const tmp = join(ROOT, '_kit.html');
    writeFileSync(tmp, doc);
    const out = join(OUTDIR, `360-dans-les-mines-${f.replace('.html', '')}${phone ? '-telephone' : '-A4'}.pdf`);
    const page = await browser.newPage();
    await page.goto('file://' + tmp, { waitUntil: 'networkidle' });
    await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
    await page.close();
    unlinkSync(tmp);
    const n = /Pages:\s+(\d+)/.exec(execFileSync('pdfinfo', [out]).toString())[1];
    console.log(`ok ${out.replace(ROOT + '/', '')} — ${n} pages`);
  }
}
await browser.close();
