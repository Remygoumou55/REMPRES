// ===== Personnages et objets dessinés en code =====
const SKIN = '#5b3521', SKIN_L = '#8a5636', HAIR = '#16110e', INK = '#2a2420';
const pal = { shirt: '#3e6d8e', jean: '#3b4a63', gold: '#c8902a', goldL: '#f0c869', yellow: '#f5b800', red: '#b4532a', green: '#2f7d4f' };

// Tout point passé à M() est transformé par l'état local (x, y, échelle, rotation)
function withT(x, y, s, rot, fn) { ctx.save(); ctx.translate(x, y); ctx.rotate(rot || 0); ctx.scale(s, s); fn(); ctx.restore(); }

// ---------- TÊTE DÉTAILLÉE (repère : centre de la tête = 0,0 ; hauteur ~300) ----------
function drawHead(st = {}) {
  const smile = st.smile || 0, worry = st.worry || 0, lk = st.look || [0, 0], blink = st.blink || 0;
  const ink2 = st.ink || INK, skin = st.skin || SKIN;
  const lw = st.lw || 1;
  // oreilles
  [-1, 1].forEach(sd => { const e = ell(sd * 112, 8, 17, 32); wash(e, skin, { a: .95, off: 2 }); ink(cr([[sd * 104, -18], [sd * 124, -20], [sd * 130, 10], [sd * 120, 38], [sd * 104, 42]]), { w: 3 * lw, c: ink2 }); });
  // visage
  const face = cr([[0, -152], [70, -140], [108, -82], [112, -10], [101, 52], [74, 108], [32, 140], [0, 146], [-32, 140], [-74, 108], [-101, 52], [-112, -10], [-108, -82], [-70, -140]], true);
  wash(face, skin, { a: .97, off: 3 });
  // modelé : lumière chaude à gauche, ombre hachurée à droite
  glow(-40, -30, 120, 'rgba(255,190,130,1)', .22);
  glow(-55, 30, 50, 'rgba(255,200,150,1)', .18);
  hatch(cr([[60, -120], [108, -82], [112, -10], [101, 52], [74, 108], [32, 140], [50, 90], [70, 20], [72, -60]], true), { ang: -1.0, sp: 9, a: .28, c: ink2, w: 1.5 });
  shade(0, 132, 40, '#2a160c', .12);
  // cheveux courts
  const hair = cr([[-113, -22], [-112, -92], [-78, -150], [0, -168], [78, -150], [112, -92], [113, -22], [102, -62], [64, -108], [0, -120], [-64, -108], [-102, -62]], true);
  wash(hair, HAIR, { a: .95, off: 1, nograin: true });
  ctx.save(); ctx.clip(pathOf(hair)); ctx.fillStyle = '#3a2c24'; const R = mulberry(31);
  for (let i = 0; i < 260; i++) { ctx.globalAlpha = .5; ctx.beginPath(); ctx.arc(-115 + R() * 230, -170 + R() * 150, 1.3, 0, 7); ctx.fill(); }
  ctx.restore();
  ink(cr([[-102, -62], [-64, -108], [0, -120], [64, -108], [102, -62]]), { w: 2, a: .6, c: ink2 });
  if (st.helmet) { const hm = cr([[-150, -40], [-140, -130], [-80, -205], [0, -222], [80, -205], [140, -130], [150, -40]], true); wash(hm, st.helmet, { a: 1 }); ink(hm, { w: 4 }); ink(dens([[-178, -40], [178, -40]]), { w: 12 }); ink(cr([[0, -222], [0, -60]]), { w: 3, a: .4 }); glow(-60, -150, 60, 'rgba(255,255,255,1)', .35); }
  // sourcils (inquiétude = bouts intérieurs relevés)
  [-1, 1].forEach(sd => {
    const ex = sd * 45, ey = -8;
    const inner = [ex - sd * 26, ey - 40 - worry * 16 - smile * 3], mid = [ex, ey - 47 - worry * 5 - smile * 4], outer = [ex + sd * 30, ey - 38 + worry * 4];
    brush(cr(sd < 0 ? [outer, mid, inner] : [inner, mid, outer], false, 10), { w: 9 * lw, c: HAIR });
  });
  // yeux
  [-1, 1].forEach(sd => {
    const ex = sd * 45, ey = -8 - smile * 2, bl = clamp(blink + smile * .25);
    const up = ey - 14 * (1 - bl) - 1, lo = ey + 9 - smile * 3;
    const eyeP = cr([[ex - 27, ey + 1], [ex - 10, up], [ex + 12, up + 1], [ex + 27, ey], [ex + 10, lo], [ex - 10, lo]], true);
    wash(eyeP, '#ece2d2', { a: 1, off: 0, mode: 'source-over', nograin: true });
    ctx.save(); ctx.clip(pathOf(eyeP));
    const ix = ex + lk[0] * 9, iy = ey + lk[1] * 4;
    ctx.fillStyle = '#3a1f10'; ctx.beginPath(); ctx.arc(ix, iy, 12.5, 0, 7); ctx.fill();
    ctx.fillStyle = '#0d0806'; ctx.beginPath(); ctx.arc(ix, iy, 6, 0, 7); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,.9)'; ctx.beginPath(); ctx.arc(ix - 4, iy - 5, 3.2, 0, 7); ctx.fill();
    ctx.restore();
    brush(cr([[ex - 28, ey + 2], [ex - 10, up - 1], [ex + 12, up], [ex + 29, ey + 1]], false, 8), { w: 6.5 * lw, c: '#140d0a' });
    ink(cr([[ex - 20, lo - 1], [ex, lo + 2], [ex + 20, lo - 1]]), { w: 1.6, a: .5, c: ink2 });
    ink(cr([[ex - 22, up - 9], [ex, up - 14], [ex + 22, up - 9]]), { w: 1.6, a: .45, c: ink2 });
  });
  // nez
  ink(cr([[-10, -2], [-14, 22], [-18, 40]]), { w: 1.8, a: .35, c: ink2 });
  [-1, 1].forEach(sd => brush(cr([[sd * 20, 36], [sd * 34, 50], [sd * 30, 62], [sd * 14, 62]], false, 8), { w: 5 * lw, c: '#1e120c' }));
  ink(cr([[-9, 65], [0, 68], [9, 65]]), { w: 2.2, a: .6, c: ink2 });
  shade(0, 70, 26, '#2a160c', .2);
  // bouche
  const cy = 98 - smile * 4, mw = 34 + smile * 7, cyC = cy - smile * 11;
  const upper = cr([[-mw, cyC], [-17, cy - 9], [-6, cy - 7], [0, cy - 5], [6, cy - 7], [17, cy - 9], [mw, cyC]]);
  const midL = cr([[-mw, cyC], [-16, cy + 1 + smile * 3], [0, cy + 2 + smile * 4], [16, cy + 1 + smile * 3], [mw, cyC]]);
  const lower = cr([[-mw + 4, cyC + 2], [-16, cy + 12 + smile * 2], [0, cy + 14 + smile * 2], [16, cy + 12 + smile * 2], [mw - 4, cyC + 2]]);
  wash(upper.concat(midL.slice().reverse()), '#43241c', { a: .75, off: 0 });
  wash(midL.concat(lower.slice().reverse()), '#5a3026', { a: .6, off: 0 });
  glow(0, cy + 12, 12, 'rgba(255,190,160,1)', .15);
  brush(midL, { w: 4.2 * lw, c: '#1c0f0b' });
  if (smile > .3) { // plis du sourire
    [-1, 1].forEach(sd => ink(cr([[sd * 40, 58], [sd * (mw + 8), cyC - 10], [sd * (mw + 6), cyC + 8]]), { w: 2, a: .4 * smile, c: ink2 }));
  }
  if (worry > .3) ink(cr([[-8, -40], [-4, -24]]), { w: 1.6, a: .4 * worry, c: ink2 }), ink(cr([[8, -40], [4, -24]]), { w: 1.6, a: .4 * worry, c: ink2 });
  // contour du visage (pinceau)
  ink(cr([[-108, -60], [-112, -10], [-101, 52], [-74, 108], [-32, 140], [0, 146], [32, 140], [74, 108], [101, 52], [112, -10], [108, -60]], false, 8), { w: 3.6 * lw, c: '#170e0a' });
}

