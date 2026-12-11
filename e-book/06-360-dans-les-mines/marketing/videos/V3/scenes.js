// ===== Vidéo 3 « Le premier mois » — vue subjective, papier quadrillé, étiquettes Dymo =====
const DUR = 73;
const bk = (a, b) => { const p = prog(a, b); return p <= 0 ? 0 : back(p); };
const ORANGE = '#f26b1d', TEAL = '#1f6f78', STEEL = '#5b6770';
let GRID;
async function init() {
  for (const f of ['700 40px Kalam', '40px Anton', '40px Marker', '900 40px Inter', '700 40px Inter']) await document.fonts.load(f);
  makePaper(); makeGrid();
  await loadImages(['p1c', 'p233', 'p235', 'p236', 'k1_9', 'k1_14', 'kit1', 'kit2', 'kit3', 'kit4']);
  buildSubs(); return true;
}
function makeGrid() {
  const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
  g.drawImage(PAPER, 0, 0); g.globalCompositeOperation = 'multiply'; g.fillStyle = 'rgba(235,240,242,1)'; g.fillRect(0, 0, W, H);
  g.globalCompositeOperation = 'source-over';
  for (let x = 0; x <= W; x += 45) { g.strokeStyle = x % 225 ? 'rgba(70,120,150,.16)' : 'rgba(70,120,150,.3)'; g.lineWidth = 1.2; g.beginPath(); g.moveTo(x + .5, 0); g.lineTo(x + .5, H); g.stroke(); }
  for (let y = 0; y <= H; y += 45) { g.strokeStyle = y % 225 ? 'rgba(70,120,150,.16)' : 'rgba(70,120,150,.3)'; g.beginPath(); g.moveTo(0, y + .5); g.lineTo(W, y + .5); g.stroke(); }
  g.strokeStyle = 'rgba(200,60,60,.35)'; g.lineWidth = 2; g.beginPath(); g.moveTo(90, 0); g.lineTo(90, H); g.stroke();
  GRID = c;
}
function grade(color, a, mode = 'multiply') { ctx.save(); ctx.globalCompositeOperation = mode; ctx.globalAlpha = a; ctx.fillStyle = color; ctx.fillRect(0, 0, W, H); ctx.restore(); }

// ---------- étiquette Dymo (bande noire, lettres blanches en relief) ----------
function dymo(s, x, y, o = {}) {
  const size = o.size || 56; ctx.save(); ctx.font = `${size}px Anton`;
  const w = ctx.measureText(s).width + size * .9, h = size * 1.45;
  ctx.translate(x, y); ctx.rotate(o.rot || 0); ctx.globalAlpha = o.a == null ? 1 : o.a;
  ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 5;
  ctx.fillStyle = o.bg || '#151515'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 6); ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.fillStyle = 'rgba(255,255,255,.06)'; ctx.fillRect(-w / 2, -h / 2, w, h * .45);
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillStyle = 'rgba(0,0,0,.6)'; ctx.fillText(s, 1.5, 3); ctx.fillStyle = o.c || '#f4f4f0'; ctx.fillText(s, 0, 1);
  ctx.restore(); return w;
}

