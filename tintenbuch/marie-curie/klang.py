"""Komposition Curie: langsamer Klavierwalzer in e-Moll mit geriebenem Glas (Radium), Bratsche für die Einsamkeit, tickendes Zählrohr, Polonaise in G-Dur mit Bläsern für Stockholm."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
pauke = lambda s, g=1.0, f=42: rein(tro, trommel(f, 1.6), s, g)
flat = lambda a, b, n, g=.4, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def lied(s, noten, sch, art=klavier, g=.7, p=.58, halt=1.6):
    """[Note oder (Note, Schläge)], 0 = Pause"""
    for n in noten:
        n, d = n if isinstance(n, tuple) else (n, 1)
        if n: rein(mus, art(n, max(.5, d * sch * halt)), s, g, p)
        s += d * sch
def walzer(a, b, akk, sch=.46, g=.6):
    """Dreivierteltakt: tiefer Ton, dann zweimal der Akkord"""
    i = 0
    while a + i * sch < b - .1:
        k = akk[(i // 3) % len(akk)]
        if i % 3 == 0: rein(mus, klavier(k[0], 2.4), a + i * sch, g * 1.1, .42)
        else: [rein(mus, klavier(n, 1.0), a + i * sch, g * .34, .46) for n in k[1:]]
        i += 1
def polonaise(a, b, akk, sch=.30, g=.8):
    """Achtel, zwei Sechzehntel, vier Achtel"""
    s, i = a, 0
    while s < b - .2:
        k = akk[i % len(akk)]; rein(mus, blech(k[0], .9, .6), s, g * .5, .4)
        for q in (0, .5, .75, 1, 1.5, 2, 2.5):
            if s + q * 2 * sch < b - .05: [rein(mus, strich(n, .22), s + q * 2 * sch, g * (.75 if q in (0, 1, 2) else .45), .4) for n in k[1:]]; rein(tro, fil(rau(.1), [900, 6000], "band") * np.exp(-zeit(.1) / .022), s + q * 2 * sch, g * .35, .6)
        rein(tro, trommel(52, .9, .5), s, g * .55); s += 6 * sch; i += 1
def zaehlrohr(a, b, g=.8, rate=9): [rein(ger, fil(rau(.02), 2400, "high") * np.exp(-zeit(.02) / .002), x, g * rng.uniform(.4, 1), rng.uniform(.3, .7)) for x in np.sort(rng.uniform(a, b, int((b - a) * rate)))]
def glimm(s, n, l=3.5, g=.45): rein(mus, glas(n, l), s, g, .4); rein(mus, glas(n + 7, l), s + .3, g * .6, .65)
def papier(s, g=.6): stoff(s, g, .4)
def spiel(n, l): q = zeit(1.8); return sum(a * np.sin(TAU * hz(n) * k * q) * np.exp(-q / d) for k, a, d in ((1, 1, .7), (2.76, .3, .25), (5.4, .1, .1))) * .4
br = lambda n, l: cello(n, l)
Em, Am, D7, G, C, H7, Fs = (40, 55, 59, 64), (45, 57, 60, 64), (38, 54, 60, 62), (43, 55, 59, 62), (36, 55, 60, 64), (35, 54, 57, 63), (42, 57, 60, 64)
TH = ((71, 2), 76, (75, 2), 71, (72, 2), 69, (71, 3), (67, 2), 71, (69, 2), 66, (64, 6))
TD = ((74, 2), 79, (78, 2), 74, (76, 2), 72, (74, 3), (71, 2), 74, (72, 2), 69, (67, 6))
# Der Preis
pauke(.05, .3); rein(mus, spiel(83, 2), .05, .7); walzer(.05, z("s02"), (Em,), .42); lied(.05, (71, 76, 79, 78), .42); pauke(z("s02"), 1.0, 40); rein(mus, klavier(28, 3), z("s02"), 1.0); schlag_holz(z("s02") + .35, 1.4)
walzer(z("s03"), z("s07"), (G, D7, G, C, G, D7, G), .44); lied(z("s03"), TD, .44); wasser(z("s04"), z("s05") - z("s04"), 1.0); glimm(z("s04"), 79, 3); glimm(W_("Radium und schon"), 83, 2.6, .6); [rein(mus, spiel(n, 1), W_("Polonium und Radium") + d, .7) for n, d in ((79, 0), (86, 1.0))]; [rein(mus, spiel(n, 1), z("s06") + i * .14, .5) for i, n in enumerate((79, 83, 86, 91))]
rein(mus, glocke(hz(52), 5), z("s07"), .6); schritte(z("s07"), 5, .7, .5); flat(z("s07"), z("s10"), (40, 47, 55), .5); lied(z("s07") + .4, ((64, 2), 67, (66, 2), 63, (64, 6)), .5, br, .55, .5, 1.0); schlag_holz(z("s08") + .6, 1.8); walzer(z("s09"), z("s10"), (H7, H7), .46); [schlag_holz(z("s09") + d, .7) for d in (.6, 1.3)]
# Der Skandal
donner(z("s10"), 1.3); regen(z("s10"), z("s11") - z("s10"), 1.0); pauke(z("s10"), 1.1, 38); rein(mus, klavier(29, 3), z("s10"), .9)
walzer(z("s11"), z("s12"), (Em, Am), .5, .5); lied(z("s11"), ((71, 3), (67, 2)), .5, br, .7, .5, 1.0); walzer(z("s12"), z("s14"), (G, C, D7, G), .4, .6); lied(z("s12"), ((74, 2), 79, (81, 2), 79, (78, 2), 74, (71, 3)), .4); [rein(mus, spiel(n, 1), z("s14") + d, .7) for n, d in ((83, .1), (90, .24))]; flat(z("s14"), z("s16"), (40, 47, 54, 59), .4); walzer(z("s15"), z("s16"), (H7, Em), .5, .45); rein(ger, sum(np.sin(TAU * f * zeit(.6)) * np.exp(-zeit(.6) / .12) for f in (2210, 3890)) * .12, z("s15") + .9, 1.0)
[(rein(tro, trommel(70, .25, 1.2), z("s16") + i * .32, .6), papier(z("s16") + i * .32, .5)) for i in range(9)]; ostinato([(0, 0, (28,))], z("s16"), z("s22") - .2, .5, .95, .23); [pauke(z("s18") + .12 * i, .7, 50) for i in range(4)]; menge_ruf(z("s18"), z("s19") - z("s18"), .7); stoff(z("s19") + .5, 1.6, .9); pauke(z("s19") + .5, .9)
menge_ruf(z("s20"), z("s21") - z("s20"), 1.3); feuer(z("s20"), z("s21") - z("s20"), 1.0); [pauke(z("s20") + i * .7, .9, 40) for i in range(4)]; schritte(z("s21"), 8, .8, .36); lied(z("s21"), ((64, 2), (63, 2), (59, 3)), .4, br, .6, .5, 1.0)
# Der Brief
glimm(z("s22"), 76, 2.6, .5); [rein(mus, spiel(n, 1), z("s22") + i * .24, .6, .3 + .06 * i) for i, n in enumerate((64, 67, 71, 76, 79, 83))]; wind(z("s22"), 1.9, .6); [rein(mus, zupf(n, 1.0), z("s23") + i * .3, .8) for i, n in enumerate((40, 47, 52, 54, 55))]
walzer(z("s24"), z("s26"), (C, G, D7, G, G), .4, .7); lied(z("s24"), ((76, 2), 79, (74, 2), 71, (72, 2), 69, (67, 1), 71, 74, (79, 4)), .4); pauke(z("s25"), .8, 45); [rein(tro, trommel(95, .2, 1.0), z("s26") + i * .23, .5) for i in range(10)]; lied(z("s26"), (64, 63, 64, 67, 66, 64, 63, 59, 60, 59), .23, klavier, .7); menge_ruf(z("s27"), z("s28") - z("s27"), .9); flat(z("s27"), z("s28"), (29, 41, 47), .6)
walzer(z("s28"), z("s29") - .4, (Am, D7, G), .46, .6); lied(z("s28"), (69, 72, 74, 78, (79, 3)), .46); [rein(mus, spiel(n, 1), z("s28") + .6 + i * .07, .6) for i, n in enumerate((86, 90, 93))]; flat(z("s29"), z("s30"), (43, 50, 59, 67), .4); glimm(z("s29"), 79, 3, .4); papier(z("s29") + .9, 1.2)
# Gute und schlechte Nachricht
rein(mus, spiel(91, 1), z("s30"), .8); walzer(z("s30"), z("s34"), (G, C, D7, G, C, D7, G), .38, .75); lied(z("s30"), TD, .38, klavier, .8); [rein(mus, spiel(n, 1), z("s31") + .8 + d, .7) for n, d in ((86, 0), (91, .15))]; wasser(z("s32"), z("s33") - z("s32"), 1.2); wind(z("s33"), z("s34") - z("s33"), .7); lied(z("s33"), ((79, 2), 83, (86, 4)), .38, spiel, .6)
wasser(z("s34"), 2.0, .8); rein(mus, glocke(hz(64), 5), z("s34"), .5); flat(z("s34"), z("s38"), (40, 47, 55, 59), .45); lied(z("s34"), ((71, 2), (69, 2), (67, 2), (66, 3), (64, 2), (63, 4)), .52, br, .65, .5, 1.0); walzer(z("s36"), z("s38"), (H7, H7, Em), .5, .5); schlag_holz(z("s37") + .1, .9)
# Ihre Antwort
walzer(z("s38"), z("s40"), (Em, Am, H7, Em), .56, .45); lied(z("s39"), ((71, 2), 67, (66, 3)), .5, br, .5, .5, 1.0); herz(z("s39"), z("s40"), .5, .95)
walzer(z("s40"), z("s42"), (Em, C, G, D7), .44, .7); lied(z("s40"), ((71, 2), 76, (79, 2), 78, (76, 2), 74, (74, 2), 71, (69, 2)), .44); glimm(z("s41"), 79, 3.4, .5); sog(z("s43"), .35, 1.2); pauke(z("s43"), .9, 38); flat(z("s43"), z("s45"), (40, 47, 55, 59, 64), .5); stein(z("s43") + .45, .7, 1.3); schlag_holz(z("s43") + .7, 1.6); lied(z("s43") + .4, ((64, 2), (67, 2), (71, 4), (69, 2)), .5, br, .5, .5, 1.0); [rein(ger, sum(np.sin(TAU * f * zeit(.2)) * np.exp(-zeit(.2) / .03) for f in (1900, 3100, 4700)) * .14, z("s44") + .5 + d, 1.2) for d in (0, .1)]
# Stockholm
[rein(ger, fil(rau(.12), [120, 1100], "band") * np.exp(-zeit(.12) / .025), z("s45") + i * .5 + d, 1.0) for i in range(4) for d in (0, .13)]; wind(z("s45"), 2.2, .7); PO = ((43, 59, 62, 67), (38, 57, 62, 66), (36, 60, 64, 67), (43, 59, 62, 67)); polonaise(z("s45"), z("s50"), PO, .29, .85)
lied(z("s45"), ((79, 3), 81, 83, 81, (79, 2), (74, 4), (76, 3), 78, 79, 76, (74, 6), (79, 3), 81, 83, 86, (84, 2), (83, 2), (81, 2), (79, 4)), .29, lambda n, l: blech(n - 12, l + .3, .8), .45, .6, 1.2); pauke(z("s46"), .8, 45); menge_ruf(z("s47") + .3, 1.2, .6)
flat(z("s50"), z("s52"), (40, 47, 52, 59), .45); lied(z("s50"), (71, 0, 67, 0, 64, 0, 59), .6, klavier, .6); wind(z("s50") + .5, z("s52") - z("s50") - .5, 1.0)
# Die Notizbücher
walzer(z("s52"), z("s54"), (Em, Am, Em, H7), .5, .5); papier(z("s52") + .1); lied(z("s52"), TH[:9], .5); glimm(z("s53"), 76, 3.4, .5); zaehlrohr(z("s53") + .8, z("s54"), .8, 6); zaehlrohr(z("s54"), z("s55"), 1.3, 26); zaehlrohr(z("s55"), z("s55") + .8, 1.0, 16); glimm(z("s54"), 83, 3, .7); rein(mus, glas(82, 3), z("s54"), .3); knarz(z("s55") + .5, .6, .9); schlag_holz(z("s55") + 1.15, 2.2); pauke(z("s55") + 1.15, .9, 38); [rein(ger, fil(rau(.9), [400, 1800], "band") * np.sin(np.pi * zeit(.9) / .9) ** 2, z("s56") + d, .9) for d in (.2, 1.5, 2.7)]; walzer(z("s56"), z("s57"), (Am, H7), .5, .5)
walzer(z("s57"), R.ENDE + .1, (G, C, G, D7, G), .42, .7); lied(z("s57"), TD, .42, klavier, .75); rein(mus, spiel(91, 1), z("s57") + 1.2, .7); [papier(z("s58") + i * .8, .5) for i in range(3)]
[rein(mus, klavier(n, 3.2), R.ENDE + .5 + i * .16, .75) for i, n in enumerate((43, 55, 59, 62, 67, 71, 79))]; glimm(R.ENDE + .4, 83, 2.6, .5)
mischen(stille=[(z("s29") - .4, z("s29"))], abstand=23, pegel=2.4)
