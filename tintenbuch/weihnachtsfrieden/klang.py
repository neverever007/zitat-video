"""Komposition Weihnachtsfrieden: „Stille Nacht“ (Gruber 1818, gemeinfrei) als Spieluhr, dann Chor von beiden Seiten; Klavier und warme Streicher in G-Dur, heiteres Zupfen beim Haareschneiden. Zum Ende bricht die Melodie ab und kommt leise wieder."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
# Stille Nacht in G, 3/4: (Ton, Achtel)
LIED = [(62, 3), (64, 1), (62, 2), (59, 6), (62, 3), (64, 1), (62, 2), (59, 6), (69, 4), (69, 2), (66, 6), (67, 4), (67, 2), (62, 6), (64, 4), (64, 2), (67, 3), (66, 1), (64, 2), (62, 3), (64, 1), (62, 2), (59, 6)]
def lied(a, b, art, g, okt=0, tempo=.27, von=0, p=.5):
    z = a
    for n, l in LIED[von:]:
        d = l * tempo
        if z + d > b + .2: break
        if art == "uhr": rein(mus, zupf(n + 12 + okt, 2.4, .8), z, g, p); rein(mus, klavier(n + 24 + okt, 1.6), z, g * .25, p)
        elif art == "chor": rein(mus, chor([n + okt, n - 12 + okt], d + .45, 1), z, g, p); rein(mus, chor([n - (5 if n not in (59, 64) else 4) + okt], d + .45, 0), z, g * .5, 1 - p)
        elif art == "cello": rein(mus, cello(n + okt, d + .3), z, g, p)
        elif art == "klavier": rein(mus, klavier(n + okt, 3), z, g, p)
        z += d
G, C, D, EM, AM, H7 = (43, [50, 55, 59]), (36, [48, 55, 64]), (38, [50, 57, 66]), (40, [52, 55, 59]), (45, [52, 57, 60]), (47, [51, 57, 59])
def feld(a, b, akk, g=.4, hoch=420): rein(mus, flaeche([akk[0], *akk[1]], b - a + 1.0, hoch, .08), a, g)
def huepf(a, b, folge, g=.5, sch=.23):   # heiteres Zupfen, Bass und Nachschlag
    z, k = a, 0
    while z < b - .15:
        gr, ak = folge[int((z - a) / (b - a) * len(folge)) % len(folge)]
        if k % 2 == 0: rein(mus, zupf(gr + (0 if k % 4 == 0 else 7), 1.1, .4), z, g * 1.1, .4)
        else: [rein(mus, zupf(n + 12, .7, .7), z, g * .5, .6) for n in ak]
        z += sch; k += 1
# Einstieg: heiter, sofort da
huepf(.05, Z["s02"] - .2, [G, D], .6); schnipp = lambda s, n, st=.34, g=.7: [klinge(s + i * st, g * (1, .7)[i % 2]) for i in range(n)]
schnipp(.25, 8)
# Heilige Nacht, dann der Krieg
feld(Z["s02"], Z["s03"], G); lied(Z["s02"] + .1, Z["s03"] - .1, "uhr", .5)
for i in range(4): rein(tro, trommel(38, 1.6), Z["s03"] + i * .8, 1.1); donner(Z["s03"] + .1 + i * .8, .7, 2)
feld(Z["s03"], Z["s04"], EM, .7, 260); feld(Z["s04"], Z["s05"], AM, .5, 240); wind(Z["s04"], Z["s05"] - Z["s04"] + .4, .5); rein(mus, cello(57, Z["s05"] - Z["s04"]), Z["s04"], .4)
# Lichter: Spieluhr, dann singen beide Seiten
feld(Z["s05"], Z["s06"], C, .4); [rein(mus, zupf(n + 12, 2.4, .8), Z["s05"] + .15 + i * .22, .4, .3 + .05 * i) for i, n in enumerate((64, 67, 72, 76, 79, 84))]
lied(Z["s06"], Z["s07"] - .1, "uhr", .55); feld(Z["s06"], Z["s07"], G, .4)
lied(Z["s07"], Z["s08"] - .05, "chor", .85, 0, .23, 0, .3); feld(Z["s07"], Z["s08"], G, .35); lied(Z["s08"], Z["s09"] - .1, "chor", .95, 0, .23, 12, .7); feld(Z["s08"], Z["s09"], G, .4)
# Morgen
for s, e, a in (("s09", "s10", D), ("s10", "s11", G), ("s12", "s13", EM), ("s13", "s14", C), ("s14", "s15", G)): feld(Z[s], Z[e], a, .45)
lied(Z["s09"] + .1, Z["s11"] - .1, "cello", .5, 0, .24, 8); lied(Z["s09"] + .1, Z["s11"] - .1, "klavier", .3, 12, .24, 8)
huepf(Z["s11"], Z["s12"], [C, D], .5); [rein(mus, klavier(n, 2.4), Z["s12"] + .2 + i * .46, .4, .4 + .03 * i) for i, n in enumerate((71, 67, 64, 67, 71, 74, 72, 67, 64, 66, 67, 71)) if Z["s12"] + .2 + i * .46 < Z["s13"]]
[rein(mus, klavier(n, 2.6), Z["s13"] + .2 + i * .52, .4, .6 - .03 * i) for i, n in enumerate((67, 72, 76, 74, 72, 71, 67, 74, 71, 67, 69, 71, 67)) if Z["s13"] + .2 + i * .52 < Z["s15"]]
# der Friseur
huepf(Z["s15"], Z["s18"], [G, G, C, D, G, C, D, G], .6); huepf(Z["s18"], Z["s19"], [EM, C, D, D], .45, .27); schnipp(Z["s15"] + .3, 5); schnipp(Z["s16"] + .4, 5, .5, .5); schnipp(Z["s17"] + .05, 7, .3, .8)
# das seltene Weihnachten
feld(Z["s19"], Z["s20"], G, .5, 520); feld(Z["s20"], Z["s21"], C, .5, 520); lied(Z["s19"] + .05, Z["s21"] - .1, "chor", .7, 0, .25, 8); lied(Z["s19"] + .05, Z["s21"] - .1, "uhr", .4, 0, .25, 8)
feld(Z["s21"], Z["s22"], D, .6, 620); rein(mus, chor([50, 57, 62, 66], Z["s22"] - Z["s21"] + .5, 1), Z["s21"], .7); [rein(mus, klavier(n, 2), Z["s22"] + .15 + i * .5, .45) for i, n in enumerate((55, 59, 54))]
rein(mus, blech(40, 2.4), Z["s23"], .8); rein(mus, blech(39, 2.4), Z["s23"] + 1.1, .7); [rein(tro, trommel(46, 1.2), Z["s23"] + d, .9) for d in (0, 1.1)]
# es endet
feld(Z["s24"], Z["s25"], EM, .5, 220); lied(Z["s24"], Z["s24"] + 1.3, "uhr", .4); wind(Z["s24"], 2.6, .4)
S1 = W_("dreimal"); [(rein(tro, trommel(70, .7), S1 + i * .5, 1.0), schlag_holz(S1 + i * .5, 1.5)) for i in range(3)]; feld(Z["s25"], Z["s26"], AM, .4, 260)
huepf(Z["s26"], Z["s28"], [G, D, C, D], .4, .29); stoff(Z["s26"] + .3, .7, 1.6); stoff(Z["s27"] + .1, .7, 1.4)
rein(mus, klavier(62, 2), Z["s28"] + .3, .5); rein(mus, klavier(55, 2.4), Z["s28"] + .8, .5); rein(mus, klavier(59, 2.4), Z["s28"] + .8, .4); feld(Z["s28"], Z["s29"], G, .3)
S2 = W_("Schüsse"); [(rein(tro, trommel(70, .7), S2 + i * .6, 1.1), schlag_holz(S2 + i * .6, 1.6)) for i in range(2)]; feld(Z["s29"], Z["s30"], H7, .5, 260)
sog(Z["s30"], .4); [(rein(tro, trommel(34, 2.4), Z["s30"] + d, 1.5), donner(Z["s30"] + d, 1.1, 2.6)) for d in (0, .55, 1.0, 1.6, 2.1)]; feld(Z["s30"], Z["s31"], EM, .8, 300); rein(mus, blech(40, 3), Z["s30"], .8)
feld(Z["s31"], Z["s32"], EM, .4, 260); lied(Z["s31"] + .1, Z["s32"] - .1, "cello", .6, -12, .3, 8); feld(Z["s32"], Z["s33"], C, .45); feld(Z["s33"], T - .3, G, .45)
lied(Z["s32"] + .1, T - .4, "uhr", .6, 0, .27, 12); rein(mus, chor([55, 59, 62], T - Z["s33"] - .3, 1), Z["s33"], .5); rein(mus, glocke(392, 5), R.ENDE + .4, .5)
schritte(Z["s09"] + .3, 4, .6); feuer(Z["s12"], Z["s15"] - Z["s12"], .25); [rein(ger, zupf(96, .3, 1), Z["s11"] + .5 + i * .12, .5) for i in range(5)]; platsch(Z["s24"] + .9, .15)
mischen(stille=[(Z["s30"] - .3, Z["s30"])], abstand=22.5)
