// ===== Vidéo 1 « Le rêve de Moussa » — scènes synchronisées sur la voix off =====
const DUR = 48.5;
const bk = (a, b) => { const p = prog(a, b); return p <= 0 ? 0 : back(p); };
async function init() {
  for (const f of ['700 40px Kalam', '40px Anton', '40px Marker', '900 40px Inter', '700 40px Inter', '700 40px Caveat']) await document.fonts.load(f);
  makePaper(); await loadImages(['C01', 'p1', 'p1c', 'p87', 'p351', 'p220', 'k4_7', 'k4_10', 'kit1', 'kit2', 'kit3', 'kit4']);
  buildSubs(); return true;
}

// ---------- SOUS-TITRES (temps mesurés sur la voix) ----------
// [début, fin, texte, mots surlignés, afficher la bande ?]
const SEGS = [
  [0.05, 2.07, 'Tu rêves de travailler dans une société minière ?', ['société', 'minière'], 1],
  [2.48, 4.83, 'Être bien payé, avoir une belle voiture,', ['payé,', 'belle', 'voiture,'], 1],
  [4.95, 6.06, 'une grande maison,', ['grande', 'maison,'], 1],
  [6.20, 7.65, 'ta maman qui ne manque plus de rien', ['maman'], 1],
  [7.73, 8.70, 'et ta famille à l\'abri.', ['famille'], 1],
  [9.13, 9.66, 'Mais…', [], 0],
  [9.93, 10.68, 'Par où commencer ?', [], 0],
  [11.13, 12.03, 'Quel métier tu vises ?', [], 0],
  [12.38, 13.31, 'Quels papiers il te faut ?', [], 0],
  [13.76, 14.75, 'Tu déposes des dossiers.', ['dossiers.'], 1],
  [15.15, 16.21, 'Personne ne te rappelle.', ['Personne'], 1],
  [16.65, 17.49, 'Tu lis les offres…', ['offres…'], 1],
  [17.86, 20.09, 'et tu ne comprends même pas de quel poste on parle.', ['comprends'], 1],
  [20.50, 22.31, 'Et pendant ce temps, les années passent.', ['années', 'passent.'], 1],
  [22.67, 23.43, 'D\'autres entrent.', ['entrent.'], 1],
  [23.83, 25.17, 'Toi, tu attends toujours.', ['Toi,', 'toujours.'], 1],
  [25.68, 27.11, 'Et le rêve reste un rêve.', ['un', 'rêve.'], 1],
  [27.67, 28.90, 'Ce n\'est pas que tu n\'es pas capable.', ['capable.'], 1],
  [29.20, 31.14, 'C\'est que personne ne t\'a montré le chemin.', ['le', 'chemin.'], 1],
  [31.56, 32.82, 'Ce guide te le montre :', ['guide'], 1],
];
let SUBW = [];
function buildSubs() {
  SUBW = SEGS.map(([a, b, s, hl]) => {
    const ws = s.split(' '); const wt = ws.map(w => w.replace(/[^\p{L}\d]/gu, '').length + 2); const tot = wt.reduce((x, y) => x + y, 0);
    let acc = 0; return ws.map((w, i) => { const t0 = a + (b - a) * acc / tot; acc += wt[i]; return { w, t0, hl: hl.includes(w) }; });
  });
}
function drawSubs(yc = 330) {
  for (let si = 0; si < SEGS.length; si++) {
    const [a, b, , , show] = SEGS[si]; if (!show) continue;
    const next = SEGS[si + 1] ? SEGS[si + 1][0] : b + .6;
    const tEnd = Math.min(next - .02, b + .7);
    if (T < a - .12 || T > tEnd) continue;
    const ws = SUBW[si];
    ctx.save(); ctx.font = '700 66px Kalam';
    const maxW = 900, sp = ctx.measureText(' ').width; const lines = [[]]; let lw = 0;
    ws.forEach(o => { const w = ctx.measureText(o.w).width; if (lw + w > maxW && lines[lines.length - 1].length) { lines.push([]); lw = 0; } lines[lines.length - 1].push({ ...o, wd: w }); lw += w + sp; });
    const lh = 84, hgt = lines.length * lh + 40;
    const kin = easeOut((T - a + .12) / .2), kout = 1 - clamp((T - tEnd + .15) / .15);
    const wMax = Math.max(...lines.map(l => l.reduce((x, o) => x + o.wd + sp, -sp)));
    ctx.translate(540, yc + (1 - kin) * 30); ctx.rotate((si % 2 ? 1 : -1) * .012);
    tornStrip(0, 0, wMax + 90, hgt, 0, '#f8f2e2', kin * kout, si + 3);
    ctx.globalAlpha = kout;
    lines.forEach((l, li) => {
      let x = -l.reduce((x, o) => x + o.wd + sp, -sp) / 2; const y = -hgt / 2 + 20 + lh * (li + .5) + 22;
      l.forEach(o => {
        const kw = clamp((T - o.t0 + .05) / .14);
        if (o.hl) marker(x, y - 18, x + o.wd, { k: clamp((T - o.t0) / .3), h: 30 });
        ctx.globalAlpha = kout * kw; ctx.fillStyle = '#231d18'; ctx.textAlign = 'left';
        ctx.fillText(o.w, x, y + (1 - kw) * 10);
        x += o.wd + sp;
      });
    });
    ctx.restore();
  }
}

