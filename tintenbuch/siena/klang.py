"""Komposition Siena: Kirchenorgel und Männerchor im alten Ton, einzelne Totenglocke, geriebenes Glas und tiefe Streicher (d-Phrygisch). Keine Harfe, kein Wind, kein Marsch. Am Schluss Orgel in D-Dur."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
# Beginn, Grundton, Akkord
AB = [(0, 38, [50, 57, 62]), (Z["s02"], 39, [51, 55, 58]), (Z["s03"], 38, [50, 57, 65]), (Z["s04"], 34, [46, 53, 62]), (Z["s05"], 36, [48, 55, 63]), (Z["s06"], 27, [39, 46, 51]), (Z["s07"], 38, [50, 56, 62]), (Z["s08"], 31, [43, 50, 58]), (Z["s09"], 34, [46, 53, 58]), (Z["s10"], 38, [50, 57, 65]), (Z["s11"], 39, [51, 58, 63]),
      (Z["s12"], 31, [43, 50, 58]), (Z["s14"], 36, [48, 55, 63]), (Z["s15"], 34, [46, 53, 62]), (Z["s16"], 27, [39, 46, 55]), (Z["s18"], 38, [50, 56, 62]), (Z["s20"], 31, [43, 50, 58]), (Z["s21"], 39, [51, 55, 58]), (Z["s22"], 38, [50, 57, 62]), (Z["s24"], 34, [46, 53, 58]), (Z["s25"], 36, [48, 54, 60]),
      (Z["s26"], 31, [43, 50, 58]), (Z["s27"], 27, [39, 46, 51]), (Z["s28"], 34, [46, 53, 62]), (Z["s29"], 36, [48, 55, 64]), (Z["s30"], 41, [53, 57, 60]), (Z["s31"], 31, [43, 50, 58]), (Z["s32"], 36, [48, 55, 64]), (Z["s33"], 38, [50, 57, 66])]
laut = {Z["s06"]: 1.5, Z["s16"]: 1.3, Z["s27"]: 1.6, Z["s22"]: .45, Z["s20"]: .7, Z["s21"]: .8}
for i, (s, g, ak) in enumerate(AB):
    e = AB[i + 1][0] if i + 1 < len(AB) else T; l = e - s + .5; k = laut.get(s, 1.0); rein(mus, orgel([g, *ak], l), s, .30 * k, .45); rein(mus, flaeche([g - 0, g + 12], l + .8, 170), s, .4 * k)
    if s >= Z["s10"]: rein(mus, chor([n - 0 for n in ak[:2]], l + .8, 0), s, .30 * k)
# klagende Choralzeile, einstimmig über der Orgel
for s, n, l, g in ((.2, 62, 2.2, .3), (Z["s02"], 63, 1.8, .3), (Z["s03"], 65, 3.0, .3), (Z["s09"] + .2, 62, 2.6, .3), (Z["s10"], 65, 2.2, .35), (Z["s11"], 63, 3.4, .35), (Z["s15"], 62, 3.0, .35), (Z["s18"], 56, 3.4, .35), (Z["s20"], 58, 3.2, .4), (Z["s21"], 55, 3.8, .4), (Z["s24"], 58, 2.0, .3), (Z["s29"], 64, 1.6, .35), (Z["s32"], 60, 2.2, .35), (Z["s33"], 62, 4.4, .4)): rein(mus, cello(n, l), s, g, .6)
# geriebenes Glas in den stillsten Bildern
for s, n in ((Z["s02"], 74), (Z["s07"], 75), (Z["s13"], 74), (Z["s22"], 81), (Z["s23"], 75), (Z["s25"], 72)): rein(mus, glas(n, 4.2), s, .28, .3)
# Totenglocke und dumpfe Schläge; bei „Keine Glocke“ bleibt sie stumm
for s, g in ((.05, .9), (Z["s03"], .5), (Z["s06"], 1.0), (Z["s16"], .7), (Z["s20"], .6), (Z["s27"], 1.0), (R.ENDE + .3, .6)): rein(mus, glocke(147, 6), s, g * .55, .5)
for i in range(5): rein(mus, glocke(196 - i * 9, 3), Z["s18"] + .45 + i * .42, .30, .3 + .1 * i); rein(tro, trommel(40, .8, .3), Z["s18"] + .45 + i * .42, .5)
for s, g in ((Z["s06"], 1.4), (W_("tot um") + .3, 1.0), (Z["s16"], 1.3), (Z["s27"], 1.5), (Z["s12"], .8)): rein(tro, trommel(33, 2.6, .5), s, g)
for s in (Z["s06"], Z["s16"], Z["s27"]): sog(s, .3, 1.1)
herz(Z["s07"], Z["s08"], .6, .8); herz(Z["s24"], Z["s26"], .5, 1.1)
# Geräusche
feuer(Z["s09"], Z["s10"] - Z["s09"], .3); feuer(Z["s23"], Z["s24"] - Z["s23"], .25); stoff(.1, .4, 1.6); [rein(ger, sum(np.sin(TAU * f * zeit(.2)) * np.exp(-zeit(.2) / .05) for f in (3100, 4700, 6200)) * .1, Z["s04"] + i * .27, .5, .3 + .04 * i) for i in range(10)]
knarz(Z["s05"] + .2, 1.6, .35); schlag_holz(W_("tot um") + .3, .9); schritte(Z["s10"], 4, .5, .55); tuer(Z["s11"] + 1.4, .55); schlag_holz(Z["s12"] + .15, .8); schlag_holz(Z["s12"] + .75, .8); knarz(Z["s13"] + .1, 1.3, .35)
schritte(Z["s15"] + .1, 6, .5, .5); [stein(Z["s16"] + d, .6, .8) for d in (.1, .7)]; [stein(Z["s17"] + d, .5, .9) for d in (.1, .75)]; stein(Z["s21"] + .4, 1.0, .5); stein(Z["s27"] + .4, 2.8, 1.0); knarz(Z["s31"] + .3, 2.0, .4); wind(Z["s31"], T - .3 - Z["s31"], .3)
mischen(stille=[(Z["s13"], Z["s13"] + 1.4), (Z["s22"] - .5, Z["s22"])], abstand=23.0)
