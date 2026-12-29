"""Komposition Mona-Lisa-Raub, Teil 2: Mandolinen-Tremolo und Gitarre, neapolitanische Tarantella in a-Moll und A-Dur, Cello vor Gericht, Glockenspiel beim Koffer; das Gegenstück zum Pariser Akkordeon aus Teil 1."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
pauke = lambda s, g=1.0, f=42: rein(tro, trommel(f, 1.6), s, g)
flat = lambda a, b, n, g=.4, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def mand(n, l):
    """Mandoline: schnell wiederholte Doppelsaite"""
    m = int(l * SR); y = np.zeros(m + SR); st = .075
    for i in range(max(1, int(l / st))):
        p = zupf(n + (.05 if i % 2 else -.04), .35, .85); j = int(i * st * SR); y[j:j + len(p)] += p * (1 if i == 0 else .62)
    return y[:m] * np.minimum(1, (l - zeit(l)[:m]) / .03).clip(0) * .8
def spiel(n, l): q = zeit(1.6); return sum(a * np.sin(TAU * hz(n) * k * q) * np.exp(-q / d) for k, a, d in ((1, 1, .6), (2.76, .35, .25), (5.4, .12, .1))) * .4
def lied(s, noten, sch, art=mand, g=.7, p=.6):
    """[Note oder (Note, Schläge)], 0 = Pause"""
    for n in noten:
        n, d = n if isinstance(n, tuple) else (n, 1)
        if n: rein(mus, art(n, d * sch * (.98 if art is mand else 1.15)), s, g, p)
        s += d * sch
def tarant(a, b, akk, sch=.155, g=.8, tamb=True):
    """Sechsachtel: Bass, Gitarre, Gitarre; dazu Schellen"""
    i = 0
    while a + i * sch < b - .08:
        s = a + i * sch; k = akk[(i // 6) % len(akk)]
        if i % 3 == 0: rein(mus, zupf(k[0] + (7 if i % 6 else 0), .9, .3), s, g * 1.2, .45)
        else: [rein(mus, zupf(n, .35, .6), s, g * .32, .34) for n in k[1:]]
        if tamb and i % 3 != 1: rein(tro, fil(rau(.09), 6200, "high") * np.exp(-zeit(.09) / .018), s, g * (.36 if i % 3 == 0 else .2), .64)
        i += 1
def schleich(a, b, n=45, sch=.28, g=.8, folge=(0, 0, 3, 0, 7, 0, 8, 7)):
    for i in range(int((b - a) / sch)): rein(mus, zupf(n + folge[i % len(folge)], .8, .35), a + i * sch, g * (1.1 if i % 4 == 0 else .75), .4 + .2 * (i % 2))
def klick(s, g=1.0): rein(ger, fil(rau(.06), 2200, "high") * np.exp(-zeit(.06) / .008), s, g)
def blitz(s, g=1.0): klick(s, g); rein(ger, fil(rau(.7), [700, 7000], "band") * np.exp(-zeit(.7) / .12), s + .04, g * .8)
def papier(s, g=.5): stoff(s, g, .4)
Am, Dm, E7, A, D, G, C, F = (33, 57, 60, 64), (38, 57, 62, 65), (40, 56, 62, 64), (33, 57, 61, 64), (38, 57, 62, 66), (31, 55, 59, 62), (36, 55, 60, 64), (29, 57, 60, 65)
TH = ((76, 2), 77, (76, 2), 74, (72, 2), 74, (72, 2), 71, (69, 2), 71, (72, 2), 74, (76, 3), (68, 3))      # Tarantella
TD = ((73, 2), 74, (76, 2), 78, (76, 2), 73, (69, 2), 73, (74, 2), 76, (74, 2), 71, (69, 6))
# Der Täter stellt sich vor
pauke(.02, 1.1); schleich(.05, z("s03") - .05); [klick(z("s02") + .1 + i * .28, .8) for i in range(6)]; pauke(z("s03"), 1.0, 45); tarant(z("s03"), z("s06"), (Am, E7, Am, Dm)); lied(z("s03"), TH + TH[:8], .155)
schritte(z("s05"), 6, .6, .42); flat(z("s06"), z("s07"), (33, 45, 52, 60), .4); lied(z("s06"), ((69, 2), (72, 2), (76, 4), (74, 2), (72, 2), (71, 4)), .3, mand, .55); schritte(z("s06"), 8, .5, .45); [klick(z("s07") + .3 + i * .28, 1.4) for i in range(4)]; schleich(z("s07"), z("s09"), 45, .26, .8); [klick(z("s08") + i * .5, .7) for i in range(5)]
# Montag
rein(mus, glocke(hz(57), 5), z("s09"), .6); schlag_holz(z("s09") + 1.05, 1.6); tarant(z("s10"), z("s12"), (C, G, C, F), .165, .7); lied(z("s10"), ((72, 2), 76, (79, 2), 76, (77, 2), 74, (72, 3), (74, 2), 77, (79, 2), 77, (76, 2), 74, (72, 3)), .165, mand, .6); schritte(z("s10") + .1, 6, .7, .42)
flat(z("s12"), z("s13"), (33, 45, 52, 57), .5); knarz(W_("Er nimmt die Mona") + .5, 1.1, .7); lied(z("s12") + .3, ((81, 2), (80, 2), (76, 4)), .33, spiel, .5); schleich(z("s13"), z("s15"), 45, .19, 1.0); schritte(z("s13"), 5, .8, .3); knarz(z("s14") + .2, .9, .8)
pauke(z("s15"), 1.3, 38); herz(z("s15"), z("s17"), .7, .7); rein(mus, glas(76, 4), z("s15"), .5); rein(mus, glas(77, 4), z("s16"), .45); wind(z("s16"), z("s17") - z("s16"), .9)
schlag_holz(z("s17"), 1.9); [schlag_holz(z("s17") + d, 1.1) for d in (1.1, 1.25, 2.2, 2.35)]; flat(z("s17"), z("s18"), (28, 40, 47, 53), .5); schritte(z("s18"), 5, .9, .2); tarant(z("s18") + .9, z("s20"), (F, C, G, C), .17, .75); lied(z("s18") + .9, ((69, 2), 72, (77, 2), 76, (72, 3), (67, 3), (71, 2), 74, (79, 2), 77, (76, 6), (72, 3)), .17, mand, .6)
klick(z("s20") + .2, 1.5); klick(z("s20") + .55, 1.5); tuer(z("s20") + .5, .6); lied(z("s20") + .5, (69, 73, 76, 81, 85), .12, zupf, .8)
# Zwei bis drei Tage
[rein(tro, trommel(120, .16, 1.2), z("s21") + d, .5) for d in np.arange(0, 3.6, .3)]; lied(z("s21"), ((60, 2), 60, 64, (67, 2), 64, 67, (72, 4)), .3, lambda n, l: blech(n, l + .3, .7), .35); schleich(z("s22"), z("s24"), 48, .3, .6, (0, 4, 7, 4, 2, 5, 9, 5)); [schlag_holz(z("s23") + .45 + .35 * i, 1.2) for i in range(3)]
rein(mus, cello(45, 2.8), z("s24"), .8); rein(mus, cello(44, 2.0), z("s24") + 1.3, .5); wind(z("s24"), 2.6, .7); [rein(mus, spiel(n, 1), z("s25") + i * .42, .7, .6) for i, n in enumerate((76, 81, 80, 76, 72, 76, 74, 71, 69, 76, 81, 84, 83, 80))]; flat(z("s25"), z("s27"), (33, 45, 52, 60), .5); knarz(z("s25"), .8, .6)
# Florenz
wind(z("s27"), 2.4, .8); lied(z("s27"), ((69, 2), (71, 2), (72, 2), (76, 4)), .24, cello, .6); schleich(z("s28"), z("s29"), 45, .24, 1.0); schritte(z("s28"), 5, .8, .45); tarant(z("s29"), z("s32"), (A, D, E7, A), .16, .8); lied(z("s29"), TD + TD, .16); papier(z("s29") + .1); papier(z("s30") + .1)
rein(mus, zupf(45, 1.6, .5), z("s31"), .9); [klick(z("s31") + d, 1.0) for d in (.3, .6)]; tarant(z("s32"), z("s34"), (D, A, E7, A), .15, .8); lied(z("s32"), (78, 0, 78, 76, 0, 76, 74, 0, 74, 73, 71, 69, (74, 3), (73, 3), (71, 2), 73, (74, 2), 76, (73, 6)), .15)
flat(z("s34"), z("s35"), (33, 45, 57, 61, 64), .6); lied(z("s34") + .2, (69, 73, 76, 81, 85, 88), .2, spiel, .7); schleich(z("s35"), z("s36"), 45, .2, .9); [rein(ger, sum(np.sin(TAU * f * zeit(.7)) for f in (1320, 1660)) * np.abs(np.sin(TAU * 11 * zeit(.7))) * .12, z("s36") + d, 1.0) for d in (0, 1.0)]
# Vor Gericht
[schlag_holz(z("s37") + d, 1.9) for d in (.5, 1.04)]; pauke(z("s37"), 1.0, 38); flat(z("s37"), z("s41"), (33, 45, 52), .5); lied(z("s37") + .3, ((57, 3), (60, 2), (59, 2), (64, 4), (62, 2), (60, 2), (59, 3), (57, 4)), .42, cello, .7); rein(mus, chor((57, 60, 64), z("s41") - z("s38")), z("s38"), .35); schlag_holz(z("s40") + .5, 1.4)
menge_ruf(z("s41"), z("s42") - z("s41"), .9); tarant(z("s41"), z("s42"), (A, D, A, E7), .15, 1.0); lied(z("s41"), TD, .15, mand, .85); [stein(z("s42") + .3 + .35 * i, .5, 1.1) for i in range(3)]; pauke(z("s42"), 1.3, 36); flat(z("s42"), z("s43"), (32, 44, 50, 53), .5)
flat(z("s43"), z("s45"), (38, 50, 57, 62, 66), .45); lied(z("s43"), ((69, 2), 74, 76, (78, 2), 76, 74, (73, 2), 71, 73, (69, 4)), .3, zupf, .8); [rein(ger, fil(rau(.1), [500, 1800], "band") * np.exp(-zeit(.1) / .015), z("s44") + i * .23, .9) for i in range(8)]
schleich(z("s45"), z("s46"), 45, .27, .8); papier(z("s45") + .2); tarant(z("s46"), z("s47"), (A, E7, A, D), .145, .9); lied(z("s46"), TD, .145, mand, .7); [rein(ger, sum(np.sin(TAU * f * zeit(.3)) * np.exp(-zeit(.3) / .05) for f in rng.uniform(2500, 5600, 4)) * .13, z("s46") + i * .24, .9, rng.uniform(.2, .8)) for i in range(11)]
rein(mus, zupf(45, 1.5), z("s47"), .8); lied(z("s47") + .3, (76, 74, 72, 71), .3, zupf, .6); kette(z("s48"), 1.2); [klick(z("s48") + .3 + i * .24, 1.0) for i in range(7)]; rein(mus, cello(45, 3), z("s48"), .7)
# Weltstar
[rein(ger, fil(rau(.12), [120, 1100], "band") * np.exp(-zeit(.12) / .025), z("s49") + i * .62 + d, 1.0) for i in range(4) for d in (0, .13)]; tarant(z("s49"), z("s51"), (C, G, Am, F), .165, .8); lied(z("s49"), ((79, 2), 76, (72, 2), 76, (74, 2), 79, (77, 2), 74, (76, 2), 72, (69, 2), 72, (77, 3), (76, 3)), .165); [papier(z("s50") + i * .3, .6) for i in range(3)]
schleich(z("s51"), z("s52"), 45, .33, .6); lied(z("s51") + .2, ((76, 2), (74, 2), (72, 2)), .4, spiel, .45); sog(z("s52"), .3, .9); pauke(z("s52"), 1.3, 40); [blitz(z("s52") + d, .7) for d in (.2, .75, 1.3, 1.9, 2.5)]; flat(z("s52"), z("s53"), (33, 45, 57, 61, 64), .6); lied(z("s52"), ((81, 2), 83, (85, 2), 83, (81, 2), 78, (76, 6)), .2, mand, .8)
tarant(z("s53"), R.ENDE, (A, D, E7, A), .16, .8); lied(z("s53"), TD + TD, .16, mand, .65); klick(z("s53") + .6, 1.4); [klick(z("s55") + .3 + i * .55, .8) for i in range(8)]
tarant(R.ENDE + .02, R.ENDE + 1.7, (A, E7), .14, 1.0); lied(R.ENDE + .02, (73, 74, 76, 78, 76, 73, 71, 73, 74, 71, 68, 71), .14, mand, .9); [rein(mus, zupf(n, 1.7, .7), R.ENDE + 1.72 + i * .02, .8) for i, n in enumerate((45, 57, 61, 64, 69, 81))]; pauke(R.ENDE + 1.72, .9, 45)
mischen(stille=[(z("s15") - .5, z("s15"))], abstand=23)