// ---------- DÉCOR COMMUN : la cour de la concession ----------
function courtyard(mode) { // mode: 'dusk' | 'day' | 'night' | valeur 0..1 pour le cycle
  const sky = ctx.createLinearGradient(0, 0, 0, 1000);
  if (mode === 'dusk') { sky.addColorStop(0, '#5d4a7a'); sky.addColorStop(.45, '#d9785a'); sky.addColorStop(1, '#f2c27d'); }
  else { const c = mode; const day = .5 - .5 * Math.cos(c * Math.PI * 2); const mix = (a, b) => a.map((v, i) => Math.round(lerp(v, b[i], day))); const s1 = mix([38, 40, 70], [150, 190, 215]), s2 = mix([70, 60, 90], [230, 215, 180]); sky.addColorStop(0, `rgb(${s1})`); sky.addColorStop(1, `rgb(${s2})`); }
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .85; ctx.fillStyle = sky; ctx.fillRect(-400, -300, 1900, 1300); ctx.restore();
  // mur en parpaings
  const wall = rect(-300, 640, 1700, 520); wash(wall, '#cdbfa6', { a: .95 }); hatch(wall, { a: .12, sp: 14 });
  for (let r = 0; r < 6; r++) for (let c = 0; c < 14; c++) ink(rect(-300 + c * 130 + (r % 2) * 65, 660 + r * 85, 130, 85), { w: 1.4, a: .28, salt: r * 20 + c });
  ink(dens([[-300, 640], [1400, 640]]), { w: 4 });
  // porte métallique bleue
  const door = rect(60, 700, 230, 460); wash(door, '#3f6f8a', { a: .95 }); ink(door, { w: 3.5 }); for (let i = 1; i < 4; i++) ink(seg2(60, 700 + i * 115, 290, 700 + i * 115), { w: 2, a: .5 });
  // ampoule au mur
  ink(seg2(820, 640, 820, 700), { w: 2 }); const bulb = ell(820, 720, 16, 22); wash(bulb, '#fff0b8', { a: 1 }); ink(bulb, { w: 2.4 });
  // manguier
  const trunk = cr([[930, 1170], [950, 860], [920, 700], [990, 690], [1000, 860], [1010, 1170]], true); wash(trunk, '#5a4030', { a: .95 }); ink(trunk, { w: 3 });
  const R = mulberry(9); for (let i = 0; i < 26; i++) { const x = 820 + R() * 300, y = 330 + R() * 420, r = 60 + R() * 70; const l = ell(x, y, r, r * .8, 20); wash(l, i % 3 ? '#2f4a2c' : '#3d5c34', { a: .92 }); ink(l, { w: 2, a: .5, salt: i }); }
  // sol en terre
  const ground = rect(-300, 1160, 1700, 900); wash(ground, '#b5764c', { a: .9 }); hatch(ground, { a: .1, sp: 18, ang: .1 });
  for (let i = 0; i < 30; i++) { const s = ell(R() * 1080, 1220 + R() * 700, 6 + R() * 10, 4 + R() * 6, 10); wash(s, '#8a5a3a', { a: .7 }); }
}

