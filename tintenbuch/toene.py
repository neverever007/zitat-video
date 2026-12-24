"""Klangbaukasten der Tintenbuch-Reihe (scipy, eigene Synthese): Instrumente, Geräusche, Mischung. Ein klang.py je Video komponiert damit:
  import os, sys; os.environ["TINTE_ORDNER"] = <ordner>; from toene import *
Spuren: mus (Musik), tro (Schlagwerk), ger (Geräusche). Z[szene] = Beginn, W_("wortfolge") = Wortbeginn, T = Dauer, R = film. Am Ende mischen(stille=[(von, bis)])."""
import json, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
import film as R
SR = 48000; T = R.DAUER; N = int(T * SR); t = np.arange(N) / SR; rng = np.random.default_rng(int.from_bytes(R.O.name.encode(), 'little') % 2 ** 32); hz = lambda n: 440 * 2 ** ((n - 69) / 12); TAU = 2 * np.pi
Z = {n: s for n, s, *_ in R.S}; W_ = lambda p: R.WORTE[R.ab(p)][1]
def fil(x, a, art, o=2): return sosfilt(butter(o, a, art, fs=SR, output="sos"), x)
def rein(z, y, s, g=1, p=.5):
    i = int(s * SR)
    if i < 0: y = y[-i:]; i = 0
    n = min(len(y), N - i)
    if n > 0: z[0, i:i + n] += y[:n] * g * np.sqrt(1 - p) * 1.41; z[1, i:i + n] += y[:n] * g * np.sqrt(p) * 1.41
def saege(f, n, st=6, det=.12):
    q = np.arange(n) / SR; return sum(2 * ((f * 2 ** (rng.uniform(-det, det) / 12) * q + rng.random()) % 1) - 1 for _ in range(st)) / st
def trommel(tief=44, l=1.8, schlag=1.0):
    q = np.arange(int(l * SR)) / SR; ph = TAU * np.cumsum(tief + 58 * np.exp(-q / .028)) / SR
    y = np.sin(ph) * np.exp(-q / .42) + .5 * np.sin(1.52 * ph) * np.exp(-q / .2) + .28 * np.sin(2.31 * ph) * np.exp(-q / .12) + schlag * .55 * fil(rng.standard_normal(len(q)), [120, 1900], "band") * np.exp(-q / .035); return np.tanh(1.9 * y) * .7
def blech(n, l=3.2, hart=1.0):
    m = int(l * SR); q = np.arange(m) / SR; x = saege(hz(n), m, 5, .09) + .8 * saege(hz(n + 7), m, 4, .09) + .7 * saege(hz(n + 12), m, 4, .09); hu = np.minimum(1, q / .05) * np.exp(-q / (l * .38))
    y = fil(x, 260, "low") + hu * fil(x, [240, 1500], "band") * 1.1 * hart; return np.tanh(2.2 * y * hu) * .55
def glocke(f, l=7):
    q = np.arange(int(l * SR)) / SR; return sum(a * np.sin(TAU * f * r * q + rng.random() * 6) * np.exp(-q / d) for r, a, d in ((.5, .7, 3.2), (1, 1, 2.4), (1.19, .7, 1.9), (1.5, .4, 1.4), (2, .6, 1.2), (2.74, .3, .7), (3.76, .18, .4), (5.4, .1, .2))) * np.minimum(1, q / .002) * .35
def chor(noten, l, vok=0):
    m = int(l * SR); q = np.arange(m) / SR; y = np.zeros(m)
    for n in noten:
        x = np.zeros(m)
        for _ in range(5): x += 2 * ((np.cumsum(hz(n + rng.uniform(-.1, .1)) * (1 + .004 * np.sin(TAU * rng.uniform(4.6, 5.6) * q + rng.random() * 6))) / SR + rng.random()) % 1) - 1
        y += x / 5
    F = ((430, 1), (780, .55), (2500, .10)) if vok == 0 else ((640, 1), (1080, .6), (2550, .14)); return sum(g * fil(y, [f * .86, f * 1.16], "band") for f, g in F) * np.minimum(1, np.minimum(q / min(1.1, l / 3), (l - q) / min(1.3, l / 3)))
