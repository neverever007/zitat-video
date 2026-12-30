"""Komposition Einsteins Gehirn: Kellerjazz der Fünfziger mit gehendem Zupfbass, Besen und Vibraphon, dazu ein Theremin für das Gehirn; Uhrticken und Glasklirren, am Schluss kleine Swing-Nummer."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
pauke = lambda s, g=1.0, f=42: rein(tro, trommel(f, 1.6), s, g)
flat = lambda a, b, n, g=.45, h=380: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def vib(n, l=2.4): q = zeit(l); return (np.sin(TAU * hz(n) * q) * np.exp(-q / 1.1) + .28 * np.sin(TAU * hz(n) * 4 * q) * np.exp(-q / .16)) * (1 + .35 * np.sin(TAU * 5.4 * q)) * np.minimum(1, q / .003) * .4
def vibs(s, noten, sch, g=.6):
    for n in noten:
        if n: [rein(mus, vib(m), s, g / (1 if isinstance(n, int) else 1.6), .62) for m in ((n,) if isinstance(n, int) else n)]
        s += sch
def theremin(s, punkte, g=.4):
    """gleitender Ton: [(Note, Dauer)]"""
    l = sum(d for _, d in punkte); q = zeit(l); x = np.cumsum([0] + [d for _, d in punkte]); xp, fp = [], []
    for (n, d), a in zip(punkte, x): xp += [a + min(.16, d * .3), a + d]; fp += [n, n]
    n = np.interp(q, xp, fp) + .32 * np.sin(TAU * 6 * q) * np.minimum(1, q / .5); p = TAU * np.cumsum(hz(n)) / SR; rein(mus, (np.sin(p) + .22 * np.sin(2 * p) + .07 * np.sin(3 * p)) * np.minimum(1, np.minimum(q / .18, (l - q) / .35)).clip(0) * .4, s, g, .38)
def besen(s, l, g): q = zeit(l); rein(tro, fil(rau(l), [2600, 9000], "band") * np.minimum(1, q / .02) * np.exp(-q / (l * .4)), s, g, .6)
def swing(a, b, akk, sch=.42, g=.8, bes=.5, vb=True):
    """gehender Bass, Besen auf zwei und vier, Vibraphon zwischen den Schlägen"""
    s, i = a, 0
    while s < b - .12:
        k = akk[(i // 4) % len(akk)]; rein(mus, zupf((k[0], k[0] + 3, k[0] + 7, k[0] + 11 - 2 * (i // 4 % 2))[i % 4], .9, .25), s, g, .42); besen(s, .3, bes * (1.1 if i % 2 else .55)); (i % 2) and besen(s + sch * .66, .16, bes * .5)
        if vb and i % 4 == 1 and s + sch * .66 < b - .1: [rein(mus, vib(n, 1.3), s + sch * .66, g * .3, .64) for n in k[1:]]
        s += sch; i += 1
def tick(a, b, sch=.5, g=1.0): [rein(ger, fil(rau(.05), 2400 if i % 2 else 1700, "high") * np.exp(-zeit(.05) / .006), a + i * sch, g) for i in range(int((b - a) / sch))]
def klirr(s, g=.5, f=(1850, 2730, 4310)): rein(ger, sum(np.sin(TAU * x * zeit(.9)) * np.exp(-zeit(.9) / d) for x, d in zip(f, (.28, .2, .1))), s, g, .6)
def motor(a, l, g=.8): q = zeit(l); rein(ger, fil(((q * 41) % 1 < .3).astype(float) - .3 + .25 * rau(l), [50, 420], "band") * (.8 + .2 * np.sin(TAU * 1.3 * q)) * np.minimum(1, np.minimum(q / .3, (l - q) / .4)).clip(0), a, g)
Am, Dm, E7, F, C, G = (33, 60, 64, 67), (38, 60, 65, 69), (28, 59, 62, 68), (29, 57, 60, 64), (36, 59, 64, 67), (31, 59, 62, 65)
FM = (65, 69, 72, 76)
# Das Glas in der Kiste
pauke(.02, 1.2, 38); klirr(.05, .7); theremin(.05, ((69, .9), (76, .7), (75, 1.2)), .5); flat(.0, z("s02"), (33, 40, 48), .5); swing(z("s02"), z("s03"), (Am, E7), .4, .8); stoff(z("s02") + .4, .6); klirr(z("s02") + 1.9, .5)
# Einstein und sein Wunsch
vibs(z("s03"), (72, 76, 79, 83, 81, 79, 76, 0, 74, 77, 81), .42, .5); flat(z("s03"), z("s04"), (36, 43, 52, 59), .5); pauke(z("s04") + .25, 1.0, 46); schritte(z("s05"), 4, .7, .36); swing(z("s05"), z("s07"), (Dm, G), .42, .7)
feuer(z("s07"), 1.9, 1.0); rein(mus, chor((45, 52, 57, 60), z("s09") - z("s07") + .4), z("s07"), .7); vibs(z("s08"), (69, 72, 76, 81, 79, 76, 72), .48, .4)
# Tod, Asche, Lücke
rein(mus, glocke(hz(57), 5), z("s09"), .5); rein(mus, cello(64, 1.4), z("s09"), .5, .4); rein(mus, cello(60, 1.3), z("s09") + 1.3, .5, .4); rein(mus, cello(57, 2.0), z("s10"), .5, .4); vibs(z("s10"), (76, 72, 69), .55, .4); flat(z("s09"), z("s12"), (33, 40, 48, 52), .5)
feuer(z("s11"), 2.6, .5); vibs(z("s11"), (65, 69, 72, 0, 64), .55, .4); wind(z("s12"), 3.2, 1.0); wasser(z("s12"), 3.2, .6); vibs(z("s12"), (84, 81, 77, 76, 72, 69, 65), .42, .4); flat(z("s12"), z("s13"), (29, 41, 48, 52), .5)
pauke(z("s13"), 1.3, 36); theremin(z("s13") + .3, ((64, .7), (70, .7), (69, 1.2)), .5)
# In der Klinik
swing(z("s14"), z("s17"), (Am, Dm, E7, Am), .46, .85); schritte(z("s14"), 5, .6, .6); stoff(z("s15") + .3, .5); vibs(z("s16"), (76, 75, 76, 75, 72), .44, .45); theremin(z("s17"), ((69, .8), (74, .6), (81, 1.1)), .5); flat(z("s17"), z("s18"), (33, 45, 52, 57), .5)
vibs(z("s18"), (69, 68, 67, 66, 65), .3, .5); klirr(z("s18") + .3, .6); pauke(z("s19"), 1.2, 40); vibs(z("s19") + .5, ((63, 69), 0, (62, 68)), .5, .5); swing(z("s20"), z("s21"), (E7,), .42, .7); flat(z("s21"), z("s23"), (33, 40, 48, 55), .5); vibs(z("s21") + .3, (72, 0, 76, 0, 79, 0, 78, 0, 76, 0, 72), .52, .32)
# Familie und Bedingung
pauke(z("s23"), 1.0, 44); stoff(z("s23") + .1, .9); rein(mus, blech(45, 1.6), z("s23"), .4); rein(mus, blech(46, 1.6), z("s23") + .8, .35); swing(z("s23") + 1.4, z("s25"), (Dm, G, C, F), .46, .75); vibs(z("s25"), (76, 79, 83, 88, 86, 83, 79), .5, .4); rein(mus, chor((48, 55, 59, 64), z("s26") - z("s25") + .3), z("s25"), .5); schlag_holz(z("s25") + .7, 1.4)
[(schlag_holz(z("s26") + .3 + i * .21, 1.1), rein(mus, zupf((45, 48, 52, 51)[i % 4], .5, .4), z("s26") + .3 + i * .21, .7)) for i in range(18)]
sog(z("s27"), .3, .7); swing(z("s27"), z("s29"), (F, C, Dm, G), .34, .85); vibs(z("s27"), (77, 81, 84, 83, 81, 79, 76, 72), .34, .4); klirr(z("s28") + .5, .5)
# Stille, Umzüge
tick(z("s29"), z("s30"), .5, .9); theremin(z("s29") + .4, ((57, .8), (58, .9)), .3); schlag_holz(z("s30") + .05, 2.0); vibs(z("s30") + .2, (72, 71, 69, 65), .3, .5); motor(z("s31"), z("s33") - z("s31"), .9); swing(z("s31"), z("s33"), (Am, Dm, G, C), .3, .9, .6); klirr(z("s32") + .4, .4); klirr(z("s32") + 1.3, .4)
# Der Reporter
[stoff(z("s33") + .1 + i * .24, .6, .3) for i in range(6)]; vibs(z("s33"), (57, 60, 64, 69, 72, 76, 81, 84), .24, .4); swing(z("s34"), z("s38") - .1, (Am, Dm, E7, Am, F), .44, .95, .6); vibs(z("s34"), (69, 72, 0, 75, 76), .33, .5); wind(z("s35"), 2.3, .5); vibs(z("s36"), (68, 69, 68, 69, 68, 65), .33, .45); stein(z("s37") + 1.0, .8, .5)
pauke(z("s38"), 1.2, 38); [klirr(z("s38") + d, .7) for d in (.2, 1.1, 1.3)]; theremin(z("s38"), ((69, .7), (76, .8), (81, 1.9)), .55); flat(z("s38"), z("s39"), (33, 45, 52, 60), .6); [rein(mus, glas(n, 3), z("s39") + i * .9, .4) for i, n in enumerate((69, 72, 76, 75))]; wasser(z("s39"), 4.6, .5); flat(z("s39"), z("s40"), (33, 40, 48, 55), .4)
# Hat es sich gelohnt?
vibs(z("s40"), (69, 0, 72, 0, 76, 75), .42, .5); knarz(z("s40") + .3, 1.6, .5); [stoff(z("s41") + i * .22, .7, .3) for i in range(4)]; swing(z("s41"), z("s43"), (Dm, G, C, F), .44, .8); vibs(z("s42") + .7, (84, 88, 91), .22, .4); pauke(z("s43"), 1.0, 44); vibs(z("s43"), ((63, 69), (62, 68), (63, 69)), .5, .4)
theremin(z("s44"), ((72, .9), (71, .9), (76, 1.1)), .38); flat(z("s44"), z("s46"), (36, 43, 52, 59), .5); vibs(z("s45"), (79, 83, 86, 91), .22, .5); vibs(z("s46"), ((65, 72), (67, 74), (69, 76), (71, 77), (72, 79), (74, 81)), .24, .5); swing(z("s46") + 1.4, z("s47"), (C, G), .42, .7)
# Quer durch Amerika
motor(z("s47"), z("s48") - z("s47"), 1.0); swing(z("s47"), z("s49"), (Am, G, F, E7), .3, .95, .7); vibs(z("s47"), (76, 0, 74, 72, 69, 0, 72, 74, 76, 0, 79, 76, 74), .3, .45); schlag_holz(z("s48") + .05, 1.4); klirr(z("s48") + .4, .5); swing(z("s49"), z("s50"), (Dm, G), .42, .7); pauke(z("s50"), 1.2, 42); vibs(z("s50") + .5, (72, 70, 69, 67, 64), .42, .45); flat(z("s50"), z("s51"), (33, 40, 48), .4)
# Museum
rein(mus, chor((41, 48, 57, 64), z("s52") - z("s51") + .4), z("s51"), .6); schritte(z("s51") + .2, 5, .6, .55); vibs(z("s51"), (77, 81, 84, 88, 86), .55, .4); [klirr(z("s52") + .1 + i * .25, .45, (2100 + 90 * i, 3130, 4800)) for i in range(6)]; swing(z("s52"), z("s53"), (Dm, G, C), .46, .7)
rein(mus, chor((45, 52, 60, 64), z("s54") - z("s53") + .2, 1), z("s53"), .6); menge_ruf(z("s53"), 2.1, .25); schlag_holz(z("s54") + .35, 1.4); pauke(z("s54") + .35, 1.0, 40); vibs(z("s54") + .5, (69, 68, 67, 66, 65, 64), .32, .5); theremin(z("s54") + .6, ((76, .5), (64, 1.3)), .35)
# Schluss
swing(z("s55"), R.ENDE + 1.3, (F, G, C, Am, Dm, G, C, C), .38, .95, .6); vibs(z("s55"), (72, 76, 0, 79, 77, 0, 74, 76, 0, 72, 69, 0), .38, .45); vibs(z("s56"), (77, 81, 84, 0, 83, 79), .3, .5); klirr(z("s56") + .3, .5); vibs(R.ENDE + 1.35, ((60, 64, 71, 76),), 1, .9); theremin(R.ENDE + 1.35, ((79, .4), (84, 1.5)), .4); pauke(R.ENDE + 1.35, .9, 44)
mischen(stille=[(W_("um meine Knochen"), W_("um meine Knochen") + .6)], abstand=23)
