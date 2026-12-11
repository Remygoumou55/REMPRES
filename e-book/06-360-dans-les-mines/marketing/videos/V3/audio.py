# Musique originale + effets sonores, synthétisés en code (aucun son emprunté)
import numpy as np, scipy.signal as ss, wave
SR = 44100; DUR = 73.0; N = int(SR * DUR)
rng = np.random.default_rng(31)
def t_(d): return np.arange(int(SR * d)) / SR
def env(d, a=.005, r=None, tau=None):
    t = t_(d); e = np.minimum(1, t / max(a, 1e-4))
    if tau: e *= np.exp(-t / tau)
    if r: e *= np.clip((d - t) / r, 0, 1)
    return e
def add(buf, x, t0, g=1., pan=0.):
    i = int(t0 * SR); j = min(len(buf), i + len(x))
    if j <= i or i < 0: return
    l = np.sqrt((1 - pan) / 2) * 1.414; r = np.sqrt((1 + pan) / 2) * 1.414
    buf[i:j, 0] += x[:j - i] * g * l; buf[i:j, 1] += x[:j - i] * g * r
def lp(x, fc, o=2): b, a = ss.butter(o, fc / (SR / 2)); return ss.lfilter(b, a, x)
def hp(x, fc, o=2): b, a = ss.butter(o, fc / (SR / 2), 'high'); return ss.lfilter(b, a, x)
def bp(x, f1, f2, o=2): b, a = ss.butter(o, [f1 / (SR / 2), f2 / (SR / 2)], 'band'); return ss.lfilter(b, a, x)
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
noise = lambda d: rng.standard_normal(int(SR * d))

# ---------- instruments ----------
def kalimba(m, d=1.4, v=1.):
    f = mtof(m); t = t_(d)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / .55) + .35 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t / .18) + .2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / .04)
    x[:60] *= np.linspace(0, 1, 60); return x * v * .5
def bell(m, d=.6, v=1.):
    f = mtof(m); t = t_(d); return v * .35 * (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t / .12)
def pad(ms, d, v=1., bright=6):
    t = t_(d); x = np.zeros_like(t)
    for m in ms:
        for det in (-.004, .004):
            f = mtof(m) * (1 + det)
            for h in range(1, bright + 1): x += np.sin(2 * np.pi * f * h * t + rng.random() * 6) / h ** 1.6
    e = np.minimum(1, t / .6) * np.clip((d - t) / .8, 0, 1)
    return v * .07 * x * e / len(ms)
def bass(m, d=.5, v=1.):
    f = mtof(m); t = t_(d); x = np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t)
    return v * .5 * x * np.minimum(1, t / .01) * np.exp(-t / .35)
def kick(v=1.):
    t = t_(.45); f = 45 + 90 * np.exp(-t / .045); ph = 2 * np.pi * np.cumsum(f) / SR
    return v * .9 * np.sin(ph) * np.exp(-t / .16)
def shaker(v=1.): x = hp(noise(.09), 6000) * env(.09, .015, tau=.025); return v * .12 * x
def clap(v=1.):
    x = np.zeros(int(SR * .25))
    for k, dt in enumerate((0, .012, .024)): n = bp(noise(.2), 900, 2600) * np.exp(-t_(.2) / (.05 if k < 2 else .12)); i = int(dt * SR); x[i:i + len(n)] += n[:len(x) - i]
    return v * .22 * x
def tick(v=1.): return v * .25 * hp(noise(.02), 7000) * env(.02, .001, tau=.004)
def lowpiano(m, d=3., v=1.):
    f = mtof(m); t = t_(d); x = sum(np.sin(2 * np.pi * f * h * t) / h ** 1.3 * np.exp(-t * h / 1.8) for h in range(1, 7))
    x[:80] *= np.linspace(0, 1, 80); return v * .4 * x
def drone(ms, d, v=1.):
    t = t_(d); x = np.zeros_like(t)
    for m in ms:
        f = mtof(m)
        for h in range(1, 10): x += np.sin(2 * np.pi * f * h * t) / h
    lfo = .5 + .5 * np.sin(2 * np.pi * .25 * t)
    x = lp(x, 400) * (.6 + .4 * lfo)
    return v * .06 * x * np.minimum(1, t / .8) * np.clip((d - t) / .6, 0, 1)
def riser(d, v=1.):
    t = t_(d); n = noise(d); out = np.zeros_like(n); seg = int(SR * .05)
    for i in range(0, len(n), seg):
        fc = 300 + 7000 * (i / len(n)) ** 2; out[i:i + seg] = bp(n[max(0, i - 2000):i + seg], fc * .7, min(fc * 1.3, 20000))[-len(out[i:i + seg]):]
    return v * .08 * out * (t / d) ** 2