// ---------- SCÈNE 1 : le rêve commence (0 – 2,45) ----------
function S1() {
  ctx.drawImage(PAPER, 0, 0);
  ctx.save();
  const zIn = easeIn(prog(1.95, 2.45));
  cam(lerp(540, 330, zIn), lerp(1000, 470, zIn), lerp(1 + T * .03, 4.2, zIn));
  courtyard('dusk');
  glow(820, 730, 260, 'rgba(255,214,140,1)', .55);
  ctx.save(); ctx.globalAlpha = .35; ctx.fillStyle = '#2a160c'; ctx.beginPath(); ctx.ellipse(560, 1600, 220, 40, 0, 0, 7); ctx.fill(); ctx.restore();
  const blink = (T > 1.2 && T < 1.32) ? 1 : 0;
  drawSeated(560, 1030, .4, { smile: .45 + .3 * prog(.3, 1.4), look: [-.6, -.7], tilt: -.06, blink });
  // bulles de pensée
  [[480, 900, 16, .45], [430, 820, 26, .7], [390, 720, 36, .95]].forEach(([x, y, r, t0], i) => { const k = bk(t0, t0 + .25); if (k > 0) { const b = ell(x, y, r * k, r * k); wash(b, '#fbf3dc', { a: .95 }); ink(b, { w: 3, salt: i }); } });
  const kb = bk(1.05, 1.45);
  if (kb > 0) {
    ctx.save(); ctx.translate(330, 470); ctx.scale(kb, kb);
    const cloud = []; for (let i = 0; i <= 64; i++) { const a = i / 64 * Math.PI * 2; const r = 235 + Math.sin(a * 7) * 22; cloud.push([Math.cos(a) * r * 1.1, Math.sin(a) * r * .8]); }
    wash(cloud, '#fbf0cf', { a: .97 }); ink(cloud, { w: 3.5 });
    glow(0, 0, 230, 'rgba(255,205,110,1)', .5);
    OINK = '#8a5a12'; drawHouse(-40, 120, .28, prog(1.3, 2.0)); drawCar(120, 150, .22, prog(1.5, 2.1)); OINK = null;
    drawHelmetIcon(-150, -40, .55);
    ctx.restore();
  }
  ctx.restore();
  // ouverture en iris doré vers le rêve
  const ir = prog(2.15, 2.45);
  if (ir > 0) { ctx.save(); ctx.globalAlpha = ir; ctx.fillStyle = '#f6e2ae'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
}

// ---------- SCÈNE 2 : le rêve en or (2,45 – 8,95) ----------
function S2() {
  ctx.drawImage(PAPER, 0, 0);
  // caméra par étapes, synchronisée sur les mots
  const keys = [[2.45, 330, 1300, 2.0], [3.55, 330, 1300, 2.0], [4.0, 720, 1170, 1.45], [4.95, 720, 1170, 1.45], [5.35, 540, 900, .92], [6.1, 540, 930, .95], [6.5, 640, 1560, 1.22], [7.65, 640, 1560, 1.22], [8.0, 540, 1180, .86], [9, 540, 1160, .84]];
  let c = keys[keys.length - 1]; for (let i = 0; i < keys.length - 1; i++) if (T >= keys[i][0] && T < keys[i + 1][0]) { const k = ease((T - keys[i][0]) / (keys[i + 1][0] - keys[i][0])); c = [0, lerp(keys[i][1], keys[i + 1][1], k), lerp(keys[i][2], keys[i + 1][2], k), lerp(keys[i][3], keys[i + 1][3], k)]; }
  ctx.save(); cam(c[1], c[2], c[3]);
  glow(540, 900, 900, 'rgba(255,200,90,1)', .35);
  OINK = '#7a4c0e';
  drawHouse(540, 1120, .92, prog(4.95, 5.95));
  if (T > 5.9) { [-300, -150, 150, 300].forEach(wx => glow(540 + wx * .92, 1120 - 490 * .92, 60, 'rgba(255,220,130,1)', .45 * prog(5.9, 6.4))); }
  drawCar(730, 1260, .5, prog(3.55, 4.75));
  // sol doré
  ink(dens([[-200, 1265], [1300, 1265]]), { w: 3, k: prog(3.6, 4.4), c: '#7a4c0e' });
  // Moussa, chemise blanche, téléphone en main
  const kM = prog(2.45, 2.9);
  if (kM > 0) {
    ctx.save(); ctx.globalAlpha = kM;
    drawPerson(330, 1800, .52, { shirt: '#f4efe4', pants: '#2c3440', sleeves: true, smile: 1, arms: [[-100, -470], [40, -690]], tilt: -.05 });
    drawPhone(352, 1800 - 690 * .52 - 22, .09, -.2, () => { ctx.fillStyle = '#d8efe0'; ctx.fillRect(-152, -318, 304, 636); });
    ctx.restore();
  }
  // carte "Salaire reçu"
  const kS = bk(2.85, 3.25) * (1 - prog(3.7, 4.0));
  if (kS > 0) {
    ctx.save(); ctx.translate(330, 1095); ctx.scale(kS, kS); ctx.rotate(-.04);
    ctx.shadowColor = 'rgba(120,80,10,.35)'; ctx.shadowBlur = 20; ctx.fillStyle = '#fffaf0'; ctx.beginPath(); ctx.roundRect(-200, -55, 400, 110, 26); ctx.fill(); ctx.shadowColor = 'transparent';
    ink(rrect(-200, -55, 400, 110, 26), { w: 3, c: '#7a4c0e' });
    ctx.fillStyle = '#2f7d4f'; ctx.beginPath(); ctx.arc(-140, 0, 30, 0, 7); ctx.fill();
    ink(cr([[-154, 0], [-142, 13], [-122, -12]]), { w: 6, c: '#fff', j: .5 });
    txt('Salaire reçu', 30, 16, { font: '700 50px Kalam', c: '#3a2a10' });
    ctx.restore();
  }
  // maman + provisions
  const kMa = prog(6.15, 6.7);
  if (kMa > 0) {
    ctx.save(); ctx.globalAlpha = kMa;
    drawPerson(760, 1800, .5, { wrap: '#c8402a', dress: true, shirt: '#2f7d9f', pattern: '#f0c040', sleeves: true, smile: 1, arms: [[-120, -560], [110, -600]] });
    ctx.restore();
    const kp = i => bk(6.6 + i * .25, 6.9 + i * .25);
    [[560, 'RIZ', 0], [640, 'HUILE', 1]].forEach(([x, l, i]) => { const k = kp(i); if (k > 0) { ctx.save(); ctx.translate(x, 1800); ctx.scale(k, k); drawSack(0, 0, .8, l); ctx.restore(); } });
    const kb2 = kp(2); if (kb2 > 0) { ctx.save(); ctx.translate(930, 1800); ctx.scale(kb2, kb2); drawBasket(0, 0, .8); ctx.restore(); }
  }
  // famille à l'abri : frères et sœurs + arche dorée
  const kF = prog(7.7, 8.1);
  if (kF > 0) {
    ctx.save(); ctx.globalAlpha = kF;
    drawPerson(470, 1800, .3, { shirt: '#e0a020', pants: '#3b4a63', smile: 1, arms: [[-90, -470], [140, -650]] });
    drawPerson(1010, 1800, .32, { shirt: '#7a9a3a', dress: true, smile: 1, wrap: null });
    ctx.restore();
    const arch = []; for (let i = 0; i <= 40; i++) { const a = Math.PI + i / 40 * Math.PI; arch.push([620 + Math.cos(a) * 560, 1790 + Math.sin(a) * 520]); }
    ink(arch, { w: 9, c: '#d79a1e', k: prog(7.8, 8.5), j: 1 });
    glow(640, 1500, 520, 'rgba(255,210,110,1)', .4 * prog(7.9, 8.6));
  }
  ctx.restore();
  OINK = null;
  // voile doré de rêve
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .28; ctx.fillStyle = '#f3c26a'; ctx.fillRect(0, 0, W, H); ctx.restore();
  sparkles(40, 1);
  // début : l'iris s'ouvre
  const ir = 1 - prog(2.45, 2.75); if (ir > 0) { ctx.save(); ctx.globalAlpha = ir; ctx.fillStyle = '#f6e2ae'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  // fin : le rêve coule (encre grise qui dégouline)
  drips(prog(8.72, 9.12), '#3b3631');
}
function sparkles(n, a) { const R = mulberry(77); for (let i = 0; i < n; i++) { const x = R() * W, y0 = R() * H, sp = 30 + R() * 50; const y = (y0 - T * sp) % H; const yy = y < 0 ? y + H : y; const tw = .5 + .5 * Math.sin(T * 5 + i); glow(x, yy, 10 + R() * 14, 'rgba(255,230,160,1)', .6 * tw * a); } }
function drips(k, col) {
  if (k <= 0) return; const R = mulberry(5); ctx.save(); ctx.fillStyle = col;
  for (let i = 0; i < 28; i++) { const x = i * 40 + R() * 20 - 10, w = 30 + R() * 40, sp = .6 + R() * .8; const L = H * 1.3 * easeIn(clamp(k * sp * 1.4)); ctx.beginPath(); ctx.roundRect(x - w / 2, -40, w, L, w / 2); ctx.fill(); }
  if (k > .55) { ctx.globalAlpha = clamp((k - .55) / .45); ctx.fillRect(0, 0, W, H); }
  ctx.restore();
}

// ---------- SCÈNE 3 : le doute (8,95 – 13,55) ----------
function S3() {
  ctx.drawImage(PAPER, 0, 0);
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .35; ctx.fillStyle = '#9aa3ad'; ctx.fillRect(0, 0, W, H); ctx.restore();
  ctx.save(); cam(540, 1000, 1 + .05 * prog(9, 13.5));
  // gribouillis d'angoisse autour de la tête
  const kx = prog(9.4, 13.3); const R = mulberry(12);
  for (let s = 0; s < 3; s++) { let x = 540, y = 760; const p = [[x, y]]; for (let i = 0; i < 90; i++) { const a = R() * 7, r = 60 + R() * 260; p.push([540 + Math.cos(a) * r * 1.2, 760 + Math.sin(a) * r * .9]); } ink(cr(p, false, 4), { w: 1.6, a: .22, k: kx * .8, salt: s, c: '#3a3530' }); }
  const w = prog(9.1, 9.7);
  const looks = T < 9.9 ? [0, .3] : T < 11.1 ? [-.8, -.6] : T < 12.35 ? [.8, -.5] : [.4, .7];
  drawBust(540, 1060, 1.25, { smile: lerp(.3, -.7, w), worry: w, look: looks, tilt: T > 12.35 ? .06 : 0, blink: (T > 10.9 && T < 11.0) ? 1 : 0 });
  ctx.restore();
  // "Mais…"
  const km = prog(9.1, 9.3) * (1 - prog(9.85, 10.05));
  if (km > 0) txt('Mais…', 540, 380, { font: '120px Marker', c: '#2a2420', a: km, rot: -.04 });
  // les 3 questions épinglées
  const Q = [[9.93, 280, 470, -.09, ['Par où', 'commencer ?']], [11.13, 820, 620, .08, ['Quel métier', 'tu vises ?']], [12.38, 790, 1530, -.05, ['Quels papiers', 'il te faut ?']]];
  Q.forEach(([t0, x, y, r, L], i) => {
    const k = bk(t0 - .05, t0 + .25); if (k <= 0) return;
    ctx.save(); ctx.translate(x, y); ctx.rotate(r); ctx.scale(k, k);
    tornStrip(0, 0, 430, 210, 0, '#fff7e6', 1, 40 + i);
    ctx.fillStyle = '#b4532a'; ctx.beginPath(); ctx.arc(0, -92, 12, 0, 7); ctx.fill();
    txt(L[0], 0, -10, { font: '700 58px Kalam', c: '#231d18' }); txt(L[1], 0, 62, { font: '700 58px Kalam', c: '#b4532a' });
    ctx.restore();
  });
  drips(1 - prog(8.95, 9.35), '#3b3631');
}

// ---------- SCÈNE 4 : les dossiers sans réponse (13,55 – 16,45) ----------
function S4() {
  ctx.drawImage(PAPER, 0, 0);
  const pan = ease(prog(14.85, 15.3));
  ctx.save(); cam(540, lerp(980, 2750, pan), 1);
  // portail + guérite
  const sky = ctx.createLinearGradient(0, 0, 0, 900); sky.addColorStop(0, '#9fb6c4'); sky.addColorStop(1, '#e8dcc0');
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .7; ctx.fillStyle = sky; ctx.fillRect(-200, 0, 1500, 1000); ctx.restore();
  drawGate(540, 980, 1);
  const gr = rect(-200, 980, 1500, 2600); wash(gr, '#b5764c', { a: .85 });
  // table de dépôt
  const tb = rect(170, 1180, 740, 40); wash(tb, '#8a6a4a', { a: .95 }); ink(tb, { w: 3 }); ink(seg2(220, 1220, 220, 1450), { w: 5 }); ink(seg2(860, 1220, 860, 1450), { w: 5 });
  // pile qui grandit
  const drops = [13.8, 14.05, 14.25, 14.45, 14.62, 14.78];
  drops.forEach((t0, i) => { const k = easeIn(prog(t0, t0 + .22)); if (k <= 0) return; const y = lerp(700, 1150 - i * 26, k); drawEnvelope(540 + (i % 2 ? 18 : -14), y, .9, (i % 2 ? .05 : -.04) + (1 - k) * .4, 'CV'); });
  // main qui dépose
  const kh = prog(13.6, 13.8) * (1 - prog(14.85, 15.0));
  if (kh > 0) { const hy = 640 + Math.sin(T * 9) * 20; ctx.save(); ctx.globalAlpha = kh; const arm = cr([[700, -100], [760, -100], [640, hy - 20], [580, hy]], true); wash(arm, pal.shirt, { a: .95 }); ink(arm, { w: 3 }); const hd = ell(585, hy + 10, 50, 40); wash(hd, SKIN, { a: 1 }); ink(hd, { w: 3 }); ctx.restore(); }
  // en bas : téléphone muet sur une table en plastique
  const tb2 = rect(-100, 2950, 1300, 700); wash(tb2, '#e9e6dc', { a: .95 }); ink(seg2(-100, 2950, 1200, 2950), { w: 3 });
  drawPhone(540, 2700, 1.2, .04, () => {
    ctx.fillStyle = '#f6f4ef'; ctx.fillRect(-152, -318, 304, 636);
    txt('Appels récents', 0, -240, { font: '700 30px Inter', c: '#444' });
    ink(dens([[-120, -210], [120, -210]]), { w: 1.5, a: .3 });
    // icône de combiné barrée
    ctx.save(); ctx.translate(0, -40); ctx.strokeStyle = '#9a9a9a'; ctx.lineWidth = 10; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.arc(0, 0, 60, Math.PI * .15, Math.PI * .85); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-60, -60); ctx.lineTo(60, 60); ctx.stroke(); ctx.restore();
    txt('Aucun appel', 0, 90, { font: '900 40px Inter', c: '#555' });
    txt('0', 0, 190, { font: '900 120px Inter', c: '#c84a2a', a: prog(15.4, 15.7) });
  });
  // horloge qui tourne
  const cx = 860, cy = 2300; const cl = ell(cx, cy, 110, 110); wash(cl, '#fbf7ec', { a: 1 }); ink(cl, { w: 4 });
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; ink(seg2(cx + Math.cos(a) * 90, cy + Math.sin(a) * 90, cx + Math.cos(a) * 102, cy + Math.sin(a) * 102), { w: 3 }); }
  const ang = (T - 15) * 6; ink(seg2(cx, cy, cx + Math.cos(ang) * 80, cy + Math.sin(ang) * 80), { w: 4 }); ink(seg2(cx, cy, cx + Math.cos(ang / 12) * 55, cy + Math.sin(ang / 12) * 55), { w: 6 });
  ctx.restore();
  // traînée de mouvement pendant le panoramique
  if (pan > 0 && pan < 1) { ctx.save(); ctx.globalAlpha = .25 * Math.sin(pan * Math.PI); ctx.fillStyle = '#efe4cc'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
}

// ---------- SCÈNE 5 : les offres incompréhensibles (16,45 – 20,30) ----------
const JARGON = ['HAUL TRUCK OPERATOR', 'SHIFT BOSS', 'HSE INDUCTION', 'LOTO', 'PERMIT TO WORK', 'FIFO 14/14', 'DOZER', 'TOOLBOX TALK', 'PPE', 'JSA'];
function S5() {
  ctx.drawImage(PAPER, 0, 0);
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .25; ctx.fillStyle = '#9aa3ad'; ctx.fillRect(0, 0, W, H); ctx.restore();
  const zo = easeOut(prog(16.45, 17.1));
  ctx.save(); cam(lerp(360, 540, zo), lerp(1450, 1150, zo), lerp(2.2, 1, zo));
  const conf = prog(17.9, 19);
  drawBust(560, 1130, 1.2, { smile: -.4, worry: .5 + .4 * conf, look: T < 17.9 ? [-.6, .8] : [Math.sin(T * 3) * .8, -.3], tilt: .05 * Math.sin(T * 1.5) });
  // main + téléphone avec l'offre
  drawPhone(330, 1500, .95, .1, () => {
    ctx.fillStyle = '#fff'; ctx.fillRect(-152, -318, 304, 636);
    ctx.fillStyle = '#1f3b57'; ctx.fillRect(-152, -318, 304, 80); txt("OFFRE D'EMPLOI", 0, -268, { font: '900 26px Inter', c: '#fff' });
    const L = [['Haul Truck Operator', '900 27px Inter', '#111'], ['Shift: 12h · FIFO 14/14', '700 20px Inter', '#333'], ['Requirements:', '900 21px Inter', '#111'], ['• Valid HSE induction', '700 20px Inter', '#333'], ['• LOTO awareness', '700 20px Inter', '#333'], ['• Permit to Work', '700 20px Inter', '#333'], ['• Toolbox talk daily', '700 20px Inter', '#333'], ['• Report to Shift Boss', '700 20px Inter', '#333'], ['• PPE compliance', '700 20px Inter', '#333']];
    L.forEach(([s, f, c], i) => txt(s, -130, -190 + i * 52, { font: f, c, align: 'left' }));
  });
  const th = cr([[180, 1560], [230, 1520], [262, 1560], [240, 1640], [190, 1660]], true); wash(th, SKIN, { a: 1 }); ink(th, { w: 3 });
  ctx.restore();
  // le jargon s'échappe du téléphone et tourne autour de sa tête
  JARGON.forEach((w, i) => {
    const t0 = 17.9 + i * .16; const k = prog(t0, t0 + .5); if (k <= 0) return;
    const a = i / JARGON.length * Math.PI * 2 + T * .9 * (i % 2 ? 1 : -1);
    const rx = 400 + (i % 3) * 40, ry = 330 + (i % 3) * 50;
    const tx = 540 + Math.cos(a) * rx, ty = 800 + Math.sin(a) * ry;
    const x = lerp(330, tx, easeOut(k)), y = lerp(1400, ty, easeOut(k));
    const blur = conf * 2.5 * (i % 2);
    ctx.save(); ctx.filter = blur > .3 ? `blur(${blur}px)` : 'none';
    txt(w, x, y, { font: `${40 + (i % 3) * 8}px Anton`, c: i % 3 ? '#2a2420' : '#b4532a', a: .9, rot: Math.sin(a) * .15, stroke: 8, sc: 'rgba(239,228,204,.9)' });
    ctx.restore();
  });
  for (let i = 0; i < 3; i++) { const k = prog(18.6 + i * .35, 19 + i * .35); if (k > 0) qmark([260, 820, 560][i], [600, 560, 470][i], .7, k, '#b4532a'); }
}

// ---------- SCÈNE 6 : les années passent (20,30 – 27,40) ----------
function S6() {
  ctx.drawImage(PAPER, 0, 0);
  const cyc = clamp((T - 20.45) / 1.85) * 3; // 3 jours/nuits
  const push = ease(prog(23.8, 24.4));
  const fin = ease(prog(25.6, 26.2));
  ctx.save();
  cam(lerp(540, 560, push), lerp(1000, lerp(1000, 900, fin), push), lerp(1, 1.55, push) * lerp(1, .85, fin));
  courtyard(T < 22.3 ? (cyc % 1) : .5);
  // soleil / lune qui traversent le ciel
  if (T > 20.45 && T < 22.35) { const c = cyc % 1; const ang = Math.PI + c * Math.PI; const sx = 540 + Math.cos(ang) * 520, sy = 620 + Math.sin(ang) * 420; const day = c < .5; glow(sx, sy, day ? 140 : 90, day ? 'rgba(255,220,120,1)' : 'rgba(220,230,255,1)', .8); const b = ell(sx, sy, 40, 40); wash(b, day ? '#ffd56a' : '#e8ecf5', { a: 1 }); }
  // calendrier qui s'effeuille
  const yr = T < 20.5 ? 2023 : 2023 + Math.min(3, Math.floor((T - 20.5) / .6));
  const cal = rect(400, 720, 170, 200); wash(cal, '#fbf7ec', { a: 1 }); ink(cal, { w: 3 }); ctx.fillStyle = '#b4532a'; ctx.fillRect(400, 720, 170, 50);
  txt(String(yr), 485, 870, { font: '900 52px Inter', c: '#2a2420' });
  const fl = ((T - 20.5) / .6) % 1; if (T > 20.5 && T < 22.3) { ctx.save(); ctx.globalAlpha = 1 - fl; ctx.translate(485 + fl * 200, 820 - fl * 150); ctx.rotate(fl * 2.4); const pg = rect(-85, -100, 170, 200); wash(pg, '#fbf7ec', { a: 1 }); ink(pg, { w: 2 }); ctx.restore(); }
  // ombre au sol qui tourne
  const shA = T < 22.3 ? cyc * Math.PI * 2 : 0; ctx.save(); ctx.globalAlpha = .3; ctx.fillStyle = '#2a160c'; ctx.translate(560, 1600); ctx.rotate(Math.sin(shA) * .6); ctx.beginPath(); ctx.ellipse(Math.sin(shA) * 120, 0, 240, 40, 0, 0, 7); ctx.fill(); ctx.restore();
  // feuilles qui tombent
  const R = mulberry(4); for (let i = 0; i < 14; i++) { const t0 = 20.5 + R() * 6, k = (T - t0) / 3; if (k < 0 || k > 1) continue; const x = 850 + R() * 250 - k * 300 + Math.sin(k * 9 + i) * 40, y = 500 + k * 1200; const l = ell(x, y, 16, 8, 10); wash(l, '#7a6a2a', { a: .8 }); }
  drawSeated(560, 1030, .4, { smile: -.35, worry: .5, look: [-.1, .8], tilt: .07, blink: ((T * 10) % 31 < 1) ? 1 : 0 });
  // les autres passent en tenue
  if (T > 22.4 && T < 24.3) { const k = (T - 22.45) / 1.75; [0, 1].forEach(i => drawPerson(-200 + k * 1500 - i * 260, 1820, .48, { helmet: true, vest: true, walk: true, phase: T * 9 + i, boots: true, pants: '#2c3440', shirt: '#38506a', smile: .8 })); }
  // le rêve se froisse
  const kb = prog(25.6, 25.9), kc = prog(26.25, 26.75), kf = easeIn(prog(26.75, 27.15));
  if (kb > 0) {
    ctx.save(); ctx.translate(380, lerp(560, 1560, kf)); const sc = lerp(1, .18, easeIn(kc)); ctx.scale(sc * kb, sc * kb); ctx.rotate(kc * 3 + kf * 4);
    const cloud = []; const Rr = mulberry(21); for (let i = 0; i <= 64; i++) { const a = i / 64 * Math.PI * 2; const r = (215 + Math.sin(a * 7) * 20) * (1 + kc * (Rr() - .5) * .9); cloud.push([Math.cos(a) * r * 1.1, Math.sin(a) * r * .8]); }
    wash(cloud, kc > .5 ? '#e7dcc2' : '#fbf0cf', { a: .97 }); ink(cloud, { w: 3.5 });
    if (kc < .4) { ctx.globalAlpha = 1 - kc * 2.5; OINK = '#8a5a12'; drawHouse(0, 110, .27, 1); drawCar(140, 150, .2, 1); OINK = null; }
    if (kc > .3) for (let i = 0; i < 9; i++) { const a = i * .7; ink(seg2(Math.cos(a) * 30, Math.sin(a) * 30, Math.cos(a + 2) * 170, Math.sin(a + 2) * 120), { w: 3, a: .5 }); }
    ctx.restore();
  }
  ctx.restore();
  // la couleur se vide ("toi, tu attends toujours")
  const ds = prog(23.85, 24.6);
  if (ds > 0) { ctx.save(); ctx.globalCompositeOperation = 'saturation'; ctx.globalAlpha = ds * .85; ctx.fillStyle = '#888'; ctx.fillRect(0, 0, W, H); ctx.restore(); vignette(.55 * ds); }
  // fermeture en iris vers le noir
  iris(1 - prog(27.0, 27.4), 560, 820);
}
function vignette(a) { ctx.save(); const v = ctx.createRadialGradient(W / 2, H / 2, H * .2, W / 2, H / 2, H * .7); v.addColorStop(0, 'rgba(15,12,10,0)'); v.addColorStop(1, `rgba(15,12,10,${a})`); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H); ctx.restore(); }
function iris(r, x, y) { if (r >= 1) return; ctx.save(); ctx.fillStyle = '#14110f'; ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.arc(x, y, Math.max(0, r) * 1300, 0, 7, true); ctx.fill('evenodd'); ctx.restore(); }