// ---------- BUSTE (gros plan) ----------
function drawBust(x, y, s, st = {}) {
  withT(x, y, s, 0, () => {
    const shirt = st.shirt || pal.shirt;
    const body = cr([[-50, 188], [-130, 212], [-235, 250], [-282, 330], [-300, 640], [300, 640], [282, 330], [235, 250], [130, 212], [50, 188], [0, 214]], true);
    wash(body, shirt, { a: .9 });
    hatch(cr([[120, 230], [282, 330], [300, 640], [160, 640], [170, 380]], true), { a: .25, sp: 10 });
    ink(cr([[-282, 330], [-235, 250], [-130, 212], [-50, 188]]), { w: 3.4 });
    ink(cr([[282, 330], [235, 250], [130, 212], [50, 188]]), { w: 3.4 });
    ink(cr([[-180, 420], [-170, 560]]), { w: 2, a: .4 }); ink(cr([[150, 400], [175, 600]]), { w: 2, a: .4 });
    // cou
    const neck = cr([[-48, 100], [-52, 196], [0, 220], [52, 196], [48, 100]], true);
    wash(neck, SKIN, { a: .97, off: 2 });
    shade(0, 150, 70, '#1d0f08', .45);
    ink(cr([[-50, 120], [-52, 196]]), { w: 3 }); ink(cr([[50, 120], [52, 196]]), { w: 3 });
    ink(cr([[-56, 196], [0, 222], [56, 196]]), { w: 3.4 });
    ink(cr([[-62, 192], [0, 232], [62, 192]]), { w: 2.2, a: .6 });
    withT(0, 180, 1, st.tilt || 0, () => withT(0, -180, 1, 0, () => drawHead(st)));
  });
}

