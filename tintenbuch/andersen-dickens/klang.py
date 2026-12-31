"""Komposition Andersen bei Dickens: tapsige Polka in G für Fagott, Pizzicato und Klarinette. Jeder Fehler bekommt denselben steifen Tusch, jedes Mal einen halben Ton höher. Klarinettenklage auf dem Rasen, tickende Standuhr für die fünf Wochen, Spieluhr zum Schluss."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
huel = lambda q, l, a=.03, b=.08: np.minimum(1, np.minimum(q / a, (l - q) / b)).clip(0)
def klar(n, l=.5, g=1.0): q = zeit(l); p = np.cumsum(hz(n) * (1 + .005 * np.sin(TAU * 5.1 * q) * np.minimum(1, q / .4))) / SR; return sum(a * np.sin(TAU * k * p) for k, a in ((1, 1), (2, .06), (3, .42), (5, .2), (7, .08))) * huel(q, l) * .3 * g      # Klarinette: ungerade Teiltöne
def fag(n, l=.3, g=1.0): q = zeit(l); x = saege(hz(n), len(q), 2, .02); return (fil(x, [90, 700], "band") + .5 * fil(x, [420, 620], "band")) * huel(q, l, .02, .06) * .75 * g      # Fagott
def spieluhr(n, l=1.4): q = zeit(l); return (np.sin(TAU * hz(n) * q) + .4 * np.sin(TAU * hz(n) * 3.01 * q) * np.exp(-q / .12)) * np.exp(-q / .4) * np.minimum(1, q / .002) * .4
pauke = lambda s, g=1.0, f=48: rein(tro, trommel(f, 1.3), s, g)
flat = lambda a, b, n, g=.45, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
lauf = lambda s, f, sch=.08, g=.6, w=klar: [rein(mus, w(n, .16) if w is not spieluhr else w(n), s + i * sch, g, .3 + .4 * i / len(f)) for i, n in enumerate(f)]
AK = {"G": (43, (59, 62, 67)), "D": (38, (57, 60, 66)), "C": (48, (60, 64, 67)), "e": (40, (59, 64, 67)), "A": (45, (61, 64, 67)), "g": (43, (58, 62, 67)), "c": (48, (60, 63, 67))}
FOLGE = "GGDDDDGGCCGGADGG"
MEL = (79, 0, 78, 79, 83, 0, 79, 0, 81, 0, 80, 81, 84, 0, 81, 0, 78, 81, 84, 81, 78, 0, 74, 0, 79, 83, 86, 83, 79, 0, 0, 0, 84, 0, 83, 84, 88, 0, 84, 0, 83, 0, 82, 83, 86, 0, 83, 0, 81, 79, 78, 76, 74, 76, 78, 81, 79, 0, 74, 0, 67, 0, 0, 0)
def polka(a, b, g=.7, ach=.17, tr=0, solo=klar, von=0):
    """Vier Achtel je Takt: Fagott auf die Eins, Pizzicato nachschlagend"""
    s, i = a, von
    while s < b - .1:
        ba, ak = AK[FOLGE[(i // 4) % 16]]; u = i % 4
        if u % 2 == 0: rein(mus, fag(ba + tr + (0 if u == 0 or i % 8 < 4 else 7), ach * 1.1), s, g, .4)
        else: [rein(mus, zupf(n + tr, .4, .6) * np.exp(-zeit(.4)[:len(zupf(n + tr, .4, .6))] / .12), s, g * .5, .6) for n in ak]
        n = MEL[i % 64]
        if n and solo: rein(mus, solo(n + tr, ach * (1.8 if not MEL[(i + 1) % 64] else .92)) if solo is not spieluhr else solo(n + tr), s, g * .7, .6)
        i += 1; s += ach
def tusch(s, tr=0):
    """Fehler Nummer …"""
    pauke(s, 1.2); [(rein(mus, blech(n + tr, .7), s + d, .8), rein(mus, fag(n - 24 + tr, .3), s + d, .8)) for d, n in ((0, 62), (.2, 62), (.4, 67))]; rein(mus, klar(79 + tr, .7), s + .4, .6)
def tick(a, b, sch=.5, g=.8): [rein(ger, fil(rau(.05), [1400, 5200] if k % 2 else [900, 3400], "band") * np.exp(-zeit(.05) / .008), a + k * sch, g, .4 + .2 * (k % 2)) for k in range(int((b - a) / sch))]
def klage(s, N_, g=.8):
    for n, l in N_: rein(mus, klar(n, l * 1.05), s, g, .55); s += l
# Vorstellung
pauke(.02, 1.1); [rein(mus, blech(n, .6), .02 + d, .7) for d, n in ((0, 55), (.18, 54), (.36, 53))]; polka(.6, z("s02"), .8, .18, -5, None); [schlag_holz(z("s02") + .1 + i * .3, 1.0) for i in range(3)]; [rein(mus, zupf(n, .8), z("s02") + 1.0 + i * .22, .7) for i, n in enumerate((67, 70, 73, 76))]
polka(z("s03"), z("s04"), .9, .17); [rein(mus, spieluhr(n), z("s04") + i * .16, .5) for i, n in enumerate((74, 79, 83, 86, 91, 86, 83, 79, 83, 86))]; wasser(z("s04"), 2, .6); polka(z("s05"), z("s06"), .7, .2, 0, fag, 8); flat(z("s06"), z("s07"), (55, 59, 62), .5); klage(z("s06") + .1, ((79, .5), (83, .5), (86, .7)), .7)
polka(z("s07"), z("s08"), 1.0, .14, 0, klar, 32); [stoff(z("s07") + i * .45, .6, .4) for i in range(7)]; polka(z("s08"), z("s09"), .5, .25, 0, None); klage(z("s08") + .2, ((74, .3), (79, .5)), .6); polka(z("s09"), z("s10"), .7, .2, -5); [rein(mus, blech(n, .8), z("s10") + .95 + i * .22, .7) for i, n in enumerate((55, 54))]; flat(z("s10"), z("s11"), (43, 49, 55), .4); schlag_holz(z("s10") + .95, 1.2)
# Ankunft
polka(z("s11"), z("s12"), 1.0, .165); schritte(z("s11"), 5, .8, .26); [schlag_holz(z("s11") + 2.3 + i * .22, 1.1) for i in range(3)]; schlag_holz(z("s12") + .22, 1.6); pauke(z("s12") + .22, .8); polka(z("s12") + .5, z("s13"), .6, .2, 0, None); polka(z("s13"), z("s14"), .9, .15, 2, klar, 16)
lauf(z("s14") + .3, (86, 84, 83, 81, 79, 78, 76, 74), .17, .7); klinge(z("s14") + 2.35, 1.0); schlag_holz(z("s14") + 2.35, 1.3)
# Fehler 1
tusch(z("s15") + .5, 0); polka(z("s15") + 1.5, z("s16"), .7, .18, 0, fag); polka(z("s16"), z("s17"), .8, .17, 0); polka(z("s17"), z("s18"), .7, .2, 1, None); [stoff(z("s17") + .2 + i * .75, .8, .4) for i in range(4)]
pauke(z("s18"), 1.3); [rein(mus, blech(n, 1.8), z("s18"), .55) for n in (49, 55, 58)]; rein(mus, klar(85, .9), z("s18") + .05, .5); polka(z("s19"), z("s20"), .9, .155, 0, klar, 32); schritte(z("s19"), 9, .7, .29)
# Fehler 2
tusch(z("s20") + .5, 1); flat(z("s20") + 1.3, z("s21"), (56, 60, 63), .5); klage(z("s21") + .1, ((80, .5), (84, .5), (87, .7), (85, .35), (84, .35), (80, .9)), .7); polka(z("s21"), z("s22"), .45, .24, 1, None); lauf(z("s22"), (68, 72, 75, 80, 84, 87, 92), .06, .9); pauke(z("s22") + .45, 1.2); polka(z("s22") + .6, z("s23"), .9, .16, 1, klar, 48)
s_, i_ = z("s23"), 0
while s_ < z("s24") - .2: rein(tro, trommel(56, .6), s_, .7 if i_ % 2 == 0 else .35); rein(mus, blech((56, 60, 63, 68, 63, 60, 63, 56, 60, 68)[i_ % 10], .4), s_, .7); s_ += .33; i_ += 1
schritte(z("s23"), 9, .9, .33)
# Fehler 3: Klage
tusch(z("s24") + .4, 2); regen(z("s24"), z("s25") - z("s24"), .9); donner(z("s24") + .5, .6, 2.2); polka(z("s25"), z("s26"), .7, .18, 0); schlag_holz(z("s25") + .28, 1.0); flat(z("s26"), z("s27"), (43, 49, 55), .6); schlag_holz(W_("und darin steht") + 1.3, 1.8); pauke(W_("und darin steht") + 1.3, 1.2)
flat(z("s27"), z("s30"), (43, 50, 58), .6); tuer(z("s27") + .0, .6); klage(z("s28") + .1, ((74, .5), (79, .8), (78, .3), (75, .3), (74, .8), (72, .3), (70, .3), (69, .6), (67, .9)), 1.0)
# Fehler 4
tusch(z("s30") + .02, 3); pauke(z("s30") + .9, 1.0, 38); polka(z("s31"), z("s32"), .6, .23, -5, fag); [(pauke(s, .9), rein(mus, glocke(hz(n), 2.6), s, .7)) for s, n in ((W_("werden drei") + .3, 67), (W_("dann vier"), 68), (W_("dann fünf"), 69))]; tick(z("s32"), z("s33"), .5, 1.0); flat(z("s32"), z("s33"), (43, 50), .4)
polka(z("s33"), z("s34"), .7, .18, 0, klar, 16); s_ = z("s34")
while s_ < z("s35") - .1: rein(mus, fag(50 + int(rng.integers(0, 3)), .1), s_, .9); s_ += .13
tick(z("s35"), z("s36") - .3, .5, 1.1); knarz(z("s35") + .3, 1.2, .7); flat(z("s35"), z("s36"), (43, 46, 50), .4)
# Abreise
polka(z("s36"), z("s37"), .8, .16, 0, None); klage(z("s36") + .2, ((79, .6), (78, .4), (75, .4), (74, 1.0)), .8); [schlag_holz(z("s36") + i * .19, .55) for i in range(17)]; flat(z("s37"), z("s38"), (55, 59, 62, 67), .6); [rein(mus, spieluhr(n), z("s37") + .1 + i * .3, .6) for i, n in enumerate((79, 83, 86, 91, 86, 88, 86, 83, 79))]
polka(z("s38"), z("s39"), .7, .21, -5, fag); schritte(z("s38"), 4, .9, .5); [schlag_holz(z("s39") + .1 + i * .604, 1.6) for i in range(3)]; polka(z("s39"), z("s40"), .5, .2, -5, None)
flat(z("s40"), z("s42"), (43, 50, 55), .45); tick(z("s40"), z("s42"), .5, 1.0); [rein(mus, glocke(hz(55), 3), z("s41") + i * .62, .55) for i in range(5)]
# Schweigen und Warten
stille_ = z("s42"); polka(z("s42"), z("s43"), .5, .26, -5, None); klage(z("s43") + .1, ((74, .5), (79, .7), (78, .4), (81, .4), (79, 1.0)), .8); flat(z("s43"), z("s45"), (43, 50, 58), .55); wind(z("s43"), 3, .5); [rein(mus, zupf(n, .9), z("s44") + .1 + i * .25, .8) for i, n in enumerate((67, 70, 73, 0, 67, 70, 76)) if n]
polka(z("s45"), z("s46"), .6, .22, 0, fag); rein(mus, glocke(hz(79), 2), W_("dass es Zeit") - .05, .5); flat(z("s46"), z("s47"), (43, 49, 55), .4); [rein(mus, klar(n, .22), z("s46") + .1 + i * .3, .7) for i, n in enumerate((79, 80, 79, 80, 79, 80))]
# Heute
polka(z("s47"), z("s48"), .8, .17, 0, None); polka(z("s48"), z("s49"), .9, .16, 0, klar, 0); tick(z("s48"), z("s49"), .25, .8); polka(z("s49"), R.ENDE + .4, .9, .17, 0, spieluhr); lauf(z("s49") + 1.0, (79, 83, 86, 91), .06, .7, spieluhr)
E_ = R.ENDE + .5; [rein(mus, spieluhr(n), E_ + i * .14, .8) for i, n in enumerate((67, 71, 74, 79, 83, 86, 91))]; rein(mus, fag(43, .5), E_ + 1.3, .9); rein(mus, fag(43, .5), E_ + 1.75, .7); pauke(E_ + 1.3, .9); [rein(mus, zupf(n, 1.2), E_ + 1.3, .6) for n in (59, 62, 67)]
mischen(stille=[(z("s42") - .35, z("s42"))], abstand=23)