// ---------- SOUS-TITRES synchronisés (temps mesurés sur la voix) ----------
const SEGS = [
  [0.09, 2.76, 'Tu peux être viré de ton travail, même dès le premier jour.', ['viré', 'premier', 'jour.']],
  [3.27, 4.39, 'Tu as signé ton contrat.', ['contrat.']],
  [4.67, 6.15, 'Toute la famille est fière de toi.', ['fière']],
  [6.65, 8.86, 'Mais lundi, à six heures, sur le site,', ['lundi,', 'six', 'heures,']],
  [9.13, 10.02, 'tout va très vite.', ['vite.']],
  [10.41, 13.23, 'Le badge. La visite médicale. L\'induction.', ['badge.', 'médicale.', 'L\'induction.']],
  [13.64, 14.55, 'Puis le chef parle :', ['chef']],
  [14.89, 17.82, 'toolbox, permis de travail, consignation…', []],
  [18.23, 19.03, 'Tu hoches la tête.', ['hoches']],
  [19.44, 20.42, 'Tu n\'as pas tout compris.', ['compris.']],
  [20.84, 21.95, 'Mais tu n\'oses pas le dire.', ['n\'oses', 'pas']],
  [22.38, 23.51, 'C\'est là que tout se joue.', ['tout', 'se', 'joue.']],
  [23.93, 28.10, 'Celui qui fait semblant de comprendre, c\'est celui qui fait l\'erreur que tout le monde remarque.', ['semblant', 'l\'erreur']],
  [28.47, 33.15, 'Et dans une mine, une erreur ne coûte pas seulement ta place… mais quelque chose de bien plus cher.', ['bien', 'plus', 'cher.']],
  [33.64, 35.23, 'Le premier mois, on t\'observe.', ['t\'observe.']],
  [35.60, 37.02, 'On se demande une seule chose :', []],
  [37.44, 38.81, 'est-ce qu\'on peut te faire confiance ?', ['confiance']],
  [39.18, 42.10, 'Est-ce que tu es capable ? Bref… trop d\'attentes.', ['capable', 'attentes.']],
  [42.66, 44.80, 'Voici « 360° dans les mines ».', ['360°', 'dans', 'les', 'mines']],
  [45.13, 47.15, 'Ce guide t\'accompagne dès le premier jour :', ['premier', 'jour']],
  [56.09, 59.98, 'Tu n\'as même pas besoin d\'attendre d\'être sur le site pour comprendre ce qui se passe.', ['avant', 'pas', 'besoin']],
  [66.81, 70.90, 'Et deviens celui sur qui l\'équipe peut compter, au lieu d\'être viré dès le premier jour.', ['compter,']],
];
let SUBW = [];
function buildSubs() { SUBW = SEGS.map(([a, b, s, hl]) => { const ws = s.split(' '); const wt = ws.map(w => w.replace(/[^\p{L}\d]/gu, '').length + 2); const tot = wt.reduce((x, y) => x + y, 0); let acc = 0; return ws.map((w, i) => { const t0 = a + (b - a) * acc / tot; acc += wt[i]; return { w, t0, hl: hl.includes(w) }; }); }); }
function drawSubs(yc) {
  for (let si = 0; si < SEGS.length; si++) {
    const [a, b] = SEGS[si]; const next = SEGS[si + 1] ? SEGS[si + 1][0] : b + .6; const tEnd = Math.min(next - .02, b + .6);
    if (T < a - .08 || T > tEnd) continue;
    const ws = SUBW[si]; ctx.save(); ctx.font = '62px Anton';
    const maxW = 860, sp = 18; const lines = [[]]; let lw = 0;
    ws.forEach(o => { const s = o.w.toUpperCase(); const w = ctx.measureText(s).width; if (lw + w > maxW && lines[lines.length - 1].length) { lines.push([]); lw = 0; } lines[lines.length - 1].push({ ...o, s, wd: w }); lw += w + sp; });
    const lh = 96; const y0 = yc - (lines.length - 1) * lh / 2;
    const kout = 1 - clamp((T - tEnd + .12) / .12);
    lines.forEach((l, li) => {
      const tw = l.reduce((x, o) => x + o.wd + sp, -sp) + 60; const kl = clamp((T - l[0].t0 + .08) / .12);
      ctx.save(); ctx.translate(540, y0 + li * lh); ctx.rotate(((li + si) % 2 ? 1 : -1) * .012); ctx.globalAlpha = kout * kl;
      ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 5; ctx.fillStyle = '#141414'; ctx.beginPath(); ctx.roundRect(-tw / 2, -44, tw * clamp(kl * 1.2), 88, 6); ctx.fill(); ctx.shadowColor = 'transparent';
      ctx.fillStyle = 'rgba(255,255,255,.05)'; ctx.fillRect(-tw / 2, -44, tw, 38);
      let x = -tw / 2 + 30; ctx.textBaseline = 'middle';
      l.forEach(o => { const kw = clamp((T - o.t0 + .04) / .1); ctx.globalAlpha = kout * kw; ctx.fillStyle = 'rgba(0,0,0,.6)'; ctx.fillText(o.s, x + 1.5, 6); ctx.fillStyle = o.hl ? '#ff8a2a' : '#f4f4f0'; ctx.fillText(o.s, x, 3 - (1 - kw) * 8); x += o.wd + sp; });
      ctx.restore();
    });
    ctx.restore();
  }
}
// horloge façon tableau de bord (coin haut gauche)
function hud(label) { if (!label) return; dymo(label, 230, 175, { size: 40, rot: -.03, bg: ORANGE, c: '#141414' }); }

// ---------- MAINS EN VUE SUBJECTIVE ----------
function povArm(side, hx, hy, rot, o = {}) { // side -1 gauche, +1 droite ; la main est en (hx, hy)
  const sx = side < 0 ? 140 : 940, sy = 2050;
  const ang = Math.atan2(hy - sy, hx - sx), nx = -Math.sin(ang), ny = Math.cos(ang);
  const w0 = 150, w1 = 70;
  const sleeve = [[sx + nx * w0, sy + ny * w0], [hx + nx * w1 - Math.cos(ang) * 60, hy + ny * w1 - Math.sin(ang) * 60], [hx - nx * w1 - Math.cos(ang) * 60, hy - ny * w1 - Math.sin(ang) * 60], [sx - nx * w0, sy - ny * w0]];
  const sl = dens(sleeve.concat([sleeve[0]]), 20);
  wash(sl, o.sleeve || ORANGE, { a: 1 }); ink(sl, { w: 4 });
  if (o.stripe !== false && (o.sleeve || ORANGE) === ORANGE) { const k = .55; const a1 = [lerp(sleeve[0][0], sleeve[1][0], k), lerp(sleeve[0][1], sleeve[1][1], k)], a2 = [lerp(sleeve[3][0], sleeve[2][0], k), lerp(sleeve[3][1], sleeve[2][1], k)]; ink(dens([a1, a2]), { w: 26, c: '#d9dde0', j: .5, passes: 1 }); }
  withT(hx, hy, 1, ang + Math.PI / 2 + (rot || 0), () => {
    const col = o.glove || SKIN;
    const palm = cr([[-62, 40], [-70, -30], [-55, -80], [55, -80], [68, -30], [60, 40]], true); wash(palm, col, { a: 1 }); ink(palm, { w: 3.5 });
    if (!o.fist) for (let i = 0; i < 4; i++) { const fx = -45 + i * 30; const f = cr([[fx - 13, -75], [fx - 13, -135 + Math.abs(i - 1.5) * 10], [fx, -148 + Math.abs(i - 1.5) * 10], [fx + 13, -135 + Math.abs(i - 1.5) * 10], [fx + 13, -75]], true); wash(f, col, { a: 1 }); ink(f, { w: 3 }); }
    const th = cr([[side * 60, 10], [side * 105, -30], [side * 118, -70], [side * 95, -75], [side * 60, -40]], true); wash(th, col, { a: 1 }); ink(th, { w: 3 });
    if (o.glove) ink(seg2(-60, 30, 60, 30), { w: 3, a: .5 });
  });
}
function badge(x, y, s, rot, o = {}) {
  withT(x, y, s, rot, () => {
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.3)'; ctx.shadowBlur = 14; ctx.fillStyle = '#fbfbf7'; ctx.beginPath(); ctx.roundRect(-150, -95, 300, 190, 16); ctx.fill(); ctx.restore();
    ctx.fillStyle = TEAL; ctx.fillRect(-150, -95, 300, 44);
    const ph = rect(-125, -35, 85, 105); wash(ph, '#c9c3b5', { a: 1 }); ink(ph, { w: 2 }); const hd = ell(-82, 0, 24, 28); wash(hd, SKIN, { a: 1 });
    ink(seg2(-20, -10, 120, -10), { w: 7, c: '#888' }); ink(seg2(-20, 25, 90, 25), { w: 6, c: '#aaa' }); ink(seg2(-20, 55, 110, 55), { w: 6, c: '#aaa' });
    ink(rrect(-150, -95, 300, 190, 16), { w: 3 });
    if (o.stamp) { const k = o.stamp; ctx.save(); ctx.rotate(-.2); ctx.scale(lerp(2.5, 1, easeIn(k)), lerp(2.5, 1, easeIn(k))); ctx.globalAlpha = k; ctx.strokeStyle = o.stampC || '#c62828'; ctx.lineWidth = 9; ctx.strokeRect(-140, -45, 280, 90); ctx.font = '74px Anton'; ctx.fillStyle = o.stampC || '#c62828'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(o.stampT || 'FIN', 0, 4); ctx.restore(); }
  });
}

