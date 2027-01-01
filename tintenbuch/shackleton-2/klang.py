"""Komposition Shackleton, Teil 2: wogende Celli und Harfe in e-Moll. Jede Hürde beginnt mit Pauke und Hornruf; die Riesenwelle kommt aus der Stille, im Gletscher bleiben nur Glas und Schritte, die Vogelscheuchen bekommen ein schräges Fagott. Mit der Rettung wechselt das Thema nach G-Dur, mit Chor und Glocken."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z["s%02d" % s]
huel = lambda q, l, a=.03, b=.08: np.minimum(1, np.minimum(q / a, (l - q) / b)).clip(0)
def fagott(n, l=.3): q = zeit(l); return fil(saege(hz(n), len(q), 2, .05), [180, 1100], "band") * huel(q, l, .02, .06) * .8
def oboe(n, l=.8): q = zeit(l); f = hz(n) * (1 + .004 * np.sin(TAU * 5.4 * q)); return fil(2 * ((np.cumsum(f) / SR) % 1) - 1, [700, 2600], "band") * huel(q, l, .05, .12) * .5
pauke = lambda s, g=1.0, f=44: rein(tro, trommel(f, 1.6), s, g)
flat = lambda a, b, n, g=.45, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def glasig(a, b, n, g=.5): [rein(mus, glas(k, b - a + 1.2), a - .2, g, .3 + .4 * (i % 2)) for i, k in enumerate(n)]
def horn(s, N_, g=.45, l=2.4): [rein(mus, blech(n, l), s, g) for n in N_]
MOLL = ((40, 47, 52, 55), (36, 43, 52, 55), (43, 50, 55, 59), (38, 45, 54, 57)); DUR = ((43, 50, 55, 59), (38, 45, 54, 57), (40, 47, 55, 59), (36, 43, 52, 55))
THEMA = ((76, 2), (79, 1), (78, 2), (74, 1), (76, 3), (71, 3), (76, 2), (79, 1), (83, 2), (81, 1), (79, 3), (78, 3)); HELL = ((74, 2), (79, 1), (81, 2), (79, 1), (83, 3), (81, 3), (79, 2), (76, 1), (74, 2), (79, 1), (78, 3), (79, 3))
def wogen(a, b, g=.7, AK=MOLL, ach=.2, st=True, harfe=True, tr=0):
    """Auf- und abrollende Dreiklänge im Zwölfachteltakt"""
    s, i = a, 0; W6 = (0, 1, 2, 3, 2, 1)
    while s < b - .1:
        ak = AK[(i // 12) % 4]; n = ak[W6[i % 6]] + tr
        if st: rein(mus, strich(n, .26), s, g * (1.2 if i % 6 == 0 else .7), .35 + .05 * (i % 6))
        if harfe: rein(mus, zupf(n + 24, 1.4, .5), s, g * .42, .7)
        if i % 12 == 0: rein(mus, zupf(ak[0] + tr, 2.2, .3), s, g * 1.1)
        i += 1; s += ach
def thema(a, b, wer=cello, TH=THEMA, g=.8, ach=.2, tr=0):
    s, i = a, 0
    while s < b - .25: n, d = TH[i % len(TH)]; l = min(d * ach * 1.15, b - s + .1); rein(mus, wer(n + tr, max(.2, l)), s, g, .42); s += d * ach; i += 1
# Auftakt
pauke(.02, 1.4); donner(.0, 1.0, 2.6); wasser(0, z(3), 1.5); regen(0, 2.3, .7); horn(.02, (40, 52, 59), .5); wogen(.1, z(3), .9); pauke(z(2), 1.1); rein(mus, glocke(hz(64), 2.6), z(2), .6)
flat(z(3), z(5), (40, 47, 55), .6); thema(z(3), z(5), cello, g=.9, tr=-12, ach=.24); knarz(z(4) + .1, 1.8, 1.1); wasser(z(4), 2.3, .6); pauke(z(4), .8, 36)
wind(z(5), z(6) - z(5), 1.0); glasig(z(5), z(6), (64, 71), .5); rein(mus, oboe(71, 1.4), z(5) + .3, .8); rein(mus, oboe(67, 1.5), z(5) + 1.6, .8)
wogen(z(6), z(9), .75); thema(z(6), z(9), cello, g=.75, tr=-12); stein(z(6), 1.6, .8); wasser(z(6), 5, .7); pauke(z(6), .9)
wogen(z(9), z(11), .6, DUR, .19, False); thema(z(9), z(11), oboe, HELL, .7, .19); platsch(z(9) + 1.2, 1.3); tuer(z(10), .5); wogen(z(11), z(12), .6); wasser(z(11), 3, .7)
# Erste Hürde
pauke(z(12), 1.3); schlag_holz(z(12) + .25, 1.3); horn(z(12), (40, 47, 52), .45); wogen(z(12), z(14), .6, harfe=False); glasig(z(13) + 1.4, z(14), (70, 76), .6); wogen(z(14), z(16), .6, st=False); thema(z(14), z(16), oboe, g=.6, tr=-5)
glasig(z(16), z(17) + .3, (64, 70), .6); wind(z(16), 1.8, .8); [schlag_holz(z(17) + d, 1.0) for d in (.12, .3, .45, .58, .7)]; [rein(mus, zupf(n, 1.0, .8), z(17) + .3 + i * .28, .9) for i, n in enumerate((64, 67, 66, 71, 70, 74, 73, 79, 76))]
# Zweite Hürde
pauke(z(18), 1.4); schlag_holz(z(18) + .25, 1.3); horn(z(18), (36, 43, 52), .5); wogen(z(18), z(19), 1.0, ach=.17); wasser(z(18), z(20) - z(18), 1.5); regen(z(18), 2.6, .7)
glasig(z(19), z(21), (64, 71, 76), .45); flat(z(19), z(21), (40, 47), .6); rein(mus, oboe(76, 1.6), z(20) + .2, .7); herz(z(20) + 1.2, z(21), 1.1, .8)
donner(z(21), 1.4, 3.4); pauke(z(21), 1.7, 36); horn(z(21), (28, 40, 46, 52), .6, 3.0); wasser(z(21), z(26) - z(21), 2.0); ostinato([(0, 0, (28,))], z(21), z(23), .8, 1.1, .18); sog(z(23), .4, 1.5)
pauke(z(23), 1.5); wogen(z(23), z(25), 1.1, ach=.15); regen(z(23), z(25) - z(23), .8); horn(z(23), (40, 47, 55), .5); pauke(z(24), 1.6); donner(z(24), 1.2, 2.4); wogen(z(25), z(26), .7, ach=.17, st=False); platsch(z(25), 1.8); platsch(z(25) + 1.3, 1.3)
flat(z(26), z(27), (40, 47, 54), .6); wasser(z(26), z(28) - z(26), 1.2); wogen(z(27), z(28), .9, ach=.15, harfe=False); [platsch(z(27) + d, 1.2) for d in (.3, .9, 1.5)]
[schlag_holz(z(28) + d, .8) for d in (.1, .3, .5, .72)]; pauke(z(29), 1.1); wogen(z(29), z(30), .75, DUR, .18); thema(z(29), z(30), cello, HELL, .9, .18, -12); stein(z(29) + .3, 1.4, 1.1); rein(mus, glocke(hz(67), 2.6), z(29), .7)
# Dritte Hürde
[rein(mus, fagott(n, .34), z(30) + .1 + i * .42, 1.0) for i, n in enumerate((55, 54, 53, 52))]; schlag_holz(z(30) + 1.0, 1.4); pauke(z(31), 1.4); schlag_holz(z(31) + .25, 1.3); horn(z(31), (40, 47, 55, 59), .55)
glasig(z(32), z(34), (64, 69, 76), .55); flat(z(32), z(34), (33, 40, 48), .6); wind(z(31), z(34) - z(31), 1.1); knarz(z(33), 1.6, 1.1)
schritte(z(34), 6, 1.4, .5); wogen(z(34), z(36), .5, ach=.25, harfe=False); schritte(z(35), 7, 1.4, .45); thema(z(34), z(36), cello, g=.7, ach=.25, tr=-12); wind(z(34), z(37) - z(34), .9)
glasig(z(36), z(37), (63, 70), .7); herz(z(36), z(37), 1.1, .95); pauke(z(37), .9); flat(z(37), z(38), (40, 46), .7); schritte(z(37), 4, 1.3, .45); horn(z(38), (40, 46, 51), .5, 2.0); pauke(z(38), 1.2)
[rein(mus, fagott(n, .2), z(39) + .05 + i * .24, 1.0) for i, n in enumerate((52, 0, 55, 54, 0, 51, 52, 0, 47, 52, 0, 55, 58, 57, 0)) if n]; [rein(mus, zupf(40 + 7 * (i % 2), .7, .4), z(39) + i * .48, .9) for i in range(8)]
# Warten und Rettung
wogen(z(40), z(41), .55, DUR, .22, False); thema(z(40), z(41), oboe, HELL, .5, .22, -12); wasser(z(40), 3, .6); flat(z(41), z(42), (40, 47, 55), .6); rein(mus, cello(59, 1.3), z(41) + .1, .9); rein(mus, cello(55, 1.4), z(41) + 1.3, .9)
wogen(z(42), z(43), .9, ach=.16); pauke(z(42), 1.0); wasser(z(42), 5, .9); [(pauke(z(43) + .2 + i * .5, 1.1), stein(z(43) + .2 + i * .5, .5, 1.4)) for i in range(3)]; flat(z(43), z(44), (40, 46, 52), .8)
wogen(z(44), z(46), .75, MOLL, .18); thema(z(44), z(46), cello, THEMA, .8, .18, -12); knarz(z(44), 1.4, .8); [stoff(z(45) + .12 + i * .3, 1.0, .3) for i in range(4)]
flat(z(46), z(47), (38, 45, 54, 60), .55); [rein(mus, zupf(62 + n, 1.2, .8), z(46) + .25 + i * .3, 1.0) for i, n in enumerate((0, 4, 7, 10, 12, 16, 19, 22))]; herz(z(46), z(47), .7, .85); sog(z(47), .3, 1.0)
pauke(z(47), 1.5); rein(mus, chor((55, 59, 62, 67, 71), z(49) - z(47) + .6, 1), z(47), 1.0); [rein(mus, glocke(hz(n), 4), z(47) + d, .7) for d, n in ((0, 67), (.5, 74), (1.5, 71))]; wogen(z(47), z(49), .7, DUR, .19); thema(z(47), z(49), cello, HELL, .8, .19, -12); menge_ruf(z(47) + .05, 1.7, .6)
glasig(z(49), z(52), (62, 67, 74), .5); flat(z(49), z(52), (31, 43, 50), .6); wasser(z(49), 6, .4); [rein(mus, zupf(n, 2.4, .4), z(49) + .2 + i * .7, .8) for i, n in enumerate((67, 74, 71, 66, 69, 62, 64, 67, 71, 74, 79, 83))]; rein(mus, glocke(hz(79), 3.5), z(51) + .9, .6)
wogen(z(52), R.ENDE + .4, .75, DUR, .2); thema(z(52), R.ENDE + .4, cello, HELL, .9, .2, -12); wasser(z(53), T - z(53) - .4, .7); e = R.ENDE + .5; rein(mus, chor((43, 50, 55, 59, 67), 2.8, 1), e, .8); rein(mus, glocke(hz(67), 2.9), e, .9); [rein(mus, zupf(n, 2.2, .6), e + i * .1, .9) for i, n in enumerate((43, 50, 55, 59, 62, 67, 71, 79))]; pauke(e, 1.0)
mischen(stille=[(z(21) - .5, z(21))], abstand=23)
