"""Komposition Apollo 13, Teil 1: Siebziger-Synthesizer in a-Moll. Tuckernde Sequenz und weiches E-Piano für den Flug, Funkpiepser, träge Lounge-Musik für die gelangweilte Erde, nach dem Knall Alarmton und pochender Bass, geriebenes Glas und leere Quinten im All, Hoffnung in C-Dur bei der Landefähre."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
pauke = lambda s, g=1.0, f=46: rein(tro, trommel(f, 1.4), s, g)
flat = lambda a, b, n, g=.5, h=480: rein(mus, flaeche(list(n), b - a + .8, h, .1), a, g)
def moog(n, l=.2, hell=1400):      # gezupfter Analogsynthesizer: Filter schließt schnell
    m = int(l * SR); q = np.arange(m) / SR; x = saege(hz(n), m, 2, .05); return (fil(x, hell, "low") * np.exp(-q / .05) + fil(x, 380, "low") * .8) * np.minimum(1, q / .004) * np.exp(-q / (l * .5)) * np.minimum(1, (l - q) / .02)
def epiano(n, l=2.2):      # weiches E-Piano mit Tremolo
    q = np.arange(int(l * SR)) / SR; m = np.sin(TAU * hz(n) * q); return np.sin(TAU * hz(n) * q + 1.1 * np.exp(-q / .5) * m + .25 * np.exp(-q / .06) * np.sin(TAU * hz(n) * 14 * q)) * np.exp(-q / (l * .38)) * np.minimum(1, q / .004) * (1 + .16 * np.sin(TAU * 4.6 * q)) * .5
def piep(s, f=2525, g=.5, l=.25): q = zeit(l); rein(ger, np.sin(TAU * f * q) * np.minimum(1, np.minimum(q, l - q) / .008) * .35, s, g, .5)
def funk(s, l, g=.5): q = zeit(l); rein(ger, fil(rau(l), [700, 2600], "band") * (.6 + .4 * np.sin(TAU * 7 * q)) * np.minimum(1, np.minimum(q, l - q) / .03), s, g)
def besen(s, g=.6): rein(tro, fil(rau(.12), [4000, 11000], "band") * np.exp(-zeit(.12) / .03), s, g, .6)
AK = {"a": (45, (57, 60, 64, 67)), "F": (41, (57, 60, 65, 69)), "C": (48, (55, 60, 64, 67)), "G": (43, (55, 59, 62, 67)), "d": (38, (57, 62, 65, 69)), "E": (40, (56, 59, 64, 68)), "e": (40, (55, 59, 64, 67)), "B": (46, (58, 62, 65, 70))}
def lauf(a, b, folge, g=.8, ach=.16, takt=16, tr=0, schlag=True):
    """Tuckernde Sequenz in Achteln, dazu Besen und Bassschlag"""
    M = (0, 1, 2, 3, 2, 1, 3, 2); s, i = a, 0
    while s < b - .08:
        ba, ak = AK[folge[(i // takt) % len(folge)]]; rein(mus, moog(ak[M[i % 8]] + tr + (12 if i % 8 in (3, 6) else 0), .24, 2200), s, g * (.9 if i % 4 == 0 else .6), .35 + .3 * (i % 2)); i % 2 == 0 and rein(mus, moog(ba + tr, .3, 700), s, g * (1.1 if i % 4 == 0 else .7), .5)
        if schlag: i % 4 == 2 and besen(s, g * .7); i % 8 == 0 and rein(tro, trommel(52, .5, .5), s, g * .7)
        s += ach; i += 1
def decke(a, b, folge, g=.7, l=1.9):      # liegende E-Piano-Akkorde
    s, i = a, 0
    while s < b - .3: ba, ak = AK[folge[i % len(folge)]]; [rein(mus, epiano(n, l * 1.3), s + j * .03, g * .55, .35 + .1 * j) for j, n in enumerate(ak)]; rein(mus, cello(ba, l), s, g * .5); s += l; i += 1
def lied(s, N_, g=.7, w=epiano, p=.58):
    for n, l in N_: n and rein(mus, w(n, max(l * 1.5, .6)), s, g, p); s += l
def lounge(a, b, folge, g=.7, vi=.3):
    """Gemütlicher Dreiertakt für die Erde"""
    s, i = a, 0
    while s < b - .1: ba, ak = AK[folge[(i // 3) % len(folge)]]; (rein(mus, moog(ba, .4, 500), s, g) if i % 3 == 0 else [rein(mus, epiano(n, .5), s, g * .35) for n in ak[1:]]); besen(s, g * (.3 if i % 3 == 0 else .55)); s += vi; i += 1
def alarm(a, b, g=.5, sch=.5):
    s, k = a, 0
    while s < b - .2: q = zeit(.2); rein(mus, np.sign(np.sin(TAU * (880 if k % 2 else 698) * q)) * np.minimum(1, np.minimum(q, .2 - q) / .006) * .16, s, g, .7); s += sch; k += 1
def puls(a, b, n=33, g=.8, sch=.32, n2=None):
    s, k = a, 0
    while s < b - .1: rein(mus, moog(n if k % 8 < 6 else (n2 or n + 1), .3, 600), s, g * (1.2 if k % 4 == 0 else .7)); k % 4 == 0 and rein(tro, trommel(44, .7, .4), s, g * .8); s += sch; k += 1
# Der falsche Satz
pauke(.02, 1.3); [rein(mus, blech(n, 1.8), .02, .5) for n in (45, 52, 57, 60)]; alarm(.3, z("s02"), .6, .4); piep(.25, 2525, .8); pauke(z("s02"), 1.1); pauke(z("s02") + .75, 1.5); schlag_holz(z("s02") + .75, 1.6)
decke(z("s03"), z("s04"), "aFE", .8, 1.15); [rein(ger, fil(rau(.04), [1500, 5000], "band") * np.exp(-zeit(.04) / .006), z("s03") + k * .083, .35) for k in range(38)]; pauke(z("s04"), 1.0); lauf(z("s04"), z("s06"), "aFCG", .85); lied(z("s04") + .1, ((76, .5), (72, .4), (69, .9), (71, .5), (72, 1.1)), .7); stoff(z("s05") + .05, .9, .5)
flat(z("s06"), z("s08"), (45, 52, 59), .6); funk(z("s06") + .1, .5, .8); piep(z("s07") - .12, 2525, 1.0); piep(z("s07") + 3.1, 2475, .9); flat(z("s08"), z("s09"), (44, 50, 56), .7); [rein(mus, glas(n, 2.6), z("s08") + d, .6) for n, d in ((80, 0), (81, .5))]; pauke(z("s08") + .9, .9)
# Unterwegs
lauf(z("s09"), z("s12"), "CGaF", .95); lied(z("s09") + .2, ((67, .5), (72, .5), (76, 1.0), (74, .5), (72, .5), (79, 1.2)), .8); [schlag_holz(z("s10") + .1 + .25 * i, 1.0) for i in range(3)]; decke(z("s11"), z("s12"), "CF", .6)
lauf(z("s12"), z("s13"), "d", .6, .18); q_ = z("s12") + .35; rein(ger, fil(rau(.35), [1200, 5000], "band") * np.sin(np.pi * zeit(.35) / .35), q_, 1.1); decke(z("s13"), z("s15"), "dBE", .7, 1.5); [rein(mus, zupf(n, .5), z("s14") + .3 + i * .17, .55) for i, n in enumerate((77, 76, 73, 70, 77, 76, 73, 70))]
# Die Erde gähnt
lounge(z("s15"), z("s17"), "CaFG", .8); [rein(ger, fil(rau(1.1), [140, 420], "band") * np.sin(np.pi * zeit(1.1) / 1.1) ** 2, z("s15") + i * 1.5, 1.3) for i in range(2)]; lied(z("s16"), ((76, .3), (74, .3), (72, .3), (67, .9), (69, .3), (71, .6)), .7); [piep(z("s16") + .25 + .35 * i, 1200 + 200 * i, .4, .08) for i in range(3)]
lauf(z("s17"), z("s18"), "CF", .7); lied(z("s17") + .2, ((79, .4), (76, .4), (77, .4), (74, .4), (72, .8)), .6); lounge(z("s18"), z("s19"), "aE", .6); menge_ruf(z("s18"), 1.0, .6); [schlag_holz(z("s18") + .3 + .3 * i, 1.2) for i in range(3)]
# Kleinigkeit
decke(z("s19"), z("s20"), "aF", .6, 1.6); funk(z("s19") + .2, 2.2, .45); [piep(z("s19") + .2 + d, 2525, .5, .1) for d in (0, 1.5)]; wasser(z("s20"), 2.1, 1.1); lauf(z("s20"), z("s22"), "aE", .6, .18, 12, 0, False); flat(z("s22"), z("s24"), (33, 45, 46), .9); schlag_holz(z("s22") + .8, 2.0); herz(z("s23"), z("s24"), 1.0, .62); sog(z("s24"), .6, 1.3)
# Knall und Alarm
[rein(tro, trommel(f, 2.6, 1.3), z("s24"), g) for f, g in ((34, 2.4), (52, 1.6))]; donner(z("s24"), 3.2, 3.5); [rein(mus, blech(n, 3.0, 1.3), z("s24"), .9) for n in (33, 39, 45, 51)]; stein(z("s24") + .1, 1.4, 1.4)
alarm(z("s25"), z("s27"), 1.0, .36); puls(z("s25"), z("s27"), 33, 1.1, .18); rein(mus, moog(57, .01), 0, 0); q = zeit(1.5); rein(mus, fil(2 * ((np.cumsum(440 * 2 ** (-q * 1.6)) / SR) % 1) - 1, 1200, "low") * np.minimum(1, (1.5 - q) / .2) * .4, z("s26"), .9)
puls(z("s27"), z("s29"), 38, .9, .24, 41); funk(z("s27") + .2, 2, .5); [(schlag_holz(z("s28") + .15 + .36 * i, 1.3), rein(mus, blech(50 + i, .6), z("s28") + .15 + .36 * i, .55)) for i in range(5)]
# Der Blick hinaus
flat(z("s29"), z("s31"), (45, 52), .6); rein(mus, glas(83, 4), z("s29") + .3, .9); herz(z("s29"), z("s31"), .8, .9); pauke(z("s30"), 1.3); [rein(mus, cello(n, 2.2), z("s30"), .7) for n in (57, 63, 68)]
flat(z("s31"), z("s33"), (33, 45, 52, 59), .8); rein(mus, chor((57, 64, 71), 5.2), z("s31"), .5); wind(z("s31"), z("s33") - z("s31"), 1.0); piep(z("s31") - .1, 2525, .6)
pauke(z("s33"), 1.1); wind(z("s33"), 1.6, 1.0); decke(z("s33"), z("s35"), "adE", .8, 1.9); [pauke(x, .8) for x in (z("s34") + .15, W_("Strom und das") - .15, W_("Trinkwasser") - .15)]; pauke(z("s35"), 1.8); donner(z("s35"), 1.6, 2.5); [rein(mus, blech(n, 2.4), z("s35"), .7) for n in (33, 45, 51, 56)]
[rein(ger, fil(rau(.05), [1400, 5200], "band") * np.exp(-zeit(.05) / .008), z("s36") + k * .5, 1.1) for k in range(6)]; flat(z("s36"), z("s38"), (45, 52, 60), .7); lied(z("s36") + .2, ((69, .9), (68, .7), (64, 1.1)), 1.0, cello); rein(mus, glas(88, 4), z("s37"), .8); lied(z("s37") + .2, ((60, 1.0), (59, .9), (57, 1.6)), .9, cello)
pauke(z("s38"), 1.3); [rein(mus, blech(n, 1.0), z("s38") + d, .6) for n, d in ((52, 0), (51, .5))]; schlag_holz(z("s38") + .5, 1.4); lauf(z("s39"), z("s41"), "aFCE", .9, .15); lied(z("s39") + .3, ((69, .6), (72, .6), (76, .6), (81, 1.2), (79, .5), (76, .9)), .7); [schlag_holz(z("s40") + .1 + .2 * i, .9) for i in range(4)]
# Das Rettungsboot
pauke(z("s41"), 1.1); decke(z("s41"), z("s43"), "CGF", .9, 2.0); lied(z("s41") + .2, ((72, .6), (76, .6), (79, 1.2), (77, .5), (76, .5), (74, .9), (72, 1.2)), .8); rein(mus, glocke(hz(84), 3), z("s41") + .3, .5); lauf(z("s42"), z("s45"), "CFCG", .9); schritte(z("s43"), 4, .8, .35); wasser(z("s44"), 2.3, 1.0); lied(z("s44"), ((79, .3), (81, .3), (84, .9)), .7)
lounge(z("s45"), z("s46"), "aFd", .55, .34); decke(z("s45") + .1, z("s46"), "aFE", .4, 1.6); puls(z("s46"), z("s48"), 33, .8, .3, 34); flat(z("s46"), z("s48"), (45, 51, 57), .5); rein(mus, glocke(hz(76), 2), W_("nicht der Sauerstoff"), .4)
pauke(z("s48"), 1.5); [rein(ger, fil(rau(1.2), [300, 1500], "band") * np.sin(np.pi * zeit(1.2) / 1.2) ** 2, z("s48") + .2 + i * 1.3, 1.6) for i in range(2)]; flat(z("s48"), z("s49"), (33, 46, 52, 58), .9); rein(mus, glas(82, 2.8), z("s48"), .8)
lauf(z("s49"), z("s50"), "CF", .7, .17); [rein(mus, zupf(n, .6), z("s49") + .2 + i * .34, .9) for i, n in enumerate((72, 0, 76, 74, 0, 79, 78, 79, 0, 72)) if n]; lauf(z("s50"), R.ENDE + .4, "aFCG", 1.0, .15, 8)
E_ = R.ENDE + .45; pauke(E_, 1.3); [rein(mus, blech(n, 2.4), E_, .5) for n in (45, 52, 57, 64)]; [rein(mus, epiano(n, 2.6), E_ + i * .08, .7) for i, n in enumerate((69, 72, 76, 83))]; piep(E_ + .9, 2475, .8)
mischen(stille=[(z("s24") - .35, z("s24"))], abstand=23)
