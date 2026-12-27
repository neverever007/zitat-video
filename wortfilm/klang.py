"""Musik und Geräusche der Wort-Filme mit dem Klangbaukasten der Tintenbuch-Reihe. Besetzung, Tonart und Tempo wechseln täglich.
Aufruf: python wortfilm/klang.py <ordner>"""
import json, os, random, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(sys.argv[1]).resolve()); sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tintenbuch"))
from toene import *
I = json.load(open(R.O / "info.json", encoding="utf8")); q_ = random.Random(I["tag"]); tr = q_.choice((-3, -1, 0, 2, 4)); art = I.get("musik") or q_.choice(("walzer", "klavier", "spieldose", "menuett")); G = [s for _, s, *_ in R.S]
AK = {"F": (53, 60, 65, 69), "d": (50, 57, 65, 69), "B": (46, 58, 62, 65), "C": (48, 60, 64, 67), "g": (43, 58, 62, 67), "a": (45, 57, 60, 64)}
FOLGE = q_.choice((("F", "d", "B", "C"), ("F", "a", "B", "C"), ("d", "B", "F", "C"), ("F", "B", "g", "C")))
MEL = [q_.choice((0, 0, 1, 2, 3, 2, 1, 4)) for _ in range(16)]; ton = lambda k, i: AK[k][1:][i % 3] + 12 * (1 + i // 3) + tr
def marimba(n, g=1.0): q = zeit(.7); return (np.sin(TAU * hz(n) * q) * np.exp(-q / .2) + .35 * np.sin(TAU * hz(n) * 3.93 * q) * np.exp(-q / .05)) * np.minimum(1, q / .002) * .5 * g
takt = {"walzer": (6, .2), "klavier": (8, .24), "spieldose": (8, .19), "menuett": (6, .23)}[art]; s, i = .05, 0
while s < R.ENDE + .6:
    k = FOLGE[(i // takt[0]) % 4]; u = i % takt[0]; m = MEL[i % 16]
    if u == 0: rein(mus, zupf(AK[k][0] + tr, 1.4, .3), s, .8, .4)
    if art == "walzer":
        if u in (2, 4): [rein(mus, zupf(n + tr, .5, .7), s + j * .012, .3, .35 + .1 * j) for j, n in enumerate(AK[k][1:])]
        if m: rein(mus, marimba(ton(k, m - 1)), s, .55, .6)
    elif art == "klavier": rein(mus, klavier(AK[k][1 + u % 3] + tr, 1.6), s, .4, .4); (rein(mus, klavier(ton(k, m - 1), 2), s, .45, .62) if m and u % 2 == 0 else None)
    elif art == "spieldose": rein(mus, glocke(hz(ton(k, u % 5) + 12), 1.2), s, .16, .35 + .06 * u)
    else: rein(mus, zupf(ton(k, u % 4), .8, .95), s, .42, .6); (rein(mus, zupf(ton(k, m), .8, .9), s, .3, .4) if m else None)
    s += takt[1]; i += 1
rein(mus, flaeche([AK[FOLGE[0]][1] + tr, AK[FOLGE[0]][2] + tr], T - .5, 380, .08), 0, .22)
rein(tro, trommel(46, 1.4), .02, 1.0)
for j, (c, z) in enumerate(zip(G[1:], I["zeilen"][1:])):      # Schnitte: Wischen und passende Geräusche
    if j % 3 == 0: sog(c, .16, .35)
    if "~fall" in z: schlag_holz(c + .42, 1.0); rein(tro, trommel(52, .9), c + .42, .5)
    if "birne" in z or "stern" in z: [rein(mus, glocke(hz(84 + tr + n), 1.8), c + .1 + .08 * k, .22) for k, n in enumerate((0, 4, 7, 12))]
    if "uhr" in z: [rein(ger, (fil(rau(.05), [1500, 5000], "band") * np.exp(-zeit(.05) / .008)), c + .1 + .4 * k, .9) for k in range(6)]
    if "schneit" in z or "schnee" in z: wind(c, min(4, T - c), .5)
    if "meer" in z: wasser(c, min(4, T - c), .7)
    if "zettel" in z or "buch" in z or "brief" in z: stoff(c + .05, .5, .5)
    if "feuer:" in z or " feuer" in z: feuer(c, 2, .7)
    if "feuerwerk" in z: donner(c + .1, .5, 1.6)
    if "zitter" in z: [rein(tro, trommel(70, .3, .6), c + k * .09, .14) for k in range(9)]
E_ = R.ENDE + .5; [rein(mus, glocke(hz(n + tr), 3), E_ + .09 * k, .3) for k, n in enumerate((65, 69, 72, 77, 81))]; rein(tro, trommel(46, 1.4), E_, .8)
mischen(abstand=22)
