// ===== Moteur "carnet de croquis vivant" =====
const W = 1080, H = 1920, FPS = 30;
const cv = document.getElementById('cv');
const ctx = cv.getContext('2d');
let T = 0;                 // temps global (s)
let BO = 0;                // image de "boil" (trait qui vibre comme un dessin animé fait main)

// --- hasard déterministe ---
function hh(a, b, c) {
  let h = (a * 374761393 + b * 668265263 + (c || 0) * 2147483647) | 0;
  h = (h ^ (h >>> 13)) * 1274126177 | 0;
  h = h ^ (h >>> 16);
  return ((h >>> 0) % 100000) / 100000;
}
function mulberry(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// --- maths ---
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k); return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const easeOut = k => 1 - Math.pow(1 - clamp(k), 3);
const easeIn = k => Math.pow(clamp(k), 3);
const back = k => { k = clamp(k); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(k - 1, 3) + c1 * Math.pow(k - 1, 2); };
const prog = (t0, t1) => clamp((T - t0) / (t1 - t0));
const win = (t0, t1) => T >= t0 && T < t1;

// --- formes (listes de points) ---
function cr(p, closed = false, seg = 8) { // Catmull-Rom -> polyligne dense
  const out = [], n = p.length;
  if (n < 3) return dens(p, 10);
  const get = i => closed ? p[(i + n) % n] : p[clamp(i, 0, n - 1)];
  const last = closed ? n : n - 1;
  for (let i = 0; i < last; i++) {
    const p0 = get(i - 1), p1 = get(i), p2 = get(i + 1), p3 = get(i + 2);
    for (let s = 0; s < seg; s++) {
      const t = s / seg, t2 = t * t, t3 = t2 * t;
      out.push([
        .5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
        .5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)]);
    }
  }
  if (!closed) out.push(p[n - 1]);
  return out;
}
function dens(p, step = 14) {
  const out = [];
  for (let i = 0; i < p.length - 1; i++) {
    const [x1, y1] = p[i], [x2, y2] = p[i + 1];
    const d = Math.hypot(x2 - x1, y2 - y1), n = Math.max(1, Math.ceil(d / step));
    for (let s = 0; s < n; s++) out.push([lerp(x1, x2, s / n), lerp(y1, y2, s / n)]);
  }
  out.push(p[p.length - 1]);
  return out;
}
const ell = (cx, cy, rx, ry, n = 36, a0 = 0, a1 = Math.PI * 2) => { const o = []; for (let i = 0; i <= n; i++) { const a = lerp(a0, a1, i / n); o.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return o; };
const rect = (x, y, w, h) => dens([[x, y], [x + w, y], [x + w, y + h], [x, y + h], [x, y]], 16);
const rrect = (x, y, w, h, r) => { const o = []; const c = (cx, cy, a0) => { for (let i = 0; i <= 6; i++) { const a = a0 + i / 6 * Math.PI / 2; o.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); } };
  c(x + w - r, y + r, -Math.PI / 2); c(x + w - r, y + h - r, 0); c(x + r, y + h - r, Math.PI / 2); c(x + r, y + r, Math.PI); o.push(o[0]); return dens(o, 16); };
const seg2 = (x1, y1, x2, y2) => dens([[x1, y1], [x2, y2]], 14);
const tr = (p, dx, dy, s = 1, rot = 0) => p.map(([x, y]) => { const c = Math.cos(rot), si = Math.sin(rot); return [dx + (x * c - y * si) * s, dy + (x * si + y * c) * s]; });
function plen(p) { let L = 0; for (let i = 1; i < p.length; i++) L += Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); return L; }