// ---------- CHAISE EN PLASTIQUE (monobloc) ----------
function drawChair(o = {}) {
  const c = o.c || '#e9e6dc';
  const back = cr([[-250, 820], [-262, 330], [-220, 210], [0, 185], [220, 210], [262, 330], [250, 820]], true);
  wash(back, c, { a: .9, mode: 'source-over' });
  for (let i = 0; i < 4; i++) ink(cr([[-200, 300 + i * 70], [0, 285 + i * 70], [200, 300 + i * 70]]), { w: 2, a: .35 });
  ink(back, { w: 3 });
  const seat = cr([[-300, 800], [-290, 760], [290, 760], [300, 800], [280, 850], [-280, 850]], true);
  wash(seat, c, { a: .95, mode: 'source-over' }); ink(seat, { w: 3 });
  [[-280, 840, -330, 1420], [280, 840, 330, 1420], [-200, 850, -170, 1380], [200, 850, 170, 1380]].forEach(([a, b, cc, d], i) => {
    const leg = cr([[a - 18, b], [cc - 16, d], [cc + 16, d], [a + 18, b]], true);
    wash(leg, i > 1 ? '#cfcbbf' : c, { a: .9, mode: 'source-over' }); ink(leg, { w: 2.6 });
  });
}

// ---------- MOUSSA ASSIS (plan large) — repère : tête 0,0 ----------
function drawSeated(x, y, s, st = {}) {
  withT(x, y, s, 0, () => {
    if (!st.nochair) drawChair(st);
    const shirt = st.shirt || pal.shirt;
    // jambes (jean)
    const legs = [[-1], [1]].map(([sd]) => cr([[sd * 30, 760], [sd * 175, 790], [sd * 185, 900], [sd * 170, 1360], [sd * 90, 1365], [sd * 95, 930], [sd * 40, 860]], true));
    legs.forEach(l => { wash(l, pal.jean, { a: .9 }); ink(l, { w: 3 }); });
    hatch(legs[1], { a: .25 });
    // sandales et pieds
    [-1, 1].forEach(sd => { const f = cr([[sd * 95, 1360], [sd * 185, 1360], [sd * 200, 1400], [sd * 80, 1405]], true); wash(f, SKIN, { a: .95 }); ink(f, { w: 2.6 }); ink(dens([[sd * 78, 1410], [sd * 205, 1405]]), { w: 6, c: '#4a3426' }); });
    // torse
    const torso = cr([[-60, 190], [-215, 240], [-235, 330], [-200, 780], [200, 780], [235, 330], [215, 240], [60, 190], [0, 214]], true);
    wash(torso, shirt, { a: .9 }); hatch(cr([[100, 230], [215, 240], [235, 330], [200, 780], [90, 780]], true), { a: .22 });
    ink(torso, { w: 3.2 });
    ink(cr([[-120, 420], [-110, 700]]), { w: 2, a: .35 });
    // cou
    const neck = cr([[-48, 100], [-52, 196], [0, 220], [52, 196], [48, 100]], true); wash(neck, SKIN, { a: .97 }); shade(0, 150, 70, '#1d0f08', .4);
    ink(cr([[-56, 196], [0, 222], [56, 196]]), { w: 3 });
    // bras
    const pose = st.pose || 'knees';
    const arm = (sd, pts) => { const a = cr(pts, true); wash(a, SKIN, { a: .96 }); ink(a, { w: 3 }); return a; };
    // bras gauche : sur le genou
    arm(-1, [[-205, 250], [-262, 330], [-268, 560], [-210, 820], [-150, 860], [-130, 820], [-195, 560], [-185, 330]]);
    wash(cr([[-215, 240], [-275, 330], [-262, 440], [-190, 430], [-190, 300]], true), shirt, { a: .9 }); ink(cr([[-275, 330], [-262, 440], [-190, 430]]), { w: 3 });
    if (pose === 'chin') {
      arm(1, [[205, 250], [262, 330], [268, 560], [240, 620], [110, 230], [70, 170], [40, 175], [80, 240], [195, 560], [185, 330]]);
    } else if (pose === 'phone') {
      arm(1, [[205, 250], [262, 330], [268, 560], [200, 640], [60, 560], [40, 520], [80, 500], [170, 560], [195, 520], [185, 330]]);
    } else {
      arm(1, [[205, 250], [262, 330], [268, 560], [210, 820], [150, 860], [130, 820], [195, 560], [185, 330]]);
    }
    wash(cr([[215, 240], [275, 330], [262, 440], [190, 430], [190, 300]], true), shirt, { a: .9 }); ink(cr([[275, 330], [262, 440], [190, 430]]), { w: 3 });
    withT(0, 180, 1, st.tilt || 0, () => withT(0, -180, 1, 0, () => drawHead(st)));
    if (pose === 'chin') { const h = cr([[30, 150], [90, 140], [110, 200], [60, 230], [25, 205]], true); wash(h, SKIN, { a: 1 }); ink(h, { w: 3 }); }
  });
}

