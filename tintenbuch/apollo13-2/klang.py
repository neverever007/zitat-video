"""Komposition Apollo 13, Teil 2: dieselbe Siebziger-Welt, aber kalt und dann erlöst. Gläsernes e-Moll in der eiskalten Kabine, gezupfter Bastelgroove in G-Dur, Blechakkorde beim Eintritt, fast Stille mit Herzschlag und Uhrticken im Funkloch, danach strahlendes D-Dur."""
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
def tick(a, b, g=1.0, sch=.5):
    s, k = a, 0
    while s < b - .05: rein(ger, fil(rau(.05), [1400 if k % 2 else 2000, 5200], "band") * np.exp(-zeit(.05) / .008), s, g); s += sch; k += 1
def ratsch(s, g=1.0, l=.5): q = zeit(l); rein(ger, fil(rau(l), [900, 6500], "band") * (.55 + .45 * np.sign(np.sin(TAU * (60 + 50 * q) * q))) * np.minimum(1, q / .03) * np.minimum(1, (l - q) / .03), s, g, .6)
def bastel(a, b, folge, g=.9, v=.19):
    """Gezupfter Bastelgroove mit Holzklopfen"""
    M = (0, 2, 1, 3, 2, 0, 3, 1); s, i = a, 0
    while s < b - .08:
        ba, ak = AK[folge[(i // 8) % len(folge)]]; rein(mus, zupf(ak[M[i % 8]] + 12, .5), s, g * (.9 if i % 2 == 0 else .55), .3 + .4 * (i % 2)); i % 4 == 0 and rein(mus, moog(ba, .32, 700), s, g, .5); i % 4 == 2 and schlag_holz(s, g * .5); i % 2 and besen(s, g * .4); s += v; i += 1
AK["D"] = (38, (57, 62, 66, 69)); AK["h"] = (47, (59, 62, 66, 71)); AK["A"] = (45, (57, 61, 64, 69))
auf = lambda s, N_, g=.5, l=1.6: [rein(mus, blech(n, l), s, g) for n in N_]
# Frage und Rückblick
pauke(.02, 1.3); auf(.02, (43, 50, 55, 59)); ratsch(.05, 1.6, .7); ratsch(1.7, 1.4, .8); bastel(.2, z("s02"), "GC", 1.0); decke(z("s02"), z("s03"), "ea", .8, 1.4); sog(z("s03") + .9, .5, 1.0); x_ = W_("explodiert"); rein(tro, trommel(34, 2.4, 1.3), x_, 2.0); donner(x_, 2.6, 2.6); auf(x_, (33, 45, 51), .7, 2.4)
decke(z("s04"), z("s05"), "eC", .7, 1.4); lauf(z("s05"), z("s07"), "GeCD", .85); wasser(z("s05"), 1.8, 1.0); lied(z("s05") + .1, ((71, .5), (74, .5), (79, 1.0), (78, .5), (74, .5), (76, 1.3)), .8)
# Kälte
[(schlag_holz(z("s07") + .2 + .42 * i, 1.5), rein(mus, moog(64 - 4 * i, .5, 900), z("s07") + .2 + .42 * i, .8)) for i in range(4)]; flat(z("s07"), z("s11"), (40, 47, 55), .6); wind(z("s08"), 3.4, .9); [rein(mus, glas(n, 3.4), z("s08") + d, .8) for n, d in ((83, 0), (79, 1.1), (78, 2.2), (76, 3.3))]; [rein(ger, np.sin(TAU * f * zeit(.16) * (1 + zeit(.16))) * np.exp(-zeit(.16) / .04), z("s09") + .2 + .31 * i, .5, .3 + .06 * i) for i, f in enumerate((900, 1300, 1050, 1500, 980, 1250, 1400))]; lied(z("s10"), ((67, .7), (66, .7), (64, 1.6)), .7); wasser(z("s10") + .2, .9, .9)
# Kohlendioxid
pauke(z("s11"), 1.2); flat(z("s11"), z("s13"), (40, 46, 55), .8); [rein(ger, fil(rau(1.3), [300, 1500], "band") * np.sin(np.pi * zeit(1.3) / 1.3) ** 2, z("s12") + i * 1.5, 1.4) for i in range(3)]; puls(z("s12"), z("s13"), 40, .9, .3, 41); decke(z("s13"), z("s14"), "G", .7, 1.3); puls(z("s14"), z("s15"), 40, .9, .24); schlag_holz(W_("reichen nicht"), 1.6); decke(z("s15"), z("s16"), "CD", .8, 1.5)
[(schlag_holz(z("s16") + .27 + i / 1.1, 2.0), rein(mus, moog(43, .3, 600), z("s16") + .27 + i / 1.1, .9)) for i in range(5)]; flat(z("s16"), z("s17"), (40, 47), .5)
# Basteln unter Zeitdruck
bastel(z("s17"), z("s20"), "eCGD", 1.0, .17); [schlag_holz(z("s18") + .1 + .3 * i, 1.1) for i in range(6)]; tick(z("s19"), z("s20"), 1.3, .34); decke(z("s20"), z("s21"), "e", .6); funk(z("s20") + .1, 3.2, .6); lauf(z("s21"), z("s22"), "G", .6, .18, 16, 0, False); [piep(z("s21") + .1 + .5 * i, 2525, .8, .14) for i in range(3)]
decke(z("s22"), z("s23"), "CG", .8, 1.9); lied(z("s22") + .2, ((74, .6), (76, .6), (79, 1.3), (78, .5), (74, .9)), .7); pauke(z("s23"), 1.0); flat(z("s23"), z("s24"), (43, 50, 55), .6); [stoff(W_(p) if p else z("s23"), 1.0, .5) for p in (None, "alte Socke")]; ratsch(W_("Klebeband und eine"), 1.6, .45)
bastel(z("s24"), z("s26"), "GCeD", 1.0); ratsch(z("s25"), 1.5, .5); ratsch(z("s25") + .9, 1.3, .4); pauke(z("s26"), 1.1); lauf(z("s26"), z("s28"), "GC", 1.0); lied(z("s26"), ((79, .3), (78, .3), (79, .3), (83, .9), (81, .4), (79, .4), (74, .9)), .9); rein(mus, glocke(hz(79), 2.6), z("s27"), .5)
# Eintritt
pauke(z("s28"), 1.2); decke(z("s28"), z("s29"), "eC", .8, 1.5); flat(z("s29"), z("s33"), (28, 40, 47), .9); wind(z("s29"), z("s31") - z("s29"), 1.5); puls(z("s29"), z("s33"), 40, .9, .24, 43); funk(z("s30"), 1.1, 1.2); auf(z("s31"), (40, 46, 52), .6); pauke(z("s32"), 1.8); feuer(z("s32"), 2.5, 2.4); auf(z("s32"), (28, 40, 47, 53), .8, 2.6); rein(mus, chor((59, 64, 70), 2.6), z("s32"), .5)
piep(z("s33"), 2525, .8); decke(z("s33"), z("s36"), "eCGD", .75, 2.1); piep(z("s34") - .1, 2525, .8); rein(mus, chor((55, 59, 64), 4.8), z("s34"), .45); lied(z("s34"), ((71, 1.0), (72, .8), (74, 1.6), (71, 1.2)), .8, cello); piep(z("s36") - .15, 2475, .8)
lied(z("s36"), ((67, .9), (64, 1.2)), .9, cello); flat(z("s36"), z("s37"), (40, 47), .5); q_ = zeit(.5); rein(ger, fil(rau(.5), [800, 5000], "band") * np.minimum(1, (.5 - q_) / .05), z("s37"), 1.3); rein(mus, np.sin(TAU * 440 * zeit(1.3)) * .1 * np.minimum(1, (1.3 - zeit(1.3)) / .3), z("s37") + .45, .6)
# Funkloch: fast nichts
herz(z("s38"), z("s41"), .9, 1.0); tick(z("s38"), z("s41"), 1.5, .5); flat(z("s38"), z("s41"), (28, 40), .45); funk(z("s39") + .1, .9, .9); rein(mus, glas(83, 4), z("s39") + 1.3, .6); rein(mus, glas(82, 3), z("s40"), .6); sog(z("s41"), .5, 1.5)
# Erlösung
funk(z("s41"), 1.8, 1.0); piep(z("s41"), 2525, 1.0); pauke(z("s41"), 1.4); auf(z("s41"), (38, 50, 57, 62, 66), .6, 2.6); lauf(z("s41"), z("s45"), "DGhA", 1.1, .15, 8); menge_ruf(z("s42"), 3.4, 1.5); lied(z("s41") + .3, ((74, .45), (78, .45), (81, .9), (83, .45), (81, .45), (78, .9), (81, .45), (86, 1.6)), .9); pauke(z("s43"), 1.2); rein(mus, chor((62, 66, 69, 74), 4.4, 1), z("s43"), .7); wind(z("s43"), 2.4, .7); wasser(z("s43") + .6, 3.4, 1.0); auf(z("s44"), (50, 57, 62, 66), .5)
decke(z("s45"), z("s46"), "hG", .9, 1.75); lied(z("s45") + .2, ((74, 1.0), (73, .8), (71, 1.5)), .8, cello); lauf(z("s46"), z("s47"), "GA", .6, .18, 12, 0, False); [(schlag_holz(W_(p), 2.0), pauke(W_(p), 1.0)) for p in ("erfolgreichen Fehlschlag", "Fehlschlag")]
lounge(z("s47"), z("s48"), "GeC", .7); bastel(z("s48"), z("s50"), "GD", .8); [schlag_holz(z("s48") + .5 + .5 * i, 1.0) for i in range(3)]; rein(mus, glocke(hz(86), 2.4), z("s49") + 1.1, .5)
bastel(z("s50"), z("s51"), "GC", 1.0); [ratsch(z("s50") + .5 * i + .2, 1.4, .35) for i in range(3)]; ratsch(z("s51"), 1.6, .6); lauf(z("s51"), R.ENDE + .4, "GD", 1.1, .15, 8)
E_ = R.ENDE + .45; pauke(E_, 1.3); auf(E_, (43, 50, 59, 62, 67), .5, 2.6); [rein(mus, epiano(n, 2.6), E_ + i * .08, .7) for i, n in enumerate((67, 71, 74, 79))]; piep(E_ + .9, 2475, .8)
mischen(stille=[(z("s38"), z("s41") - .4)], abstand=23)