// --- trait de crayon / encre ---
// o: {c: couleur, w: épaisseur, a: alpha, j: amplitude de vibration, k: progression 0..1, passes, salt}
function ink(p, o = {}) {
  const c = o.c || '#2a2420', w = o.w || 3.2, a = o.a == null ? .9 : o.a, j = o.j == null ? 1.6 : o.j;
  const k = o.k == null ? 1 : o.k, passes = o.passes || 2, salt = o.salt || 1;
  if (k <= 0 || p.length < 2) return;
  let pts = p;
  if (k < 1) { const L = plen(p) * k; let acc = 0; pts = [p[0]]; for (let i = 1; i < p.length; i++) { const d = Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); if (acc + d >= L) { const r = (L - acc) / d; pts.push([lerp(p[i - 1][0], p[i][0], r), lerp(p[i - 1][1], p[i][1], r)]); break; } acc += d; pts.push(p[i]); } }
  ctx.save();
  ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.strokeStyle = c;
  for (let ps = 0; ps < passes; ps++) {
    ctx.globalAlpha = a * (ps ? .45 : 1);
    ctx.lineWidth = w * (ps ? .6 : 1);
    ctx.beginPath();
    for (let i = 0; i < pts.length; i++) {
      const jx = (hh(i, BO, salt + ps * 7) - .5) * 2 * j * (ps ? 1.8 : 1), jy = (hh(i + 99, BO, salt + ps * 13) - .5) * 2 * j * (ps ? 1.8 : 1);
      const x = pts[i][0] + jx, y = pts[i][1] + jy;
      i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    }
    ctx.stroke();
  }
  ctx.restore();
}
// trait "pinceau" à épaisseur variable (pour les contours de visage)
function brush(p, o = {}) {
  const c = o.c || '#2a2420', w = o.w || 5, a = o.a == null ? .95 : o.a, k = o.k == null ? 1 : o.k;
  const n = Math.max(2, Math.floor(p.length * k));
  ctx.save(); ctx.strokeStyle = c; ctx.globalAlpha = a; ctx.lineCap = 'round';
  const J = i => [(hh(i, BO, 9) - .5) * 1.2, (hh(i, BO, 11) - .5) * 1.2];
  for (let i = 0; i < n - 1; i++) {
    const t = i / (p.length - 1), r = w * (0.4 + 0.6 * Math.sin(Math.PI * t));
    const j0 = J(i), j1 = J(i + 1);
    ctx.lineWidth = r; ctx.beginPath(); ctx.moveTo(p[i][0] + j0[0], p[i][1] + j0[1]); ctx.lineTo(p[i + 1][0] + j1[0], p[i + 1][1] + j1[1]); ctx.stroke();
  }
  ctx.restore();
}