// ---------- SCÈNE 7 : « personne ne t'a montré le chemin » (27,40 – 31,40) ----------
function S7() {
  const wide = ease(prog(29.75, 30.25));
  ctx.drawImage(PAPER, 0, 0);
  if (wide < 1) {
    ctx.save(); ctx.globalAlpha = 1 - wide;
    const up = ease(prog(27.6, 29.0));
    glow(900, 300, 700, 'rgba(255,210,130,1)', .45 * up);
    drawBust(540, 1120, 1.2, { smile: lerp(-.3, .25, up), worry: lerp(.6, 0, up), look: [lerp(0, .3, up), lerp(.8, -.6, up)], tilt: lerp(.12, -.03, up) });
    ctx.restore();
  }
  if (wide > 0) { ctx.save(); ctx.globalAlpha = wide; pathWorld(); ctx.restore(); }
  iris(prog(27.4, 27.85), 540, 900);
}
// monde vertical : Moussa en bas, le chemin jaune monte jusqu'au livre
function pathPts() { return cr([[540, 3330], [420, 3050], [700, 2780], [360, 2480], [720, 2150], [380, 1850], [640, 1560], [540, 1350]], false, 14); }
function pathCam() { // la caméra suit la pointe du chemin
  const k = prog(30.3, 32.0), p = pathPts(); const L = plen(p) * easeOut(k); let acc = 0, tip = p[0];
  for (let i = 1; i < p.length; i++) { const d = Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); if (acc + d >= L) { tip = p[i]; break; } acc += d; tip = p[i]; }
  return [k, tip];
}
function pathWorld() {
  const [k, tip] = pathCam();
  const cy = T < 30.3 ? 2900 : Math.min(2900, tip[1] + 250);
  const toBook = ease(prog(31.7, 32.3));
  ctx.save(); cam(540, lerp(cy, 1000, toBook), lerp(1, .95, toBook));
  // terre, collines, la mine au loin
  const g = rect(-300, 1300, 1700, 2400); wash(g, '#c9915e', { a: .55 });
  for (let i = 0; i < 18; i++) { const R = mulberry(i + 3); ink(cr([[R() * 1080, 1400 + i * 120], [R() * 1080 + 100, 1420 + i * 120]]), { w: 1.6, a: .25, salt: i }); }
  // le chemin
  ctx.save(); ctx.setLineDash([46, 30]); ink(pathPts(), { w: 22, c: '#f5b800', k: easeOut(k), j: .8, passes: 1, a: .95 }); ctx.restore();
  if (k > 0 && k < 1) glow(tip[0], tip[1], 90, 'rgba(255,215,90,1)', .7);
  // Moussa debout au départ du chemin
  drawPerson(540, 3420, .55, { shirt: pal.shirt, pants: pal.jean, smile: .6, look: [0, -1] });
  ctx.restore();
}

