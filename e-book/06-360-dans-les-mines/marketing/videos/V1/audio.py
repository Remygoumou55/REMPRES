# Musique originale + effets sonores, synthétisés en code (aucun son emprunté)
import numpy as np, scipy.signal as ss, wave
SR = 44100; DUR = 48.5; N = int(SR * DUR)
rng = np.random.default_rng(7)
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

M = np.zeros((N, 2))
beat = .6  # 100 BPM
# A — le rêve (0 – 8,7) : kalimba lumineuse en do majeur
chords = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]
arp = [0, 2, 1, 2, 0, 2, 1, 2]
for bar in range(4):
    t0 = .2 + bar * 2.4; ch = chords[bar % 4]
    add(M, pad([c - 12 for c in ch], 2.6, .9), t0)
    for i, a in enumerate(arp):
        tt = t0 + i * .3
        if tt < 8.6: add(M, kalimba(ch[a] + 12, 1.2, .55 + .1 * (i % 2 == 0)), tt, pan=(-.3 if i % 2 else .3))
for k in range(16):
    tt = 2.45 + k * beat
    if tt < 8.6:
        if k % 2 == 0: add(M, kick(.45), tt)
        add(M, bass(chords[int((tt - .2) // 2.4) % 4][0] - 24, .5, .6), tt)
        for s in range(4): add(M, shaker(.6 + .4 * (s % 2 == 0)), tt + s * .15, pan=.4)
# coupure "Mais…" : on étouffe la fin du rêve
cut = int(8.85 * SR); fade = int(.25 * SR); M[cut - fade:cut] *= np.linspace(1, 0, fade)[:, None]; M[cut:] = 0
# B — le doute (9,1 – 13,4) : bourdon grave + battements de cœur
add(M, drone([33, 40], 4.6, 1.), 9.05)
for k in range(4):
    tt = 9.6 + k * 1.1; add(M, kick(.5), tt); add(M, kick(.3), tt + .22)
# C — la situation s'aggrave (13,4 – 25,6) : ostinato tendu en la mineur, qui monte
osti = [45, 48, 52, 48, 45, 50, 53, 50]
for k in range(int((25.55 - 13.5) / .3)):
    tt = 13.5 + k * .3; lvl = .35 + .5 * (tt - 13.5) / 12
    add(M, kalimba(osti[k % 8] - 0, .5, lvl * .7), tt, pan=-.2)
    add(M, tick(.5 + .5 * (k % 2 == 0)), tt, pan=.5)
    if k % 4 == 0: add(M, bass(osti[k % 8] - 12, .5, lvl), tt)
    if tt > 20.4 and k % 2 == 0: add(M, kick(.35 + .3 * lvl), tt)
for k, ch in enumerate([[45, 48, 52, 59], [41, 45, 48, 55], [43, 47, 50, 57], [40, 44, 47, 52]]):
    add(M, pad(ch, 3.2, .9, 5), 13.4 + k * 3.05)
cut = int(25.6 * SR); fade = int(.15 * SR); M[cut - fade:cut] *= np.linspace(1, 0, fade)[:, None]; M[cut:] = 0
add(M, lowpiano(33, 3.5, .9), 25.68)
# D — l'espoir (27,5 – 31,55)
add(M, pad([53, 57, 60, 64], 2.2, .8), 27.5); add(M, pad([55, 60, 64, 67], 2.3, .8), 29.5)
for i, m in enumerate([72, 76, 79, 76, 81, 79, 84]):
    add(M, kalimba(m, 1.6, .45), 27.7 + i * .55, pan=(-.3 if i % 2 else .3))
add(M, riser(1.6, 1.), 30.0)
# E/F — la solution puis l'offre (31,55 – fin) : groove afro lumineux
prog_ = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]
mel = [79, 76, 74, 76, 79, 81, 79, 76, 74, 72, 74, 76, 74, 72, 69, 72]
t0 = 31.55; k = 0
while t0 + k * beat < 46.6:
    tt = t0 + k * beat; ch = prog_[(k // 4) % 4]
    add(M, kick(.7), tt)
    if k % 2 == 1: add(M, clap(.8), tt)
    for s in range(4): add(M, shaker(.7 + .5 * (s == 2)), tt + s * .15, pan=.4)
    add(M, bass(ch[0] - 24, .3, .8), tt); add(M, bass(ch[0] - 24 + (7 if k % 2 else 0), .25, .5), tt + .45)
    if k % 4 == 0: add(M, pad([c - 12 for c in ch], 2.5, .8), tt)
    add(M, kalimba(mel[k % 16], 1.0, .5), tt, pan=.25); add(M, kalimba(mel[(k + 5) % 16] - 12, .8, .3), tt + .3, pan=-.25)
    if tt > 40: add(M, bell(84 + (k % 3) * 2, .5, .6), tt + .15, pan=-.4); add(M, bell(86, .4, .4), tt + .45, pan=.4)
    k += 1
add(M, pad([48, 55, 60, 64, 67, 72], 2.4, 1.3, 7), 46.4)
for i, m in enumerate([72, 76, 79, 84]): add(M, kalimba(m, 2., .5), 46.4 + i * .08)
# réverbération (réponse impulsionnelle synthétique)
ir_t = t_(2.2); ir = rng.standard_normal((len(ir_t), 2)) * np.exp(-ir_t / .55)[:, None]; ir[:, 0] = lp(ir[:, 0], 6000); ir[:, 1] = lp(ir[:, 1], 6000)
wet = np.stack([ss.fftconvolve(M[:, c], ir[:, c])[:N] for c in range(2)], 1)
M = M + .12 * wet / np.max(np.abs(wet)) * np.max(np.abs(M))
M[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))[:, None]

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
add(S, crickets(2.5, 1.), 0)
add(S, whoosh(.55, 200, 4000, 1.), 1.95); add(S, chime(.7), 2.4)
for tt in (2.5, 3.6, 4.97, 6.2, 7.75): add(S, scribble(.7, .9), tt, pan=rng.uniform(-.4, .4))
add(S, pop(.5, 96), 2.9)
for i in range(3): add(S, pop(.45, 79 + i * 3), 6.65 + i * .25)
add(S, whoosh(.45, 3000, 200, .9), 8.7); add(S, thud(.8, 55), 9.12)
for tt in (9.93, 11.13, 12.38): add(S, paper(1.), tt); add(S, pop(.4, 72), tt + .02)
add(S, whoosh(.3, 400, 2500, .6), 13.25)
for tt in (13.8, 14.05, 14.25, 14.45, 14.62, 14.78): add(S, paper(1.1, .1), tt + .2, pan=rng.uniform(-.3, .3))
add(S, whoosh(.4, 300, 3000, .8), 14.9)
for k in range(5): add(S, tick(1.4), 15.25 + k * .25, pan=.5)
add(S, pop(.4, 60), 15.45)
add(S, whoosh(.4, 2000, 400, .5), 16.45)
for i in range(10): add(S, pop(.25, 76 + (i * 5) % 12), 17.9 + i * .16, pan=rng.uniform(-.6, .6))
add(S, whoosh(1.2, 500, 1500, .5), 17.95)
add(S, whoosh(.3, 400, 2500, .6), 20.05)
for k in range(5): add(S, flip(.7), 20.5 + k * .4)
for k in range(6): add(S, thud(.25, 90), 22.55 + k * .3, pan=-.6 + k * .25)
add(S, thud(.6, 40), 23.85)
for k in range(9): add(S, paper(.8, .06), 26.25 + k * .055 + rng.uniform(0, .02), pan=rng.uniform(-.3, .3))
add(S, thud(.4, 80), 27.1)
add(S, whoosh(.6, 200, 900, .5), 27.0)
add(S, scribble(1.7, .9), 30.3); add(S, chime(.4), 31.5)
add(S, thud(.9, 60), 31.93)
for tt, *_ in [(33.10,), (34.46,), (35.41,), (36.37,), (37.65,)]: add(S, flip(.9), tt - .1); add(S, scribble(.2, .6), tt + .05)
add(S, whoosh(.4, 300, 3000, .7), 39.75)
add(S, thud(.8, 60), 40.35)
for i in range(4): add(S, pop(.45, 79 + i * 2), 41.0 + i * .42)
add(S, paper(1.), 41.05)
add(S, thud(1., 50), 43.33); add(S, paper(.8, .2), 43.33)
add(S, pop(.6, 84), 44.5); add(S, pop(.5, 96), 45.12); add(S, chime(.8), 45.45)

def write(fn, X):
    X = X / max(1e-9, np.max(np.abs(X))) * .89
    with wave.open(fn, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X * 32767).astype(np.int16).tobytes())
write('music.wav', M); write('sfx.wav', S)
print('ok')
