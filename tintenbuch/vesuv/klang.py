"""Komposition Vesuv: dumpfes Klavier, geriebenes Glas, Herzschlag, klagendes Cello (c-Moll), am Schluss Aufhellung nach Es-Dur. Keine Trommelmärsche."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
# Beginn, Grundton, Akkord
AB = [(0, 36, [48, 55, 63]), (Z["a03"], 36, [48, 51, 55]), (W_("Alle fliehen"), 32, [44, 51, 60]), (Z["a07"], 36, [48, 55, 63]), (Z["a09"], 29, [41, 48, 56]), (Z["a12"], 34, [46, 53, 62]), (Z["a13"], 36, [48, 55, 60]), (Z["a16"], 32, [44, 51, 60]), (Z["a19"], 31, [43, 50, 56]), (Z["a20"], 36, [48, 54, 60]),
      (Z["a22"], 29, [41, 48, 56]), (Z["a24"], 36, [48, 55, 63]), (Z["a26"], 31, [43, 49, 56]), (Z["a28"], 32, [44, 51, 60]), (W_("Und dies sei"), 29, [41, 48, 56]), (Z["a30"], 39, [51, 58, 67]), (Z["a32"], 32, [44, 51, 60]), (Z["a33"], 39, [51, 58, 63])]
for i, (s, g, ak) in enumerate(AB):
    e = AB[i + 1][0] if i + 1 < len(AB) else T; l = e - s + 1.8
    rein(mus, flaeche([g, g + 12, ak[1]], l, 260), s, .55); rein(mus, klavier(g, 5), s, .55); [rein(mus, klavier(n, 4), s + .04 * k, .30, .4 + .1 * k) for k, n in enumerate(ak)]
# Klavierfigur: langsam, fallend, setzt in den Szenen des Schlafs aus
def figur(a, b, g, sch=.62, muster=(2, 1, 0, 1)):
    z, k = a, 0
    while z < b - .3: ak = next(x[2] for x in reversed(AB) if x[0] <= z + .01); rein(mus, klavier(ak[muster[k % 4]] + 12, 2.6), z, g * (1.2 if k % 4 == 0 else .8), .35 + .3 * (k % 2)); z += sch; k += 1
figur(Z["a03"], Z["a04"], .22); figur(Z["a06"], Z["a09"], .26); figur(Z["a11"], Z["a13"], .26, .5); figur(Z["a13"], Z["a17"], .22, .74, (0, 2, 1, 2)); figur(Z["a24"], Z["a26"], .28, .5); figur(Z["a30"], T - 3, .24, .74, (0, 1, 2, 1))
for s, n, l, g in ((0, 87, 5, .30), (Z["a09"], 84, 5, .28), (Z["a17"], 91, 6, .26), (Z["a20"], 85, 6, .34), (Z["a26"], 90, 4, .34), (Z["a28"], 87, 8, .30), (Z["a33"], 87, 7, .22)): rein(mus, glas(n, l), s, g, .7)
for s, n, l, g in ((Z["a07"], 51, 2.6, .45), (Z["a07"] + 2.4, 50, 2.4, .4), (Z["a12"], 53, 3.2, .5), (Z["a22"], 56, 2.4, .5), (Z["a22"] + 2.2, 53, 2.6, .5), (Z["a24"], 51, 2.5, .45), (Z["a28"], 60, 3.0, .5), (Z["a28"] + 2.8, 56, 3.2, .5), (Z["a30"], 63, 3.4, .5), (Z["a30"] + 3.2, 58, 3.2, .45), (Z["a33"], 55, 3.2, .45), (Z["a33"] + 3.0, 51, 4.2, .4)): rein(mus, cello(n, l), s, g, .4)
herz(W_("Alle fliehen"), Z["a07"], .55, .8); herz(Z["a09"], Z["a12"], .6, .84); herz(Z["a17"], Z["a19"], .5, 1.3); herz(Z["a20"], Z["a22"], .6, 1.0); herz(Z["a24"], Z["a27"], .7, .72)
sturz = W_("Dann bricht") + .85
for s, g in ((Z["a02"], 1.0), (Z["a04"], 1.3), (R.zeitpunkt(R.STOESSE and ("Dann fallen", 1, .1)), .9), (Z["a19"], 1.1), (sturz, 1.0), (R.ENDE + .55, .5)): rein(tro, trommel(34, 2.6, .5), s, g); rein(mus, klavier(24, 6), s, g * .7)
[sog(s, .3, .9) for s in (Z["a02"], Z["a04"], Z["a19"])]
# Geräusche
donner(Z["a02"], .5); donner(Z["a04"], 1.2, 4.5); feuer(Z["a04"], Z["a06"] - Z["a04"], .4); wind(Z["a01"], 3.0, .3); schritte(W_("Alle fliehen"), 5, .6, .26)
def hagel(s, l, g):   # Bimssteine auf Holz und Boden
    for z in rng.uniform(s, s + l - .3, int(l * 7)): rein(ger, fil(rau(.12), [250, 2200], "band") * np.exp(-zeit(.12) / .014), z, g * rng.uniform(.4, 1), rng.uniform(.2, .8))
fst = W_("Dann fallen") + .2; hagel(Z["a02"], Z["a03"] - Z["a02"], .8); hagel(fst, Z["a12"] - fst, .9); hagel(Z["a12"], 2.5, .4)
for a, b, g in (("a06", "a07", .35), ("a09", "a11", .35), ("a12", "a13", .3), ("a13", "a15", .3), ("a15", "a16", .28), ("a21", "a22", .3), ("a30", "a32", .28), ("a33", None, .22)): wasser(Z[a], (Z[b] if b else T - .5) - Z[a], g)
knarz(Z["a11"] + .1, 1.4, .9); platsch(Z["a15"] + .1, .35)
for z in np.arange(Z["a17"] + .3, Z["a19"] - 1.0, 2.0): l = 1.1; q = zeit(l); rein(ger, fil(saege(46 + 10 * np.sin(np.pi * .5), len(q), 3, .3) * (.5 + .5 * np.sign(np.sin(TAU * 27 * q))), [90, 700], "band") * np.sin(np.pi * q / l) ** 1.5, z, .5)   # Schnarchen
feuer(Z["a19"], Z["a20"] - Z["a19"], .7); wind(Z["a20"], Z["a21"] - Z["a20"], .5); wind(Z["a24"], Z["a26"] - Z["a24"], .5); schritte(Z["a24"], 9, .5, .3); menge_ruf(Z["a26"], Z["a27"] - Z["a26"], .5); schlag_holz(sturz, .8); wind(Z["a28"], Z["a30"] - Z["a28"], .4)

mischen(stille=[(Z["a12"] + .2, W_("Den Mutigen"))], abstand=23.0)