// ---------- PERSONNE SIMPLE (plans larges) — repère : pieds au sol (0,0), hauteur ~ 1000 ----------
function drawPerson(x, y, s, o = {}) {
  withT(x, y, s * (o.flip ? -1 : 1), 0, () => {
    ctx.scale(o.flip ? -1 : 1, 1); ctx.scale(o.flip ? -1 : 1, 1);
    const ph = o.phase || 0, walk = o.walk ? 1 : 0;
    const sw = Math.sin(ph) * 120 * walk, bob = Math.abs(Math.cos(ph)) * 10 * walk;
    const skin = o.skin || SKIN, shirt = o.shirt || '#8a6d52', pants = o.pants || '#3b3f4a';
    ctx.translate(0, -bob);
    // jambes
    [[-1, sw], [1, -sw]].forEach(([sd, d]) => {
      const ly = o.dress ? -130 : -470; const leg = cr([[sd * 35 - 25, ly], [sd * 35 + 25, ly], [sd * 30 + d * .5 + 22, (ly - 20) / 2], [sd * 25 + d + 22, -20], [sd * 25 + d - 22, -20], [sd * 30 + d * .5 - 22, (ly - 20) / 2]], true);
      wash(leg, o.dress ? skin : pants, { a: .92 }); ink(leg, { w: 3 });
      const sh = cr([[sd * 25 + d - 28, -25], [sd * 25 + d + 45, -25], [sd * 25 + d + 50, 5], [sd * 25 + d - 30, 5]], true); wash(sh, o.boots ? '#3a2c22' : '#4a3426', { a: .95 }); ink(sh, { w: 2.6 });
    });
    // corps
    const body = o.dress
      ? cr([[-75, -760], [75, -760], [110, -420], [150, -110], [-150, -110], [-110, -420]], true)
      : cr([[-80, -770], [80, -770], [90, -440], [-90, -440]], true);
    wash(body, shirt, { a: .92 }); if (o.pattern) { ctx.save(); ctx.clip(pathOf(body)); for (let i = 0; i < 14; i++) for (let j = 0; j < 6; j++) { ctx.fillStyle = o.pattern; ctx.globalAlpha = .7; ctx.beginPath(); ctx.arc(-140 + j * 55 + (i % 2) * 27, -760 + i * 50, 9, 0, 7); ctx.fill(); } ctx.restore(); }
    ink(body, { w: 3 });
    if (o.vest) { const v = cr([[-80, -770], [-30, -770], [-20, -560], [20, -560], [30, -770], [80, -770], [88, -470], [-88, -470]], true); wash(v, '#e8b10f', { a: .95, mode: 'source-over' }); ink(v, { w: 2.6 }); [-600, -520].forEach(yy => ink(dens([[-86, yy], [86, yy]]), { w: 9, c: '#d9d6cc', a: .95 })); }
    // bras
    [[-1, -sw * .7], [1, sw * .7]].forEach(([sd, d]) => {
      const ar = o.arms && o.arms[sd < 0 ? 0 : 1];
      const hx = ar ? ar[0] : sd * 100 + d * .6, hy = ar ? ar[1] : -470;
      const a = cr([[sd * 70, -760], [sd * 105, -740], [(sd * 105 + hx) / 2 + sd * 15, (-740 + hy) / 2], [hx + sd * 15, hy], [hx - sd * 15, hy], [(sd * 70 + hx) / 2, (-720 + hy) / 2]], true);
      wash(a, o.sleeves ? shirt : skin, { a: .95 }); ink(a, { w: 2.8 });
      const hd = ell(hx, hy + 12, 18, 20); wash(hd, skin, { a: 1 }); ink(hd, { w: 2.4 });
    });
    // cou + tête
    const nk = cr([[-22, -800], [22, -800], [22, -760], [-22, -760]], true); wash(nk, skin, { a: 1 });
    withT(0, -900, .5, o.tilt || 0, () => { drawHeadSimple(o); });
  });
}
function drawHeadSimple(o = {}) {
  const skin = o.skin || SKIN;
  const face = cr([[0, -150], [80, -125], [108, -40], [100, 60], [60, 125], [0, 148], [-60, 125], [-100, 60], [-108, -40], [-80, -125]], true);
  wash(face, skin, { a: .97 }); hatch(cr([[50, -120], [108, -40], [100, 60], [60, 125], [40, 60], [60, -40]], true), { a: .25 });
  if (o.wrap) { const wr = cr([[-120, -40], [-130, -140], [-60, -230], [40, -250], [130, -170], [125, -40], [60, -100], [-60, -100]], true); wash(wr, o.wrap, { a: .95 }); ink(wr, { w: 3.5 }); ink(cr([[90, -200], [170, -250], [150, -180]]), { w: 3 }); }
  else if (o.helmet) { const hm = cr([[-135, -40], [-120, -120], [-60, -185], [0, -195], [60, -185], [120, -120], [135, -40]], true); wash(hm, '#f4f1e8', { a: 1, mode: 'source-over' }); ink(hm, { w: 3.5 }); ink(dens([[-160, -40], [160, -40]]), { w: 10 }); ink(cr([[0, -195], [0, -60]]), { w: 3, a: .5 }); }
  else { const hr = cr([[-108, -40], [-100, -110], [-50, -150], [40, -152], [100, -110], [108, -40], [80, -90], [0, -105], [-80, -90]], true); wash(hr, HAIR, { a: .95, nograin: true }); }
  [-1, 1].forEach(sd => { ctx.fillStyle = '#120a07'; ctx.beginPath(); ctx.ellipse(sd * 38, 0, 8, 11 * (1 - (o.blink || 0)) + 1, 0, 0, 7); ctx.fill(); brush(cr([[sd * 18, -36], [sd * 38, -44], [sd * 58, -38]]), { w: 8, c: HAIR }); });
  brush(cr([[-14, 50], [0, 56], [14, 50]]), { w: 6, c: '#1c0f0b' });
  const sm = o.smile == null ? .6 : o.smile;
  brush(cr([[-30, 88 - sm * 8], [0, 92 + sm * 4], [30, 88 - sm * 8]]), { w: 7, c: '#1c0f0b' });
  brush(cr([[-100, -30], [-100, 60], [-60, 125], [0, 148], [60, 125], [100, 60], [100, -30]], false, 8), { w: 6, c: '#170e0a' });
}