def strich(n, l=.17):
    m = int(l * SR); q = np.arange(m) / SR; return fil(saege(hz(n), m, 4, .08), [160, 2600], "band") * np.minimum(1, q / .008) * np.exp(-q / .07)

mus, tro = np.zeros((2, N)), np.zeros((2, N))
def marsch(a, b, g0, g1, sch=.84):
    z, k = a, 0
    while z < b - .15: u = (z - a) / (b - a); g = g0 + (g1 - g0) * u; rein(tro, trommel(), z, g); rein(tro, trommel(58, 1.0), z + sch * .625, g * .45, .35); rein(tro, trommel(58, 1.0), z + sch * .75, g * .55, .65); z += sch; k += 1
def ostinato(AB, a, b, g0, g1, sch=.21, muster=(12, 12, 19, 12, 13, 12, 19, 12)):   # treibende tiefe Streicher
    ak = lambda z: next(x[2] for x in reversed(AB) if x[0] <= z + .01); z, k = a, 0
    while z < b - .1: n = ak(z)[0] + muster[k % len(muster)]; u = (z - a) / (b - a); rein(mus, strich(n), z, (g0 + (g1 - g0) * u) * (1.25 if k % 4 == 0 else .8), .35 + .3 * (k % 2)); z += sch; k += 1

# weitere Farben, damit nicht jedes Video gleich klingt
def orgel(noten, l, reg=(1, .6, .5, .3, .2)):   # Kirchenorgel
    q = np.arange(int(l * SR)) / SR; y = sum(a * np.sin(TAU * hz(n) * k * q * (1 + rng.uniform(-6e-4, 6e-4)) + rng.random() * 6) for n in noten for a, k in zip(reg, (1, 2, 3, 4, 6))); return np.tanh(y * .35) * .5 * np.minimum(1, np.minimum(q / .06, (l - q) / .25)).clip(0)
def cello(n, l, vib=.006):   # einzelne klagende Streicherstimme
    q = np.arange(int(l * SR)) / SR; f = hz(n) * (1 + vib * np.sin(TAU * 5.2 * q) * np.minimum(1, q / .8)); p = np.cumsum(f) / SR; x = 2 * (p % 1) - 1 + .5 * (2 * ((p * 1.003 + .3) % 1) - 1)
    return (fil(x, [130, 900], "band") + .35 * fil(x, [1700, 2600], "band")) * np.minimum(1, np.minimum(q / .18, (l - q) / .35)).clip(0) * .5
def zupf(n, l=2.6, hell=.5):   # Laute, Harfe (Karplus-Strong)
    N0 = max(2, int(SR / hz(n))); r = rng.uniform(-1, 1, N0); r = hell * r + (1 - hell) * np.roll(r, 1); y = [r]
    for _ in range(int(l * SR / N0)): r = .4985 * (r + np.roll(r, 1)); y.append(r)
    return np.concatenate(y)[:int(l * SR)] * .6
def klavier(n, l=3.5):   # dumpfes, altes Klavier
    q = np.arange(int(l * SR)) / SR; return sum(a * np.sin(TAU * hz(n) * k * (1 + 4e-4 * k * k) * q) * np.exp(-q * (.9 + .55 * k)) for k, a in ((1, 1), (2, .55), (3, .3), (4, .2), (5, .1), (6, .06))) * np.minimum(1, q / .004) * .5
def glas(n, l=5):   # geriebenes Glas, unheimlich
    q = np.arange(int(l * SR)) / SR; return sum(a * np.sin(TAU * hz(n) * k * q + .8 * np.sin(TAU * 3.1 * q)) for k, a in ((1, 1), (2.76, .25), (5.4, .08))) * np.minimum(1, np.minimum(q / (l * .4), (l - q) / (l * .4))).clip(0) * .3