// --- lavis d'aquarelle ---
function pathOf(p) { const P = new Path2D(); p.forEach(([x, y], i) => i ? P.lineTo(x, y) : P.moveTo(x, y)); P.closePath(); return P; }
function wash(p, color, o = {}) {
  const a = o.a == null ? .95 : o.a, off = o.off == null ? 5 : o.off, k = o.k == null ? 1 : o.k;
  if (k <= 0) return;
  ctx.save();
  ctx.globalCompositeOperation = o.mode || 'source-over';
  const dx = (hh(1, BO, 3) - .5) * 2 + off * .6, dy = (hh(2, BO, 3) - .5) * 2 + off * .4;
  ctx.translate(dx, dy);
  const P = pathOf(p);
  if (k < 1) { // l'aquarelle "coule" de haut en bas
    let y0 = Infinity, y1 = -Infinity; p.forEach(q => { y0 = Math.min(y0, q[1]); y1 = Math.max(y1, q[1]); });
    ctx.beginPath(); ctx.rect(-5000, y0 - 10, 10000, (y1 - y0 + 20) * k); ctx.clip();
  }
  ctx.globalAlpha = a; ctx.fillStyle = color; ctx.fill(P);
  // bord plus foncé (effet de séchage de l'aquarelle)
  ctx.globalAlpha = a * .35; ctx.lineWidth = 5; ctx.strokeStyle = color; ctx.filter = 'blur(1.5px)'; ctx.stroke(P);
  ctx.filter = 'none';
  // grain
  if (!o.nograin) { ctx.globalAlpha = .18 * a; ctx.fillStyle = GRAIN_PAT; ctx.fill(P); }
  ctx.restore();
}
function hatch(p, o = {}) {
  const ang = o.ang == null ? -0.9 : o.ang, sp = o.sp || 11, c = o.c || '#2a2420', a = o.a == null ? .35 : o.a, w = o.w || 1.6, k = o.k == null ? 1 : o.k;
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity; p.forEach(([x, y]) => { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); });
  ctx.save(); ctx.clip(pathOf(p));
  ctx.strokeStyle = c; ctx.lineWidth = w; ctx.globalAlpha = a; ctx.lineCap = 'round';
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, R = Math.hypot(x1 - x0, y1 - y0) / 2 + 20;
  const ca = Math.cos(ang), sa = Math.sin(ang);
  const n = Math.floor(2 * R / sp);
  for (let i = 0; i < n * k; i++) {
    const d = -R + i * sp + (hh(i, BO, 77) - .5) * 3;
    const ox = cx - sa * d, oy = cy + ca * d;
    ctx.beginPath(); ctx.moveTo(ox - ca * R, oy - sa * R); ctx.lineTo(ox + ca * R + (hh(i, BO, 4) - .5) * 6, oy + sa * R); ctx.stroke();
  }
  ctx.restore();
}
function glow(x, y, r, color, a = .5) {
  ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = a;
  const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, color); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore();
}
function shade(x, y, r, color, a = .3) { // tache sombre douce (multiply)
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = a;
  const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, color); g.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore();
}