// ---------- SCÈNE 8 : le guide montre le chemin (31,40 – 40,00) ----------
const PAGES = [[33.10, 'p87', 'Plus de 200 métiers'], [34.46, 'p351', 'Ce qu\'on y fait'], [35.41, 'p220', 'Comment on y entre'], [36.37, 'k4_7', 'Les certificats demandés'], [37.65, 'k4_10', 'Ton modèle de CV pour la mine']];
function S8() {
  ctx.drawImage(PAPER, 0, 0);
  if (T < 32.4) { pathWorld(); }
  // le livre tombe sur le chemin
  const kb = prog(31.6, 31.95);
  const toSide = ease(prog(32.9, 33.3));
  if (kb > 0) {
    const y = lerp(-600, 1000, easeIn(kb)) + (kb >= 1 ? -Math.sin(prog(31.95, 32.25) * Math.PI) * 30 : 0);
    const x = lerp(540, 540, toSide), w = lerp(560, 600, toSide), yy = lerp(y, 1180, toSide);
    if (kb >= 1) glow(x, yy, 520, 'rgba(255,215,90,1)', .5 * (1 - toSide));
    taped(IMG.p1c, x, yy, w, lerp(-.03, .02, toSide), { notape: true });
  }
  // pages qui s'empilent
  PAGES.forEach(([t0, im], i) => {
    const k = bk(t0 - .08, t0 + .3); if (k <= 0) return;
    const off = PAGES.filter(p => T > p[0] + .3).length - 1 - i;
    const r = [-.05, .04, -.03, .05, -.02][i];
    const x = 600 + (i % 2 ? 30 : -20) - Math.max(0, off) * 4, y = 1180 + (1 - k) * 900;
    taped(IMG[im], x, y, 580, r * k + (1 - k) * .4);
  });
  // compteur sur la première page
  const kc = prog(33.15, 34.1);
  if (kc > 0 && T < 34.5) { const n = Math.round(lerp(0, 200, easeOut(kc))); ctx.save(); ctx.translate(800, 760); ctx.rotate(.06); tornStrip(0, 0, 300, 130, 0, '#f5b800', 1, 8); txt(n + (kc >= 1 ? '+' : ''), 0, 30, { font: '84px Anton', c: '#1d1a17' }); ctx.restore(); }
  // liste qui se coche en haut
  const done = PAGES.filter(p => T > p[0] - .05);
  if (done.length) {
    ctx.save(); const top = 215, lh = 74;
    tornStrip(540, top + (done.length * lh) / 2 + 20, 920, done.length * lh + 60, -.01, '#f8f2e2', 1, 55);
    done.forEach(([t0, , s], i) => { const k = clamp((T - t0 + .05) / .18); const y = top + 60 + i * lh; ctx.globalAlpha = k;
      ink(cr([[130, y - 18], [148, y + 2], [180, y - 38]]), { w: 8, c: '#2f7d4f', k: clamp((T - t0) / .25), j: .6 });
      txt(s, 205, y, { font: '700 54px Kalam', c: '#231d18', align: 'left' }); });
    ctx.restore();
  }
  // Moussa, petit, qui lit et sourit (coin bas droit)
  const km = prog(34.2, 34.6);
  if (km > 0) { ctx.save(); ctx.globalAlpha = km; drawBust(915, 1760 + (1 - km) * 200, .42, { smile: .85, look: [-.7, -.2], tilt: -.05 + Math.sin(T * 4) * .02 }); ctx.restore(); }
  // sortie : tout s'efface vers l'offre
  const ko = prog(39.75, 40.05); if (ko > 0) { ctx.save(); ctx.globalAlpha = ko; ctx.fillStyle = '#1f1c19'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
}

// ---------- SCÈNE 9 : l'offre (40,00 – fin) ----------
function hazard(y, h) { ctx.save(); ctx.beginPath(); ctx.rect(0, y, W, h); ctx.clip(); ctx.fillStyle = '#f5b800'; ctx.fillRect(0, y, W, h); ctx.fillStyle = '#1d1a17'; for (let x = -200; x < W + 200; x += 80) { ctx.beginPath(); ctx.moveTo(x + (T * 40 % 80), y); ctx.lineTo(x + 40 + (T * 40 % 80), y); ctx.lineTo(x + (T * 40 % 80), y + h); ctx.lineTo(x - 40 + (T * 40 % 80), y + h); ctx.fill(); } ctx.restore(); }
function S9() {
  ctx.drawImage(PAPER_DARK, 0, 0);
  hazard(0, 40); hazard(H - 40, 40);
  glow(540, 700, 700, 'rgba(255,200,90,1)', .25);
  const up = ease(prog(44.25, 44.65));
  // le livre
  const kb = bk(40.12, 40.5);
  ctx.save(); ctx.translate(540, lerp(660, 600, up)); ctx.scale(kb, kb); taped(IMG.p1c, 0, 0, lerp(420, 380, up), -.02, { notape: true }); ctx.restore();
  // + 4 kits
  ['kit1', 'kit2', 'kit3', 'kit4'].forEach((k, i) => { const t0 = 40.85 + i * .42; const kk = bk(t0, t0 + .3); if (kk <= 0) return; const x = 165 + i * 250, y = 1250; if (up >= 1) return; ctx.save(); ctx.translate(x, y + (1 - kk) * 300 + up * 200); ctx.scale(kk, kk); taped(IMG[k], 0, 0, 175, [-.06, .03, -.03, .06][i], { notape: true, a: 1 - up }); ctx.restore(); });
  const kplus = bk(41.0, 41.3); if (kplus > 0) { ctx.save(); ctx.translate(540, lerp(1060, 1005, up)); ctx.scale(kplus, kplus); ctx.rotate(-.03); tornStrip(0, 0, 560, 100, 0, '#f5b800', 1, 61); txt('+ 4 KITS BONUS', 0, 30, { font: '76px Anton', c: '#1d1a17' }); ctx.restore(); }
  // prix (tampon)
  const ks = prog(42.75, 43.0), kp = prog(43.15, 43.35);
  const py = lerp(1560, 1265, up);
  if (ks > 0) txt('seulement', 540, py - 120, { font: '700 58px Kalam', c: '#f8f2e2', a: ks });
  if (kp > 0) { const sc = lerp(2.6, 1, easeIn(kp)); ctx.save(); ctx.translate(540, py); ctx.scale(sc, sc); ctx.rotate(-.05); ctx.globalAlpha = kp;
    ctx.fillStyle = '#f5b800'; ctx.beginPath(); ctx.roundRect(-330, -90, 660, 170, 20); ctx.fill(); ctx.strokeStyle = '#1d1a17'; ctx.lineWidth = 6; ctx.setLineDash([16, 10]); ctx.strokeRect(-312, -74, 624, 138); ctx.setLineDash([]);
    txt('4 900 FCFA', 0, 42, { font: '120px Anton', c: '#1d1a17' }); ctx.restore(); }
  // bouton commander
  const kc = bk(44.45, 44.8);
  if (kc > 0) {
    const pulse = 1 + Math.sin((T - 44.8) * 7) * .035 * (T > 44.8 ? 1 : 0);
    ctx.save(); ctx.translate(540, 1480); ctx.scale(kc * pulse, kc * pulse);
    ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 30; ctx.fillStyle = '#25a35a'; ctx.beginPath(); ctx.roundRect(-440, -78, 880, 156, 78); ctx.fill(); ctx.shadowColor = 'transparent';
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(-350, 0, 42, 0, 7); ctx.fill(); ctx.beginPath(); ctx.moveTo(-384, 22); ctx.lineTo(-398, 52); ctx.lineTo(-360, 38); ctx.fill();
    ctx.fillStyle = '#25a35a'; ctx.beginPath(); ctx.arc(-350, 0, 29, 0, 7); ctx.fill(); ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(-350, 0, 13, 0, 7); ctx.fill();
    txt('COMMANDE MAINTENANT', 50, 27, { font: '70px Anton', c: '#fff' });
    ctx.restore();
    txt('Écris-nous sur WhatsApp', 540, 1630, { font: '700 50px Kalam', c: '#f8f2e2', a: prog(44.9, 45.3) });
    const tap = prog(44.95, 45.2) * (1 - prog(45.25, 45.5));
    if (tap > 0) { ctx.save(); ctx.strokeStyle = 'rgba(255,255,255,.85)'; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(815, 1500, 30 + tap * 70, 0, 7); ctx.stroke(); ctx.restore(); }
  }
  // "et réalise ton rêve" : retour de l'or
  const kd = prog(45.45, 46.2);
  if (kd > 0) { glow(540, 600, 600, 'rgba(255,205,100,1)', .35 * kd); sparkles(30, kd); }
  txt("Cas fictif · Guide d'information. Aucune promesse d'emploi.", 540, H - 80, { font: '700 28px Inter', c: 'rgba(248,242,226,.75)' });
}

// ---------- RENDU ----------
const SCENES = [[0, 2.45, S1], [2.45, 8.95, S2], [8.95, 13.55, S3], [13.55, 16.45, S4], [16.45, 20.30, S5], [20.30, 27.40, S6], [27.40, 31.40, S7], [31.40, 40.00, S8], [40.00, 99, S9]];
function render(t) {
  T = t; BO = Math.floor(t * 8);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.filter = 'none'; ctx.globalCompositeOperation = 'source-over';
  const sc = SCENES.find(s => t >= s[0] && t < s[1]); sc[2]();
  // transition "page de carnet qui glisse" (scène 3 → 4 et 5 → 6)
  [[13.55, S3, S4], [20.30, S5, S6]].forEach(([tt, A, B]) => { const k = clamp((t - tt + .3) / .3); if (t > tt - .3 && t < tt) { ctx.save(); A(); ctx.restore(); const x0 = W * (1 - ease(k)); ctx.save(); ctx.beginPath(); ctx.rect(x0, 0, W, H); ctx.clip(); ctx.translate(x0 * .15, 0); T = tt + .001; B(); T = t; ctx.restore(); ctx.save(); const g = ctx.createLinearGradient(x0 - 40, 0, x0, 0); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.35)'); ctx.fillStyle = g; ctx.fillRect(x0 - 40, 0, 40, H); ctx.restore(); } });
  if (t < 40) drawSubs(t >= 31.4 ? 330 : 330);
  // étiquette "Cas fictif"
  if (t < 40) { ctx.save(); ctx.globalAlpha = .8; txt('Cas fictif', 975, 140, { font: '700 30px Kalam', c: '#4a4038', rot: .04 }); ctx.restore(); }
  // papier vivant : grain qui bouge
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .06; ctx.translate((BO * 37) % 256, (BO * 53) % 256); ctx.fillStyle = GRAIN_PAT; ctx.fillRect(-256, -256, W + 512, H + 512); ctx.restore();
}