def flaeche(noten, l, hoch=300, st=.12): m = int(l * SR); q = np.arange(m) / SR; return sum(fil(saege(hz(n), m, 6, st), hoch, "low") for n in noten) * np.minimum(1, np.minimum(q / .8, (l - q) / 1.4)).clip(0) * .42
def sog(s, g=.34, l=1.1): q = np.arange(int(l * SR)) / SR; rein(mus, fil(rng.standard_normal(len(q)), [300, 3200], "band") * (q / l) ** 3.2 * g, s - l)
def herz(a, b, g, sch=.92):   # Herzschlag
    z = a
    while z < b - .3: rein(tro, trommel(38, .5, .1), z, g); rein(tro, trommel(42, .4, .1), z + .24, g * .7); z += sch

# Geräusche, je Szene andere
ger = np.zeros((2, N)); rau = lambda l: rng.standard_normal(int(l * SR)); zeit = lambda l: np.arange(int(l * SR)) / SR
def wind(s, l, g): q = zeit(l); x = rau(l); rein(ger, (fil(x, [240, 520], "band") * (.6 + .4 * np.sin(1.7 * q)) + .5 * fil(x, [600, 900], "band") * (.5 + .5 * np.sin(2.3 * q + 1))) * np.minimum(1, np.minimum(q / .4, (l - q) / .4)), s, g)
def stein(s, l, g): q = zeit(l); x = fil(rau(l), [70, 700], "band") * (.5 + .5 * np.abs(fil(rau(l), 14, "low")) * 24).clip(0, 1.6); rein(ger, x * np.minimum(1, np.minimum(q / .1, (l - q) / .3)), s, g)
def feuer(s, l, g):
    q = zeit(l); x = fil(rau(l), [90, 420], "band") * .5; k = np.zeros(len(q)); [k.__setitem__(slice(i, i + 200), rng.uniform(.3, 1) * np.exp(-np.arange(200) / 30) * rng.choice([-1, 1])) for i in rng.integers(0, len(q) - 300, int(l * 14))]; rein(ger, (x + fil(k, 900, "high") * 1.4) * np.minimum(1, np.minimum(q / .3, (l - q) / .3)), s, g)
def wasser(s, l, g): q = zeit(l); rein(ger, sum(fil(rau(l), [a, b], "band") * (.5 + .5 * np.sin(w * q + w)) for a, b, w in ((250, 700, 2.1), (700, 1600, 3.3))) * np.minimum(1, np.minimum(q / .3, (l - q) / .4)), s, g)
def kette(s, g): [rein(ger, sum(np.sin(TAU * f * zeit(.25)) * np.exp(-zeit(.25) / .04) for f in rng.uniform(1700, 5200, 6)) * .12, s + d, g, .3) for d in (0, .09, .15, .27, .42, .48)]
def knarz(s, l, g): q = zeit(l); f = 34 + 26 * q / l; p = (np.cumsum(f) / SR) % 1; rein(ger, fil((p < .06).astype(float) - .06, [300, 1500], "band") * np.minimum(1, (l - q) / .2), s, g)
def regen(s, l, g): q = zeit(l); rein(ger, (fil(rau(l), [900, 6500], "band") * .5 + fil(rau(l), [200, 600], "band") * .4) * np.minimum(1, np.minimum(q / .5, (l - q) / .5)).clip(0), s, g)
def donner(s, g, l=3.5): q = zeit(l); rein(ger, fil(rau(l), [28, 240], "band") * 5 * (.5 + .5 * np.abs(fil(rau(l), 7, "low")) * 40).clip(0, 1.8) * np.minimum(1, q / .03) * np.exp(-q / 1.1), s, g)
def schritte(s, n, g, sch=.55): [rein(ger, (fil(rau(.18), [90, 900], "band") * np.exp(-zeit(.18) / .03) + .3 * fil(rau(.18), [1500, 4000], "band") * np.exp(-zeit(.18) / .012)), s + i * sch, g * (1, .8)[i % 2], .4 + .2 * (i % 2)) for i in range(n)]
def klinge(s, g): q = zeit(1.5); rein(ger, sum(np.sin(TAU * f * q) * np.exp(-q / d) for f, d in ((2310, .3), (3470, .2), (5120, .12))) * .16 + fil(rau(1.5), [200, 2400], "band") * np.exp(-q / .03) * 1.1, s, g, .6)
def stoff(s, g, l=1.0): rein(ger, fil(rau(l), [500, 5200], "band") * (np.abs(fil(rau(l), 40, "low")) * 16).clip(0, 1.4) * np.exp(-zeit(l) / .4), s, g)
def platsch(s, g): q = zeit(1.6); rein(ger, fil(rau(1.6), [180, 2600], "band") * np.minimum(1, q / .02) * np.exp(-q / .35), s, g)
def menge_ruf(s, l, g): m = zeit(l); rein(ger, sum(fil(saege(hz(n), len(m), 5, .9), [f * .8, f * 1.2], "band") for n, f in ((45, 500), (50, 700), (53, 1000), (57, 640))) * (.6 + .4 * np.sin(5.1 * m)) * np.minimum(1, np.minimum(m / .5, 4 * (l - m))).clip(0), s, g)
def tuer(s, g): knarz(s, 1.0, g); q = zeit(1.4); rein(ger, trommel(62, 1.4, .8), s + 1.0, g * .7)
def schlag_holz(s, g): rein(ger, fil(rau(.4), [120, 1500], "band") * np.exp(-zeit(.4) / .03) * 1.2 + trommel(90, .4, .3), s, g)

