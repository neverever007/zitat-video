"""Komposition Shackleton, Teil 1: Seemannslied im Sechsachteltakt in d-dorisch für Banjo und Konzertina. Je enger das Eis, desto dünner das Lied: erst volle Fahrt, dann nur noch einzelne Töne über geriebenem Glas, knarrendes Holz und tiefe Pauken; auf der Insel kommt das Lied zurück, vor dem Meer reißt es ab."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
huel = lambda q, l, a=.03, b=.08: np.minimum(1, np.minimum(q / a, (l - q) / b)).clip(0)
def banjo(n, l=.7): y = zupf(n, l, .95); return (fil(y, 320, "high") * 1.5 + .4 * y) * np.exp(-zeit(l)[:len(y)] / .22)
def konz(n, l=.4, g=1.0): q = zeit(l); return fil(saege(hz(n), len(q), 3, .13), [260, 3000], "band") * huel(q, l, .04, .07) * (1 + .12 * np.sin(TAU * 6 * q)) * .5 * g      # Konzertina: schwebende Zungen
pauke = lambda s, g=1.0, f=44: rein(tro, trommel(f, 1.6), s, g)
flat = lambda a, b, n, g=.45, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def glasig(a, b, n, g=.5): [rein(mus, glas(k, b - a + 1.2), a - .2, g, .3 + .4 * (i % 2)) for i, k in enumerate(n)]
AK = {"d": (38, (62, 65, 69)), "C": (36, (60, 64, 67)), "F": (41, (60, 65, 69)), "a": (45, (60, 64, 69)), "G": (43, (62, 67, 71)), "B": (46, (62, 65, 70))}
FOLGE = "ddCCddCaFFCCdCdd"
MEL = (74, 0, 74, 77, 0, 74, 69, 0, 69, 69, 0, 72, 76, 0, 76, 76, 74, 72, 67, 0, 67, 67, 0, 72, 74, 0, 74, 77, 76, 74, 69, 0, 74, 77, 0, 79, 81, 79, 77, 76, 0, 72, 74, 0, 0, 0, 0, 69, 81, 0, 81, 81, 79, 77, 77, 0, 77, 81, 0, 81, 79, 0, 76, 72, 0, 76, 79, 0, 76, 72, 0, 74, 77, 0, 74, 69, 0, 77, 76, 0, 72, 67, 0, 72, 74, 0, 69, 74, 77, 76, 74, 0, 0, 0, 0, 0)
def lied(a, b, g=.7, ach=.19, tr=0, solo=konz, von=0, bass=True, beg=True):
    s, i = a, von
    while s < b - .08:
        ba, ak = AK[FOLGE[(i // 6) % 16]]; u = i % 6
        if bass and u == 0: rein(mus, zupf(ba + tr, 1.0, .3), s, g * 1.1, .5)
        if beg and u % 3: [rein(mus, banjo(n + tr, .35), s + k * .012, g * .34, .65) for k, n in enumerate(ak)]
        n = MEL[i % 96]
        if n and solo: rein(mus, solo(n + tr, ach * (1.9 if not MEL[(i + 1) % 96] else .95)) if solo is konz else solo(n + tr), s, g * (.7 if solo is konz else .95), .4)
        i += 1; s += ach
def einzeln(a, b, N_, d=.55, g=.8, w=banjo): [rein(mus, w(n, 1.2), a + i * d, g, .35 + .3 * (i % 2)) for i, n in enumerate(N_) if n and a + i * d < b]
def krach(s, g=1.0): knarz(s, 1.1, g); rein(ger, fil(rau(.5), [300, 4200], "band") * np.exp(-zeit(.5) / .05), s + .1, g * 1.4)
def ball(s, g=1.0): rein(ger, trommel(110, .25, .5), s, g)
# Festgefroren
pauke(.02, 1.3); glasig(0, z("s03"), (62, 69, 77), .6); wind(0, z("s02"), 1.1); knarz(.6, 1.6, .9); einzeln(.5, z("s02"), (74, 77, 69, 0, 72, 69), .5, .9); pauke(z("s02") + .1, .7, 60); einzeln(z("s02") + .2, z("s03"), (81, 0, 80, 0), .5, .8)
lied(z("s03"), z("s05"), .8, .2); pauke(z("s04"), 1.2); schritte(z("s04"), 5, .7, .3); lied(z("s05"), z("s06"), .75, .19, 0, banjo, 48); schritte(z("s06"), 4, .8, .4); lied(z("s06"), z("s07"), .7, .19, 0, konz, 66)
flat(z("s07"), z("s08"), (50, 57, 62, 65), .6); wasser(z("s07"), 3.6, .6); [rein(mus, glocke(hz(n), 2.8), z("s07") + d, .5) for d, n in ((0, 62), (.5, 69))]; lied(z("s08"), z("s09"), .8, .185, 0, konz, 0)
lied(z("s09"), z("s11"), .85, .18, 5, konz, 48); wasser(z("s09"), 3.4, .7); rein(mus, glocke(hz(79), 2.4), z("s10"), .7); pauke(z("s10"), .9)
# Ausfahrt und Eis
lied(z("s11"), z("s12"), 1.0, .18, 0, konz, 0); wasser(z("s11"), 2.4, .8); pauke(z("s12"), 1.0); lied(z("s12"), z("s13"), .65, .22, 0, banjo, 30); [krach(z("s12") + d, .9) for d in (.8, 2.2)]; lied(z("s13"), z("s14"), .5, .25, 0, banjo, 48, beg=False)
flat(z("s14"), z("s15"), (38, 45, 53), .7); [schlag_holz(z("s14") + .3 + i * .62, 1.0) for i in range(6)]; einzeln(z("s14") + .1, z("s15"), (69, 0, 68, 0, 65, 0, 62), .5, .8)
glasig(z("s15"), z("s17"), (62, 65, 74), .6); [rein(ger, fil(rau(.05), [1400, 5200], "band") * np.exp(-zeit(.05) / .008), z("s15") + i * .5, 1.3) for i in range(4)]; wind(z("s16"), z("s17") - z("s16"), .9); [rein(mus, cello(n, 1.3), z("s16") + i * 1.05, .8) for i, n in enumerate((62, 57, 50))]
morse = lambda s, g=1.0: [rein(ger, np.sin(TAU * 720 * zeit(l)) * huel(zeit(l), l, .005, .005) * .3, s + d, g) for d, l in ((0, .07), (.13, .07), (.26, .07), (.45, .2), (.71, .2), (.97, .2), (1.27, .07), (1.4, .07), (1.53, .07))]
morse(z("s17") + .3, .8); flat(z("s17"), z("s18"), (45, 52), .4); pauke(W_("haben sie nicht"), 1.3); glasig(z("s18"), z("s19"), (61, 68), .7); rein(mus, cello(53, 1.8), z("s18"), .8)
# Tagesablauf
lied(z("s19"), z("s20"), .7, .2, 0, banjo, 0); [rein(mus, glocke(hz(86), 1.0), z("s19") + .3 + i * .4, .35) for i in range(4)]; lied(z("s20"), z("s21"), 1.0, .165, 0, konz, 48); [ball(z("s20") + d, 1.5) for d in (.05, .8, 1.45, 2.1)]; menge_ruf(z("s20") + .8, 1.6, .5); lied(z("s21"), z("s22"), 1.0, .155, 0, banjo, 0); schritte(z("s21"), 8, .7, .24)
flat(z("s22"), z("s24"), (53, 57, 60, 65), .7); lied(z("s22"), z("s24"), .55, .24, 0, konz, 48, beg=False)
# Das Eis drückt
krach(z("s24"), 1.8); pauke(z("s24"), 1.5); donner(z("s24"), .8, 2.4); flat(z("s24"), z("s26"), (38, 45, 51), .8); stein(z("s25"), 3.0, 1.0); [knarz(z("s25") + i * .8, 1.0, 1.2) for i in range(4)]; herz(z("s25"), z("s26"), .9, .8)
lied(z("s26"), z("s27"), .5, .24, 0, banjo, 0, beg=False); schlag_holz(z("s26") + .3, 1.2); schlag_holz(z("s26") + .8, 1.2); flat(z("s27"), z("s28"), (38, 44, 50), .7); [knarz(z("s27") + i * .7, 1.1, 1.5) for i in range(3)]; krach(z("s28") + .1, 1.6); rein(mus, glas(80, 2.6), z("s28"), .6)
wasser(z("s29"), z("s30") - z("s29"), 1.8); ostinato([(0, 0, (26,))], z("s29"), z("s31"), .7, 1.0, .19); pauke(z("s29"), 1.2); pauke(z("s30"), 1.3); [rein(mus, blech(n, 2.4), z("s30"), .4) for n in (50, 57, 65)]
# Auf dem Eis
lied(z("s31"), z("s32"), .6, .23, -5, banjo, 0); stoff(z("s31") + .3, .9); stoff(z("s31") + 1.2, .8); einzeln(z("s32"), z("s33"), (74, 72, 0, 69), .4, .9); schlag_holz(z("s32") + .7, 1.3); lied(z("s33"), z("s34"), .7, .26, -5, None, 0); stein(z("s33"), 2.8, .9); wind(z("s33"), 2.8, .7)
flat(z("s34"), z("s36"), (38, 45, 53, 57), .7); [rein(mus, cello(n, 1.5), z("s34") + .1 + i * 1.15, 1.0) for i, n in enumerate((69, 65, 62, 57))]; knarz(z("s35"), 1.6, 1.3); wasser(z("s35") + .6, 1.8, .9); pauke(z("s35") + 1.6, .9, 36)
glasig(z("s36"), z("s38"), (62, 69, 76), .4); wasser(z("s36"), z("s38") - z("s36"), .7); lied(z("s36"), z("s38"), .5, .25, 0, banjo, 0, beg=False); lied(z("s38"), z("s39"), .85, .18, 0, konz, 72); [rein(mus, konz(n, .12), W_("und Pinguine") + .3 + i * .16, .9) for i, n in enumerate((86, 81))]
[schlag_holz(z("s39") + .1 + i * .1, .5) for i in range(12)]; flat(z("s39"), z("s41"), (45, 52, 57), .6); einzeln(z("s39") + .1, z("s40"), (69, 72, 76, 81), .5, .8); krach(z("s40") + .1, 1.4); krach(z("s40") + 1.0, 1.1)
ostinato([(0, 0, (38,))], z("s41"), z("s44"), .6, .9, .2, (0, 12, 7, 0, 12, 7)); lied(z("s41"), z("s42"), .8, .2, 0, konz, 0, beg=False); wasser(z("s41"), z("s44") - z("s41"), 1.0); wind(z("s42"), z("s44") - z("s42"), .9); [rein(mus, blech(n, 2.6), z("s43") + .1, .45) for n in (50, 57, 62)]; pauke(z("s43"), 1.1)
# Land
pauke(z("s44"), 1.3); lied(z("s44"), z("s46"), 1.05, .175, 0, konz, 48); menge_ruf(z("s44") + .1, 1.8, .7); schlag_holz(z("s45") + .2, 1.8); schlag_holz(z("s45") + .5, 1.3)
glasig(z("s46"), z("s47"), (62, 65), .6); wind(z("s46"), z("s47") - z("s46"), .9); rein(mus, cello(57, 2.6), z("s46") + .2, .8); herz(z("s47"), z("s48"), 1.1, .85); flat(z("s47"), z("s48"), (38, 45, 53), .6); einzeln(z("s47") + .2, z("s48"), (69, 0, 70, 0, 69, 0, 65), .55, .8)
donner(z("s48"), 1.6, 3.2); pauke(z("s48"), 1.6, 36); wasser(z("s48"), z("s49") - z("s48"), 2.0); regen(z("s48"), z("s49") - z("s48"), 1.0); [rein(mus, blech(n, 2.6), z("s48"), .6) for n in (38, 50, 56)]; einzeln(z("s49") + .1, z("s50"), (81, 0, 77, 0), .45, 1.0)
flat(z("s50"), T - .3, (38, 45, 50, 57), .7); wasser(z("s50"), T - z("s50") - .4, .9); lied(z("s50"), z("s51"), .6, .24, 0, banjo, 0, beg=False); lied(z("s51"), R.ENDE + .3, .85, .19, 0, konz, 0)
E_ = R.ENDE + .5; [rein(mus, banjo(n, 1.6), E_ + i * .13, 1.0) for i, n in enumerate((62, 69, 74, 77, 81))]; [rein(mus, konz(n, 2.0), E_ + .7, .55) for n in (62, 69, 74)]; pauke(E_ + .7, 1.2)
mischen(stille=[(W_("haben sie nicht") - .3, W_("haben sie nicht")), (z("s48") - .4, z("s48"))], abstand=23)