// --- papier ---
let PAPER, GRAIN_PAT, PAPER_DARK;
function makePaper() {
  const mk = (base, fib) => {
    const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
    g.fillStyle = base; g.fillRect(0, 0, W, H);
    const id = g.getImageData(0, 0, W, H), d = id.data, R = mulberry(7);
    for (let i = 0; i < d.length; i += 4) { const n = (R() - .5) * 18; d[i] += n; d[i + 1] += n; d[i + 2] += n * .9; }
    g.putImageData(id, 0, 0);
    // taches et fibres
    for (let i = 0; i < 70; i++) { const x = R() * W, y = R() * H, r = 60 + R() * 260; const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(${fib},${.03 + R() * .04})`); gr.addColorStop(1, `rgba(${fib},0)`); g.fillStyle = gr; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
    g.strokeStyle = `rgba(${fib},.08)`; g.lineWidth = .8;
    for (let i = 0; i < 900; i++) { const x = R() * W, y = R() * H, a = R() * 7, l = 4 + R() * 16; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l / 2 + R() * 3, y + Math.sin(a) * l / 2, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
    // vignette
    const v = g.createRadialGradient(W / 2, H / 2, H * .3, W / 2, H / 2, H * .75); v.addColorStop(0, 'rgba(60,40,20,0)'); v.addColorStop(1, 'rgba(60,40,20,.28)'); g.fillStyle = v; g.fillRect(0, 0, W, H);
    return c;
  };
  PAPER = mk('#efe4cc', '90,70,40');
  PAPER_DARK = mk('#2b2723', '0,0,0');
  const gc = document.createElement('canvas'); gc.width = 256; gc.height = 256; const gg = gc.getContext('2d'); const id = gg.createImageData(256, 256); const R = mulberry(3);
  for (let i = 0; i < id.data.length; i += 4) { const v = 120 + R() * 135; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 255; }
  gg.putImageData(id, 0, 0); GRAIN_PAT = ctx.createPattern(gc, 'repeat');
}

// --- images ---
const IMG = {};
function loadImages(list) { return Promise.all(list.map(n => new Promise(r => { const i = new Image(); i.onload = () => { IMG[n] = i; r(); }; i.src = '../pages/' + n + '.jpg'; }))); }

// --- photo/page "scotchée" sur le carnet ---
function taped(img, x, y, w, rot = 0, o = {}) {
  const h = w * img.height / img.width, a = o.a == null ? 1 : o.a;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(rot);
  ctx.shadowColor = 'rgba(40,25,10,.35)'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 14;
  ctx.fillStyle = '#fff'; ctx.fillRect(-w / 2 - 10, -h / 2 - 10, w + 20, h + 20);
  ctx.shadowColor = 'transparent';
  ctx.drawImage(img, -w / 2, -h / 2, w, h);
  if (!o.notape) { tape(-w / 2 + 30, -h / 2 - 6, -0.5); tape(w / 2 - 30, -h / 2 - 6, 0.5); }
  ctx.restore();
}
function tape(x, y, r) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(r); ctx.globalAlpha *= .75; ctx.fillStyle = '#e9dcae';
  ctx.beginPath(); ctx.moveTo(-55, -16); for (let i = 0; i <= 8; i++) ctx.lineTo(-55 + i * 13.75, -16 + (i % 2 ? -3 : 0)); ctx.lineTo(55, 16); for (let i = 8; i >= 0; i--) ctx.lineTo(-55 + i * 13.75, 16 + (i % 2 ? 3 : 0)); ctx.closePath(); ctx.fill();
  ctx.restore();
}

// --- caméra ---
function cam(x, y, z, rot = 0) { ctx.translate(W / 2, H / 2); ctx.rotate(rot); ctx.scale(z, z); ctx.translate(-x, -y); }

// --- texte ---
function txt(s, x, y, o = {}) {
  ctx.save();
  ctx.font = o.font || '700 64px Kalam'; ctx.fillStyle = o.c || '#231d18'; ctx.textAlign = o.align || 'center'; ctx.textBaseline = 'alphabetic';
  ctx.globalAlpha = o.a == null ? 1 : o.a;
  if (o.rot) { ctx.translate(x, y); ctx.rotate(o.rot); x = 0; y = 0; }
  if (o.stroke) { ctx.lineWidth = o.stroke; ctx.strokeStyle = o.sc || '#fff'; ctx.lineJoin = 'round'; ctx.strokeText(s, x, y); }
  ctx.fillText(s, x, y); ctx.restore();
}
function marker(x1, y, x2, o = {}) { // trait de surligneur jaune sous un mot
  const k = o.k == null ? 1 : o.k; if (k <= 0) return;
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = o.a || .85; ctx.fillStyle = o.c || '#f5b800';
  const xe = lerp(x1, x2, easeOut(k)), hgt = o.h || 26;
  ctx.beginPath(); ctx.moveTo(x1 - 6, y - hgt / 2 + 3); ctx.lineTo(xe + 6, y - hgt / 2 - 2); ctx.lineTo(xe + 4, y + hgt / 2); ctx.lineTo(x1 - 4, y + hgt / 2 + 2); ctx.closePath(); ctx.fill(); ctx.restore();
}
// bande de papier déchiré
function tornStrip(x, y, w, h, rot = 0, color = '#f7f0de', a = 1, seed = 1) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha = a;
  ctx.shadowColor = 'rgba(30,20,10,.3)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 6;
  ctx.fillStyle = color; ctx.beginPath();
  const R = mulberry(seed); const n = Math.ceil(w / 14);
  ctx.moveTo(-w / 2, -h / 2);
  for (let i = 0; i <= n; i++) ctx.lineTo(-w / 2 + i * w / n, -h / 2 + (R() - .5) * 8);
  for (let i = 0; i <= 6; i++) ctx.lineTo(w / 2 + (R() - .5) * 8, -h / 2 + i * h / 6);
  for (let i = n; i >= 0; i--) ctx.lineTo(-w / 2 + i * w / n, h / 2 + (R() - .5) * 10);
  for (let i = 6; i >= 0; i--) ctx.lineTo(-w / 2 + (R() - .5) * 8, -h / 2 + i * h / 6);
  ctx.closePath(); ctx.fill(); ctx.restore();
}