// ---------- SCÈNES ----------
// A. Accroche : le badge arraché (0 – 3,1)
function SA() {
  ctx.drawImage(PAPER_DARK, 0, 0);
  const shake = T > 1.55 && T < 1.9 ? (Math.random() - .5) * 18 : 0;
  ctx.save(); ctx.translate(shake, shake * .6);
  glow(540, 1050, 600, 'rgba(255,255,255,1)', .12);
  const pull = easeIn(prog(1.0, 1.5));
  const bx = 540 + pull * 520, by = 1150 - pull * 220;
  // main d'un responsable qui reprend le badge
  if (T > .7) { ctx.save(); const k = easeOut(prog(.7, 1.0)); const hx = lerp(1300, 700, k) + pull * 520, hy = 1080 - pull * 220; ctx.translate(hx, hy); ctx.rotate(-1.4); const sl = rect(-70, 0, 140, 700); wash(sl, '#e9e9e4', { a: 1 }); ink(sl, { w: 4 }); const hd = cr([[-60, 0], [-70, -60], [-40, -110], [40, -110], [65, -60], [60, 0]], true); wash(hd, '#4a2a1a', { a: 1 }); ink(hd, { w: 3 }); ctx.restore(); }
  povArm(-1, 470 + pull * 60, 1300 - pull * 30, .25 - pull * .3, { sleeve: ORANGE });
  badge(bx, by, 1.5, -.08 + pull * .4, { stamp: prog(1.55, 1.75), stampT: 'FIN' });
  ctx.restore();
  vignette(.6);
  const fl = prog(1.55, 1.62) * (1 - prog(1.62, 1.8)); if (fl > 0) grade('#ffffff', fl * .5, 'screen');
}
// B. Contrat signé, famille fière (3,1 – 6,4)
function SB() {
  ctx.drawImage(PAPER, 0, 0);
  glow(540, 500, 800, 'rgba(255,200,120,1)', .35);
  ctx.save(); cam(540, 960, 1 + .04 * prog(3.1, 6.4));
  // la famille autour de la table (en face)
  const k = prog(4.6, 5.0);
  [[190, '#c8402a', true, .75], [420, '#2f7d9f', false, 1], [670, '#e0a020', true, .95], [900, '#7a9a3a', false, .7]].forEach(([x, sh, f, sc], i) => {
    const clap = Math.sin(T * 14 + i) * 40 * k;
    drawPerson(x, 1180, .85 * sc, { shirt: sh, dress: f, wrap: f && i === 0 ? '#c8402a' : null, sleeves: true, smile: lerp(.3, 1, k), arms: k > 0 ? [[-40 - clap * .3, -650], [40 + clap * .3, -650]] : null });
  });
  // la table
  const tb = dens([[-200, 1080], [1280, 1080], [1400, 2000], [-320, 2000], [-200, 1080]], 20); wash(tb, '#8a5a36', { a: 1 }); ink(tb, { w: 4 }); hatch(tb, { a: .12, sp: 22, ang: .05 });
  // le contrat
  const doc = dens([[300, 1250], [800, 1230], [860, 1900], [250, 1920], [300, 1250]], 18); wash(doc, '#fbfaf4', { a: 1 }); ink(doc, { w: 3 });
  txt('CONTRAT DE TRAVAIL', 560, 1330, { font: '900 40px Inter', c: '#222', rot: -.03 });
  for (let i = 0; i < 9; i++) ink(seg2(320 + i * 2, 1400 + i * 45, 790 + i * 3, 1390 + i * 45), { w: 4, c: '#bbb', salt: i });
  // signature qui s'écrit
  const sig = cr([[460, 1800], [500, 1760], [520, 1810], [560, 1750], [580, 1805], [620, 1770], [700, 1790], [760, 1760]], false, 10);
  const ks = prog(3.35, 4.3); ink(sig, { w: 5, c: '#1a3d8a', k: ks, j: .4, passes: 1 });
  // main qui signe (vue subjective)
  const tip = sig[Math.min(sig.length - 1, Math.floor(ks * (sig.length - 1)))];
  povArm(1, tip[0] + 70, tip[1] + 110, -.5, { sleeve: '#f1ede2' });
  ink(seg2(tip[0], tip[1], tip[0] + 70, tip[1] + 80), { w: 12, c: '#1d1d1d', passes: 1 });
  ctx.restore();
  // confettis de joie
  if (k > 0) { const R = mulberry(3); for (let i = 0; i < 40; i++) { const x = R() * W, y = ((R() * H + (T - 4.6) * (300 + R() * 300)) % H); ctx.save(); ctx.globalAlpha = .8 * k; ctx.fillStyle = [ORANGE, '#f5b800', TEAL, '#c8402a'][i % 4]; ctx.translate(x, y); ctx.rotate(T * 5 + i); ctx.fillRect(-8, -4, 16, 8); ctx.restore(); } }
}
// C. Lundi 6 h : tout va très vite (6,4 – 13,45)
function SC() {
  ctx.drawImage(GRID, 0, 0);
  const sub = T < 10.4 ? 0 : T < 11.2 ? 1 : T < 12.5 ? 2 : 3;
  if (sub === 0) { // dans le car, le portail du site par la fenêtre
    grade('#2c3e50', .35);
    const sky = ctx.createLinearGradient(0, 300, 0, 1300); sky.addColorStop(0, '#f3a26b'); sky.addColorStop(1, '#ffe3b3');
    ctx.save(); ctx.beginPath(); ctx.roundRect(120, 420, 840, 900, 60); ctx.clip(); ctx.fillStyle = sky; ctx.fillRect(0, 0, W, H);
    const dx = -prog(6.5, 10.4) * 600;
    ctx.save(); ctx.translate(dx, 0); for (let i = 0; i < 8; i++) { const p = rect(200 + i * 260, 900, 20, 400); wash(p, '#555', { a: 1 }); }
    drawGate(1100, 1300, .9); const R = mulberry(2); for (let i = 0; i < 6; i++) drawPerson(1500 + i * 120, 1300, .3, { helmet: true, vest: true, walk: true, phase: T * 8 + i });
    ctx.restore();
    ink(dens([[120, 1150], [960, 1150]]), { w: 3, a: .3 });
    ctx.restore();
    const fr = rrect(120, 420, 840, 900, 60); ink(fr, { w: 10, c: '#2b2f33' });
    const seat = dens([[0, 1400], [1080, 1400], [1080, 1920], [0, 1920], [0, 1400]]); wash(seat, '#3d4650', { a: 1 }); hatch(seat, { a: .2 });
    povArm(-1, 380, 1560, .2, { sleeve: '#3e6d8e' }); povArm(1, 720, 1580, -.1, { sleeve: '#3e6d8e' });
  } else if (sub === 1) { // le badge
    grade('#d8e6ea', .4); povArm(-1, 420, 1200, .3, { sleeve: ORANGE });
    const k = easeOut(prog(10.4, 10.8)); badge(lerp(900, 560, k), lerp(900, 1080, k), 1.5, -.1);
    povArm(1, 1200 - k * 450, 1000, -1.5, { sleeve: TEAL, stripe: false });
    if (T > 10.75) { ctx.save(); ctx.fillStyle = 'rgba(46,204,113,.9)'; ctx.beginPath(); ctx.arc(820, 820, 50 * bk(10.75, 10.95), 0, 7); ctx.fill(); ctx.restore(); ink(cr([[795, 820], [815, 842], [850, 795]]), { w: 9, c: '#fff', k: prog(10.8, 11), j: .4 }); }
  } else if (sub === 2) { // visite médicale : tensiomètre au bras
    grade('#e8f4f2', .4);
    povArm(-1, 520, 1150, .9, { sleeve: '#f1ede2' });
    const cuff = dens([[300, 1350], [470, 1300], [520, 1480], [350, 1530], [300, 1350]], 12); wash(cuff, '#2d5d8a', { a: 1 }); ink(cuff, { w: 3 });
    ink(cr([[480, 1400], [640, 1300], [700, 1100]]), { w: 6, c: '#333' });
    const g = ell(720, 1020, 120, 120); wash(g, '#fafafa', { a: 1 }); ink(g, { w: 5 });
    const a = -2.3 + Math.sin(prog(11.2, 12.4) * Math.PI) * 2.6; ink(seg2(720, 1020, 720 + Math.cos(a) * 95, 1020 + Math.sin(a) * 95), { w: 6, c: '#c62828' });
    for (let i = 0; i < 9; i++) { const aa = -2.4 + i * .6; ink(seg2(720 + Math.cos(aa) * 100, 1020 + Math.sin(aa) * 100, 720 + Math.cos(aa) * 112, 1020 + Math.sin(aa) * 112), { w: 3 }); }
  } else { // induction : écran de pictogrammes
    grade('#1d2730', .55);
    const sc = rrect(140, 600, 800, 560, 20); wash(sc, '#f4f7f8', { a: 1 }); ink(sc, { w: 6 });
    const ic = [['⚠', '#f5b800'], ['⛑', '#1f6f78'], ['🦺', ORANGE], ['🔒', '#c62828']];
    ic.forEach(([e, c], i) => { const k = bk(12.5 + i * .12, 12.75 + i * .12); if (k <= 0) return; const x = 260 + i * 185, y = 880; ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.fillStyle = c; ctx.beginPath(); ctx.roundRect(-75, -75, 150, 150, 20); ctx.fill(); ctx.restore(); });
    [['!', 260], ['', 445], ['', 630], ['', 815]].forEach(([s, x], i) => { if (T < 12.5 + i * .12) return; if (i === 0) txt('!', x, 915, { font: '110px Anton', c: '#141414' }); if (i === 1) drawHelmetIcon(x, 905, .6); if (i === 2) { const v = dens([[x - 45, 830], [x + 45, 830], [x + 50, 940], [x - 50, 940], [x - 45, 830]]); wash(v, '#ffd166', { a: 1 }); ink(v, { w: 3 }); } if (i === 3) { ink(ell(x, 860, 30, 34, 20, Math.PI, Math.PI * 2), { w: 9, c: '#fff' }); ctx.fillStyle = '#fff'; ctx.fillRect(x - 45, 860, 90, 70); } });
    ink(rect(520, 1160, 40, 120), { w: 4 }); ink(dens([[380, 1290], [700, 1290]]), { w: 6 });
    for (let i = 0; i < 4; i++) drawHeadSimpleAt(230 + i * 210, 1620);
  }
  // flash de transition entre les sous-plans
  [10.4, 11.2, 12.5].forEach(t0 => { const k = 1 - clamp((T - t0) / .12); if (T >= t0 && k > 0) grade('#ffffff', k * .8, 'screen'); });
  hud('LUN ' + clock(6 * 60 + prog(6.6, 13.4) * 150));
}
function clock(min) { const h = Math.floor(min / 60), m = Math.floor(min % 60); return String(h).padStart(2, '0') + ':' + String(m).padStart(2, '0'); }
function drawHeadSimpleAt(x, y) { withT(x, y, .7, 0, () => { const b = cr([[-150, 120], [-140, 300], [140, 300], [150, 120], [0, 80]], true); wash(b, ORANGE, { a: 1 }); ink(b, { w: 4 }); drawHeadSimple({ helmet: true, smile: 0 }); }); }

