"""Komposition Napoleon, Teil 2: Die Taschenuhr tickt als Puls durch den ganzen Tag. c-Moll, tiefe Streicher und Pauken; Oboe zum Frühstück, Hornsignal für die Preußen, Cello und Glocke für das verlassene Feld."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
pauke = lambda s, g=1.0, f=40: rein(tro, trommel(f, 1.7), s, g)
flat = lambda a, b, n, g=.5, h=360: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def oboe(n, l):
    q = zeit(l); p = np.cumsum(hz(n) * (1 + .005 * np.sin(TAU * 5.4 * q) * np.minimum(1, q / .35))) / SR; return sum(a * np.sin(TAU * k * p) for k, a in ((1, .5), (2, 1), (3, .7), (4, .35), (5, .2))) * np.minimum(1, np.minimum(q / .03, (l - q) / .06)).clip(0) * .17
def horn(n, l): q = zeit(l); return fil(saege(hz(n), len(q), 4, .05), [120, 950], "band") * np.minimum(1, np.minimum(q / .06, (l - q) / .14)).clip(0) * .85
def pizz(n, l=.8): return zupf(n, max(l, .7), .3)
def lied(s, noten, sch, art=cello, g=.8, p=.5, halt=.97):
    for n in noten:
        n, d = n if isinstance(n, tuple) else (n, 1)
        if n: rein(mus, art(n, max(.14, d * sch * halt)), s, g, p)
        s += d * sch
def tick(a, b, g=.5, sch=.5):
    i = 0
    while a + i * sch < b - .05: q = zeit(.05); rein(ger, (np.sin(TAU * (2600 if i % 2 else 2050) * q) + .5 * fil(rau(.05), 1800, "high")) * np.exp(-q / .007), a + i * sch, g, .42 + .16 * (i % 2)); i += 1
def schuss(s, g=1.0): donner(s, 1.3 * g, 2.2); pauke(s, 1.1 * g, 34)
def salve(s, n=7, g=.8, br=.45): [rein(ger, fil(rau(.22), [300, 5200], "band") * np.exp(-zeit(.22) / .03) * 1.4, s + d, g * rng.uniform(.6, 1), rng.uniform(.25, .75)) for d in np.sort(rng.uniform(0, br, n))]
def tritt(a, b, g=.6, sch=.3): [rein(ger, fil(rau(.12), [100, 1100], "band") * np.exp(-zeit(.12) / .022), s, g * (1 if i % 2 else .75), .4 + .2 * (i % 2)) for i, s in enumerate(np.arange(a, b - .1, sch))]
def hufe(a, b, g=1.1): [rein(ger, fil(rau(.12), [110, 1300], "band") * np.exp(-zeit(.12) / .02), s + d, g) for s in np.arange(a, b - .25, .4) for d in (0, .1, .2)]
C, As, F, G, Es = (36, 43, 48, 51), (32, 44, 48, 51), (41, 48, 53, 56), (43, 47, 50, 55), (39, 46, 51, 55)
AKK = [C, As, F, G]
def treiben(a, b, g0=.5, g1=.8, sch=.2, akk=AKK, takt=1.6): ostinato([(a + i * takt, 0, akk[i % len(akk)]) for i in range(int((b - a) / takt) + 1)], a, b, g0, g1, sch); [pauke(s, .45 + .3 * (s - a) / (b - a), 42) for s in np.arange(a, b - .2, takt / 2)]
THEMA = ((60, 3), (63, 1), (67, 4), (68, 2), (67, 1), (65, 1), (63, 4), (62, 2), (59, 2), (60, 4))
# Frage und Aufstellung
donner(.05, 1.4); pauke(.05, 1.0, 36); regen(0, z("s03"), 1.1); flat(0, z("s02"), C, .7); lied(.5, ((67, 2), (68, 1), (67, 3)), .4); tick(1.9, z("s03"), .5)
rein(mus, glocke(hz(48), 6), z("s02"), .55); rein(mus, glocke(hz(55), 5), z("s02") + 1.6, .4); flat(z("s02"), z("s03"), As, .5); lied(z("s02") + .4, THEMA[:5], .36, cello, .7)
wasser(z("s03"), z("s04") - z("s03"), 1.0); lied(z("s03"), ((63, 2), (67, 2), (70, 3), (68, 1), (67, 3)), .33, horn, .7); flat(z("s03"), z("s05"), Es, .5)
pauke(z("s05"), 1.1); lied(z("s05"), ((55, 1), (60, 1), (63, 1), (67, 3), (65, 1), (63, 1), (62, 2), (55, 3)), .33, horn, .85); treiben(z("s05"), z("s07"), .3, .55, .24)
flat(z("s07"), z("s08"), (36, 42, 48), .7); wind(z("s07"), z("s08") - z("s07"), .9); tritt(z("s07") + .2, z("s08"), .5, .36); PR = ((55, 1), (55, .5), (55, .5), (60, 2), (55, 1), (60, 1), (64, 3)); lied(z("s08"), PR, .22, horn, .85); treiben(z("s09"), z("s10"), .35, .6, .24); tick(z("s09"), z("s10"), .5)
# Frühstück
FR_ = ((72, 1), 75, 74, 72, (79, 2), (75, 1), 74, (72, 1), 71, 72, 74, (75, 2), (72, 2), (77, 1), 75, 74, 72, (71, 2), (74, 2), (72, 3)); tick(z("s10"), z("s15"), .55); lied(z("s10") + .1, FR_, .235, oboe, .8, .55); [rein(mus, pizz(k[(0, 2, 1, 3)[i % 4]]), z("s10") + i * .47, .85, .4) for i in range(int((z("s12") - z("s10")) / .47)) for k in (AKK[(i // 4) % 4],)]
flat(z("s12"), z("s13"), (43, 49, 55), .5); lied(z("s12") + .2, ((68, 1), 67, 68, 67, (65, 2), (66, 3)), .27, cello, .7); pauke(z("s13"), .7); lied(z("s13") + .2, (79, 75, 72, (67, 2)), .22, oboe, .7)
lied(z("s14") + .1, FR_[:16], .27, oboe, .55, .55); [rein(mus, pizz(AKK[(i // 4) % 4][(0, 2, 1, 3)[i % 4]]), z("s14") + i * .54, .7, .4) for i in range(9)]; [rein(ger, sum(np.sin(TAU * f * zeit(.5)) * np.exp(-zeit(.5) / .09) for f in (2900, 4300)) * .12, z("s14") + d, .7) for d in (.2, 1.6, 3.0, 4.4)]
# Schlamm und Warten
pauke(z("s15"), 1.0); treiben(z("s15"), z("s16"), .7, .9, .18); tritt(z("s15"), z("s16"), .7); donner(z("s16"), 1.5); regen(z("s16"), z("s18") - z("s16") + .4, 1.3); flat(z("s16"), z("s19"), As, .7); lied(z("s16") + .3, ((56, 3), (55, 2), (53, 2), (51, 3), (50, 4)), .36, cello, .9); [platsch(z("s17") + d, .8) for d in (.1, .7, 1.3)]; knarz(z("s18"), 1.4, .9); platsch(z("s18") + .4, .9)
tick(z("s19"), z("s22"), .9); flat(z("s19"), z("s21"), (36, 43, 51), .35); lied(z("s19") + .4, ((63, 3), (62, 3), (60, 4)), .4, oboe, .4); lied(z("s20"), ((67, 2), (72, 2), (75, 4)), .3, oboe, .4); tick(z("s21") + .25, z("s22"), .9, .25); [rein(mus, pizz(n), z("s21") + i * .25, .8) for i, n in enumerate((48, 51, 55, 60, 63, 67, 72, 75, 79, 84)) if z("s21") + i * .25 < z("s22")]
# Mittag und Nachmittag
schuss(z("s22") + .03, 1.2); schuss(z("s22") + 1.1, .6); treiben(z("s22"), z("s23"), .7, .8); flat(z("s23"), z("s25"), (36, 43, 49), .7); wind(z("s23"), z("s25") - z("s23"), .7); herz(z("s23"), z("s25"), .8, .8); tritt(z("s24"), z("s25"), .35, .33)
pauke(z("s25"), 1.2, 36); lied(z("s25"), PR, .17, horn, 1.1); treiben(z("s26"), z("s28"), .8, 1.0, .17); hufe(z("s26"), z("s27")); [schuss(z("s26") + d, .55) for d in (.9, 2.6)]; lied(z("s26"), THEMA, .26, horn, .8); salve(z("s27") + .3); salve(z("s27") + 1.3)
flat(z("s28"), z("s30"), F, .6); lied(z("s28"), ((68, 2), (67, 2), (65, 2), (63, 2), (62, 4)), .4, cello, .9); [pauke(z("s28") + d, .6) for d in (.3, .95, 1.6)]; tick(z("s28"), z("s31"), 1.0); flat(z("s30"), z("s31"), (36, 43, 50, 51), .5); [rein(mus, glas(n, 3.4), z("s30"), .5) for n in (72, 79)]
# Die Preußen, die Garde
pauke(z("s31"), 1.3, 34); lied(z("s31"), PR + PR, .19, horn, 1.0); hufe(z("s31"), z("s32")); treiben(z("s31"), z("s34"), .8, 1.0, .17); schuss(z("s32") + .75, .9); salve(z("s32") + 1.2, 8); schuss(z("s33") + 1.0, .6); lied(z("s33"), ((67, 1), (68, 1)) * 5, .28, horn, .7)
rein(mus, glocke(hz(43), 5), z("s34"), .6); flat(z("s34"), z("s35"), As, .6); tick(z("s34"), z("s35"), .9); schlag_holz(W_("alles auf eine") + .1, 1.8); pauke(W_("alles auf eine") + .1, 1.0)
[pauke(s, .9, 44) for s in np.arange(z("s36"), z("s38") - .1, .56)]; tritt(z("s36"), z("s38"), .9, .28); flat(z("s36"), z("s38"), C, .7); lied(z("s36"), ((60, 2), (60, 1), (62, 1), (63, 2), (60, 2), (67, 3), (65, 1), (63, 2)), .24, lambda n, l: blech(n - 12, l + .3, .8), .7)
salve(z("s38") + .02, 12, 1.2, .8); schuss(z("s38") + .05, .8); salve(z("s38") + 1.4, 9, 1.0, .8); treiben(z("s38"), z("s40"), .9, 1.0, .16); pauke(z("s39"), 1.0, 34); tritt(z("s40"), z("s41"), 1.0, .15); lied(z("s40"), (72, 71, 68, 67, 65, 63, 62, 59), .16, horn, .8)
# Das verlassene Feld
rein(mus, glocke(hz(36), 7), z("s41"), .8); wind(z("s41"), z("s44") - z("s41"), .8); flat(z("s41"), z("s43"), (36, 43, 48), .35); lied(z("s41") + .5, THEMA, .43, cello, 1.0); rein(mus, glocke(hz(43), 6), z("s42"), .5); flat(z("s43"), z("s45"), As, .45); lied(z("s43") + .3, ((63, 3), (62, 2), (60, 3)), .4, cello, .9)
[rein(mus, pizz(n), z("s44") + i * .5, .8) for i, n in enumerate((60, 63, 60, 63, 59, 62, 60, 55))]; pauke(z("s45") + .4, .8); flat(z("s45"), z("s46"), G, .5); klinge(z("s45") + .5, .4); wasser(z("s46"), z("s49") - z("s46"), 1.1); flat(z("s46"), z("s48"), Es, .5); lied(z("s46"), ((67, 3), (63, 1), (70, 4), (68, 2), (67, 2), (65, 4)), .33, horn, .6); flat(z("s48"), z("s49"), C, .5); lied(z("s48"), ((67, 3), (65, 1), (63, 4)), .36, cello, .9)
# Was wäre gewesen
regen(z("s49"), z("s50") - z("s49"), 1.0); lied(z("s49") + .2, FR_[:8], .26, oboe, .55); tick(z("s50"), z("s51"), 1.0, .25); [rein(mus, pizz(n), z("s50") + i * .25, .8) for i, n in enumerate((84, 79, 75, 72, 67, 63, 60, 55, 51, 48))]
D_ = ((60, 1), 64, 67, (72, 2), (67, 1), 72, (76, 3), (74, 1), (72, 2)); hufe(z("s51"), z("s52"), .8); lied(z("s51"), D_, .24, horn, .8); flat(z("s51"), z("s52"), (36, 43, 52, 55), .5); lied(z("s52"), FR_, .22, oboe, .6); [rein(mus, pizz(AKK[(i // 4) % 4][(0, 2, 1, 3)[i % 4]]), z("s52") + i * .44, .75, .4) for i in range(int((z("s54") - z("s52")) / .44))]; pauke(z("s53") + .8, .8, 34)
regen(z("s54"), T - z("s54") - .3, 1.0); flat(z("s54"), R.ENDE + .5, As, .5); lied(z("s54"), THEMA[:5], .3, cello, .9); pauke(R.ENDE + .5, 1.2, 34); [rein(mus, blech(n, 2.6, .7), R.ENDE + .5, .5) for n in (36, 43, 51)]; rein(mus, glocke(hz(48), 4), R.ENDE + .5, .5); tick(R.ENDE + .9, T - .5, .8)
mischen(stille=[(z("s41") - .25, z("s41") + .05)], abstand=23, pegel=3.4)
