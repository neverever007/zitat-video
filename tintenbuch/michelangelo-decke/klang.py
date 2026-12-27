"""Komposition Michelangelo: hüpfender Renaissancetanz in D (dorisch) mit Blockflöte, näselndem Krummhorn und Rahmentrommel. Das Krummhorn ist der schimpfende Maler, tiefes Blech der Papst, Chor und Glocken gehören der fertigen Decke."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
def floete(n, l=.3, g=1.0):   # Blockflöte: fast reiner Ton mit Anblasgeräusch
    q = zeit(l); v = 1 + .004 * np.sin(TAU * 5.4 * q) * np.minimum(1, q / .25); p = TAU * np.cumsum(hz(n) * v) / SR
    return (np.sin(p) + .16 * np.sin(2 * p) + .10 * np.sin(3 * p) + .10 * fil(rau(l), [hz(n) * .9, min(9000, hz(n) * 2.2)], "band") * np.exp(-q / .06)) * np.minimum(1, np.minimum(q / .02, (l - q) / .05)).clip(0) * .5 * g
def krumm(n, l=.4, g=1.0, zu=0.0):   # Krummhorn: näselnd, zu = Ton rutscht um so viele Halbtöne ab
    q = zeit(l); p = np.cumsum(hz(n + zu * (q / l) ** 2)) / SR; x = np.sign(np.sin(TAU * p) + .25) * .6 + .4 * (2 * (p % 1) - 1); return fil(x, [180, 2300], "band") * np.minimum(1, np.minimum(q / .02, (l - q) / .05)).clip(0) * .42 * g
def rahmen(s, g=1.0, hell=False): q = zeit(.35); rein(tro, (np.sin(TAU * np.cumsum(92 + 40 * np.exp(-q / .02)) / SR) * np.exp(-q / .09) * (0 if hell else 1) + (.35 if hell else .2) * fil(rau(.35), [1800, 7000], "band") * np.exp(-q / .04)), s, g, .42 if hell else .55)
MEL = ((74, 2), (77, 1), (76, 2), (74, 1), (72, 2), (74, 1), (69, 3), (77, 2), (79, 1), (81, 2), (79, 1), (77, 2), (76, 1), (74, 3), (72, 2), (76, 1), (79, 2), (76, 1), (74, 2), (72, 1), (69, 3), (70, 2), (72, 1), (74, 1), (76, 1), (73, 1), (74, 3))
BASS = (38, 45, 36, 43, 38, 45, 45, 38)
def tanz(a, b, g=.7, sch=.185, solo="fl", tr=0, trom=True, von=0):
    s = a; i = 0
    while s < b - .1:
        n = BASS[(i // 6) % 8] + tr
        if i % 6 == 0: rein(mus, zupf(n + 12, 1.3, .35), s, g * 1.1, .4)
        if i % 6 == 3: [rein(mus, zupf(n + 12 + d, 1.0, .5), s, g * .55, .62) for d in (7, 12)]
        if trom and i % 6 in (0, 3, 5): rahmen(s, g * (.9 if i % 6 == 0 else .5), i % 6 == 5)
        i += 1; s += sch
    s, k = a, von
    while solo and s < b - .15:
        n, l = MEL[k % len(MEL)]; d = min(l * sch * .92, b - s); rein(mus, floete(n + tr, d) if solo == "fl" else krumm(n - 12 + tr, d), s, g * (.6 if solo == "fl" else .5), .35 if solo == "fl" else .65); s += l * sch; k += 1
def linie(s, folge, sch=.24, g=.6, art=krumm, p=.6): [rein(mus, art(n, sch * .9), s + i * sch, g, p) for i, n in enumerate(folge) if n]
flat = lambda a, b, n, g=.45, h=400: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
harfe = lambda s, f, sch=.08, g=.5: [rein(mus, zupf(n, 2.4, .7), s + i * sch, g, .3 + .4 * i / len(f)) for i, n in enumerate(f)]
pauke = lambda s, g=1.0, f=42: rein(tro, trommel(f, 1.6), s, g)
meissel = lambda s, g=1.0: rein(ger, sum(np.sin(TAU * f * zeit(.3)) * np.exp(-zeit(.3) / d) for f, d in ((2900, .05), (4300, .03), (1450, .04))) * .3, s, g, .6)
papst_ = lambda s, g=.8: [rein(mus, blech(n, 1.5), s + d, g) for n, d in ((38, 0), (33, .42), (38, .84))]
# Die Hände, der Unwillige, der Bildhauer
rein(mus, chor((62, 69, 74, 78), 2.6, 1), 0, 1.0); pauke(.02, 1.0, 40); harfe(.1, (62, 69, 74, 78, 81, 86), .12, .6); flat(0, z("s02"), (38, 50, 57), .5)
linie(z("s02") + .05, (62, None, 61, 60, None, 57), .28, .8); [pauke(z("s02") + d, .8, 48) for d in (0, .84, 1.68)]; rein(mus, krumm(50, 1.2, 1, -3), z("s02") + 1.9, .7)
tanz(z("s03"), z("s05"), .75); [meissel(z("s03") + .35 + i * 1.21, .9) for i in range(4)]; [meissel(z("s55") + .3 + i * 1.05, 1.0) for i in range(2)]
papst_(z("s05"), .8); flat(z("s05"), z("s06"), (38, 45, 53), .5); stoff(z("s05"), .7, .7); harfe(z("s06") + .1, (62, 65, 69, 74, 77, 81, 86), .16, .55); rein(mus, chor((50, 57, 62, 65), 3.6), z("s06"), .7)
linie(z("s07"), (65, 64, 65, 64, 65, 64), .16, .7); tanz(z("s08"), z("s09"), .7, .17, "fl", 5); papst_(z("s09"), 1.0); pauke(z("s09"), 1.4, 36)
# Gerüst, Legende, Missgeschicke
tanz(z("s10"), z("s12"), .8, .185, "kr"); [schlag_holz(z("s10") + .2 + i * .74, .7) for i in range(4)]; tanz(z("s12"), W_("Legende"), .45, .25, "fl", -2, False); V = W_("Legende"); schlag_holz(V, 1.6); pauke(V, 1.4, 38)
linie(z("s13") + .3, (57, 58, 59, 60, 61, 62, 63, 64), .2, .6); knarz(z("s13") + .4, 1.4, .8)
q_ = zeit(.8); rein(ger, np.sin(TAU * np.cumsum(1500 - 1100 * q_ / .8) / SR) * .25 * np.minimum(1, (.8 - q_) / .1), z("s14") + .15, .8); platsch(z("s14") + 1.0, 1.4); pauke(z("s14") + 1.0, 1.2)
[rein(ger, np.sin(TAU * np.cumsum(700 + 900 * zeit(.09) / .09) / SR) * np.exp(-zeit(.09) / .03) * .4, z("s15") + .1 + i * .31, .8, .3 + .1 * (i % 5)) for i in range(6)]; linie(z("s15"), (62, None, 60, None, 58, None, 57), .27, .5, floete, .4)
flat(z("s16"), z("s17"), (38, 44, 50), .7); [rein(mus, krumm(44 + i, .5, .8, 1), z("s16") + i * .52, .6) for i in range(5)]; rein(mus, krumm(57, 1.5, 1, -7), z("s17") + .05, .9); tanz(z("s18"), z("s19"), .75, .18, "fl", 0, True, 8); [stoff(z("s18") + .2 + i * .6, .6, .4) for i in range(6)]
# Das Gedicht: das Krummhorn schimpft
tanz(z("s19"), z("s20"), .6, .2, None); linie(z("s19") + .1, (50, 53, 57, None, 56, 57, 50), .3, .7); tanz(z("s20"), z("s22"), .65, .19, "kr", 0, True, 4)
for a, b, n in (("s22", "s23", 57), ("s23", "s24", 60), ("s24", "s25", 55)): tanz(z(a), z(b), .6, .2, None, trom=False); linie(z(a) + .1, (n, n, n + 1, n, None, n - 4, None, n - 2, n - 5), .24, .8)
rein(mus, krumm(45, .9, 1, 5), W_("ein Kropf") - .1, .9); rein(ger, np.sin(TAU * np.cumsum(620 + 260 * np.sin(np.pi * zeit(.7) / .7)) / SR) * np.sin(np.pi * zeit(.7) / .7) * .22, z("s23") + .6, .9)      # Katze
linie(z("s25"), (62, 61, 60, 59, 58, 57), .3, .6); pauke(z("s25"), .8)
flat(z("s26"), z("s28"), (38, 45, 53, 57), .5); [rein(mus, klavier(n, 1.6), z("s26") + .1 + i * .42, .45, .3 + .4 * (i % 2)) for i, n in enumerate((81, 77, 74, 81, 76, 72))]; [rein(ger, np.sin(TAU * np.cumsum(600 + 1100 * zeit(.1) / .1) / SR) * np.exp(-zeit(.1) / .035) * .5, z("s26") + .5 + i * .5, 1.0) for i in range(4)]
pauke(z("s27"), 1.2); harfe(z("s27"), (62, 66, 69, 74, 78, 81, 86, 90), .11, .6); rein(mus, chor((62, 66, 69, 74), 3.2, 1), z("s27"), .7)
tanz(z("s28"), z("s29"), .6, .19, "fl", 0, False); rein(mus, krumm(50, 1.5, 1, 7), z("s29") + .05, .8); knarz(z("s29") + .1, 1.3, .7); tanz(z("s30"), z("s31"), .8, .175, "fl", 5, True, 4); schlag_holz(z("s30") + .35, 1.2)
flat(z("s31"), z("s33"), (38, 45, 53), .6); [rein(mus, floete(n, .75), z("s31") + .1 + i * .62, .55) for i, n in enumerate((74, 72, 69, 70, 69, 65, 62))]
pauke(z("s33"), 1.5, 36); rein(mus, orgel((38, 50, 57, 62, 66, 69), z("s34") - z("s33")), z("s33"), .9); rein(mus, chor((62, 66, 69, 74), z("s34") - z("s33"), 1), z("s33"), 1.0); harfe(z("s33") + .1, (62, 66, 69, 74, 78, 81), .1, .5)
# Der ungeduldige Papst
papst_(z("s34"), .7); [schlag_holz(z("s34") + .26 + i * .524, 1.1) for i in range(5)]; rein(mus, blech(45, .9), z("s35"), .9); rein(mus, blech(50, .9), z("s35") + .5, .9)
linie(z("s36") + .1, (57, None, 53, None, 50, None, None, 50, 49, 50), .28, .8); tanz(z("s37"), z("s38"), .5, .2, "fl", 0, False, 8); pauke(z("s38"), 1.6, 34); donner(z("s38"), .8, 1.8); rein(mus, blech(39, 1.8), z("s38"), 1.0)
rein(mus, floete(93, 1.6) * 0, z("s39"), 0); q_ = zeit(1.7); rein(mus, np.sin(TAU * np.cumsum(1300 * np.exp(-q_ * .9)) / SR) * np.minimum(1, (1.7 - q_) / .2) * .4, z("s39"), .8)
# Fertig
rein(mus, orgel((38, 50, 57, 62, 65, 69), 2.2), z("s40"), .8); rein(mus, orgel((36, 48, 55, 60, 64, 67), 2.0), z("s40") + 2.0, .8); [rein(mus, glocke(f, 4), z("s40") + .3 + i * .7, .5) for i, f in enumerate((587, 440, 523, 587, 698))]; rein(mus, chor((62, 65, 69, 74), 4.2, 1), z("s40"), .9)
tanz(z("s41"), z("s42"), .9, .165, "fl"); papst_(z("s42"), .6); flat(z("s43"), z("s44"), (38, 44, 53), .45); [rein(mus, glocke(hz(n), 1.6), z("s43") + .2 + i * .5, .35) for i, n in enumerate((86, 81, 77, 74))]
[schlag_holz(z("s44") + .35 + i * .45, 1.3) for i in range(4)]; linie(z("s44"), (50, 50, 53, 53, 55, 55, 57, 57, 58, 58, 59, 59), .29, .6); rein(mus, krumm(50, .5), z("s45") + .1, .9); rein(mus, krumm(45, .8), z("s45") + .75, .9); pauke(z("s45") + .75, 1.1)
linie(z("s46"), (62, 65, 69, 74), .2, .6, floete, .4); flat(z("s47"), z("s49"), (38, 45, 53, 60), .5); [harfe(z("s47") + i * 1.75, f, .2, .42) for i, f in enumerate(((50, 57, 62, 65), (48, 55, 60, 64), (46, 53, 58, 62), (45, 52, 57, 61)))]; [rein(mus, floete(n, .8), z("s47") + .2 + i * .85, .35) for i, n in enumerate((74, 77, 76, 72, 74, 70, 69, 73))]
rein(mus, orgel((38, 50, 57, 62, 66, 69), z("s50") - z("s49") + .2), z("s49"), .8); rein(mus, chor((62, 66, 69, 74), z("s50") - z("s49") + .3), z("s49"), .7)
# Heute
tanz(z("s50"), z("s51"), .75, .18, "fl"); menge_ruf(z("s50") + .2, 4.0, .4); linie(z("s51"), (57, None, 56, None, 55, None, 54, None, 53, 50), .3, .8); knarz(z("s51") + .3, .6, .9); tanz(z("s52"), z("s53"), .6, .19, "kr", 0, True, 8)
tanz(z("s53"), z("s54"), .75, .18, "kr"); E_ = z("s54"); rein(mus, orgel((38, 50, 57, 62, 66, 69), T - E_ - .3), E_, .6); rein(mus, chor((62, 66, 69, 74, 78), T - E_ - .2, 1), E_, .9); harfe(E_ + .1, (62, 66, 69, 74, 78, 81, 86), .13, .55); [rein(mus, floete(n, .5), E_ + 1.6 + i * .34, .6) for i, n in enumerate((74, 78, 81, 86))]; pauke(T - 1.7, 1.2, 38)
mischen(stille=[(z("s12") + .0, z("s12") + .2)], abstand=23)
