"""Komposition Mondschwindel: eigener Mondwalzer in F mit singender Säge, Marimba und Harfe; ratternde Druckpresse für die Zeitung, Fagott-Hüpfer für die Tiere. Bei der Wahrheit bricht der Walzer ab, am Ende schwebt er langsam über dem echten Mond."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
def marimba(n, l=.9): q = zeit(l); return (np.sin(TAU * hz(n) * q) * np.exp(-q / .28) + .35 * np.sin(TAU * hz(n) * 3.93 * q) * np.exp(-q / .06) + .1 * np.sin(TAU * hz(n) * 9.2 * q) * np.exp(-q / .02)) * np.minimum(1, q / .003) * .7
def saege_solo(folge, g=.4):   # singende Säge: gleitet von Ton zu Ton; folge = [(ton, sekunden)]
    f = np.concatenate([np.full(int(l * SR), float(n)) for n, l in folge]); f = fil(f - f[0], 5, "low", 1) + f[0]; q = np.arange(len(f)) / SR; l = len(f) / SR
    return np.sin(TAU * np.cumsum(hz(f + .28 * np.sin(TAU * 5.6 * q) * np.minimum(1, q / .5))) / SR) * np.minimum(1, np.minimum(q / .15, (l - q) / .4)).clip(0) * g
AK = ((41, 57, 60), (38, 57, 62), (43, 58, 62), (36, 58, 64)); MEL = (72, None, 77, 76, 74, 72, 74, None, 70, 67, None, 72)
def walzer(a, b, g=.7, sch=.28, mel=True, tr=0):
    i, s = 0, a
    while s < b - .1:
        ak = AK[(i // 3) % 4]
        if i % 3 == 0: rein(mus, zupf(ak[0] + tr, 1.2, .3), s, g * 1.2, .4)
        else: [rein(mus, marimba(n + tr, .5), s, g * .4, .35) for n in ak[1:]]
        if mel and MEL[i % 12]: rein(mus, marimba(MEL[i % 12] + tr), s, g * .75, .65)
        i += 1; s += sch
def presse(a, b, g=.5, sch=.26):   # Druckpresse
    k, s = 0, a
    while s < b - .1: rein(tro, fil(rau(.12), (300, 1800) if k % 4 else (90, 900), "band") * np.exp(-zeit(.12) / .025), s, g * (1.3, .4, .7, .4)[k % 4], .4 + .2 * (k % 2)); s += sch; k += 1
def pauke(s, g=1.0, f=42): rein(tro, trommel(f, 1.8), s, g)
def hops(s, folge, sch=.2, g=.8): [rein(mus, strich(n, .22), s + i * sch, g, .45) for i, n in enumerate(folge) if n]
def harfe(s, folge, sch=.08, g=.5): [rein(mus, zupf(n, 2.4, .7), s + i * sch, g, .3 + .4 * i / len(folge)) for i, n in enumerate(folge)]
flat = lambda a, b, n, g=.45, h=380: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
# Mond und Zeitung
pauke(.02, .9); flat(0, z("s03"), (41, 48, 57), .5); rein(mus, saege_solo([(72, .8), (77, .9), (81, 1.7)], .5), .05); [stoff(z("s02") + i * .45, .8, .5) for i in range(3)]; harfe(z("s02"), (65, 69, 72, 77, 81))
presse(z("s03"), z("s04"), .8); schlag_holz(z("s03") + .3, .9); hops(z("s03") + .4, (53, 53, 57, 60, None, 53), .2)
walzer(z("s04"), z("s06"), .75); wasser(z("s04"), 3.2, .4); presse(z("s05"), z("s06"), .5); [rein(mus, glocke(f, 2.5), z("s05") + .1 + i * .2, .4) for i, f in enumerate((1047, 1319))]
# Herschel und das Riesenrohr
walzer(z("s06"), z("s08"), .6, mel=False); rein(mus, saege_solo([(69, .9), (72, .9), (77, 1.6), (76, 1.6)], .35), z("s06") + .1); knarz(z("s07") + .3, 2.2, .5)
flat(z("s08"), z("s09"), (29, 41, 48), .6); knarz(z("s08") + .1, 1.5, .6); V = W_("sieben Tonnen"); pauke(V, 1.6, 34); schlag_holz(V, 1.0); hops(V + .4, (41, 36, 29), .3, 1.0)
harfe(z("s09") + .1, (60, 65, 69, 72, 77, 79, 81, 84), .13); rein(mus, glas(81, 2.8), z("s09"), .5); flat(z("s09"), z("s10"), (41, 48, 55), .4)
# Die Tiere
[pauke(z("s10") + d, 1.0, 40) for d in (.05, .4, .75, 1.1)]; hops(z("s10") + .05, (41, 41, 44, 41, 48, 41), .22, 1.1)
walzer(z("s11"), z("s12"), .7, .25, tr=2); rein(mus, saege_solo([(79, .5), (83, .5), (86, .9)], .3), z("s11") + .8)
hops(z("s12") + .05, (48, None, 52, None, 55, None, 52, None, 53, None, 57, None, 60, None, 48, 48), .21, 1.0); [schlag_holz(z("s12") + .1 + i * .42, .35) for i in range(8)]; walzer(z("s12"), z("s14"), .4, .42, mel=False)
walzer(z("s14"), z("s15"), .7, .28); feuer(z("s14"), 2.9, .9)
# Landung und Zitat
sog(z("s15"), .3); pauke(z("s15"), 1.3); flat(z("s15"), z("s16"), (38, 50, 57), .7); [stoff(z("s15") + i * .42, .9, .5) for i in range(7)]; rein(mus, chor((62, 65, 69, 74), 3.4, 1), z("s15"), .8)
flat(z("s16"), z("s19"), (41, 48, 57), .5); rein(mus, saege_solo([(77, 1.6), (76, 1.0), (74, 1.4), (72, 1.4), (74, 1.2), (77, 1.6)], .42), z("s16") + .1); [harfe(s, k, .16, .45) for s, k in ((z("s16"), (53, 60, 65, 69)), (z("s17"), (50, 57, 62, 65)), (z("s18"), (46, 53, 58, 62)))]
walzer(z("s19"), z("s21"), .75, .24); rein(mus, chor((53, 60, 65, 69), 2.0, 1), z("s20"), .8); harfe(z("s20"), (65, 69, 72, 77, 81, 84), .07)
walzer(z("s21"), z("s22"), .7, .24, tr=2); presse(z("s21"), z("s22"), .4); menge_ruf(z("s21") + .2, 2.4, .5)
# Schluss, Brand
schlag_holz(z("s22") + .4, 1.8); pauke(z("s22") + .4, 1.5, 36); flat(z("s22") + .4, z("s23"), (36, 42, 48), .4)
flat(z("s23"), z("s24"), (38, 45, 53, 56), .6, 500); rein(mus, saege_solo([(69, 1.0), (75, 1.0), (81, 1.1)], .4), z("s23")); sog(z("s24"), .5, 1.6)
pauke(z("s24"), 1.6, 34); donner(z("s24"), .6, 2.4); feuer(z("s24"), 2.7, 1.3); rein(mus, blech(38, 2.6), z("s24"), .8); rein(mus, blech(44, 2.0), z("s24") + .8, .6)
# Wahrheit: der Walzer ist weg, nur noch Holz und Fagott
K = W_("keine Riesenlinse"); [rein(ger, fil(rau(.2), [500, 5000], "band") * np.exp(-zeit(.2) / .07), K + d, 1.2) for d in (0, .18)]; hops(z("s25") + .2, (48, 47, 46, 45), .42, .9); pauke(K, 1.0)
for w, n in (("Keine Ziegen", 45), ("Keine Biber", 41)): schlag_holz(W_(w) + .75, 1.5); hops(W_(w), (n + 12, n + 7, n), .2, 1.0)
presse(z("s28"), z("s30"), .45, .2); hops(z("s28") + .1, (53, None, 56, 57, None, 53, None, 48, 50, None, 53, 51, 50, 48, None, 41, None, 53, 56, 57), .24, .8); rein(mus, klavier(41, 2.5), z("s29"), .6)
# Der echte Herschel
rein(mus, klavier(53, 3), z("s30"), .6); schlag_holz(W_("ist echt") + .3, 1.5); flat(z("s30"), z("s32"), (41, 48, 57), .5); harfe(z("s31"), (53, 60, 65, 69, 72, 77, 81), .22, .5); rein(mus, saege_solo([(77, 1.2), (76, .6), (74, .6), (72, 1.4)], .3), z("s31") + .2)
walzer(z("s32"), z("s33"), .8, .22); [stoff(z("s33") + i * .22, .9, .3) for i in range(8)]; hops(z("s33"), (60, 61, 62, 63, 64, 65, 66, 67), .19, .8); flat(z("s33"), z("s34"), (36, 43, 49), .4)
[rein(mus, klavier(n, 2.4), z("s34") + i * .5, .5) for i, n in enumerate((65, 64, 60, 57, 58, 57, 53))]; flat(z("s34"), z("s35"), (41, 48, 56), .4)
walzer(z("s35"), z("s36"), .7, .26, tr=-2); [schlag_holz(z("s35") + .1 + i * .52, .5) for i in range(8)]
for i, w in enumerate(("Englisch", "Französisch", "Italienisch", "Deutsch")): s = W_(w) - .1; rein(mus, glocke(hz(72 + (0, 2, 4, 7)[i]), 1.5), s, .5); schlag_holz(s, .7); hops(s, (53 + 2 * i, 60 + 2 * i), .18, .9)
# Der echte Mond
flat(z("s37"), z("s39"), (29, 41, 48, 57), .6); rein(mus, chor((53, 60, 65, 69), z("s39") - z("s37") + .5, 0), z("s37"), .9); rein(mus, saege_solo([(72, 1.2), (77, 1.2), (81, 1.6), (79, 1.0), (77, 1.6)], .45), z("s37") + .2); donner(z("s37") + .2, .4, 3.0); pauke(z("s38") + 1.5, 1.0, 38); harfe(z("s38"), (53, 60, 65, 69, 72, 77), .2, .5)
hops(z("s39") + .9, (48, None, 52, None, 55, 57, 60), .2, 1.0); walzer(z("s39") + 1.0, T - 1.6, .75, .26); [rein(mus, klavier(n, 2.5), T - 1.5, .7) for n in (29, 41, 57, 60, 65)]; rein(mus, saege_solo([(77, .5), (84, 1.0)], .35), T - 1.5)
mischen(stille=[(z("s25") - .05, z("s25") + .25)], abstand=23)
