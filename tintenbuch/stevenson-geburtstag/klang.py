"""Komposition Stevenson: Inselwalzer in F für Ukulele (gezupft), Flageolett (Stevensons Blechflöte) und Marimba über Meeresrauschen. Die Urkunde bekommt ein gravitätisches Kanzlei-Menuett mit Cembalo-Zupfen und Stempelschlägen, der Abschied nur Männerchor, Wellen und eine einzelne Flöte."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
def floete(n, l=.5, g=1.0):
    q = zeit(l); p = np.cumsum(hz(n) * (1 + .006 * np.sin(TAU * 5.4 * q) * np.minimum(1, q / .3))) / SR; x = np.sin(TAU * p) + .22 * np.sin(2 * TAU * p) + .06 * np.sin(3 * TAU * p) + .05 * fil(rau(l), [1500, 5000], "band"); return x * np.minimum(1, np.minimum(q / .035, (l - q) / .08)).clip(0) * .34 * g
def marimba(n, g=1.0): q = zeit(.7); return (np.sin(TAU * hz(n) * q) * np.exp(-q / .2) + .35 * np.sin(TAU * hz(n) * 3.93 * q) * np.exp(-q / .05)) * np.minimum(1, q / .002) * .5 * g
uke = lambda s, ak, g=.5, auf_=False: [rein(mus, zupf(n, .55, .75) * np.exp(-zeit(.55)[:len(zupf(n, .55, .75))] / .22), s + i * .014, g, .35 + .08 * i) for i, n in enumerate(ak[::-1] if auf_ else ak)]
pauke = lambda s, g=1.0, f=46: rein(tro, trommel(f, 1.4), s, g)
flat = lambda a, b, n, g=.45, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
klingel = lambda s, n=84, g=.4: rein(mus, glocke(hz(n), 2.2), s, g)
lauf = lambda s, f, sch=.09, g=.6: [rein(mus, marimba(n), s + i * sch, g, .25 + .5 * i / len(f)) for i, n in enumerate(f)]
stempel = lambda s, g=1.0: (schlag_holz(s, 1.4 * g), pauke(s, g, 50))
AK = {"F": (65, 69, 72, 77), "B": (65, 70, 74, 77), "C": (64, 67, 72, 76), "d": (65, 69, 74, 77), "g": (62, 67, 70, 74)}; BS = {"F": 41, "B": 46, "C": 48, "d": 50, "g": 43}
FOLGE = ("F", "F", "B", "F", "d", "g", "C", "F")
MEL = (81, 0, 84, 82, 81, 79, 77, 0, 81, 84, 0, 0, 86, 0, 84, 82, 81, 79, 81, 0, 77, 0, 0, 0, 74, 77, 81, 79, 0, 77, 74, 77, 79, 76, 0, 79, 82, 81, 79, 76, 77, 0, 81, 77, 0, 0, 0, 0)
def walzer(a, b, g=.7, ach=.2, solo="fl", tr=0, von=0):
    """Dreivierteltakt, sechs Achtel je Takt"""
    s, i = a, von
    while s < b - .1:
        k = FOLGE[(i // 6) % 8]; u = i % 6
        if u == 0: rein(mus, zupf(BS[k] + tr, 1.1, .3), s, g * 1.2, .4)
        if u in (2, 4): uke(s, [n + tr for n in AK[k]], g * .5, u == 4)
        n = MEL[i % 48]
        if n and solo in ("fl", "beide"): rein(mus, floete(n + tr, ach * (2.0 if not MEL[(i + 1) % 48] else 1.05)), s, g * .8, .6)
        if n and solo in ("ma", "beide"): rein(mus, marimba(n - 12 + tr), s, g * .8, .35)
        i += 1; s += ach
def kanzlei(a, b, g=.7, sch=.23, tr=0):
    """steifes Menuett: Cembalo und Bass"""
    M = (65, 69, 72, 77, 76, 74, 72, 70, 69, 70, 72, 67, 69, 65, 64, 65); s, i = a, 0
    while s < b - .1:
        for n in (M[i % 16], M[i % 16] + 12): rein(mus, zupf(n + tr, .7, .95), s, g * .5, .6)
        if i % 2 == 0: rein(mus, zupf((41, 45, 46, 48, 41, 43, 48, 41)[(i // 2) % 8] + tr, .8, .8), s, g * .7, .35)
        i += 1; s += sch
# Samoa, der Schriftsteller
pauke(.02, 1.0); wasser(0, 5, .7); walzer(.05, z("s03"), .8, .19); lauf(z("s02") - .05, (65, 69, 72, 77, 81, 84)); kanzlei(z("s03"), z("s05"), .8, .2); stempel(W_("Siegel") + .05, 1.1); [schlag_holz(z("s04") + .25 + i * .2, .8) for i in range(2)]
walzer(z("s05"), z("s07"), .8, .17, "ma", -3); wasser(z("s05"), 3, .9); knarz(z("s05") + .2, 1.0, .5); stempel(z("s06") + .95, .6); flat(z("s07"), z("s08"), (41, 47, 53), .6); donner(z("s07"), .9, 2.4); [rein(mus, marimba(n), z("s07") + .1 + i * .28, .7) for i, n in enumerate((65, 64, 62, 61, 59, 58, 57))]
walzer(z("s08"), z("s10"), .8, .21); wasser(z("s08"), 5, .8); stempel(z("s09") + .65, .5); flat(z("s10"), z("s11"), (38, 45, 53), .6); regen(z("s10"), z("s11") - z("s10"), .9); [rein(ger, fil(rau(.16), [350, 1500], "band") * np.sin(np.pi * zeit(.16) / .16), z("s10") + .3 + i * .3, 1.0) for i in range(2)]
walzer(z("s11"), z("s13"), .8, .22, "fl", 0, 24); wasser(z("s11"), 4, .9); lauf(z("s12") + .8, (72, 77, 81, 84), .07); walzer(z("s13"), z("s14"), .6, .2, "ma", -3)
# Annies Kummer
flat(z("s14"), z("s16"), (38, 45, 53, 57), .5); [rein(mus, floete(n, l), z("s14") + s, .8) for s, n, l in ((.1, 74, .7), (.8, 77, .5), (1.3, 76, .5), (1.8, 74, .9))]; [klingel(z("s15") + .1 + i * .3, n, .45) for i, n in enumerate((81, 81, 84, 77, 79, 81))]; walzer(z("s16"), z("s17"), 1.0, .15, "beide", 5); menge_ruf(z("s16") + .2, 2.2, .35); flat(z("s17"), z("s18"), (38, 45, 53), .5); klingel(z("s17") + .55, 74, .7); rein(mus, floete(69, 1.0), z("s17") + .7, .6)
# Der Anwalt
[stempel(z("s18") + s, .9) for s in (.05, .55)]; kanzlei(z("s18") + .6, z("s20"), .7, .24, -3); kanzlei(z("s20"), z("s22"), .8, .21); kette(z("s20") + .1, .4); [stoff(z("s21") + .4 + i * .5, .5, .3) for i in range(7)]; kanzlei(z("s22"), z("s24"), .8, .22, 2); stempel(z("s22") + .1, .5)
flat(z("s24"), z("s26"), (41, 48, 57), .4); [rein(mus, zupf(n, .8, .9), z("s24") + .2 + i * .5, .6) for i, n in enumerate((65, 69, 72, 70, 69, 67))]; lauf(z("s25") + .1, (84, 81, 77, 76), .1); walzer(z("s26"), z("s27"), .6, .2, "ma"); stoff(z("s26") + .3, .9, .6)
lauf(z("s27"), (60, 64, 67, 72, 76, 79, 84), .06, .8); walzer(z("s27") + .4, z("s28"), .7, .18, "beide", 2); feuer(z("s27"), 1.8, .5)
# Das Geschenk und die Gebrauchsanweisung
pauke(z("s28"), 1.1); walzer(z("s28"), z("s29"), 1.0, .16, "beide", 0); [rein(mus, blech(n, .9), z("s29") + .1 + i * .3, .5) for i, n in enumerate((53, 57, 60, 65))]; kanzlei(z("s29") + 1.2, z("s31"), .7, .2)
walzer(z("s31"), z("s35"), .75, .18, "beide", 0); [stempel(z("s33") + .12 + i * .11, .4) for i in range(6)]; [klingel(z("s31") + .2 + i * .4, n, .3) for i, n in enumerate((89, 93, 96))]; lauf(z("s34") + .1, (77, 81, 84, 89), .09)
# Bedingungen
flat(z("s35"), z("s36"), (41, 47, 53), .5); [stempel(z("s35") + .35 + i * .25, .7) for i in range(3)]; walzer(z("s36"), z("s37"), .7, .2, "fl"); stempel(W_("Louisa") + .1, .6); walzer(z("s37"), z("s39"), .6, .22, "ma", -3); [stoff(z("s37") + .3 + i * .6, .4, .3) for i in range(3)]
flat(z("s39"), z("s41"), (38, 44, 50), .6); [rein(tro, trommel(70, .3, .6), z("s40") + i * .09, .16 + .015 * i) for i in range(int((z("s41") - z("s40")) / .09))]; kanzlei(z("s41"), z("s42"), .8, .21); [stempel(z("s41") + .6, .8)]
P_ = z("s42"); pauke(P_, 1.3); [(rein(mus, blech(n, .7), P_ + i * .34, .6), rein(tro, trommel(80, .3, 1.0), P_ + i * .34, .5)) for i, n in enumerate((65, 65, 69, 72, 72, 69, 65, 60, 65)) if P_ + i * .34 < z("s43") - .2]
[rein(mus, fil(blech(n, .6), 900, "low"), z("s43") + .15 + i * .32, .8) for i, n in enumerate((57, 56, 55, 54))]; walzer(z("s44"), z("s46"), .9, .18, "beide"); walzer(z("s46"), z("s47"), .75, .21, "fl", 0, 24); wasser(z("s46"), 5, .8); rein(mus, fil(blech(41, 1.6), 500, "low"), z("s46") + .3, .7); kanzlei(z("s47"), z("s48") - .4, .7, .22); [stempel(z("s47") + s, .8) for s in (.1, 1.05, 2.1)]
# Abschied: Chor, Wellen, Flöte
wasser(z("s48"), z("s51") - z("s48"), 1.0); wind(z("s48"), 5, .3); A, B, C_, D_ = z("s48"), z("s49"), z("s50"), z("s51")
rein(mus, chor((53, 57, 60), B - A + .8, 1), A, .55); rein(mus, chor((50, 58, 62, 65), C_ - B + .8, 1), B, .75); rein(mus, chor((53, 60, 65, 69), D_ - C_ + .4, 1), C_, .75); [rein(mus, floete(n, l), A + s, .75) for s, n, l in ((.4, 81, 1.0), (1.4, 79, .5), (1.9, 77, 1.2), (3.2, 74, .8), (4.0, 77, 1.2))]; [rein(mus, floete(n, l), C_ + s, .6) for s, n, l in ((.3, 77, .8), (1.1, 81, .8), (1.9, 84, 1.0))]; [pauke(B + i * .92, .6, 40) for i in range(int((C_ - B) / .92))]
# Weitergabe und Schluss
pauke(D_, 1.0); lauf(D_, (65, 69, 72, 77, 81, 84, 89), .07, .7); walzer(D_ + .1, z("s54"), .9, .185, "beide"); [klingel(z(s) + .7, n, .4) for s, n in (("s52", 84), ("s53", 89))]
flat(z("s54"), z("s55"), (41, 48, 57), .4); [klingel(z("s54") + .1 + i * .33, n, .45) for i, n in enumerate((81, 81, 81, 84, 77, 79, 81))]; walzer(z("s55"), R.ENDE + .4, .9, .185, "beide"); lauf(z("s55") + .3, (77, 81, 84), .07)
E_ = R.ENDE + .5; uke(E_, AK["F"], .9); lauf(E_, (65, 69, 72, 77, 81, 84, 89), .08, .7); wasser(E_ - 1, 3.8, .8); uke(E_ + 1.2, AK["F"], .7); rein(mus, floete(89, 1.0), E_ + 1.2, .5); pauke(E_ + 1.2, .7)
mischen(stille=[(z("s48") - .4, z("s48"))], abstand=23)
