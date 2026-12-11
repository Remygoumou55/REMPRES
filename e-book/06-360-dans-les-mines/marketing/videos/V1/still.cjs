const { chromium } = require('playwright');
(async()=>{
const times = process.argv.slice(2).map(Number);
const b = await chromium.launch({args:['--allow-file-access-from-files']}); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('console', m => console.log('LOG', m.text())); p.on('pageerror', e => console.log('ERR', e.message));
await p.goto('file://' + process.cwd() + '/index.html'); await p.evaluate(() => init());
for (const t of times) { const d = await p.evaluate(t => { render(t); return cv.toDataURL('image/jpeg', .85); }, t); require('fs').writeFileSync(`../st_${t}.jpg`, Buffer.from(d.split(',')[1], 'base64')); }
await b.close();
})();