// D. Le chef parle, tu hoches la tête (13,45 – 22,2)
const JARG = [[14.89, 'TOOLBOX', 250, 620, -.08], [15.71, 'PERMIS DE TRAVAIL', 720, 560, .06], [16.77, 'CONSIGNATION', 330, 830, .05], [17.2, 'LOTO', 820, 800, -.05], [17.5, 'JSA', 560, 470, .03]];
function SD() {
  ctx.drawImage(GRID, 0, 0); grade('#c9d6dc', .35);
  // la tête qui hoche = la caméra qui bouge
  const nod = (T > 18.2 && T < 19.1) ? Math.sin((T - 18.2) * 14) * 26 : 0;
  ctx.save(); ctx.translate(0, nod);
  // l'équipe en arc de cercle derrière le chef
  for (let i = 0; i < 6; i++) { const x = 120 + i * 168; drawPerson(x, 1520, .42, { helmet: true, vest: true, shirt: '#38506a', pants: '#2c3440', smile: 0 }); }
  // le chef (buste, casque blanc) qui parle
  const talk = T < 18.2 ? Math.abs(Math.sin(T * 13)) : 0;
  drawBust(540, 1270, .95, { helmet: '#f4f1e8', smile: -.1 + talk * .2, look: [0, .1], shirt: '#e8b10f', worry: 0 });
  // engin à l'arrière-plan
  ctx.restore();
  // bulles de jargon
  const scr = prog(19.4, 20.3);
  JARG.forEach(([t0, s, x, y, r], i) => {
    const k = bk(t0 - .05, t0 + .2); if (k <= 0) return;
    ctx.save(); ctx.translate(x, y + nod * .5); ctx.rotate(r); ctx.scale(k, k);
    let str = s; if (scr > 0) { const R = mulberry(Math.floor(T * 12) + i); str = s.split('').map(ch => (R() < scr * .8 && ch !== ' ') ? '#?!%&@'[Math.floor(R() * 6)] : ch).join(''); }
    ctx.filter = scr > .4 ? `blur(${(scr - .4) * 5}px)` : 'none';
    ctx.font = '58px Anton'; const w = ctx.measureText(str).width + 60;
    ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.roundRect(-w / 2, -50, w, 100, 50); ctx.fill(); ctx.beginPath(); ctx.moveTo(-20, 45); ctx.lineTo(0, 85); ctx.lineTo(20, 45); ctx.fill();
    ctx.filter = 'none'; ink(rrect(-w / 2, -50, w, 100, 50), { w: 3 });
    ctx.fillStyle = '#141414'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(str, 0, 4);
    ctx.restore();
  });
  // jauge "je comprends"
  const lvl = 1 - .85 * prog(15.0, 20.4);
  gauge(lvl, 'JE COMPRENDS');
  // la main qui se lève… puis redescend
  const hand = Math.sin(prog(20.8, 21.9) * Math.PI);
  povArm(1, 860, lerp(2100, 1350, hand), -.2, { glove: '#d8b968' });
  hud('LUN ' + clock(6 * 60 + 150 + prog(13.4, 22) * 20));
}
function gauge(lvl, label) {
  ctx.save(); ctx.translate(980, 760);
  ctx.fillStyle = 'rgba(20,20,20,.85)'; ctx.beginPath(); ctx.roundRect(-34, -300, 68, 600, 34); ctx.fill();
  const c = lvl > .6 ? '#2ecc71' : lvl > .3 ? '#f5b800' : '#e74c3c';
  ctx.fillStyle = c; ctx.beginPath(); ctx.roundRect(-22, 288 - 576 * lvl, 44, 576 * lvl, 22); ctx.fill();
  ctx.rotate(-Math.PI / 2); ctx.font = '34px Anton'; ctx.fillStyle = '#f4f4f0'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(label, 0, -70);
  ctx.restore();
}

