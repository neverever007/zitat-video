"""Komposition Mona-Lisa-Raub, Teil 1: Musette-Walzer mit Akkordeon und Kontrabass, schleichendes Pizzicato für den Dieb, Klarinette für die Ermittler; g-Moll, am Ende offen."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
pauke = lambda s, g=1.0, f=42: rein(tro, trommel(f, 1.6), s, g)
flat = lambda a, b, n, g=.4, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def akk(n, l):
    """Akkordeonzunge: zwei leicht verstimmte Stimmen, dazu die Oktave"""
    q = zeit(l); x = sum(g * (2 * ((hz(n + d) * q + p) % 1) - 1) for d, g, p in ((-.07, 1, .1), (.08, 1, .6), (12.02, .35, .3))); return fil(x, [220, 3400], "band") * np.minimum(1, np.minimum(q / .03, (l - q) / .06)).clip(0) * (.86 + .14 * np.sin(TAU * 5.8 * q)) * .26
def klar(n, l):
    """Klarinette: ungerade Teiltöne"""
    q = zeit(l); p = TAU * np.cumsum(hz(n) * (1 + .004 * np.sin(TAU * 5 * q) * np.minimum(1, q / .4))) / SR; return sum(a * np.sin(k * p) for k, a in ((1, 1), (3, .42), (5, .2), (7, .1))) * np.minimum(1, np.minimum(q / .035, (l - q) / .07)).clip(0) * .34
def lied(s, noten, sch, art=akk, g=.7, p=.58):
    """[Note oder (Note, Schläge)], 0 = Pause"""
    for n in noten:
        n, d = n if isinstance(n, tuple) else (n, 1)
        if n: rein(mus, art(n, d * sch * .96) if art in (akk, klar) else art(n, 1.4), s, g, p)
        s += d * sch
def walzer(a, b, akkorde, sch=.27, g=.8):
    """Bass auf eins, Akkordeon auf zwei und drei"""
    s, i = a, 0
    while s < b - .1:
        k = akkorde[(i // 3) % len(akkorde)]
        if i % 3 == 0: rein(mus, zupf(k[0] + (7 if (i // 3) % 2 else 0), 1.1, .3), s, g * 1.25, .45); rein(tro, trommel(56, .4, .2), s, g * .22)
        else: [rein(mus, akk(n, .13), s, g * .34, .36) for n in k[1:]]; rein(tro, fil(rau(.1), 5200, "high") * np.exp(-zeit(.1) / .02), s, g * .3, .62)
        s += sch; i += 1
def schleich(a, b, n=43, sch=.3, g=.8, folge=(0, 0, 3, 0, 6, 0, 7, 6)):
    """Pizzicato auf Zehenspitzen"""
    for i in range(int((b - a) / sch)): rein(mus, zupf(n + folge[i % len(folge)], .8, .35), a + i * sch, g * (1.1 if i % 4 == 0 else .75), .4 + .2 * (i % 2)); i % 4 == 2 and rein(mus, zupf(n + 24 + folge[i % len(folge)], .5, .6), a + i * sch, g * .4, .66)
def klick(s, g=1.0): rein(ger, fil(rau(.06), 2200, "high") * np.exp(-zeit(.06) / .008), s, g)
def blitz(s, g=1.0): klick(s, g); rein(ger, fil(rau(.7), [700, 7000], "band") * np.exp(-zeit(.7) / .12), s + .04, g * .8)
Gm, Cm, D7, Es, B, F = (31, 58, 62, 67), (36, 60, 63, 67), (38, 60, 66, 69), (39, 58, 63, 67), (34, 58, 62, 65), (29, 57, 60, 65)
THEMA = (74, 73, 74, (79, 2), 77, 75, 74, 72, (70, 2), 0, 72, 71, 72, (75, 2), 74, 72, 70, 69, (67, 3))
# Vor der Wand
pauke(.02, 1.1); schleich(.05, z("s03") - .05, 43, .28); knarz(.4, 1.0, .5); [rein(ger, fil(rau(1.1), [180, 700], "band") * np.sin(np.pi * zeit(1.1) / 1.1) ** 2, z("s02") + .1 + i * 1.4, .7) for i in range(2)]
walzer(z("s03"), z("s05"), (Gm, Cm, D7, Gm)); lied(z("s03"), THEMA, .27, akk, .75); lied(z("s05"), (55, 58, 62, (61, 2), 62, (55, 2), 0, 54, 55), .3, klar, .6); schleich(z("s05"), z("s06"), 43, .3, .6); schlag_holz(z("s06") + .28, 1.8); kette(z("s06") + .1, 1.4); rein(mus, blech(43, 2), z("s06"), .4)
rein(mus, glocke(hz(55), 5), z("s07"), .7); rein(mus, orgel((43, 50, 58, 62), z("s09") - z("s07")), z("s07"), .45); schritte(z("s08") + .1, 8, .8, .28); lied(z("s08") + .2, (67, 70, 74, 79, 78, 79, 82), .22, zupf, .6)
# Béroud und der Wärter
walzer(z("s09"), z("s11"), (B, F, Gm, Es, F, B), .28); lied(z("s09"), (70, 74, 77, (82, 2), 81, 79, 77, 74, (77, 3), 75, 74, 72, (74, 2), 70, (72, 3), 0, 70, 74, 77, (82, 2), 81), .28, akk, .7)
pauke(z("s11"), 1.3, 36); [rein(mus, zupf(n, 1.6, .7), z("s11") + .9 + i * .3, .9) for i, n in enumerate((67, 66, 63, 54))]; flat(z("s11"), z("s12"), (31, 38, 46, 49), .5)
schleich(z("s12"), z("s14"), 46, .32, .7, (0, 4, 7, 4, 2, 5, 9, 5)); lied(z("s12"), (62, 65, (70, 2), 69, 67, (65, 2), 0, 63, 67, (70, 2), 68, 67, (65, 2)), .32, klar, .6)
walzer(z("s14"), z("s16"), (Es, B, F, B), .27); [blitz(z("s14") + .4 + i * 1.1, .9) for i in range(2)]; lied(z("s15"), (74, 75, 74, 72, 70, 0, 77, 77, 82), .24, klar, .6)
walzer(z("s16"), z("s18"), (B, Es, F, B), .34, .6); lied(z("s16"), ((77, 2), 74, (79, 2), 77, (75, 2), 72, (74, 3)), .34, akk, .6); blitz(z("s17") + .8, 1.0)
# Niemand hat es
[klick(z("s18") + i * .25, .8) for i in range(10)]; rein(mus, glocke(hz(67), 4), z("s18") + 2.0, .5); schleich(z("s18"), z("s19"), 43, .25, .7); [schlag_holz(z("s19") + i * .35, 1.5) for i in range(4)]; lied(z("s19"), (67, 68, 69, 70, 71, 72), .22, klar, .55); lied(z("s20"), ((70, 1), (69, 1), (68, 1), (67, 3)), .4, akk, .7); pauke(z("s20"), 1.0, 40)
flat(z("s21"), z("s23"), (31, 38, 46, 50), .5); lied(z("s21"), (74, 70, 67, 62, 79, 74, 70, 67, 75, 72, 67, 63), .3, zupf, .6); knarz(z("s22") + .1, 1.4, .7); schleich(z("s23"), z("s24"), 43, .26, 1.0); schritte(z("s23"), 6, .7, .5)
# Die Welt sucht
schlag_holz(z("s24") + .05, 2.0); [klick(z("s24") + .3 + i * .22, 1.4) for i in range(7)]; walzer(z("s25"), z("s28"), (Gm, D7, Gm, Cm), .24, .9); lied(z("s25"), THEMA + (74, 78, 81, 79), .24, akk, .75); stoff(z("s26") + .1, 1.0); [stoff(z("s27") + i * .4, .5, .4) for i in range(3)]
tuer(z("s28") + .3, .8); flat(z("s28"), z("s29"), (34, 41, 50, 53), .5); lied(z("s28") + .6, (70, 74, 77, 82, 81, 77), .4, akk, .55); walzer(z("s29"), z("s31"), (B, F, Gm, Es), .3); menge_ruf(z("s29"), z("s31") - z("s29"), .35); lied(z("s29"), (82, 81, 79, 77, 75, 74, (72, 2), 70, 74, 72, 70, (69, 3)), .3, akk, .6); lied(z("s31"), ((55, 2), (54, 2), (58, 2), (57, 3)), .36, klar, .6); schleich(z("s31") + .1, z("s32"), 31, .18, .4)
# Heiße Spur
feuer(z("s32"), z("s33") - z("s32"), 1.0); schleich(z("s32"), z("s33"), 43, .2, .9); pauke(z("s33"), 1.3, 38); kette(z("s33") + .1, 1.4); rein(mus, blech(43, 2.4), z("s33"), .45); schleich(z("s34"), z("s36"), 48, .28, .8); lied(z("s34"), (60, 63, 67, (66, 2), 67, 63, 60, (59, 2), 0, 60, 63, 67, (72, 3)), .28, klar, .6); stein(z("s35") + .7, 1.0, .7)
lied(z("s36"), (67, 0, 68, 0, 69, 0, 70, 71, 72, 73), .34, zupf, .7); flat(z("s36"), z("s37"), (38, 45, 54, 60), .45); pauke(z("s37"), 1.3, 40); walzer(z("s37"), z("s38"), (Gm, Es), .27); lied(z("s37"), (74, 79, 82, (86, 2), 84, 82, 79), .27, akk, .8)
[klick(z("s38") + i * .5, .8) for i in range(5)]; herz(z("s38"), z("s39"), .7, .7); lied(z("s38"), ((58, 2), (57, 2), (56, 2)), .36, klar, .6); walzer(z("s39"), z("s41"), (Es, B, F, B), .27); lied(z("s39"), (75, 74, 72, (70, 2), 74, 77, 75, 74, (72, 3), 74, 75, 77, (82, 3)), .27, akk, .7); kette(z("s40") + .5, 1.3)
# Der Daumen
pauke(z("s41"), 1.4, 36); flat(z("s41"), z("s43"), (31, 38, 46, 49), .5); schleich(z("s41") + .4, z("s43"), 43, .3, .9); rein(mus, glas(74, 3), z("s42"), .5); rein(mus, glas(79, 3), z("s42") + .9, .4); walzer(z("s43"), z("s45"), (Cm, D7, Gm, D7), .28, .8); lied(z("s43"), (72, 75, 79, 78, 75, 72, 74, 70, 67, (66, 3), 67, 70, 74, 73, 74, 70, (69, 3)), .28, klar, .6); schlag_holz(z("s43") + .75, 1.6)
# In seiner Wohnung
[rein(tro, trommel(70, .2, .8), z("s45") + i * .075, .12 + .012 * i, .5) for i in range(int((z("s46") - z("s45")) / .075))]; sog(z("s46"), .3, 1.0); [schlag_holz(z("s46") + d, 1.5) for d in (.0, .22, .44)]; schleich(z("s46"), z("s49"), 43, .24, .9); lied(z("s46") + .7, (67, 70, 74, 73, 0, 67, 70, 75, 74, 0), .24, klar, .55); stoff(z("s47") + .3, .6); knarz(z("s48"), 1.0, .6); schritte(z("s49"), 5, .9, .42); tuer(z("s49") - .2, .6)
rein(mus, chor((43, 50, 58, 62), z("s51") - z("s50") + .5), z("s50"), .7); lied(z("s50"), ((74, 2), 70, (67, 2), 70, (74, 2), 73, (74, 3)), .33, akk, .5); lied(z("s50") + .2, (79, 82, 86, 91), .5, zupf, .5); feuer(z("s50"), 3.6, .3)
# Wer war das?
pauke(z("s51"), 1.3, 38); rein(mus, blech(38, 1.8), z("s51"), .4); [klick(z("s52") + .3 + i * .4, 1.2) for i in range(3)]; walzer(z("s52"), z("s55"), (Gm, Cm, D7, Gm), .27, .9); lied(z("s52"), THEMA, .27, akk, .75); schlag_holz(z("s53") + .35, 1.3); schleich(z("s55"), R.ENDE, 43, .27, .9); lied(z("s55"), (74, 73, 74, (79, 2), 77, 75, 74), .27, akk, .6)
walzer(R.ENDE + .05, R.ENDE + 1.6, (Gm, D7), .26, 1.0); lied(R.ENDE + .05, (79, 78, 79, 82, 81, 79), .26, akk, .9); [rein(mus, akk(n, 1.3), R.ENDE + 1.62, .5) for n in (50, 60, 66, 69, 78)]; rein(mus, zupf(38, 1.8, .4), R.ENDE + 1.62, 1.2); pauke(R.ENDE + 1.62, .9, 44)
mischen(stille=[(W_("Die Mona Lisa war die ganze") - .5, W_("Die Mona Lisa war die ganze") + .1)], abstand=23)