# ---------- instruments propres à la V3 (métal, marimba) ----------
def clank(v=1., f0=420):
    t = t_(.5); x = sum(np.sin(2*np.pi*f0*r*t + rng.random()*6) * np.exp(-t/(.18/r**.5)) / r for r in (1, 2.31, 3.97, 5.43, 6.8))
    x += .4 * hp(noise(.5), 3000) * np.exp(-t/.01); return v * .22 * x
def hat(v=1., d=.05): return v * .1 * hp(noise(d), 8000) * np.exp(-t_(d)/(d/4))
def marimba(m, d=1., v=1.):
    f = mtof(m); t = t_(d)
    x = np.sin(2*np.pi*f*t)*np.exp(-t/.4) + .3*np.sin(2*np.pi*f*4*t)*np.exp(-t/.06) + .12*np.sin(2*np.pi*f*9.9*t)*np.exp(-t/.015)
    x[:40] *= np.linspace(0, 1, 40); return v * .45 * x
def heart(v=1.):
    x = np.zeros(int(SR*.6)); a = kick(.8); b = kick(.5); x[:len(a)] += a[:len(x)]; i = int(.2*SR); x[i:i+len(b)] += b[:len(x)-i]; return v * lp(x, 150)
def sub(v=1., d=2.5): t = t_(d); return v * .9 * np.sin(2*np.pi*(38 + 20*np.exp(-t/.08))*t) * np.exp(-t/.7)
def fadecut(X, a, b):
    i, j = int(a*SR), int(b*SR); X[i:j] *= np.linspace(1, 0, j-i)[:, None]; X[j:] = 0

M = np.zeros((N, 2)); B = 60/112
# 0 – 3,1 : l'accroche, impact grave + bourdon tendu
add(M, sub(1.), .05); add(M, drone([38, 45], 3.2, 1.2), 0)
for k in range(6): add(M, clank(.35, 600), .6 + k*B*.5, pan=.4)
fadecut(M, 2.9, 3.15)
# 3,1 – 6,4 : la fierté (marimba majeure, chaleureuse mais courte)
P = np.zeros((N, 2))
for i, m in enumerate([62, 66, 69, 74, 69, 66, 64, 69, 73, 76, 73, 69]):
    add(P, marimba(m, 1., .55), 3.2 + i*B*.5, pan=(.25 if i%2 else -.25))