// E. Ce qui se joue (22,2 – 33,4)
function SE() {
  ctx.drawImage(GRID, 0, 0);
  const frz = prog(22.38, 22.7);
  grade('#9aa6ad', .35 + .2 * frz);
  // la main hésite devant un panneau de commande
  ctx.save(); cam(540, 1000, 1 + .08 * prog(22.4, 28));
  const pn = rrect(170, 560, 740, 760, 24); wash(pn, '#6d7a82', { a: 1 }); ink(pn, { w: 5 }); hatch(pn, { a: .15 });
  [[340, 760, '#2ecc71'], [540, 760, '#f5b800'], [740, 760, '#e74c3c']].forEach(([x, y, c]) => { const b = ell(x, y, 60, 60); wash(b, c, { a: 1 }); ink(b, { w: 4 }); glow(x, y, 80, c, .3); });
  const lev = rrect(470, 900, 140, 300, 30); wash(lev, '#2b2f33', { a: 1 }); ink(lev, { w: 4 }); const kn = ell(540, 930, 60, 60); wash(kn, '#c62828', { a: 1 }); ink(kn, { w: 4 });
  const reach = Math.sin(prog(23.9, 27.3) * Math.PI * 3) * .5 + .5;
  povArm(1, lerp(800, 600, reach), lerp(1500, 1050, reach), -.3, { glove: '#d8b968' });
  ctx.restore();
  // tous les regards se tournent vers toi
  const ke = prog(26.0, 27.3);
  for (let i = 0; i < 10; i++) { const k = clamp((ke * 10 - i)); if (k <= 0) continue; const a = i / 10 * Math.PI * 2 + .3; const x = 540 + Math.cos(a) * 430, y = 1000 + Math.sin(a) * 720; ctx.save(); ctx.globalAlpha = k; ctx.translate(x, y); const e = cr([[-60, 0], [0, -34], [60, 0], [0, 34]], true); wash(e, '#fff', { a: 1 }); ink(e, { w: 4, c: '#c62828' }); const dx = (540 - x) / 30, dy = (1000 - y) / 30; ctx.fillStyle = '#141414'; ctx.beginPath(); ctx.arc(clamp(dx, -20, 20), clamp(dy, -12, 12), 17, 0, 7); ctx.fill(); ctx.restore(); }
  // "pas seulement ta place… quelque chose de bien plus cher"
  const kc = prog(28.4, 29.5), kf = prog(31.25, 32.4);
  if (kc > 0) {
    grade('#3a2a2a', .55 * kc);
    ctx.save(); ctx.globalAlpha = kc; badge(540, 900, 1.6, -.05, { stamp: prog(29.8, 30.1), stampT: 'PLACE' }); ctx.restore();
    if (kf > 0) {
      ctx.save(); ctx.globalAlpha = kf; ctx.translate(540, 1300 - (1 - kf) * 60); ctx.rotate(.04);
      ctx.fillStyle = '#fbfaf4'; ctx.shadowColor = 'rgba(0,0,0,.4)'; ctx.shadowBlur = 20; ctx.fillRect(-260, -190, 520, 380); ctx.shadowColor = 'transparent';
      ctx.save(); ctx.beginPath(); ctx.rect(-235, -165, 470, 300); ctx.clip(); ctx.fillStyle = '#e8d2a6'; ctx.fillRect(-235, -165, 470, 300);
      [[-150, '#c8402a', true], [-50, '#2f7d9f', false], [50, ORANGE, false], [150, '#e0a020', true]].forEach(([x, c, f]) => drawPerson(x, 130, .26, { shirt: c, dress: f, sleeves: true, smile: 1 }));
      ctx.restore();
      ctx.restore();
      ctx.save(); ctx.globalCompositeOperation = 'saturation'; ctx.globalAlpha = prog(32.2, 33.2) * .9; ctx.fillStyle = '#888'; ctx.fillRect(0, 0, W, H); ctx.restore();
    }
  }
  vignette(.35 + .3 * kc);
}
// F. Le premier mois, on t'observe (33,4 – 42,45)
function SF() {
  ctx.drawImage(GRID, 0, 0); grade('#b9c3c8', .3);
  // calendrier de 30 jours qui se coche
  const k0 = prog(33.6, 35.3);
  ctx.save(); ctx.translate(540, 820);
  ctx.fillStyle = '#fbfaf4'; ctx.shadowColor = 'rgba(0,0,0,.25)'; ctx.shadowBlur = 20; ctx.fillRect(-400, -330, 800, 640); ctx.shadowColor = 'transparent';
  ctx.fillStyle = TEAL; ctx.fillRect(-400, -330, 800, 90); txt('MOIS 1', 0, -268, { font: '60px Anton', c: '#fff' });
  for (let d = 0; d < 30; d++) { const cx = -340 + (d % 7) * 113, cy = -180 + Math.floor(d / 7) * 105; ink(rect(cx - 50, cy - 45, 100, 90), { w: 2, a: .5, salt: d }); txt(String(d + 1), cx - 22, cy - 12, { font: '700 30px Inter', c: '#555' }); if (d < 30 * k0) { ink(seg2(cx - 35, cy - 30, cx + 35, cy + 35), { w: 5, c: '#c62828', j: 1, salt: d }); ink(seg2(cx + 35, cy - 30, cx - 35, cy + 35), { w: 5, c: '#c62828', j: 1, salt: d + 50 }); } }
  ctx.restore();
  // les superviseurs qui observent, planchette en main
  const ko = prog(34.3, 35.0);
  [[150, 1650, .5], [930, 1650, .5]].forEach(([x, y, s], i) => { ctx.save(); ctx.globalAlpha = ko; drawPerson(x, y, s, { helmet: true, shirt: '#ffffff', pants: '#2c3440', vest: false, smile: 0, arms: [[-60, -560], [60, -560]] }); const cl = rect(x - 45, y - 560 * s - 80, 90, 110); wash(cl, '#a07a50', { a: 1 }); ink(cl, { w: 3 }); ctx.restore(); });
  // les deux questions en cases à cocher
  [[37.44, 'CONFIANCE ?', 1260], [39.18, 'CAPABLE ?', 1400]].forEach(([t0, s, y]) => { const k = bk(t0, t0 + .25); if (k <= 0) return; ctx.save(); ctx.translate(540, y); ctx.scale(k, k); ink(rect(-260, -40, 80, 80), { w: 5 }); dymo(s, 70, 0, { size: 60 }); ctx.restore(); });
  // les attentes qui s'empilent comme des poids
  const W8 = ['RÈGLES', 'HORAIRES', 'ANGLAIS', 'SÉCURITÉ', 'RENDEMENT'];
  W8.forEach((s, i) => { const t0 = 40.6 + i * .3; const k = easeIn(prog(t0, t0 + .2)); if (k <= 0) return; const y = lerp(-100, 1800 - i * 90, k); ctx.save(); ctx.translate(540 + (i % 2 ? 20 : -15), y); ctx.rotate((i % 2 ? 1 : -1) * .03); ctx.fillStyle = '#2b2f33'; ctx.beginPath(); ctx.roundRect(-230, -40, 460, 80, 10); ctx.fill(); txt(s, 0, 22, { font: '56px Anton', c: '#f4f4f0' }); ctx.restore(); });
  if (T > 41) vignette(.3 + .4 * prog(41, 42.4));
}
// G. La solution : le guide (42,45 – 60,2)
const GPAGES = [[47.45, 'p233', 'L\'ARRIVÉE'], [48.70, 'p235', 'LES RÈGLES D\'OR'], [50.05, 'p236', 'À QUI DEMANDER'], [51.42, 'p236', 'LE DROIT DE DIRE « JE NE SAIS PAS »'], [53.20, 'k1_14', 'LEXIQUE FRANÇAIS-ANGLAIS']];
function SG() {
  ctx.drawImage(GRID, 0, 0);
  const night = T > 55.9;
  glow(540, 900, 800, 'rgba(255,210,140,1)', .3);
  // impact : le livre arrive
  const kb = bk(42.6, 43.0);
  const stage = prog(46.9, 47.4);
  if (!night) {
    if (kb > 0 && stage < 1) { ctx.save(); ctx.globalAlpha = 1 - stage; ctx.translate(540, 1000); ctx.scale(kb, kb); ctx.rotate(-.03); taped(IMG.p1c, 0, 0, 600, 0, { notape: true }); ctx.restore(); povArm(-1, 310, 1500, .25, { glove: '#d8b968' }); povArm(1, 770, 1500, -.25, { glove: '#d8b968' }); }
    // les pages, une par une, avec leur étiquette
    GPAGES.forEach(([t0, im, lab], i) => {
      const k = bk(t0 - .1, t0 + .25); if (k <= 0) return; const out = T > (GPAGES[i + 1] ? GPAGES[i + 1][0] - .1 : 56) ? prog(GPAGES[i + 1] ? GPAGES[i + 1][0] - .1 : 56, (GPAGES[i + 1] ? GPAGES[i + 1][0] : 56.2) + .1) : 0;
      if (out >= 1) return;
      ctx.save(); ctx.translate(540 - out * 900, 1080 + (1 - k) * 800); ctx.rotate([-.03, .03, -.02, .02, -.03][i]);
      taped(IMG[im], 0, 0, 640, 0); ctx.restore();
      dymo(lab, 540 - out * 900, 400, { size: 50, bg: ORANGE, c: '#141414', rot: -.02 });
    });
    // la jauge remonte
    if (T > 47.3) gauge(.15 + .85 * prog(47.4, 55.6), 'JE COMPRENDS');
  } else { // dimanche soir, à la maison, on lit avant d'y aller
    grade('#1b2a3a', .6); glow(540, 1150, 520, 'rgba(160,200,255,1)', .35);
    drawPhone(540, 1150, 1.25, -.05, () => { ctx.drawImage(IMG.p233, -152, -318, 304, 541); ctx.fillStyle = '#fff'; ctx.fillRect(-152, 223, 304, 95); });
    povArm(-1, 360, 1600, .35, { sleeve: '#3e6d8e' }); povArm(1, 720, 1620, -.35, { sleeve: '#3e6d8e' });
    hud('DIM ' + clock(21 * 60 + prog(56, 60) * 20));
    dymo('AVANT LE PREMIER JOUR', 540, 640, { size: 54, bg: TEAL });
  }
}
// H. L'offre (60,2 – 65,6) et I. l'appel à l'action (65,6 – fin)
function SH() {
  ctx.drawImage(GRID, 0, 0); grade('#f3e9d6', .25);
  const up = ease(prog(65.5, 65.95));
  const kb = bk(60.25, 60.6);
  ctx.save(); ctx.translate(lerp(390, 540, up), lerp(830, 600, up)); ctx.scale(kb * lerp(1, .8, up), kb * lerp(1, .8, up)); taped(IMG.p1c, 0, 0, 470, -.03, { notape: false }); ctx.restore();
  const k1 = bk(60.9, 61.3); if (k1 > 0 && up < 1) { ctx.save(); ctx.translate(800, 940); ctx.scale(k1, k1); taped(IMG.kit1, 0, 0, 330, .05, { a: 1 - up }); ctx.restore(); dymo('LE CARNET DU NOUVEAU', 800, 1290, { size: 40, bg: ORANGE, c: '#141414', a: k1 * (1 - up) }); }
  const fk = 1 - prog(63.35, 63.6);
  ['kit2', 'kit3', 'kit4'].forEach((k, i) => { const kk = bk(62.2 + i * .25, 62.5 + i * .25); if (kk <= 0 || fk <= 0) return; ctx.save(); ctx.translate(270 + i * 270, 1460); ctx.scale(kk, kk); taped(IMG[k], 0, 0, 175, [-.05, .02, .06][i], { notape: true, a: fk }); ctx.restore(); });
  if (T > 62.2 && fk > 0) dymo('+ 3 AUTRES KITS', 540, 1680, { size: 46, a: prog(62.2, 62.5) * fk });
  const kp = prog(63.6, 63.85);
  if (kp > 0) { const sc = lerp(2.4, 1, easeIn(kp)) * lerp(1, .9, up); ctx.save(); ctx.translate(540, lerp(1470, 1170, up)); ctx.scale(sc, sc); ctx.rotate(-.04); ctx.globalAlpha = kp; ctx.fillStyle = '#141414'; ctx.beginPath(); ctx.roundRect(-330, -85, 660, 170, 12); ctx.fill(); ctx.strokeStyle = ORANGE; ctx.lineWidth = 6; ctx.setLineDash([16, 10]); ctx.strokeRect(-310, -66, 620, 132); ctx.setLineDash([]); txt('4 900 FCFA', 0, 42, { font: '118px Anton', c: '#ff8a2a' }); ctx.restore(); if (up < .5) dymo('SEULEMENT', 540, 1335, { size: 44, a: kp * (1 - up * 2) }); }
  // bouton
  const kc = bk(65.6, 65.95);
  if (kc > 0) {
    const pulse = 1 + Math.sin((T - 66) * 7) * .035 * (T > 66 ? 1 : 0);
    ctx.save(); ctx.translate(540, 1420); ctx.scale(kc * pulse, kc * pulse);
    ctx.shadowColor = 'rgba(0,0,0,.4)'; ctx.shadowBlur = 24; ctx.fillStyle = '#25a35a'; ctx.beginPath(); ctx.roundRect(-440, -78, 880, 156, 78); ctx.fill(); ctx.shadowColor = 'transparent';
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(-350, 0, 42, 0, 7); ctx.fill(); ctx.beginPath(); ctx.moveTo(-384, 22); ctx.lineTo(-398, 52); ctx.lineTo(-360, 38); ctx.fill(); ctx.fillStyle = '#25a35a'; ctx.beginPath(); ctx.arc(-350, 0, 29, 0, 7); ctx.fill(); ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(-350, 0, 13, 0, 7); ctx.fill();
    txt('COMMANDE MAINTENANT', 50, 27, { font: '70px Anton', c: '#fff' }); ctx.restore();
    txt('Écris-nous sur WhatsApp', 540, 1565, { font: '700 48px Kalam', c: '#141414', a: prog(66, 66.4) });
  }
  // la jauge pleine + le badge validé
  const kv = prog(68.9, 69.3);
  if (kv > 0) { ctx.save(); ctx.translate(890, 1740); ctx.scale(.55, .55); badge(0, 0, 1, -.08, { stamp: kv, stampT: 'VALIDÉ', stampC: '#1e8e4e' }); ctx.restore(); }
  txt("Cas fictif · Guide d'information. Ne remplace pas la formation de ton site.", 540, H - 60, { font: '700 26px Inter', c: 'rgba(20,20,20,.65)' });
}