def hall(x, l, hoch=4600):
    q = np.arange(int(l * SR)) / SR; o = []
    for c in range(2): ir = fil(rng.standard_normal(len(q)) * np.exp(-q * 6.9 / l), [120, hoch], "band"); ir /= np.sqrt((ir ** 2).sum()); o.append(fftconvolve(x[c], ir)[:N])
    return np.stack(o)
def mischen(stille=(), abstand=22.0, pegel=3.4):
    """abstand = wie viele dB die Musik im Mittel unter der Stimme liegt (22 ist vom Nutzer so abgenommen, nie kleiner)"""
    global mus, tro, ger
    mus = .62 * mus + .38 * hall(mus, 4.2) + .8 * tro + .22 * hall(tro, 2.6); ger = .8 * ger + .2 * hall(ger, 2.2)
    h = np.interp(t, [0, T - 2.2, T], [1, 1, 0])
    for a, b in stille: h *= np.interp(t, [a - .35, a, b - .02, b], [1, .22, .22, 1])
    mus *= h
    st = np.frombuffer(subprocess.run([R.FF, "-v", "error", "-i", str(R.O / "stimme.mp3"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); st = np.r_[st, np.zeros(max(0, N - len(st)))][:N].astype(float); st /= np.abs(st).max()
    hu = np.sqrt(fil(st ** 2, 6, "low", 1).clip(0)); sp = (hu > .03).astype(float); sp = np.maximum.reduce([np.roll(sp, k) for k in range(-int(.25 * SR), int(.35 * SR), 2400)]); sp = fil(sp, 2.2, "low", 1).clip(0, 1)
    db = lambda x, w=None: 20 * np.log10(np.sqrt((x ** 2 if w is None else x[..., w] ** 2).mean()) + 1e-9); red = hu > .05
    ziel_st = -18.0; st *= 10 ** ((ziel_st - db(st, red)) / 20); lage = -18.0 - abstand
    mus = np.tanh(mus / (np.sqrt((mus ** 2).mean()) * 5)) ; mus *= 10 ** ((lage - db(mus)) / 20); mus *= 1 + .45 * (1 - sp); ger *= 10 ** ((lage - 4 - db(ger)) / 20)
    mix = np.stack([st, st]) + mus + ger; spitze = np.abs(mix).max(); mix *= .9 / spitze
    with wave.open(str(R.O / "ton-roh.wav"), "wb") as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((mix.T.clip(-1, 1) * 32767).astype("<i2").tobytes())
    subprocess.run([R.FF, "-y", "-v", "error", "-i", str(R.O / "ton-roh.wav"), "-af", f"volume={pegel}dB,alimiter=limit=0.84:level=false", str(R.O / "ton.wav")], check=True)
    w = dict(musik_unter_stimme=round(ziel_st - db(mus, red), 1), musik_in_pausen=round(db(mus, sp < .1) - ziel_st, 1), geraeusche=round(db(ger) - ziel_st, 1)); (R.O / "ton.json").write_text(json.dumps(w)); (R.O / "ton-roh.wav").unlink(); print(w)
