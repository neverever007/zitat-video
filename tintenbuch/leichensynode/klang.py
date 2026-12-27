"""Komposition der Leichensynode: Kriegstrommeln, verzerrtes Tiefblech, Männerchor, Streicher-Ostinato, Totenglocke. Aufruf: python klang.py"""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
schl = Z["a12"]
# Grundton je Abschnitt (d-Moll, phrygisch gefärbt) und Harmonie
AB = [(0, 26, [38, 41, 45]), (Z["a03"], 26, [38, 41, 45]), (Z["a04"], 22, [34, 41, 46]), (Z["a06"], 27, [39, 46, 51]), (Z["a07"], 26, [38, 45, 53]), (Z["a09"], 26, [38, 44, 50]), (Z["a11"], 26, [38, 39, 45]), (schl, 26, [38, 45, 50]), (Z["a14"], 27, [39, 46, 51]),
      (Z["a15"], 22, [34, 41, 50]), (Z["a16"], 24, [36, 43, 48]), (Z["a17"], 26, [38, 45, 48]), (Z["a19"], 26, [38, 45, 50]), (Z["a20"], 27, [39, 46, 51]), (Z["a21"], 26, [38, 44, 51]), (Z["a22"], 22, [34, 46, 53]), (Z["a24"], 29, [41, 48, 57]), (Z["a25"], 26, [38, 45, 53]), (Z["a26"], 26, [38, 45, 50])]
for i, (s, g, ak) in enumerate(AB):
    e = AB[i + 1][0] if i + 1 < len(AB) else T; l = e - s + 1.6; m = int(l * SR); q = np.arange(m) / SR; h = np.minimum(1, np.minimum(q / .7, (l - q) / 1.5))
    rein(mus, (np.sin(TAU * hz(g) * q) + .45 * np.sin(TAU * hz(g + 12) * q)) * h * .30, s); [rein(mus, fil(saege(hz(n), m, 6, .14), 240 + 60 * k, "low") * h * .42, s, 1, (.3, .5, .7)[k]) for k, n in enumerate(ak)]
    if AB[i][0] not in (Z["a11"],): rein(mus, chor([n + 12 for n in ak], l, 1 if s in (Z["a15"], Z["a24"]) else 0), s, .42 if s in (Z["a09"], schl, Z["a15"], Z["a19"], Z["a24"], Z["a26"]) else .20)
ostinato(AB, Z["a04"], Z["a06"], .16, .34); ostinato(AB, Z["a09"], Z["a11"] - .5, .20, .42); ostinato(AB, schl + .2, Z["a15"] - .1, .34, .44); ostinato(AB, Z["a19"], Z["a20"], .40, .50); ostinato(AB, Z["a26"], T - 2.6, .28, .40)
marsch(.02, Z["a02"] - .3, .5, .7, .84); marsch(Z["a04"], Z["a06"], .3, .6, 1.68); marsch(Z["a09"], Z["a11"] - .6, .3, .75, 1.68); marsch(schl + .84, Z["a14"], .6, .7, .84); marsch(Z["a19"], Z["a20"] - .1, .7, .95, .84); marsch(Z["a26"], T - 2.4, .6, .8, .84)
hieb = R.WORTE[R.ab("Finger ab") + 1][1] + .04
for s, n, g in ((0, 26, .7), (Z["a02"], 26, 1.0), (Z["a09"], 27, .7), (schl, 26, 1.25), (hieb, 27, .9), (Z["a19"], 26, .9), (Z["a21"], 27, .7), (Z["a26"], 26, 1.1), (R.ENDE + .55, 26, 1.0)): rein(mus, blech(n), s, g); rein(tro, trommel(36, 2.6, .7), s, g * .9)
[rein(mus, glocke(hz(50)), s, g) for s, g in ((Z["a03"], .55), (Z["a03"] + 1.7, .35), (Z["a11"] + .1, .45), (Z["a25"], .45), (R.ENDE + .55, .5))]
for s in (Z["a02"], schl, hieb, Z["a19"], Z["a26"]):   # Sog vor dem Schlag
    l = 1.1; q = np.arange(int(l * SR)) / SR; rein(mus, fil(rng.standard_normal(len(q)), [300, 3200], "band") * (q / l) ** 3.2 * .34, s - l)

wind(Z["a03"], 2.8, .5); stein(Z["a04"] + .5, 2.3, .9); feuer(Z["a04"], Z["a06"] - Z["a04"], .30); q = zeit(1.5)
rein(ger, fil(rau(1.0), [500, 5200], "band") * (np.abs(fil(rau(1.0), 40, "low")) * 16).clip(0, 1.4) * np.exp(-zeit(1.0) / .4), Z["a13"] + .15, .55)     # reißender Stoff
rein(ger, sum(np.sin(TAU * f * q) * np.exp(-q / d) for f, d in ((2310, .3), (3470, .2), (5120, .12))) * .16 + fil(rau(1.5), [200, 2400], "band") * np.exp(-q / .03) * 1.1, hieb, .75, .6)   # Beil
f_ = zeit(1.6); rein(ger, fil(rau(1.6), [180, 2600], "band") * np.minimum(1, f_ / .02) * np.exp(-f_ / .35), Z["a17"] - .45, .85); wasser(Z["a17"], Z["a19"] - Z["a17"] - .1, .22); knarz(Z["a18"] + .5, 1.3, .8)
feuer(Z["a19"], Z["a20"] - Z["a19"], .55); m = zeit(Z["a20"] - Z["a19"]); rein(ger, sum(fil(saege(hz(n), len(m), 5, .9), [f * .8, f * 1.2], "band") for n, f in ((45, 500), (50, 700), (53, 1000), (57, 640))) * (.6 + .4 * np.sin(5.1 * m)) * np.minimum(1, np.minimum(m / .5, 4 * (m[-1] - m) + .01)), Z["a19"], .30)   # aufgebrachte Menge
kette(Z["a20"] + .5, 1.2); kette(Z["a20"] + 1.7, .8); knarz(Z["a21"] + .4, 1.5, 1.2)

mischen(stille=[(schl - 1.0, schl)])
