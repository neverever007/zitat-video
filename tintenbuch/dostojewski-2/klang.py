"""Komposition Dostojewski 2: hastiger Klavierwalzer in Moll für Kasino und Frist, tickende Uhr, Kratzen der Druckerpresse; für Anna derselbe Walzer in Dur und langsam mit Cello, Glockenspiel und Harfe; Balalaika und Chor zur Hochzeit."""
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

F, C7, Bb, Dd = (41, 53, 57, 60), (36, 52, 55, 58), (46, 53, 58, 62), (38, 53, 57, 62)
tick = lambda a, b, sch=.5, g=1.2: [rein(ger, fil(rau(.05), 2400 if i % 2 else 1700, "high") * np.exp(-zeit(.05) / .006), a + i * sch, g) for i in range(int((b - a) / sch))]
def geld(s, n=8, sch=.12, g=.5): [rein(ger, sum(np.sin(TAU * f * zeit(.3)) * np.exp(-zeit(.3) / .06) for f in (3100, 4700, 6200)), s + i * sch, g * rng.uniform(.6, 1), rng.uniform(.3, .7)) for i in range(n)]
def papier(s, n=3, sch=.25, g=.5): [stoff(s + i * sch, g, .3) for i in range(n)]
def liebe(a, b, akk, mel=(), sch=.34, g=.5):
    """langsamer Walzer in F-Dur: Harfe, dazu Glockenspiel und Cello"""
    s, i = a, 0
    while s < b - .1:
        k = akk[(i // 3) % len(akk)]; rein(mus, zupf(k[0], 1.6, .3), s, g * 1.3) if i % 3 == 0 else [rein(mus, zupf(n + 12, .9, .5), s, g * .6, .4 + .1 * q) for q, n in enumerate(k[1:])]; s += sch; i += 1
    s = a
    for n, l in mel:
        if s > b - .1: break
        if n: rein(mus, cello(n, l * sch + .2), s, g * .8, .42); rein(mus, glocke(hz(n + 12), 2), s, g * .3, .6)
        s += l * sch
M1 = ((69, 2), (72, 1), (77, 3), (76, 1), (74, 1), (72, 1), (74, 3), (70, 2), (74, 1), (72, 3)); M2 = ((81, 2), (79, 1), (77, 3), (79, 1), (77, 1), (74, 1), (72, 3))
# Die Frist und die Klemme
pauke(.02, 1.2); tick(.0, z("s02"), .25); walz(.05, z("s02"), .19, 0, .8); pauke(z("s02"), 1.2, 38); gl(z("s02"), 50, .5); flat(z("s02"), z("s03"), (38, 45, 53), .5); tick(z("s02"), z("s03"))
wirbel(z("s03"), W_("die nur gespielt"), .2, .6); ch(z("s03"), z("s05"), Dm, .6); stoff(W_("die nur gespielt"), 1.2, .9); pauke(W_("war Siebzehn"), .9)
knarz(z("s05"), 1.2, 1.2); [schlag_holz(z("s05") + i * .3, .8) for i in range(4)]; [rein(mus, zupf(n, .6, .4), z("s05") + i * .38, .7) for i, n in enumerate((50, 51, 53, 54, 56, 57, 58, 61, 62))]; flat(z("s05"), z("s06"), (38, 44, 50), .4); rein(mus, glas(74, 2.4), z("s06"), .4); cel(z("s06"), ((57, .8), (56, 1.1)), .6)
# Kasino
pauke(z("s07"), 1.2, 38); kugel(z("s07"), 1.8, .9, .04); walz(z("s07"), z("s08"), .15, 0, .9); walz(z("s08"), z("s09"), .22, 0, .7); schritte(z("s08") + .3, 5, .6, .5); menge_ruf(z("s08"), 3, .25)
geld(z("s09") + .2, 10, .13, .6); kugel(z("s09") + .4, 2.4, .8); walz(z("s09"), z("s10"), .19, 0, .7); pauke(z("s10"), 1.2, 36); knarz(z("s10") + .15, 1.1, .7); geld(z("s10") + .3, 7, .1, .5); cel(z("s10"), ((62, .5), (61, .5), (60, .9)), .6); flat(z("s10"), z("s11"), (38, 44, 50), .4)
# Der Vertrag
[rein(mus, zupf(n, .5, .8), z("s11") + .1 + i * .26, .6) for i, n in enumerate((62, 0, 58, 0, 55, 50)) if n]; stoff(z("s11") + .3, .4); [rein(mus, blech(n, 1.0), z("s12") + i * .55, .45) for i, n in enumerate((38, 41, 44, 45))]; papier(z("s12"), 2); walz(z("s12") + .1, z("s13"), .27, 0, .6)
gl(z("s13"), 50, .7); tick(z("s13"), z("s14")); flat(z("s13"), z("s14"), (38, 45, 53), .5); pauke(z("s14"), 1.2, 36); [(schlag_holz(z("s14") + .49 + i * .98, 1.8), knarz(z("s14") + i * .98, .4, .6), papier(z("s14") + .7 + i * .98, 1)) for i in range(4)]; ostinato([(z("s14"), 0, (38,))], z("s14"), z("s15"), .4, .7, .2)
kette(z("s15") + .1, .8); schlag_holz(z("s15"), 1.4); ch(z("s15"), z("s16"), Gm, .5); cel(z("s15") + .3, ((62, .9), (60, .7), (58, 1.4)), .5)
# Aufgeschoben
[rein(mus, zupf(n, .5, .5), z("s16") + i * .3, .7) for i, n in enumerate((50, 57, 53, 57, 51, 57, 54))]; stein(z("s16"), 2.0, .5); pauke(z("s17"), 1.0, 40); klinge(z("s17") + .45, .5); ch(z("s17"), z("s18"), A_, .5); wind(z("s18"), 4.4, .8); [rein(mus, klavier(n, 2), z("s18") + i * .6, .45) for i, n in enumerate((74, 69, 65, 62, 61, 57))]; tick(z("s18"), z("s19"), .5, .9)
walz(z("s19"), z("s20"), .16, 0, .9); tick(z("s19"), z("s20"), .16, 1.2); wasser(z("s20"), 2.5, .8); platsch(z("s20") + .7, .9); [rein(mus, klavier(n, 1.4), z("s20") + i * .3, .5) for i, n in enumerate((57, 61, 64, 69, 73, 76, 79))]
# Anna
[schlag_holz(z("s21") - .65 + i * .2, 1.3) for i in range(3)]; tuer(z("s21") + .1, .5); liebe(z("s21"), z("s23"), (F, Bb, C7, F), M1, .34, .5); ch(z("s21"), z("s22"), F, .35, 1)
bass(z("s23"), z("s25"), (41, 48, 46, 48), .3, .7); [rein(ger, fil(rau(.09), [2200, 6000], "band") * np.exp(-zeit(.09) / .03), z("s23") + .2 + i * .17, .5) for i in range(42)]; lied(z("s23"), ((77, .3), (76, .3), (77, .3), (79, .3), (81, .6), (77, .6), (74, .3), (76, .3), (77, .3), (74, .3), (72, .6), (69, .6), (70, .3), (72, .3), (74, .3), (76, .3), (77, .9)), .3)
walz(z("s25"), z("s26"), .2, 0, .7); kugel(z("s25"), 1.8, .8); pauke(z("s26"), 1.2, 41); ch(z("s26"), z("s27"), F_, .7, 1); gl(z("s26"), 65, .5); bass(z("s27"), z("s28"), (41, 48, 46, 48), .25, .9); lied(z("s27"), ((77, .25), (81, .25), (84, .25), (81, .25), (82, .25), (79, .25), (77, .5)), .5); papier(z("s27"), 5, .3, .5)
schlag_holz(z("s28") + .25, 1.8); liebe(z("s28"), z("s30") - .2, (Bb, C7, F), M2, .3, .5); tick(z("s28"), z("s30"), .5, .7)
# Er traut sich nicht
schritte(z("s30") + .3, 5, .7, .6); cel(z("s30"), ((69, 1.0), (67, .8), (65, .8), (64, .9)), .55); flat(z("s30"), z("s32"), (38, 45, 53), .4); cel(z("s31"), ((62, .9), (65, .7), (64, 1.0)), .55); herz(z("s32"), z("s33"), 1.0, .7); [rein(mus, zupf(n, .5, .6), z("s32") + i * .33, .5) for i, n in enumerate((65, 64, 65, 67, 65, 64))]
[rein(mus, zupf(n, .8, .5), z("s33") + i * .36, .55) for i, n in enumerate((45, 57, 60, 48, 69, 72, 53, 77))]; [rein(mus, zupf(n, .5, .4), z("s34") + i * .3, .65) for i, n in enumerate((53, 60, 57, 60, 54, 60, 57, 60, 55, 58, 52, 58, 53, 57))]; stoff(z("s34") + .2, .6)
liebe(z("s35"), z("s37"), (Dd, Bb, C7, F), ((69, 3), (70, 2), (69, 1), (67, 3), (65, 3), (74, 2), (72, 1), (70, 3), (69, 3), (67, 3)), .33, .45)
# Die Frage und die Antwort
flat(z("s37"), z("s38"), (41, 48, 57), .45); rein(mus, cello(65, 2.6), z("s37") + .1, .5); herz(z("s37") + .1, z("s39"), .8, .85); rein(mus, glas(77, 3), z("s38"), .35)
ch(z("s39"), z("s40"), F_, .8, 1); gl(z("s39"), 53, .5); liebe(z("s39"), z("s41"), (F, Bb, C7), M2, .33, .6); ch(z("s40"), z("s41"), (46, 53, 58, 62, 65), .8, 1)
[gl(z("s41") + i * .32, n, .45) for i, n in enumerate((65, 72, 69, 77, 65, 72, 69, 77))]; ch(z("s41"), z("s42"), F_, .8, 1); lied(z("s41"), ((77, .5), (81, .5), (84, .5), (81, .9)), .4)
# Kein Märchen
[rein(mus, glocke(hz(n), 2), z("s42") + i * .16, .35) for i, n in enumerate((84, 81, 77))]; schlag_holz(z("s42") + .5, 2); stein(z("s42") + .5, .8, 1.0); flat(z("s42"), z("s43"), (38, 44, 50), .5); pauke(z("s43"), 1.3, 38); walz(z("s43"), z("s44"), .15, 0, .9); kugel(z("s43"), 2, .9, .04); geld(z("s43") + .2, 14, .12, .5)
cel(z("s44"), ((62, .7), (57, 1.0)), .6); stoff(z("s44") + .1, .7); [(schlag_holz(z("s45") + t0, 2.2), pauke(z("s45") + t0, .9, 44)) for t0 in (.55, 1.05, 1.65)]; ch(z("s45") + 1.6, z("s46"), F_, .6, 1); flat(z("s45"), z("s45") + 2, (38, 45, 50), .4)
# Anna rechnet
bass(z("s46"), z("s49"), (41, 48, 46, 53, 48, 55, 41, 48), .3, .8); lied(z("s46"), ((77, .3), (79, .3), (81, .6), (84, .3), (82, .3), (81, .6), (79, .3), (77, .3), (79, .6), (81, .3), (84, .3), (86, .6), (84, .6)), .4); geld(z("s46") + .3, 4, .4, .4); geld(z("s47") + .3, 5, .25, .4); papier(z("s48"), 4, .35, .6); ch(z("s48"), z("s49"), F_, .6, 1)
# Heute und Schluss
tick(z("s49"), z("s50"), .25, 1.3); walz(z("s49"), z("s50"), .2, 0, .7); [rein(ger, fil(rau(.05), [900, 4000], "band") * np.exp(-zeit(.05) / .01), z("s49") + .2 + i * .13, .5) for i in range(26)]; sog(z("s50"), .3, .6); liebe(z("s50"), R.ENDE + 2.4, (F, Bb, C7, F, F), M1, .34, .6); ch(R.ENDE, R.ENDE + 3, F_, .6, 1); gl(R.ENDE + .4, 53, .5)
mischen(stille=[(z("s38") + .1, W_("Anna versteht") + .2)], abstand=23)