add(P, pad([50, 54, 57], 1.9, .8), 3.15); add(P, pad([52, 57, 61], 1.6, .8), 4.95)
fadecut(P, 6.15, 6.45); M += P
# 6,4 – 13,45 : tout va très vite (112 BPM, métal, tic-tac)
R = np.zeros((N, 2)); k = 0
while 6.45 + k*B*.5 < 13.4:
    tt = 6.45 + k*B*.5; lvl = .5 + .5*(tt-6.45)/7
    add(R, hat(lvl*(1.3 if k%2 else .8)), tt, pan=.5)
    if k % 2 == 0: add(R, kick(.55*lvl), tt); add(R, bass(38 if (k//8)%2==0 else 41, .3, .6*lvl), tt)
    if k % 4 == 2: add(R, clank(.5*lvl, 380), tt, pan=-.3)
    add(R, marimba([62, 65, 69, 65][k%4] + (3 if (k//8)%2 else 0), .4, .25*lvl), tt, pan=-.2)
    k += 1
add(R, riser(2.5, 1.), 10.9); fadecut(R, 13.3, 13.47); M += R
# 13,45 – 22,2 : le chef, le jargon (boucle industrielle qui s'étouffe)
I = np.zeros((N, 2)); k = 0
while 13.5 + k*B*.5 < 22.15:
    tt = 13.5 + k*B*.5
    if k % 4 == 0: add(I, kick(.6), tt)
    if k % 4 == 2: add(I, clank(.6, 300), tt)
    if k % 2 == 1: add(I, hat(.8), tt, pan=.4)
    if k % 8 == 0: add(I, pad([38, 41, 45, 48], 4*B+.3, .9, 4), tt)
    k += 1
i0 = int(19.3*SR)  # la tête qui tourne : passe-bas progressif + désaccord
seg = I[i0:int(22.2*SR)].copy()
for c in range(2): seg[:, c] = lp(seg[:, c], 700)
w = np.linspace(0, 1, len(seg))[:, None]; I[i0:int(22.2*SR)] = I[i0:int(22.2*SR)]*(1-w) + seg*w*1.4
add(I, drone([37, 38], 3., 1.3), 19.3)
fadecut(I, 22.0, 22.25); M += I
# 22,2 – 33,4 : le silence qui pèse (bourdon + cœur)
add(M, drone([33, 40], 11.3, 1.1), 22.25)
for k in range(9): add(M, heart(.55 + .04*k), 22.7 + k*1.2)
add(M, lowpiano(45, 3.5, .7), 28.47); add(M, lowpiano(41, 3.5, .6), 31.25)
# 33,4 – 42,45 : on t'observe (horloge + pulsation qui monte)
for k in range(int((42.4-33.5)/.5)):
    tt = 33.5 + k*.5; lvl = .4 + .6*k/18
    add(M, clank(.6*lvl, 1400), tt, pan=(.5 if k%2 else -.5))
    if k % 2 == 0: add(M, heart(1.0*lvl), tt)
add(M, pad([45, 48, 52], 4.5, 1.6), 33.5); add(M, pad([44, 47, 52], 4.4, 1.9), 38.0)
add(M, riser(1.8, 1.2), 40.6); fadecut(M, 42.3, 42.5)
# 42,66 – fin : la solution (groove marimba chaud, majeur)
prog_ = [[57, 61, 64], [54, 57, 61], [50, 54, 57], [52, 56, 59]]
mel = [76, 73, 71, 73, 76, 78, 76, 73, 71, 69, 71, 73, 71, 69, 66, 69]
k = 0; t0 = 42.66
add(M, sub(.7), 42.6); add(M, pad([45, 52, 57, 61], 3., 1.1, 7), 42.6)
while t0 + k*B < 70.6:
    tt = t0 + k*B; ch = prog_[(k//4) % 4]; full = tt > 47.3
    add(M, kick(.65 if full else .3), tt)
    if full and k % 2 == 1: add(M, clap(.7), tt)
    for s in range(2): add(M, hat(.7 + .4*(s==1)), tt + s*B/2, pan=.4)
    add(M, bass(ch[0]-24, .3, .8), tt); add(M, bass(ch[0]-24+7, .2, .45), tt + B*.75)
    if k % 4 == 0: add(M, pad([c-12 for c in ch], 4*B+.4, .75), tt)
    add(M, marimba(mel[k%16], .9, .5), tt, pan=.25)
    if full: add(M, marimba(ch[(k)%3]+12, .5, .3), tt + B/2, pan=-.3)
    if tt > 60.3: add(M, bell(81 + 2*(k%3), .5, .5), tt + B*.25, pan=-.4)
    k += 1
add(M, sub(1.), 70.85); add(M, pad([45, 52, 57, 61, 64, 69], 2.2, 1.4, 7), 70.85)
for i, m in enumerate([69, 73, 76, 81]): add(M, marimba(m, 1.8, .55), 70.85 + i*.07)
ir_t = t_(2.2); ir = rng.standard_normal((len(ir_t), 2)) * np.exp(-ir_t/.5)[:, None]; ir[:, 0] = lp(ir[:, 0], 6000); ir[:, 1] = lp(ir[:, 1], 6000)
wet = np.stack([ss.fftconvolve(M[:, c], ir[:, c])[:N] for c in range(2)], 1)
M = M + .12*wet/np.max(np.abs(wet))*np.max(np.abs(M))
M[-int(1.2*SR):] *= np.linspace(1, 0, int(1.2*SR))[:, None]

# ---------- EFFETS SONORES ----------
S = np.zeros((N, 2))
def whoosh(d=.5, f1=300, f2=3000, v=1.):
    n = noise(d); out = np.zeros_like(n); seg = 1024
    for i in range(0, len(n), seg):
        fc = f1 + (f2 - f1) * i / len(n); out[i:i + seg] = bp(n[max(0, i - 3000):i + seg], fc * .6, min(fc * 1.6, 20000))[-len(out[i:i + seg]):]
    e = np.sin(np.pi * t_(d) / d) ** 2; return v * .35 * out * e
def scribble(d=.6, v=1.):
    n = bp(noise(d), 2000, 6000); am = np.abs(np.interp(t_(d), np.linspace(0, d, int(d * 18)), rng.random(int(d * 18)))) ** 2
    return v * .18 * n * am * np.sin(np.pi * t_(d) / d)
def thud(v=1., f=70): t = t_(.5); return v * .8 * (np.sin(2 * np.pi * np.cumsum(f + 60 * np.exp(-t / .03)) / SR) * np.exp(-t / .12) + .3 * lp(noise(.5), 400) * np.exp(-t / .05))
def paper(v=1., d=.12): return v * .35 * bp(noise(d), 800, 5000) * np.exp(-t_(d) / (d / 4))
def flip(v=1.):
    w = whoosh(.25, 1500, 4000, .7); p = np.zeros_like(w); q = paper(.6, .08); i = int(.15 * SR); p[i:i + len(q)] = q[:len(p) - i]; return v * (w + p)
def pop(v=1., m=84): t = t_(.15); f = mtof(m) * (1 + 2 * np.exp(-t / .01)); return v * .4 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .04)
def chime(v=1.):
    x = np.zeros(int(SR * 1.2))
    for i, m in enumerate([88, 91, 95, 100]): b = bell(m, 1.0, .5); j = int(i * .06 * SR); x[j:j + len(b)] += b[:len(x) - j]
    return v * x
def crickets(d, v=1.):
    t = t_(d); x = np.zeros_like(t)
    for k, f in enumerate((4400, 4700)):
        gate = (np.sin(2 * np.pi * (28 + k * 3) * t) > .3) * (np.sin(2 * np.pi * (1.3 + k * .4) * t + k) > 0)
        x += np.sin(2 * np.pi * f * t) * lp(gate.astype(float), 200)
    return v * .05 * x

def stamp(v=1.):
    x = thud(v, 55); p = paper(.7*v, .1); x[:len(p)] += p; return x
def beep(v=1., m=93, d=.12): t = t_(d); return v*.18*np.sign(np.sin(2*np.pi*mtof(m)*t))*np.minimum(1, (d-t)/.01)*np.minimum(1, t/.005)
def scramble(d, v=1.):
    x = np.zeros(int(SR*d))
    for i in range(int(d*25)): b = beep(.5, rng.integers(70, 100), .03); j = int(i/25*SR); x[j:j+len(b)] += b[:len(x)-j]
    return v * lp(x, 3000)
def rumble(d, v=1.): t = t_(d); return v * .5 * lp(noise(d), 120) * (.7 + .3*np.sin(2*np.pi*1.7*t)) * np.minimum(1, t/.5) * np.clip((d-t)/.6, 0, 1)
def clapcrowd(d, v=1.):
    x = np.zeros(int(SR*d))
    for i in range(int(d*14)): c = clap(rng.uniform(.4, 1)); j = int(rng.uniform(0, d-.25)*SR); x[j:j+len(c)] += c
    return v * x
add(S, whoosh(.35, 3000, 300, 1.), 1.2); add(S, stamp(1.), 1.55)
add(S, scribble(.9, .9), 3.35)
add(S, clapcrowd(1.6, .7), 4.6); add(S, pop(.35, 88), 4.7)
add(S, rumble(3.8, 1.), 6.55)
for tt in (10.4, 11.2, 12.5): add(S, whoosh(.25, 600, 5000, .7), tt - .2); add(S, beep(.6, 93), tt + .1)
add(S, whoosh(.3, 400, 2500, .6), 13.4)
for tt in (14.89, 15.71, 16.77, 17.2, 17.5): add(S, pop(.5, 74 + int(tt*7) % 10), tt)
add(S, scramble(2.4, .7), 19.4)
add(S, whoosh(.5, 3000, 150, .7), 22.1); add(S, thud(.5, 45), 22.38)
add(S, whoosh(1.2, 200, 700, .45), 26.0)
add(S, stamp(1.), 29.8)
add(S, paper(.8, .2), 31.25)
add(S, whoosh(.3, 400, 2500, .6), 33.35)
for tt in (34.2, 35.0, 35.8, 36.6): add(S, scribble(.35, .6), tt)
add(S, scribble(.4, .8), 37.44); add(S, scribble(.4, .8), 39.18)
for k in range(4): add(S, thud(.45, 70 - k*6), 40.6 + k*.35, pan=-.4 + k*.25)
add(S, thud(1., 50), 42.55); add(S, chime(.7), 42.7)
for tt in (47.35, 48.6, 49.95, 51.3, 53.1): add(S, flip(.8), tt)
add(S, whoosh(.4, 300, 2000, .5), 55.85)
add(S, whoosh(.3, 400, 2500, .6), 60.15)
add(S, pop(.5, 84), 60.9)
for i in range(3): add(S, pop(.45, 79 + i*3), 62.2 + i*.25)
add(S, stamp(.9), 63.85)
add(S, pop(.6, 91), 65.6); add(S, pop(.4, 96), 65.75)
add(S, stamp(1.), 68.9); add(S, chime(.6), 69.05)

def write(fn, X):
    X = X / max(1e-9, np.max(np.abs(X))) * .89
    with wave.open(fn, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X * 32767).astype(np.int16).tobytes())
write('music.wav', M); write('sfx.wav', S)
print('ok')