// ---------- OBJETS ----------
function drawCar(x, y, s, k = 1, col = '#d8dde0') { // berline vue de côté, repère : bas centre
  withT(x, y, s, 0, () => {
    const body = cr([[-460, -60], [-455, -150], [-380, -175], [-250, -190], [-160, -290], [120, -295], [230, -195], [420, -175], [470, -120], [465, -60]], true);
    if (k > .5) wash(body, col, { a: .9 * (k - .5) * 2 });
    ink(body, { w: 4, k: clamp(k * 1.6), c: o_ink() });
    const win = cr([[-140, -270], [110, -275], [195, -200], [-215, -195]], true);
    if (k > .6) wash(win, '#7fa3b8', { a: .7 });
    ink(win, { w: 3, k: clamp(k * 1.6 - .3), c: o_ink() });
    ink(seg2(-20, -275, -25, -195), { w: 3, k: clamp(k * 2 - 1), c: o_ink() });
    [-290, 290].forEach((wx, i) => { const wl = ell(wx, -60, 72, 72); if (k > .5) wash(wl, '#2a2522', { a: .95 }); ink(wl, { w: 4, k: clamp(k * 1.6 - .2 - i * .1), c: o_ink() }); ink(ell(wx, -60, 34, 34), { w: 3, k: clamp(k * 2 - 1), c: o_ink() }); });
    ink(seg2(-400, -120, 420, -125), { w: 2, a: .5, k: clamp(k * 2 - 1), c: o_ink() });
    if (k > .9) { glow(-180, -240, 60, 'rgba(255,255,255,1)', .5); glow(440, -140, 30, 'rgba(255,240,180,1)', .6); }
  });
}
let OINK = null; const o_ink = () => OINK || INK;
function drawHouse(x, y, s, k = 1) { // villa à étage, repère : bas centre
  withT(x, y, s, 0, () => {
    const c = o_ink(), K = i => clamp(k * 2.2 - i * .18);
    const g = rect(-430, -330, 860, 330);
    const f1 = rect(-380, -620, 760, 290);
    const roof = dens([[-450, -620], [0, -800], [450, -620], [-450, -620]], 16);
    if (k > .5) { wash(g, '#f2e3c4', { a: .9 * (k - .5) * 2 }); wash(f1, '#f2e3c4', { a: .9 * (k - .5) * 2 }); wash(roof, '#b4532a', { a: .9 * (k - .5) * 2 }); }
    ink(g, { w: 4, k: K(0), c }); ink(f1, { w: 4, k: K(1), c }); ink(roof, { w: 4.5, k: K(2), c });
    ink(dens([[-460, -330], [460, -330]]), { w: 6, k: K(2), c });
    [-300, -150, 150, 300].forEach((wx, i) => { const w1 = rect(wx - 45, -560, 90, 150); if (k > .7) wash(w1, '#8fb2c4', { a: .7 }); ink(w1, { w: 3, k: K(3 + i * .2), c }); const w2 = rect(wx - 45, -270, 90, 150); if (k > .7) wash(w2, '#8fb2c4', { a: .7 }); ink(w2, { w: 3, k: K(3 + i * .2), c }); });
    const door = dens([[-55, 0], [-55, -210], [0, -250], [55, -210], [55, 0]], 14); if (k > .7) wash(door.concat([[-55, 0]]), '#7a4a2c', { a: .9 }); ink(door, { w: 3.5, k: K(4), c });
    for (let i = -6; i <= 6; i++) ink(seg2(i * 55, -330, i * 55, -380), { w: 2.5, k: K(4.5), c });
    ink(dens([[-400, -380], [400, -380]]), { w: 3, k: K(4.5), c });
    [-1, 1].forEach(sd => { ink(seg2(sd * 120, 0, sd * 120, -330), { w: 6, k: K(4), c }); });
  });
}
function drawSack(x, y, s, label) { withT(x, y, s, 0, () => { const sk = cr([[-60, 0], [-70, -120], [-50, -170], [50, -170], [70, -120], [60, 0]], true); wash(sk, '#efe7d2', { a: .95, mode: 'source-over' }); ink(sk, { w: 3, c: o_ink() }); ink(cr([[-50, -170], [0, -185], [50, -170]]), { w: 3, c: o_ink() }); if (label) txt(label, 0, -70, { font: '700 34px Kalam', c: '#8a3a1c' }); }); }
function drawBasket(x, y, s) { withT(x, y, s, 0, () => { const b = cr([[-80, 0], [-95, -90], [95, -90], [80, 0]], true); wash(b, '#c99a52', { a: .9 }); for (let i = 0; i < 4; i++) ink(seg2(-90 + i * 4, -20 - i * 20, 90 - i * 4, -20 - i * 20), { w: 2, a: .5, c: o_ink() }); ink(b, { w: 3, c: o_ink() }); [[-40, -110, '#c8402a'], [10, -118, '#e0a020'], [55, -108, '#7a9a3a'], [-10, -100, '#c8402a']].forEach(([a, bb, cc]) => { const f = ell(a, bb, 26, 22); wash(f, cc, { a: .9 }); ink(f, { w: 2.4, c: o_ink() }); }); }); }
function drawPhone(x, y, s, rot, screenFn) {
  withT(x, y, s, rot, () => {
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 12;
    ctx.fillStyle = '#1b1a1d'; ctx.beginPath(); ctx.roundRect(-170, -340, 340, 680, 42); ctx.fill(); ctx.restore();
    ctx.fillStyle = '#f6f4ef'; ctx.beginPath(); ctx.roundRect(-152, -318, 304, 636, 30); ctx.fill();
    ctx.save(); ctx.beginPath(); ctx.roundRect(-152, -318, 304, 636, 30); ctx.clip(); if (screenFn) screenFn(); ctx.restore();
    ink(rrect(-170, -340, 340, 680, 42), { w: 3.5 });
    ctx.fillStyle = '#1b1a1d'; ctx.beginPath(); ctx.roundRect(-40, -312, 80, 16, 8); ctx.fill();
  });
}
function drawEnvelope(x, y, s, rot, label) {
  withT(x, y, s, rot, () => {
    const e = rect(-150, -95, 300, 190); wash(e, '#e8d6a8', { a: .97, mode: 'source-over' }); ink(e, { w: 3 });
    ink(cr([[-150, -95], [0, 10], [150, -95]]), { w: 2.6 });
    if (label) txt(label, 0, 70, { font: '700 36px Kalam', c: '#6b3a1c' });
  });
}
function drawGate(x, y, s) { // portail d'entreprise générique, repère : bas centre
  withT(x, y, s, 0, () => {
    [-1, 1].forEach(sd => { const p = rect(sd * 330 - 45, -620, 90, 620); wash(p, '#c9bfa8', { a: .9 }); ink(p, { w: 3.5 }); hatch(p, { a: .2 }); });
    const g = rect(-285, -520, 570, 520); for (let i = 0; i <= 12; i++) ink(seg2(-285 + i * 47.5, -520, -285 + i * 47.5, 0), { w: 4, c: '#3c3a36' });
    ink(dens([[-285, -520], [285, -520]]), { w: 6 }); ink(dens([[-285, -260], [285, -260]]), { w: 5 });
    const sign = rect(-200, -720, 400, 90); wash(sign, '#3c4a5a', { a: .95 }); ink(sign, { w: 3 });
    ink(seg2(-150, -688, 150, -688), { w: 6, c: '#d8d2c0', a: .8 }); ink(seg2(-110, -658, 110, -658), { w: 4, c: '#d8d2c0', a: .6 });
  });
}
function drawHelmetIcon(x, y, s) { withT(x, y, s, 0, () => { const hm = cr([[-90, 0], [-80, -70], [-30, -115], [30, -115], [80, -70], [90, 0]], true); wash(hm, '#f5b800', { a: .95 }); ink(hm, { w: 4 }); ink(dens([[-110, 0], [110, 0]]), { w: 9 }); ink(seg2(0, -115, 0, -20), { w: 3, a: .5 }); }); }
function drawTruck(x, y, s, k = 1) { // tombereau (dumper) vu de côté, repère : bas centre
  withT(x, y, s, 0, () => {
    const c = o_ink();
    const bed = cr([[-420, -260], [-460, -470], [200, -470], [230, -300], [120, -260]], true); wash(bed, '#e0a618', { a: .9 }); ink(bed, { w: 4, c, k });
    const cab = cr([[160, -260], [160, -420], [300, -420], [360, -320], [380, -260]], true); wash(cab, '#e0a618', { a: .9 }); ink(cab, { w: 4, c, k });
    ink(rect(200, -400, 100, 80), { w: 3, c, k }); wash(rect(200, -400, 100, 80), '#7fa3b8', { a: .7 });
    ink(dens([[-440, -260], [400, -260]]), { w: 6, c, k });
    [-300, 260].forEach(wx => { const wl = ell(wx, -120, 125, 125); wash(wl, '#2a2522', { a: .95 }); ink(wl, { w: 4, c, k }); ink(ell(wx, -120, 55, 55), { w: 3, c, k }); });
  });
}
function qmark(x, y, s, k = 1, col = '#b4532a') { withT(x, y, s, 0, () => { ink(cr([[-40, -60], [-30, -110], [20, -125], [55, -90], [40, -40], [5, -10], [0, 30]], false, 10), { w: 13, c: col, k, passes: 2, j: 2 }); if (k > .95) { ctx.fillStyle = col; ctx.beginPath(); ctx.arc(0, 75, 12, 0, 7); ctx.fill(); } }); }
