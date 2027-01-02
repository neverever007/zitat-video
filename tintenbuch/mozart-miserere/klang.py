"""Komposition Mozart und die geheime Musik: eigener geistlicher Chorsatz in g-Moll mit Orgel und Glocken für die Kapelle, hüpfendes Pizzicato mit Glockenspiel in G-Dur für Wolfgang, brummende Fagott-Töne für Strafe und Zweifel; am Schluss kommen beide Welten zusammen. Kein Zitat aus Allegris Stück."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[f"s{s:02d}"]
pauke = lambda s, g=1.0, f=48: rein(tro, trommel(f, 1.3), s, g)
flat = lambda a, b, n, g=.45, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def spiel(n, l=1.2): q = zeit(l); return sum(a * np.sin(TAU * hz(n) * r * q) * np.exp(-q / d) for r, a, d in ((1, 1, .5), (2.76, .35, .18), (5.4, .15, .07))) * np.minimum(1, q / .002) * .45      # Glockenspiel
def fagott(n, l): q = zeit(l); x = 2 * ((np.cumsum(hz(n) * (1 + .003 * np.sin(TAU * 5 * q))) / SR) % 1) - 1; return (fil(x, [150, 620], "band") + .3 * fil(x, [900, 1300], "band")) * np.minimum(1, np.minimum(q / .03, (l - q) / .06)).clip(0) * .8
AK = {"G": (43, (59, 62, 67)), "D": (38, (57, 62, 66)), "C": (48, (60, 64, 67)), "e": (40, (59, 64, 67)), "a": (45, (60, 64, 69)), "g": (43, (58, 62, 67)), "c": (48, (60, 63, 67)), "Es": (39, (58, 63, 67)), "B": (46, (58, 62, 65)), "F": (41, (57, 60, 65)), "d": (38, (57, 62, 65))}
def satz(a, b, folge, g=.9, org=.5):
    """Langsamer Chorsatz über liegender Orgel"""
    n = len(folge); l = (b - a) / n
    for i, k in enumerate(folge): ba, ak = AK[k]; rein(mus, chor([ba + 12 if ba < 43 else ba] + list(ak) + [ak[1] + 12], l + .7, i % 2), a + i * l, g, .5); org and rein(mus, orgel([ba, ba + 12] + list(ak), l + .3), a + i * l, org * .5)
M1 = ((79, 1), (83, 1), (86, 1), (83, 1), (81, 1), (79, 1), (78, 2), (81, 1), (84, 1), (86, 1), (84, 1), (83, 1), (81, 1), (79, 2))
def hupf(a, b, folge="GDGCDG", g=.8, ach=.19, mel=M1, tr=0, spl=True):
    """Gezupfte Begleitung, darüber eine kleine Melodie: vier Achtel je Takt"""
    fo = folge.split() if " " in folge else list(folge); s, i = a, 0
    while s < b - .1:
        ba, ak = AK[fo[(i // 4) % len(fo)]]
        if i % 2 == 0: rein(mus, zupf(ba + tr + (7 if i % 4 == 2 else 0), .9, .4), s, g * 1.1, .4)
        else: [rein(mus, zupf(n + tr, .5, .6), s, g * .5, .6) for n in ak]
        s += ach; i += 1
    s, i = a, 0
    while s < b - .12: n, l = mel[i % len(mel)]; rein(mus, zupf(n + tr, .7, .8), s, g * .9, .55); spl and rein(mus, spiel(n + tr + 12, .8), s, g * .22, .65); s += l * ach; i += 1
def brumm(a, folge, l=.28, g=.9): [rein(mus, fagott(n, l * .85), a + i * l, g, .4) for i, n in enumerate(folge) if n]
def tusch(s, n=(43, 55, 59, 62, 67), g=.55): pauke(s, 1.0); [rein(mus, blech(x, 1.8), s, g) for x in n]
def kiel(s, n, g=.5): [rein(ger, fil(rau(.12), [1800, 5200], "band") * np.sin(np.pi * zeit(.12) / .12) ** 2, s + i * .19, g * (1, .6)[i % 2], .6) for i in range(n)]
# Der Diebstahl
tusch(.02); [rein(mus, spiel(n, 1.4), .05 + i * .07, .7) for i, n in enumerate((79, 83, 86, 91))]; stoff(.3, .8); hupf(.55, z(2), "GD", .9, .17); rein(mus, orgel((43, 50, 55, 58, 62), 1.4), z(2), .8); brumm(z(2) + 1.3, (55, 54, 53, 50), .3, 1.0)
satz(z(3), z(4), ("g", "Es"), .6, .3); [rein(mus, spiel(n, 1.5), z(3) + .2 + i * .22, .4) for i, n in enumerate((74, 79, 82, 86, 82, 79))]; stoff(z(3), .7); brumm(z(4), (43, 0, 50, 0, 49, 0, 50, 0, 55, 0, 54), .29, .8); rein(mus, spiel(91), W_("stimmt"), .6)
# Reise nach Rom
hupf(z(5), z(7), "GCDGCDG", 1.0, .17); [rein(ger, fil(rau(.07), [500, 2200], "band") * np.exp(-zeit(.07) / .012), z(5) + k * .17, .7 * (1, .6)[k % 2]) for k in range(11)]
flat(z(7), z(8), (43, 50, 55, 59, 62), .8); [rein(mus, glocke(hz(n), 4), z(7) + d, .8, p) for n, d, p in ((55, .1, .3), (62, .9, .7), (59, 1.7, .4), (67, 2.4, .6))]; hupf(z(7) + .3, z(8), "GeCD", .5, .2, spl=False)
# Die Kapelle
satz(z(8), z(9), ("g", "d"), 1.2); satz(z(9), z(10), ("Es", "B"), 1.3); satz(z(10), z(11), ("c", "D"), 1.2); rein(mus, glas(86, 3), z(10), .3)
flat(z(11), z(13), (43, 50, 58), .5); schlag_holz(z(11) + .33, 1.2); brumm(z(11) + .5, (55, 58, 57, 54), .25, .7); [rein(ger, fil(rau(.05), [1400, 5200], "band") * np.exp(-zeit(.05) / .008), z(12) + k * .4, .9) for k in range(7)]; pauke(z(12) + .4, .8); satz(z(12), z(13), ("g", "D"), .6, 0)
tuer(z(13) - .7, .8); flat(z(13), z(14), (43, 49, 55), .5); kette(z(13) + .5, 1.0); brumm(z(13) + .2, (43, 0, 43, 0, 46, 0, 42), .32, 1.0); hupf(z(14), z(15), "Ce", .5, .22, spl=False); kiel(z(14) + .2, 11, .7); feuer(z(14), 2.3, .35)
# Das Verbot
pauke(z(15), 1.5); klinge(z(15) + .2, .9); klinge(z(15) + .42, .8); satz(z(15), z(17), ("g", "Es", "c", "D"), .8, .6); schlag_holz(z(16) + .9, 1.3); pauke(z(16) + .9, 1.0)
tuer(z(17) - .6, 1.0); rein(mus, orgel((31, 43, 50, 55, 58), z(18) - z(17)), z(17), .9); pauke(z(17) + 1.2, 1.3); schlag_holz(z(17) + 1.2, 1.3); pauke(z(18), 1.4); feuer(z(18), z(19) - z(18), 1.2); satz(z(18), z(19), ("c", "Es", "D"), 1.1, .8); brumm(z(18) + .2, (55, 54, 53, 52, 51, 50, 49, 48), .45, .7)
# Zuhören
satz(z(19), z(21), ("g", "c", "F", "B"), 1.1, .4); [rein(mus, spiel(n, 1.6), z(20) + .1 + i * .3, .45) for i, n in enumerate((79, 82, 86, 84, 82))]; [rein(ger, fil(rau(.05), [1400, 5200] if k % 2 else [900, 3400], "band") * np.exp(-zeit(.05) / .008), z(21) + k * .3, 1.1) for k in range(8)]; flat(z(21), z(22), (43, 50, 58, 62), .6)
for i, n in enumerate((43, 50, 55, 58, 62, 67, 70, 74, 79)): rein(mus, chor([n], z(23) - z(22) - .16 * i + .3, i % 2), z(22) + .16 * i, 1.0, .25 + .5 * (i % 3) / 2)
# Aus dem Kopf
hupf(z(23), z(24), "gDgD", .7, .2, ((67, 1), (70, 1), (74, 2), (72, 1), (70, 1), (69, 2), (67, 2))); schritte(z(23), 6, .8, .4); hupf(z(24), z(25), "GCD", .8, .16); kiel(z(24) + .1, 12, .9); feuer(z(24), 2.2, .3)
tusch(z(25), (43, 50, 59, 62, 67, 71), .7); hupf(z(25) + .3, z(26), "CDG", 1.0, .17); hupf(z(26), z(27), "GC", .8, .19); pauke(z(27), 1.0); hupf(z(27), z(28), "DGCDG", 1.1, .16); [rein(mus, blech(n, 1.0), z(27), .45) for n in (55, 62, 67, 71)]
# Die Zweifel
flat(z(28), z(30), (43, 50, 57), .5); stoff(z(28), .8); [rein(mus, klavier(n, 1.6), z(28) + .3 + i * .6, .6) for i, n in enumerate((67, 62, 65, 58, 62, 57, 60, 55))]; rein(mus, glas(79, 2.6), z(29), .5); brumm(z(30), (55, 0, 54, 55, 0, 49, 50, 0, 43, 42), .28, 1.1); [rein(mus, spiel(n, .9), z(30) + .25 * i, .6) for i, n in enumerate((85, 86, 80))]
knarz(z(31), .9, .8); hupf(z(31), z(32), "gDCG", .8, .18); pauke(z(31) + .7, 1.1); schlag_holz(z(31) + .7, 1.2)
MEN = ((67, 2), (71, 1), (74, 2), (72, 1), (71, 2), (69, 1), (67, 3)); s, i = z(32), 0
while s < z(33) - .2: n, l = MEN[i % 7]; rein(mus, blech(n, .5), s, .55, .6); rein(mus, zupf(n - 12, .8, .9), s, .7); s += l * .25; i += 1
wasser(z(32), 3.6, .5); flat(z(32), z(33), (43, 50, 55), .5); hupf(z(33), z(34), "GCGDG", .9, .16); satz(z(34), z(35), ("g", "Es"), .5, 0); rein(mus, glas(86, 2.4), z(34) + .2, .4); brumm(z(34) + 1.0, (55, 58, 57, 0, 62), .3, .6)
[rein(ger, fil(rau(.4), [300, 2400], "band") * np.sin(np.pi * zeit(.4) / .4) ** 2, z(35) + .3 + i * .5, 1.1) for i in range(5)]; hupf(z(35), z(36), "GDGD", .8, .2); brumm(z(35) + .2, (43, 50, 43, 50, 47, 50, 43), .4, .9); tusch(z(36), (43, 55, 59, 62, 67, 71, 74), .9); [rein(mus, spiel(n, 1.5), z(36) + .1 + i * .09, .7) for i, n in enumerate((79, 83, 86, 91, 95))]
# Lob statt Strafe
hupf(z(37), z(38), "CDG", 1.0, .17); flat(z(38), z(39), (43, 49, 55), .5); pauke(z(38), 1.0); brumm(z(38) + .2, (55, 54, 53), .3, .9); tusch(z(38) + 1.2, (43, 59, 62, 67), .5); schlag_holz(z(38) + 1.2, 1.2)
rein(mus, orgel((43, 50, 59, 62, 67), 1.8), z(39), .8); satz(z(39), z(40), ("G", "C", "D"), .9, .5); schritte(z(39), 5, .7, .3); tusch(z(40), (43, 50, 59, 62, 67, 74), .8); [rein(mus, glocke(hz(n), 3), z(40) + i * .3, .6) for i, n in enumerate((67, 71, 74))]; hupf(z(40) + .5, z(41), "CDG", .9, .17)
# Die Nachschrift
flat(z(41), z(43), (48, 55, 60, 64), .6); [rein(mus, klavier(n, 2.0), z(41) + .2 + i * .48, .7) for i, n in enumerate((64, 67, 72, 71, 67, 69, 64))]; kiel(z(41) + 1.9, 9, .7); hupf(z(42), z(43), "CGDG", .7, .2); kiel(z(42) + .2, 14, .8)
satz(z(43), z(45), ("g", "Es", "B", "D"), 1.0, .6); rein(mus, glocke(hz(55), 4), z(43), .8); schritte(z(44), 4, .7, .4); [rein(mus, zupf(n, .5, .8), z(45) + i * .26, 1.0) for i, n in enumerate((67, 74, 67, 74, 68, 75))]; [rein(ger, trommel(90, .2, .6), z(45) + .52 * i, .6) for i in range(3)]
[rein(mus, fagott(n, .1), z(46) + i * .075, .8) for i, n in enumerate((43, 45, 47, 48, 50, 52, 54, 55, 57, 59))]; rein(mus, spiel(91, 1.5), z(46) + .78, .9); hupf(z(46) + .8, z(47), "G", .9, .16); hupf(z(47), z(48), "CD", .6, .2, spl=False); kiel(z(47) + .1, 11, .9)
# Der Narr
pauke(z(48), 1.2); hupf(z(48), z(49), "GDGDCG", 1.2, .145, ((91, 1), (90, 1), (91, 1), (86, 1), (83, 1), (86, 1), (79, 2), (84, 1), (83, 1), (81, 1), (83, 1), (79, 2))); [rein(mus, spiel(n, .3), z(48) + k * .15 + .05, .4, float(rng.random())) for k, n in enumerate(rng.integers(96, 104, 20))]
satz(z(49), z(50), ("G", "C"), 1.1, .7); tusch(z(49) + .7, (43, 55, 62, 67, 71), .5); hupf(z(50), z(51), "GDG", 1.1, .155); brumm(z(50), (55, 50, 55, 50, 47, 50), .3, .8)
# Schluss: Chor und Pizzicato zusammen
rein(mus, spiel(86, 1), z(51) + .1, .7); rein(mus, spiel(91, 1), z(51) + .7, .7); hupf(z(51), z(52), "Ce", .7, .19); sog(z(51) + 1.7, .2, .6); pauke(z(52), 1.0); hupf(z(52), z(53), "GCDGCDG", 1.1, .17); satz(z(52), z(53), ("G", "C", "D"), .8, 0)
satz(z(53), R.ENDE + .4, ("G", "D"), 1.0, .6); hupf(z(53), R.ENDE + .3, "GCDG", .9, .17); E_ = R.ENDE + .45; tusch(E_, (43, 50, 59, 62, 67, 71), .7); rein(mus, chor((43, 55, 59, 62, 67, 74), 2.6, 1), E_, 1.3); [rein(mus, spiel(n, 2), E_ + i * .09, .8) for i, n in enumerate((79, 83, 86, 91, 95))]; rein(mus, glocke(hz(55), 3), E_, .8)
mischen(stille=[(z(28) - .35, z(28))], abstand=23)
