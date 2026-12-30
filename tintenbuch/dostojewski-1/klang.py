"""Komposition Dostojewski 1: russischer Männerchor in d-Moll, Trommelwirbel und tiefe Glocke für den Platz; Balalaika-Tremolo für Freunde und Freude; völlige Stille beim ausbleibenden Schuss; Cello für den Brief; am Ende ein hastiger Spieltisch-Walzer mit Klappern der Roulettekugel."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
pauke = lambda s, g=1.0, f=42: rein(tro, trommel(f, 1.6), s, g)
flat = lambda a, b, n, g=.45, h=380: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def ch(a, b, n, g=.6, v=0): rein(mus, chor(n, b - a + .7, v), a, g)
def gl(s, n=50, g=.6): rein(mus, glocke(hz(n), 6), s, g)
def wirbel(a, b, g0, g1):
    """kleine Trommel"""
    s = a; x = fil(rau(.12), [180, 3800], "band") * np.exp(-zeit(.12) / .022) + .35 * np.sin(TAU * 190 * zeit(.12)) * np.exp(-zeit(.12) / .03)
    while s < b - .04: rein(tro, x, s + rng.uniform(-.006, .006), (g0 + (g1 - g0) * (s - a) / (b - a)) * rng.uniform(.75, 1.1), .55); s += .062
def bala(n, s, l, g=.4):
    """Balalaika-Tremolo auf einem Ton"""
    y = zupf(n, .32, .9) * np.exp(-zeit(.32)[:len(zupf(n, .32, .9))] / .12); i = 0
    while i * .085 < l - .05: rein(mus, y, s + i * .085, g * (1, .75)[i % 2] * (.8 + .3 * np.sin(np.pi * i * .085 / l)), .62); i += 1
def lied(s, noten, g=.4, tempo=1.0):
    for n, l in noten:
        if n: bala(n, s, l * tempo, g)
        s += l * tempo
def bass(a, b, folge, sch=.5, g=.8):
    s, i = a, 0
    while s < b - .1: rein(mus, zupf(folge[i % len(folge)], .9, .3), s, g * (1.1 if i % 2 == 0 else .7), .4); s += sch; i += 1
def cel(s, noten, g=.5):
    for n, l in noten: rein(mus, cello(n, l + .15), s, g, .4); s += l
def walz(a, b, sch=.2, tr=0, g=.7):
    """hastiger Spieltisch-Walzer: Klavier"""
    B = (38, 45, 43, 46, 38, 45, 45, 38); AK = ((57, 62, 65), (57, 61, 64), (58, 62, 67), (58, 62, 65), (57, 62, 65), (55, 61, 64), (57, 61, 67), (57, 62, 65)); M = (74, 77, 76, 73, 76, 74, 79, 77, 74, 82, 81, 77, 81, 77, 74, 76, 73, 69, 73, 76, 79, 74, 0, 0); s, i = a, 0
    while s < b - .1:
        k = (i // 3) % 8
        if i % 3 == 0: rein(mus, klavier(B[k] + tr, 1.0), s, g)
        else: [rein(mus, klavier(n + tr, .35), s, g * .28) for n in AK[k]]
        if M[i % 24]: rein(mus, klavier(M[i % 24] + tr, .8), s, g * .55, .62)
        s += sch; i += 1
def kugel(a, l, g=.7, dichte=.05):
    s, d = a, dichte
    while s < a + l: rein(ger, np.sin(TAU * rng.uniform(1500, 2300) * zeit(.05)) * np.exp(-zeit(.05) / .009), s, g * rng.uniform(.5, 1), rng.uniform(.3, .7)); s += d; d *= 1.045
Dm, Gm, A_, B_, F_ = (38, 50, 57, 62, 65), (43, 50, 58, 62), (45, 52, 57, 61, 64), (46, 53, 58, 62), (41, 53, 57, 60, 65)
# Der Platz
pauke(.02, 1.2); gl(0, 50, .7); wirbel(.05, z("s02"), .3, .5); pauke(z("s02"), 1.2, 38); ch(.0, z("s03"), Dm, .7); wind(0, 12, .7)
ch(z("s03"), z("s04"), B_, .55); gl(z("s03"), 57, .4); ch(z("s04"), z("s05"), Gm, .6); gl(z("s04"), 50, .5); menge_ruf(z("s04"), 3, .3); schritte(z("s04") + .2, 6, .6, .5)
ch(z("s05"), z("s06"), Dm, .6); [pauke(z("s05") + i * 1.05, .8, 40) for i in range(4)]; wirbel(z("s05"), z("s06"), .12, .3); ch(z("s06"), z("s07"), A_, .6); [pauke(z("s06") + i * 1.0, .7, 40) for i in range(3)]
pauke(z("s07"), 1.1); flat(z("s07"), z("s08"), (38, 45, 50), .5); [rein(ger, fil(rau(.05), 2400, "high") * np.exp(-zeit(.05) / .006), z("s07") + i * .5, 1.3) for i in range(int((z("s08") - z("s07")) / .5))]; herz(z("s07") + .2, z("s08"), .5)
# Der junge Schriftsteller und seine Freunde
lied(z("s08"), ((69, .5), (74, .5), (77, .5), (76, .25), (74, .25), (72, .45)), .4); bass(z("s08"), z("s10"), (41, 48, 46, 53), .5); lied(z("s09"), ((77, .5), (81, .5), (79, .5), (77, .5), (81, .8)), .45); rein(mus, glocke(hz(77), 3), z("s09") + .3, .3)
flat(z("s10"), z("s11"), (38, 45, 53), .5); schlag_holz(z("s10") + .6, 1.8); stoff(z("s10"), .7, .6); lied(z("s11"), ((74, .25), (77, .25), (81, .25), (77, .25), (79, .25), (76, .25), (74, .35)), .45); bass(z("s11"), z("s12"), (38, 45), .3)
kette(z("s12") + .1, .9); flat(z("s12"), z("s14"), (43, 50, 58), .5); cel(z("s13"), ((62, .8), (65, .5), (69, .7)), .45); feuer(z("s13"), 2, .3); pauke(z("s14"), .9); ch(z("s14"), z("s15"), (41, 45, 53, 56), .6); [gl(z("s14") + s, 45, .4) for s in (0, 1.2)]
tuer(z("s15") - .3, .9); flat(z("s15"), z("s16"), (38, 45), .5); [schlag_holz(z("s15") + .8 + i * .33, .5) for i in range(8)]; pauke(z("s16"), .9); wind(z("s16"), 7, .8); ch(z("s16"), z("s17"), Dm, .5)
cel(z("s17"), ((69, .9), (67, .5), (65, .8), (62, .9), (65, .9)), .6); flat(z("s17"), z("s19"), (46, 53, 58), .4); rein(mus, glocke(hz(74), 3), z("s18") + .1, .3)
# Anlegen und Stille
pauke(z("s19"), 1.4, 36); wirbel(z("s19"), z("s20") - .05, .4, 1.1); rein(mus, blech(38, 2.2), z("s19"), .8); ch(z("s19"), z("s20") - .5, (38, 45, 51, 57), .7); [klinge(z("s19") + .25 + i * .12, .5) for i in range(3)]
wind(z("s20"), 2.4, 1.0); rein(mus, glas(81, 2.2), z("s20") + .1, .3)
# Der Bote und das Schauspiel
[rein(ger, fil(rau(.12), [120, 900], "band") * np.exp(-zeit(.12) / .02), z("s21") + k * .42 + d, 1.5) for k in range(5) for d in (0, .11, .22)]; ostinato([(z("s21"), 0, (38,))], z("s21"), z("s22"), .4, .8, .14); [rein(mus, blech(n, .6), z("s21") + .1 + i * .2, .6) for i, n in enumerate((57, 62, 65))]
gl(z("s22"), 62, .5); ch(z("s22"), z("s23"), F_, .6, 1); stoff(z("s22"), .8, .7); ch(z("s23"), z("s24"), (46, 53, 58, 62, 65), .8, 1); [gl(z("s23") + i * .5, n, .35) for i, n in enumerate((65, 69, 62, 70))]
[rein(mus, zupf(n, .6, .4), z("s24") + .2 + i * .32, .7) for i, n in enumerate((62, 0, 61, 0, 60, 59, 0, 58, 57, 0, 56, 0)) if n]; stoff(z("s24") + .2, 1.2, 1.4); flat(z("s24"), z("s25"), (38, 44, 50), .5); pauke(z("s25"), 1.0, 38); rein(mus, blech(38, 2.4), z("s25"), .5); flat(z("s25"), z("s27"), (38, 45, 53), .5)
pauke(z("s26"), 1.1); knarz(z("s26") + .2, 1.6, .7); [rein(mus, zupf(n, .5, .8), z("s26") + .15 + i * .2, .5) for i, n in enumerate((74, 73, 72, 71, 70, 69, 68, 65, 62))]
# Der Brief
cel(z("s27"), ((62, 1.1), (65, .6), (69, 1.5)), .6); flat(z("s27"), z("s29"), (38, 45, 53), .4); feuer(z("s27"), 4, .3); cel(z("s28"), ((67, .7), (65, .5), (64, .6)), .55); ch(z("s29"), z("s30"), B_, .4); lied(z("s29"), ((69, .6), (70, .3), (74, .9), (72, .7)), .25)
ch(z("s30"), z("s31"), (38, 45, 50, 57), .7); gl(z("s30"), 38, .8); herz(z("s30") + .3, z("s31"), .7, .9); rein(mus, glas(74, 4), z("s30"), .35); lied(z("s31"), ((69, .5), (74, .5), (77, .8)), .4)
bass(z("s32"), z("s33"), (41, 48, 46, 48), .28, .9); lied(z("s32"), ((77, .28), (81, .28), (84, .28), (81, .28), (82, .28), (79, .28), (77, .28), (76, .28), (77, .8)), .55); [schlag_holz(z("s32") + i * .56, .5) for i in range(6)]
flat(z("s33"), z("s35"), (43, 50, 58), .4); cel(z("s33"), ((62, .8), (67, .7), (70, .8)), .5); lied(z("s34"), ((70, .5), (74, .5), (72, .5), (76, .8)), .35)
ch(z("s35"), z("s36"), F_, .85, 1); gl(z("s35"), 53, .6); ch(z("s36"), z("s37"), (46, 53, 58, 62, 70), .85, 1); [stoff(z("s36") + i * .33, .5, .25) for i in range(5)]; ch(z("s37"), z("s38"), (48, 55, 60, 64, 67), .7, 1); ch(z("s37") + 1.8, z("s38"), F_, .7, 1); [rein(mus, glocke(hz(n), 3), z("s37") + .2 + i * .5, .28) for i, n in enumerate((77, 81, 84, 89, 84, 81))]
# Sibirien
pauke(z("s38"), 1.2, 36); kette(z("s38") + .1, 1.0); kette(z("s38") + 1.1, .8); wind(z("s38"), 9, 1.0); ch(z("s38"), z("s39"), Dm, .7); ch(z("s39"), z("s40"), Gm, .7); [rein(ger, sum(np.sin(TAU * f * zeit(.2)) * np.exp(-zeit(.2) / .05) for f in (2650, 3900)), z("s39") + i * .33, .35) for i in range(9)]; wirbel(z("s40"), z("s41"), .2, .35); [pauke(z("s40") + i * .55, .7, 48) for i in range(4)]; ch(z("s40"), z("s41"), A_, .5)
cel(z("s41"), ((62, .7), (65, .7), (69, .7), (74, .9)), .55); flat(z("s41"), z("s42"), (46, 53, 58), .45); [(schlag_holz(z("s42") + .42 + i * .42, 1.2), rein(mus, klavier(n, 2), z("s42") + .42 + i * .42, .6)) for i, n in enumerate((53, 57, 60, 65))]; ch(z("s42") + 1.6, z("s43"), F_, .7, 1)
lied(z("s43"), ((81, .5), (79, .5), (77, .5), (74, .5), (77, .9)), .4); bass(z("s43"), z("s44"), (41, 48, 46, 53), .5)
# Der Spieltisch
pauke(z("s44"), 1.3, 38); kugel(z("s44"), 2.2, .7); walz(z("s44"), z("s46"), .2, 0, .8); [rein(ger, sum(np.sin(TAU * f * zeit(.3)) * np.exp(-zeit(.3) / .06) for f in (3100, 4700, 6200)), z("s45") + .2 + i * .17, .5, rng.uniform(.3, .7)) for i in range(14)]; walz(z("s46"), z("s47"), .15, 2, .9); kugel(z("s46"), 2.6, .9, .04)
flat(z("s47"), z("s48"), (38, 44, 50), .5); [stoff(z("s47") + .4 + i * .25, .5, .25) for i in range(5)]; pauke(z("s47") + 1.6, .7); ostinato([(z("s48"), 0, (38,)), (z("s49"), 0, (39,)), (z("s50"), 0, (41,))], z("s48"), z("s51"), .4, .85, .17); [pauke(z(s), 1.0) for s in ("s48", "s50")]; [rein(tro, trommel(80, .2, 1.0), z("s48") + i * .5, .3) for i in range(8)]; schlag_holz(z("s50") + .6, 2)
flat(z("s51"), z("s53"), (45, 52, 57, 61), .5); [rein(mus, klavier(n, 1.2), z("s51") + .1 + i * .3, .45) for i, n in enumerate((73, 76, 79, 82, 79, 76, 73))]; gl(z("s52"), 57, .5); walz(z("s52") + .3, z("s53"), .2, 0, .5)
ch(z("s53"), R.ENDE + .5, (46, 53, 58, 62), .6); lied(z("s53"), ((74, .6), (77, .6), (76, .6), (74, .6)), .35); tuer(z("s53") - .6, .5)
E_ = R.ENDE + .45; ch(E_, E_ + 2.6, Dm, .7); gl(E_, 50, .7); schritte(E_ + .1, 4, .7, .5); rein(mus, cello(69, 2.4), E_ + .1, .4)
mischen(stille=[(z("s20") - .05, W_("Stattdessen") - .1)], abstand=23)
