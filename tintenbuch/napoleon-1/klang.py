"""Komposition Napoleon, Teil 1: Harfe und Querflöte für Elba, kleine Trommel und Querpfeife für den Marsch, Hörner für die Berge, Stille vor den Gewehren, höfisches Cembalo für den König. d-Moll nach D-Dur."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
pauke = lambda s, g=1.0, f=42: rein(tro, trommel(f, 1.6), s, g)
flat = lambda a, b, n, g=.4, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def pfeife(n, l):   # Querpfeife
    q = zeit(l); v = 1 + .004 * np.sin(TAU * 5.6 * q) * np.minimum(1, q / .3); p = TAU * np.cumsum(hz(n) * v) / SR; m = len(q)
    return (np.sin(p) + .32 * np.sin(2 * p) + .1 * np.sin(3 * p) + .1 * fil(rng.standard_normal(m), [2000, 6000], "band")) * np.minimum(1, np.minimum(q / .025, (l - q) / .05)).clip(0) * .3
def horn(n, l): q = zeit(l); return fil(saege(hz(n), len(q), 4, .05), [120, 900], "band") * np.minimum(1, np.minimum(q / .07, (l - q) / .15)).clip(0) * .8
def cembalo(n, l): return fil(zupf(n, max(l, .8), 1.0), 500, "high") * .9
def lied(s, noten, sch, art=pfeife, g=.7, p=.58, halt=.95):
    """[Note oder (Note, Schläge)], 0 = Pause"""
    for n in noten:
        n, d = n if isinstance(n, tuple) else (n, 1)
        if n: rein(mus, art(n, max(.12, d * sch * halt)), s, g, p)
        s += d * sch
def snare(s, g=.6): q = zeit(.16); rein(tro, fil(rau(.16), [700, 7000], "band") * np.exp(-q / .035) + .5 * np.sin(TAU * 190 * q) * np.exp(-q / .03), s, g, .58)
def zug(a, b, g0=.5, g1=.8, sch=.27, bass=((38, 45), (38, 45), (43, 38), (45, 40))):
    """Marschtakt: Schlag, zwei kurze, zwei lange, darunter wechselnder Bass"""
    s, i = a, 0
    while s < b - .1:
        g = g0 + (g1 - g0) * (s - a) / (b - a); k = bass[(i // 8) % len(bass)]
        if i % 4 == 0: rein(tro, trommel(50, .7, .5), s, g); rein(mus, horn(k[(i // 4) % 2], .4), s, g * .8, .42)
        [snare(s + d * sch, g * v) for d, v in (((0, .6),), ((0, .35), (.5, .45)), ((0, .7),), ((0, .3), (.33, .35), (.66, .5)))[i % 4]]; s += sch; i += 1
def wirbel(a, b, g0, g1): [snare(s, g0 + (g1 - g0) * (s - a) / (b - a)) for s in np.arange(a, b, .058)]
def harfe(a, b, akk, sch=.24, g=.6):
    i = 0
    while a + i * sch < b - .1: k = akk[(i // 8) % len(akk)]; rein(mus, zupf(k[(0, 2, 3, 4, 3, 2, 1, 2)[i % 8]], 1.8, .4), a + i * sch, g * (1.1 if i % 8 == 0 else .75), .35 + .06 * (i % 6)); i += 1
D, G, A, Dm, Gm, B = (38, 50, 57, 62, 66), (43, 50, 59, 62, 67), (45, 52, 57, 61, 64), (38, 50, 57, 62, 65), (43, 50, 58, 62, 67), (46, 53, 58, 62, 65)
M1 = ((74, 2), 74, 76, (78, 2), (74, 2), (79, 2), (78, 1), 76, (78, 4), (81, 2), 81, 79, (78, 2), (76, 2), (74, 1), 76, 78, 76, (74, 4))
Mm = ((74, 2), 74, 76, (77, 2), (74, 2), (79, 2), 77, 76, (77, 4), (81, 2), 79, 77, (76, 2), (73, 2), (74, 4))
# Aufstieg und Fall
wirbel(0.02, .5, .3, .7); pauke(.05, 1.0); zug(.5, z("s02"), .6, .8); lied(.05, (0, 0, (74, 2), (78, 2), (81, 2), (86, 3)), .27); pauke(z("s02"), 1.0, 38); [rein(mus, pfeife(n, .13), z("s02") + 1.0 + d, .5, .7) for n, d in ((93, 0), (96, .14), (93, .28), (98, .5), (96, .64))]
flat(z("s03"), z("s04"), (38, 45, 53, 57), .5); lied(z("s03"), ((69, 2), (65, 2), (64, 2), (62, 4)), .36, horn, .7); zug(z("s04"), W_("und alles wieder"), .5, .8); lied(z("s04"), ((74, 1), 76, 77, 79, 81, 82), .29); [schlag_holz(W_("alles wieder verloren") + d, .6) for d in (.5, .62, .8, .95)]; pauke(W_("alles wieder verloren") + .5, .9, 38)
flat(z("s05"), z("s06"), (38, 46, 53), .5); rein(ger, sum(np.sin(TAU * f * zeit(.9)) * np.exp(-zeit(.9) / .2) for f in (1640, 2470, 3710)) * .12, z("s05") + .4, 1.0)
wasser(z("s06"), z("s07") - z("s06"), 1.0); harfe(z("s06"), z("s07"), (G, D), .22); lied(z("s06") + .2, ((78, 3), 76, (74, 2), (71, 2), (74, 4)), .28, pfeife, .45)
C = ((74, 1.5), (76, .5), 78, 81, 79, 78, (76, 2), 76, 78, 79, 76, 74, 73, (74, 2)); lied(z("s07"), C, .3, cembalo, .8); lied(z("s07"), ((50, 2), (54, 2), (55, 2), (57, 2), (52, 2), (57, 2), (50, 2)), .3, cembalo, .7, .4)
# Langeweile und Flucht
wasser(z("s08"), z("s09") - z("s08"), 1.1); harfe(z("s08"), z("s09"), (D,), .36, .45); lied(z("s08") + .3, ((69, 2), (68, 2), (67, 3)), .27, horn, .45); menge_ruf(z("s09"), z("s10") - z("s09"), .9); ostinato([(0, 0, (38,))], z("s09"), z("s10"), .4, .8, .24)
flat(z("s10"), z("s11"), (38, 45, 52, 57), .5); wasser(z("s10"), z("s12") - z("s10"), .9); [rein(mus, zupf(n, 1.0), z("s10") + i * .5, .7) for i, n in enumerate((50, 53, 57, 52, 56, 50, 53, 57, 61))]
wind(z("s11"), z("s12") - z("s11"), .8); harfe(z("s11"), z("s12"), (Dm, B), .16, .7); lied(z("s11"), ((62, 2), (69, 3), 67, (65, 2), (69, 4)), .32, horn, .9)
# Der Marsch
pauke(z("s12"), 1.0); wasser(z("s12"), 2, .7); zug(z("s12"), z("s13"), .35, .5); lied(z("s12") + .27, Mm[:9], .27, pfeife, .5); wirbel(z("s13"), z("s14"), .15, .7); flat(z("s13"), z("s14"), (38, 45, 50), .7); [pauke(z("s13") + i * .8, .8, 40) for i in range(5)]; pauke(z("s14"), .8, 38); lied(z("s14"), (86, 85, 86, (81, 2)), .16, pfeife, .7)
zug(z("s15"), z("s17"), .35, .55); lied(z("s15"), M1, .27, pfeife, .55); wind(z("s16"), z("s17") - z("s16"), 1.2); lied(z("s16") + .3, ((57, 2), (62, 2), (66, 2), (69, 4)), .3, horn, .7); schritte(z("s16"), 6, .6, .54)
# Vor den Gewehren
flat(z("s17"), z("s19"), (38, 45, 53, 57), .55); [pauke(z("s17") + i * 1.17, .7, 40) for i in range(4)]; wind(z("s17"), z("s19") - z("s17"), .7); pauke(z("s19"), 1.1, 36); [klinge(z("s19") + d, .5) for d in (.05, .2)]; [schlag_holz(z("s19") + d, 1.0) for d in (.4, .52, .6)]
harfe(z("s20"), z("s21"), (B, Gm), .26, .5); lied(z("s20"), ((74, 2), (77, 2), (74, 1), 72, (70, 4)), .3, pfeife, .35); flat(z("s21"), z("s23"), (38, 45, 52), .45); schritte(z("s22"), 5, 1.4, .56); herz(z("s21"), z("s23"), .7, 1.0)
flat(z("s23"), z("s24"), (38, 50, 57), .3); wind(z("s24"), z("s25") - z("s24"), .5); herz(z("s24"), z("s25") - .1, .5, .9)
pauke(z("s25"), 1.2); menge_ruf(z("s25"), z("s26") - z("s25") + .5, 1.6); zug(z("s25"), z("s27"), .7, .9); lied(z("s25"), M1, .24, pfeife, .8); lied(z("s25"), ((62, 2), (66, 2), (69, 4), (71, 4), (69, 4)), .24, horn, .8, .4)
# König und Ney
lied(z("s27"), (74, 73, 74, 77, 76, 74, 73, 70, 69, 73, 74, 76, 77, 76, 73, 74, 69, 65, 64, 61, (62, 3)), .19, cembalo, .9); lied(z("s27"), ((50, 4), (45, 4), (46, 4), (45, 4), (50, 4)), .19, cembalo, .8, .4)
pauke(z("s29"), 1.0); lied(z("s29"), ((57, 1), (62, 1), (66, 1), (69, 4)), .18, lambda n, l: blech(n, l + .4, .8), .6); zug(z("s30"), z("s31"), .4, .5); lied(z("s30"), M1[:6], .24, pfeife, .45); [rein(mus, orgel((50, 57, 62, k), z("s32") - z("s31") + .1), z("s31"), .55) for k in (65,)]; lied(z("s32"), C, .27, cembalo, .7); zug(z("s32"), z("s33") - .2, .3, .45)
flat(z("s33"), z("s34"), (38, 44, 50), .5); kette(z("s33") + .1, 1.0); knarz(z("s33") + 1.0, 1.0, .7); knarz(z("s34") + .2, .9, .7); flat(z("s34"), z("s35"), (38, 45, 53), .4); lied(z("s34"), ((62, 2), (64, 1), (65, 2), (69, 1), (68, 2)), .36, cello, .8, .5, 1.1)
pauke(z("s35"), 1.0); zug(z("s35"), z("s39"), .5, 1.0, .26); lied(z("s35"), M1 + M1, .26, pfeife, .7); lied(z("s36"), ((50, 4), (57, 4), (62, 4), (59, 4), (57, 4), (62, 4), (66, 4)), .26, horn, .8, .4); [rein(ger, fil(rau(.12), [120, 1300], "band") * np.exp(-zeit(.12) / .02), z("s37") + i * .42 + d, 1.4) for i in range(6) for d in (0, .1, .2)]; menge_ruf(z("s38"), z("s39") - z("s38"), .7)
# Paris
[rein(ger, fil(rau(.12), [120, 1300], "band") * np.exp(-zeit(.12) / .02), z("s39") + i * .4 + d, 1.3) for i in range(7) for d in (0, .1, .2)]; lied(z("s39"), (74, 73, 70, 69, 73, 70, 69, 65, 64, 65, 61, 62), .21, cembalo, .9); ostinato([(0, 0, (38,))], z("s39"), z("s40"), .4, .7, .21)
pauke(z("s40"), 1.3); menge_ruf(z("s40"), z("s41") - z("s40"), 1.4); zug(z("s40"), z("s41"), .8, .9, .25); [rein(mus, glocke(hz(n), 4), z("s40") + d, .4) for n, d in ((62, 0), (69, .5), (66, 1.0), (74, 1.5))]
MA = ((62, .5), (62, 1), (62, .5), (67, 2), (67, 2), (69, 2), (69, 2), (74, 3), (71, 1), (67, 2)); lied(z("s40"), MA, .235, lambda n, l: blech(n, l + .3, .9), .75, .45); lied(z("s40"), [(n + 12, d) for n, d in MA], .235, pfeife, .6)
[snare(z("s41") + .1 + r * .38, .6) for r in range(4)]; harfe(z("s41"), z("s42"), (D, G), .2, .6)
# Europa
pauke(z("s42"), 1.1, 36); flat(z("s42"), z("s43"), (38, 46, 52, 57), .7); lied(z("s42") + .1, ((69, 3), (68, 4)), .35, horn, .7); schlag_holz(z("s43") + .1, 2.0); pauke(z("s43"), 1.1, 38); wirbel(z("s43") + .4, z("s45") - .2, .2, .9); [pauke(z("s44") + i * .52, 1.0, 42) for i in range(5)]; ostinato([(0, 0, (38,))], z("s44"), z("s45"), .6, .9, .2)
flat(z("s45"), z("s47"), (38, 45, 53), .4); [schlag_holz(z("s45") + i * .5, .3) for i in range(6)]; lied(z("s45") + .3, ((62, 2), (65, 2), (69, 3), (67, 1), (65, 2)), .34, cello, .8, .5, 1.1); zug(z("s46"), z("s47"), .3, .55)
donner(z("s47"), 1.4); regen(z("s47"), z("s50") - z("s47"), 1.1); flat(z("s47"), z("s50"), (38, 45, 50, 53), .5); lied(z("s47") + .8, ((62, 3), (69, 3), (68, 2), (65, 3), (64, 3), (61, 4)), .42, horn, .6); donner(z("s48") + .3, .9); pauke(z("s49"), .9, 36); rein(mus, glocke(hz(50), 5), z("s49"), .4)
zug(z("s50"), R.ENDE + .4, .4, .7); lied(z("s50"), M1[:11], .27, pfeife, .6); pauke(R.ENDE + .5, 1.1); [rein(mus, blech(n, 2.4, .7), R.ENDE + .5, .5) for n in (50, 57, 62)]; wirbel(R.ENDE + .1, R.ENDE + .5, .3, .7)
mischen(stille=[(z("s23") - .3, z("s23") + .1), (z("s25") - .4, z("s25"))], abstand=23, pegel=3.4)
