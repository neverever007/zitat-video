"""Komposition Box Brown: Eisenbahnrhythmus und Zupfbass in G, Cello für die Familie, enge Töne und Herzschlag in der Kiste, Hymnenchor beim Öffnen, Varieté-Klavier auf der Bühne."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
def zug(a, b, g=.5, sch=.17):   # Dampflok: vier Schläge, der erste betont
    k, s = 0, a
    while s < b - .1: q = zeit(.16); rein(tro, fil(rau(.16), [260, 2600], "band") * np.minimum(1, q / .012) * np.exp(-q / .045), s, g * (1, .45, .65, .45)[k % 4], .4 + .2 * (k % 2)); s += sch; k += 1
def bass(a, b, folge, g=.7, sch=.34):
    for i in range(int((b - a) / sch)): rein(mus, zupf(folge[i % len(folge)], .9, .35), a + i * sch, g * (1.2 if i % 4 == 0 else .85), .45)
def melodie(a, folge, sch=.34, g=.5, l=1.6):
    for i, n in enumerate(folge):
        if n: rein(mus, zupf(n, l, .8), a + i * sch, g, .62)
flat = lambda a, b, n, g=.45, h=380: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def pauke(s, g=1.0, f=42): rein(tro, trommel(f, 2.0), s, g)
def pfeife(s, g=.4, l=1.1): q = zeit(l); rein(mus, sum(np.sin(TAU * hz(n) * q * (1 + .004 * np.sin(TAU * 5 * q))) for n in (67, 71, 74, 76)) * .16 * np.minimum(1, np.minimum(q / .08, (l - q) / .35)).clip(0), s, g)
G, C, D, EM = (31, 43, 38, 43), (36, 43, 40, 43), (38, 45, 42, 45), (40, 47, 43, 47)
# Haken und Richmond
schlag_holz(.02, .9); pauke(.02, 1.0); bass(.1, z("s02"), EM, .8); zug(.1, z("s04"), .5); bass(z("s02"), z("s03"), G, .8); pfeife(z("s02") + .3, .5); bass(z("s03"), z("s04"), G, .7); melodie(z("s03") + .1, (67, 71, 74, 76, 74, 71, 67, 64), .3)
bass(z("s04"), z("s05") - .1, EM + G, .7); melodie(z("s04") + .2, (64, 67, 71, None, 69, 67, 64, None, 62, 64), .38, .45)
pauke(z("s05"), 1.4); kette(z("s05") + .05, .9); rein(mus, blech(40, 2.0), z("s05"), .7)
# Familie
flat(z("s06"), z("s08"), (43, 50, 59), .5); [rein(ger, sum(np.sin(TAU * f * zeit(.3)) * np.exp(-zeit(.3) / .07) for f in (3100, 4300, 5700)) * .14, z("s06") + .3 + i * .42, .9) for i in range(4)]
[rein(mus, cello(n, l), z("s07") + d, .6) for n, l, d in ((67, 1.0, 0), (71, .9, .7), (74, 1.3, 1.3))]
flat(z("s08"), z("s10"), (40, 46, 52), .6); [rein(mus, zupf(n, .6, .3), z("s08") + .1 + i * .4, .9) for i, n in enumerate((40, 41, 40, 39))]; V = W_("verkauft"); pauke(V + .1, 1.6, 36); schlag_holz(V + .1, 1.3); rein(mus, blech(39, 2.2), V + .1, .8)
flat(z("s10"), z("s12"), (40, 47, 55), .6); [rein(mus, cello(n, l), z("s10") + d, .85) for n, l, d in ((64, 1.0, .1), (62, .9, .9), (59, 1.7, 1.6))]; knarz(z("s10") + .2, 2.6, .35); schritte(z("s10") + .2, 6, .4, .48)
# Die Idee, das Paket
melodie(z("s12") + .4, (59, 62, 67, 71, 74), .24, .6); rein(mus, glocke(784, 3), z("s12") + 1.2, .5); flat(z("s12"), z("s13"), (43, 50, 57), .4)
[pauke(z("s13") + d, .9) for d in (0, .62, 1.24, 1.86)]; flat(z("s13"), z("s14"), (40, 47, 52), .55); bass(z("s14"), z("s16"), G + C, .8); zug(z("s14"), z("s16"), .4); melodie(z("s14") + .2, (67, 71, 74, None, 76, 74, 71, 67, 69, None, 71, 74, 71, 67), .34, .5); schlag_holz(z("s15") + .28, 1.0)
bass(z("s16"), z("s17"), EM, .6, .5); platsch(W_("Wasser"), .35); schlag_holz(W_("Kekse"), .5); melodie(z("s16") + .3, (64, None, 67, None, 71, None, 69, None), .5, .45); bass(z("s17"), z("s18"), G, .8); [schlag_holz(z("s17") + .6 + i * .3, .6) for i in range(3)]
# Kopfüber
schlag_holz(z("s18") + .02, 1.4); rein(mus, np.concatenate([cello(n, .3) for n in (74, 71, 67, 62)]), z("s18") + .1, .8); schlag_holz(z("s18") + 1.05, 1.5); pauke(z("s18") + 1.05, 1.2)
wasser(z("s19"), 3.0, .8); zug(z("s19"), z("s20"), .6, .24); pfeife(z("s19") + .2, .6, 1.4); bass(z("s19"), z("s20"), C, .7, .48)
pauke(z("s20"), 1.4, 36); flat(z("s20"), z("s23"), (33, 40, 46), .6); rein(mus, glas(77, z("s23") - z("s20")), z("s20"), .5); herz(z("s20") + .3, z("s23") - .1, .9, .8); [schlag_holz(z("s22") + .15 + i * .63, .8) for i in range(4)]
pauke(z("s23"), 1.5, 34); herz(z("s23") + .3, z("s25") - .1, 1.4, .56); [rein(mus, glas(n, z("s25") - z("s23") + .3), z("s23"), .6) for n in (76, 77, 82)]; flat(z("s23"), z("s25"), (33, 39, 45), .7, 460); sog(z("s25"), .4)
# Rettung aus Versehen
bass(z("s25"), z("s26") - .1, (43, 47, 50, 52), .75, .42); melodie(z("s25") + .5, (67, None, 66, None, 64, None, 62), .42, .5)
stein(z("s26"), 1.1, .8); schlag_holz(z("s26") + 1.1, 1.6); pauke(z("s26") + 1.1, 1.3); [schlag_holz(z("s27") + d, 1.2) for d in (.2, .4)]; bass(z("s27"), z("s28"), G, .7); rein(mus, chor((55, 62, 67, 71), 2.4), z("s28") - .1, .8); melodie(z("s28") + .1, (67, 71, 74, 79), .3, .5)
# Philadelphia
zug(z("s29"), z("s30"), .55); bass(z("s29"), z("s30"), G + C, .8); melodie(z("s29") + .2, (67, 71, 74, 76, 74, 71, 74, 79), .36, .55); [rein(mus, glocke(f, 4), W_("Philadelphia") + d, .45) for f, d in ((392, 0), (523, .5))]
flat(z("s30"), z("s33"), (38, 45, 52), .5); herz(z("s30") + .2, z("s31"), .6, .9); [schlag_holz(z("s31") + d, 1.6) for d in (.33, .68, 1.03)]; melodie(z("s32") + .1, (62, None, 64, None, 66, None), .3, .4); rein(mus, glocke(587, 3), W_("antwortet") + 1.0, .5)
knarz(z("s33"), .8, .9); pauke(z("s33") + .75, 1.3); rein(mus, orgel([43, 50, 59, 62, 67], z("s34") - z("s33") - .5), z("s33") + .7, .6)
rein(mus, chor((43, 55, 59, 62, 67), z("s35") - z("s34") + .4, 1), z("s34"), 1.1); rein(mus, chor((48, 55, 60, 64, 72), z("s36") - z("s35") + .5, 1), z("s35"), 1.1); rein(mus, orgel([43, 55, 62], z("s35") - z("s34")), z("s34"), .4); rein(mus, orgel([36, 48, 55], z("s36") - z("s35")), z("s35"), .4); melodie(z("s34") + .2, (67, 71, 74, 79, 78, 74, 71, 74, 76, 79, 76, 72, 74, 76, 79), .36, .5)
X_ = R.WORTE[R.ab("Henry Box")]; bass(z("s36"), z("s38"), G + D, .8); zug(z("s36"), z("s38"), .45); B_ = R.WORTE[R.ab("Henry Box") + 1][1]; schlag_holz(B_, 1.8); pauke(B_, 1.5); melodie(z("s36") + .1, (67, None, 71, None, 74, 76, 74, 71, 67, 71, 74, 79), .36, .55)
# Bühne: Varieté-Klavier
def varieté(a, b, g=.6, sch=.21):
    A = ((43, 59, 62), (48, 60, 64), (38, 60, 66), (43, 59, 62)); M_ = (79, 78, 79, 83, 81, 79, 76, 79, 78, 76, 74, 78, 79, 74, 71, 74); i, s = 0, a
    while s < b - .1:
        ak = A[(i // 4) % 4]; rein(mus, klavier(ak[0], .5) if i % 2 == 0 else klavier(ak[1], .35) + klavier(ak[2], .35), s, g, .4); rein(mus, klavier(M_[i % 16], .7), s, g * .8, .62); i += 1; s += sch
varieté(z("s38"), T - 2.4); menge_ruf(z("s38") + .2, 2.4, .45); pauke(z("s39"), 1.2); sog(z("s39"), .4); [rein(mus, glocke(f, 2.5), z("s39") + .1 + i * .09, .35) for i, f in enumerate((784, 988, 1175, 1568))]; pauke(z("s40"), 1.0); [rein(mus, klavier(n, 3), T - 2.3, .7) for n in (31, 43, 59, 62, 67, 79)]; rein(mus, chor((55, 59, 62, 67), 2.4, 1), T - 2.4, .7)
mischen(stille=[(z("s22") + .1, z("s22") + .6)], abstand=23)