// ---------- RENDU ----------
const SCENES = [[0, 3.1, SA], [3.1, 6.4, SB], [6.4, 13.45, SC], [13.45, 22.2, SD], [22.2, 33.4, SE], [33.4, 42.45, SF], [42.45, 60.2, SG], [60.2, 99, SH]];
function render(t) {
  T = t; BO = Math.floor(t * 10);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.filter = 'none'; ctx.globalCompositeOperation = 'source-over';
  const sc = SCENES.find(s => t >= s[0] && t < s[1]); sc[2]();
  // coupe "obturateur" entre les scènes : deux volets noirs qui claquent
  SCENES.forEach(([t0]) => { if (!t0) return; const d = t - t0; if (d > -.1 && d < .12) { const k = d < 0 ? (d + .1) / .1 : 1 - d / .12; ctx.save(); ctx.fillStyle = '#141414'; ctx.fillRect(0, 0, W, H * k / 2); ctx.fillRect(0, H - H * k / 2, W, H * k / 2); ctx.restore(); } });
  drawSubs(330);
  if (t < 60.2) { ctx.save(); txt('Cas fictif', 975, 140, { font: '700 30px Kalam', c: t < 3.1 ? 'rgba(240,240,240,.7)' : 'rgba(40,40,40,.7)', rot: .04 }); ctx.restore(); }
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .05; ctx.translate((BO * 37) % 256, (BO * 53) % 256); ctx.fillStyle = GRAIN_PAT; ctx.fillRect(-256, -256, W + 512, H + 512); ctx.restore();
}
function vignette(a) { ctx.save(); const v = ctx.createRadialGradient(W / 2, H / 2, H * .2, W / 2, H / 2, H * .7); v.addColorStop(0, 'rgba(15,12,10,0)'); v.addColorStop(1, `rgba(15,12,10,${a})`); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H); ctx.restore(); }
