"""Komposition Franklin: eigenes Cembalo-Menuett in D-Dur mit Fagottbass, Glasharmonika für den Strom (Franklin baute später selbst eine), Knistern. Mit dem Blitz reißt die Musik ab, danach dasselbe Menuett betrunken in Moll, am Ende wieder heiter."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
def cemb(n, l=1.4): a, b = zupf(n, l, .95), zupf(n + 12, l, .95); m = min(len(a), len(b)); y = a[:m] + .45 * b[:m]; return y + .5 * fil(y, 2400, "high")
def fagott(n, l): q = zeit(l); x = 2 * ((hz(n) * q) % 1) - 1; return (fil(x, [90, 700], "band") + .7 * fil(x, [420, 620], "band")) * np.minimum(1, np.minimum(q / .02, (l - q) / .06)).clip(0) * .5
# Menuett, 3/4: je Takt Bass, Dreiklang, sechs Achtel (None = Pause)
D, G, A, HM, EM = (38, (62, 66, 69)), (43, (62, 67, 71)), (45, (61, 64, 69)), (47, (62, 66, 71)), (40, (59, 64, 67))
M = [(D, (78, None, 74, 76, 78, 79)), (G, (81, None, 79, 78, 76, 74)), (A, (76, None, 73, 74, 76, 78)), (D, (74, None, 69, None, 66, None)), (HM, (78, 79, 78, 76, 74, 73)), (EM, (76, 78, 76, 74, 73, 71)), (A, (73, 74, 76, 78, 79, 73)), (D, (74, None, 74, None, None, None))]
def menuett(a, b, g=.5, ach=.2, von=0, moll=False, schief=0.0, bass=True, duenn=False):
    z, k = a, von
    mo = lambda n: n - 1 if moll and n % 12 in (6, 11, 1) else n
    while z < b - .2:
        (gr, ak), mel = M[k % len(M)]
        for i in range(6):
            s = z + i * ach
            if s > b - .12: break
            if mel[i]: rein(mus, cemb(mo(mel[i]) + (rng.uniform(-schief, schief))), s, g, .6)
            if not duenn and i in (2, 4): [rein(mus, cemb(mo(n), .7), s, g * .28, .4) for n in ak]
        if bass: rein(mus, fagott(mo(gr) + 12, ach * 1.6), z, g * 1.1, .42); rein(mus, fagott(mo(gr) + 19, ach * .8), z + ach * 4, g * .7, .42) if z + ach * 5 < b else None
        z += ach * 6; k += 1
def glasf(noten, a, b, g=.6): [rein(mus, glas(n, b - a + .8), a, g, .35 + .1 * i) for i, n in enumerate(noten)]
def knister(s, l, g):   # Funken
    y = np.zeros(int(l * SR) + 2000)
    for i in rng.integers(0, int(l * SR), int(l * 34)): y[i:i + 500] += rng.uniform(.3, 1) * np.exp(-np.arange(500) / rng.uniform(20, 90)) * rng.standard_normal(500)
    q = np.arange(len(y)) / SR; rein(ger, fil(y, 1500, "high") * 1.4 + .16 * np.sign(np.sin(TAU * 100 * q)) * np.abs(np.sin(TAU * 3 * q)) * np.minimum(1, q / .05), s, g)
def donnerschlag(s, g=1): rein(tro, trommel(36, 2.6), s, 1.6 * g); rein(ger, fil(rau(.7), 700, "high") * np.exp(-zeit(.7) / .09) * 1.6, s, g); donner(s, 1.0 * g, 3)
flat = lambda a, b, n, g=.45, h=380: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
z = lambda s: Z[s]
# Haken
menuett(.05, z("s02") - .15, .6, .17); knister(.2, 3.4, .5); donnerschlag(z("s02")); knister(z("s02"), 1.7, 1.1); rein(mus, blech(38, 2.2), z("s02"), .8); glasf((74, 75), z("s02"), z("s03"), .5)
# Philadelphia, der Tüftler
menuett(z("s03") + .1, z("s05"), .5, .2); flat(z("s03"), z("s05"), (38, 50, 57), .3); [rein(mus, glocke(f, 3), z("s03") + .2 + i * .5, .25) for i, f in enumerate((587, 440))]
glasf((69, 73, 76, 79), z("s05"), z("s06"), .6); knister(z("s05"), z("s06") - z("s05"), .7); menuett(z("s05"), z("s06"), .3, .2, 6, bass=False, duenn=True)
glasf((74, 78, 81), z("s06"), z("s07"), .6); menuett(z("s06"), z("s08"), .4, .22, 0, duenn=True); [rein(ger, np.sin(TAU * 2900 * zeit(.7)) * np.exp(-zeit(.7) / .15), z("s07") + d, .25) for d in (.1, .5)]; knister(z("s07") + .6, 2.2, .6)
menuett(z("s08"), z("s09") - .1, .5, .2, 4); donnerschlag(z("s09"), .6); knister(z("s09"), 1.2, .8); flat(z("s09"), z("s09b"), (40, 47, 52), .5); menuett(z("s09b"), z("s10") - .5, .5, .2, 0); feuer(z("s09b"), 2.6, .5)
# 23. Dezember: Spannung unter dem Menuett
menuett(z("s10"), z("s11"), .5, .2, 4); flat(z("s11"), z("s12"), (33, 45, 52), .5, 300); glasf((69, 76, 77), z("s11"), z("s12"), .6); knister(z("s11") + .3, 4, .6)
[rein(mus, fagott(n, .32), z("s12") + .15 + i * .42, .9) for i, n in enumerate((50, 49, 47, 45, 42))]; menuett(z("s13"), z("s14"), .5, .18, 0); menuett_e = z("s15"); menuett(z("s14"), menuett_e, .4, .18, 4); herz(z("s14") + .2, z("s17") - .1, .8, .62)
flat(z("s15"), z("s17"), (33, 40, 46), .7, 420); glasf((70, 76, 82), z("s15"), z("s17"), .7); knister(z("s15") + .6, 2.8, .8); kette(z("s15") + 1.6, .7); sog(z("s17"), .5)
# der Schlag
donnerschlag(z("s17"), 1.5); rein(mus, blech(33, 3.2), z("s17"), 1.2); rein(mus, orgel([45, 51, 57, 63, 69], 2.0), z("s17"), .9); knister(z("s17"), 1.8, 1.4); P_ = W_("Pistole"); rein(tro, trommel(62, .9), z("s18") + .02, 1.4); schlag_holz(z("s18") + .02, 1.6); donner(z("s18"), .9, 2)
rein(mus, orgel([44, 50, 56, 62], z("s20") - z("s19")), z("s19"), .6); menge_ruf(z("s19") + .1, 1.8, .6); [rein(tro, trommel(50, .8), z("s19") + d, .8) for d in (0, 1.2)]
rein(mus, glas(93, 3.6), z("s20"), .5); menuett(z("s20") + .5, z("s21") - .2, .32, .30, 0, True, .28, False, True)
# Brief und Zitat 1
menuett(z("s21"), z("s22") - .1, .4, .24, 4, True, duenn=True); feuer(z("s21"), 2.8, .3)
rein(tro, trommel(36, 2.2), z("s22"), 1.2); flat(z("s22"), z("s24"), (38, 45, 50, 53), .7, 420); glasf((74, 77, 81), z("s22"), z("s24"), .7); knister(z("s22"), 5.4, .7); rein(mus, cello(57, 2.6), z("s22"), .5); rein(mus, cello(58, 2.8), z("s23"), .6)
rein(tro, trommel(40, 1.5), z("s23"), .9); [rein(mus, cemb((62, 63)[i % 2], .3), z("s24") + i * .07, .4) for i in range(21)]; glasf((86, 87), z("s25"), z("s26"), .5); flat(z("s25"), z("s26"), (38, 50, 53), .5)
herz(z("s26"), z("s27"), 1.0, .8); rein(mus, cello(53, 2.0), z("s26"), .6); ST = W_("verletzter"); [rein(mus, fagott(n, .45), ST + i * .36, .9) for i, n in enumerate((45, 44, 43, 38))]; klinge(ST, .8)
# Geheimhaltung: schleichendes Zupfen
def schleich(a, b, folge, g=.5, sch=.3): [rein(mus, zupf(folge[i % len(folge)], .8, .5), a + i * sch, g, .4 + .2 * (i % 2)) for i in range(int((b - a) / sch))]
schleich(z("s28"), z("s30") - .1, (50, 57, 53, 57, 49, 57, 52, 57)); [rein(mus, fagott(n, .24), z("s29") + i * .6, .6) for i, n in enumerate((38, 45, 44))]
flat(z("s30"), z("s32"), (38, 45, 53), .5); rein(mus, orgel([50, 57, 62, 65], z("s31") - z("s30")), z("s30"), .4); rein(tro, trommel(56, .7), z("s30") + .45, 1.0); menuett(z("s31"), z("s32") - .1, .42, .23, 4, True); glasf((69, 74, 77), z("s30"), z("s31"), .4)
# doch bewahrt, dann der Blitzableiter
menuett(z("s32"), z("s34"), .5, .2, 0); flat(z("s32"), z("s34"), (43, 50, 55), .3); stoff(z("s32") + .4, .3)
menuett(z("s34"), z("s35"), .5, .2, 4); donnerschlag(z("s35"), .9); regen(z("s35"), 2.6, .5); rein(mus, orgel([38, 50, 57, 62, 66, 69], z("s36") - z("s35")), z("s35"), .7); rein(mus, blech(38, 2.4), z("s35"), .5)
menuett(z("s36") + .05, T - 1.6, .6, .18, 0); knister(z("s36") + 1.0, .7, .7); knister(z("s36") + 2.2, .8, .7); [rein(mus, cemb(n, 2), T - 1.5, .5) for n in (50, 62, 66, 69, 74)]
mischen(stille=[(z("s17") - .22, z("s17"))], abstand=23)
