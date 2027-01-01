"""Komposition Schiller auf der Flucht: rebellischer Sturm und Drang in d-Moll. Cembalo mit gebrochenen Akkorden und jagende Streicher für Schiller, steifes Menuett mit kleiner Trommel für den Herzog, Tumult im Theater, Feuerwerk, warmes D-Dur mit Hammerklavier bei Weimar."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
def cemb(n, l=.9): y = zupf(n, l, .95); q = np.arange(len(y)) / SR; return fil(y + .5 * zupf(n + 12, l, 1.0)[:len(y)], 500, "high") * np.exp(-q / .45) * 1.1      # Cembalo: hell, mit Oktavregister
def geige(n, l, g=1.0): return cello(n, l, .005) * g
pauke = lambda s, g=1.0, f=48: rein(tro, trommel(f, 1.3), s, g)
flat = lambda a, b, n, g=.45, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def wirbel(a, b, g0, g1):      # kleine Trommel
    s, k = a, 0
    while s < b: u = (s - a) / (b - a); rein(tro, fil(rau(.09), [500, 5200], "band") * np.exp(-zeit(.09) / .022), s, (g0 + (g1 - g0) * u) * (1 if k % 4 == 0 else .55), .55); s += .075; k += 1
AK = {"d": (38, (62, 65, 69)), "g": (43, (62, 67, 70)), "A": (45, (61, 64, 69)), "B": (46, (62, 65, 70)), "F": (41, (60, 65, 69)), "C": (48, (60, 64, 67)), "D": (38, (62, 66, 69)), "G": (43, (62, 67, 71)), "h": (47, (62, 66, 71)), "e": (40, (59, 64, 67))}
def jagd(a, b, folge, g=.8, ach=.15, bass=True, strei=True):
    """Gebrochene Akkorde auf dem Cembalo, darunter jagende Streicher: acht Töne je Akkord"""
    s, i = a, 0
    while s < b - .08:
        ba, ak = AK[folge[(i // 8) % len(folge)]]; k = i % 8; rein(mus, cemb(ak[(0, 1, 2, 1, 0, 2, 1, 2)[k]] + (12 if k in (2, 5) else 0), .7), s, g * (.95 if k % 4 == 0 else .65), .62)
        if strei: rein(mus, strich(ba + (12 if k % 2 else 0), .15), s, g * (1.0 if k % 4 == 0 else .55), .35)
        if bass and k == 0: rein(mus, cello(ba, ach * 7.5), s, g * .7, .4)
        s += ach; i += 1
def menuett(a, b, tr=0, g=.8, vi=.26):
    """Steifer Dreiertakt des Hofes, mit Trommelschlag auf die Eins"""
    M = (74, 67, 69, 71, 72, 74, 67, 67, 76, 72, 74, 76, 78, 79, 67, 67); D = (2, 1, 1, 1, 1, 2, 1, 1, 2, 1, 1, 1, 1, 2, 1, 1); s, i, t_ = a, 0, 0
    while s < b - .1: l = D[i % 16] * vi; rein(mus, blech(M[i % 16] + tr, l * 1.2), s, g * .5, .6); rein(mus, cemb(M[i % 16] + tr, .6), s, g * .8, .4); s += l; i += 1
    s = a
    while s < b - .1: rein(mus, cello((43, 38, 48, 38)[t_ % 4] + tr, vi * 2.6), s, g * .7); rein(tro, trommel(62, .5), s, g * .6); [rein(mus, cemb((59, 62)[j] + tr, .4), s + vi * (j + 1), g * .45) for j in range(2)]; s += vi * 3; t_ += 1
def lied(s, N_, g=.8, w=geige, p=.58):
    for n, l in N_: n and rein(mus, w(n, l * 1.08), s, g, p); s += l
def bumm(s, g=1.0, h=True): rein(tro, trommel(40, 1.8, .9), s, g); h and [rein(ger, fil(rau(.05), [1800, 7000], "band") * np.exp(-zeit(.05) / .01), s + .18 + float(v), g * .35, float(rng.random())) for v in rng.uniform(0, .9, 22)]
def hufe(a, b, g=.7, sch=.3): s = a; [[rein(ger, fil(rau(.07), [500, 2200], "band") * np.exp(-zeit(.07) / .012), a + k * sch + d, g * v, .55) for d, v in ((0, 1), (.1, .7), (.17, .85))] for k in range(int((b - a) / sch))]
# Gitter und Vorstellung
pauke(.02, 1.3); [rein(mus, blech(n, 1.6), .02, .6) for n in (38, 50, 57, 62)]; kette(.1, 1.0); jagd(.5, z("s02"), "dA", .8); pauke(z("s02"), 1.2); jagd(z("s02"), z("s03"), "dB", 1.0); lied(z("s02"), ((74, .45), (77, .45), (81, .9)), .9)
# Kaserne und Herzog
menuett(z("s03"), z("s04"), 0, .7); wirbel(z("s03"), z("s03") + 1.0, .3, .8); flat(z("s04"), z("s05"), (43, 49, 55), .5); [rein(mus, zupf(n, .5), z("s04") + i * .2, .8) for i, n in enumerate((67, 73, 66, 72, 65, 71, 64, 70))]; menuett(z("s05"), z("s06"), 5, .6); schritte(z("s05"), 8, .8, .3)
pauke(z("s06"), 1.2); menuett(z("s06"), z("s07"), 0, 1.0); [(schlag_holz(z("s07") + .2 + .35 * i, 1.1), rein(mus, blech(55 + i, .5), z("s07") + .2 + .35 * i, .6)) for i in range(4)]; flat(z("s07"), z("s08"), (43, 50), .5); menuett(z("s08"), z("s09"), -2, .55); schlag_holz(z("s08") + .5, 1.2); rein(mus, glocke(hz(79), 2), z("s08") + 1.1, .4)
# Heimlich schreiben
jagd(z("s09"), z("s10"), "d", .45, .18, True, False); feuer(z("s09"), 1.7, .5); jagd(z("s10"), z("s11"), "dgA", .9, .14); lied(z("s10"), ((69, .5), (74, .5), (77, .6), (76, .4), (74, .8)), .9); klinge(z("s10") + .2, .8); ostinato([(0, 0, (38,))], z("s11"), z("s12"), .9, 1.3, .14); pauke(z("s11") + .35, 1.4); klinge(z("s11") + .38, .7); pauke(z("s12"), 1.2); [rein(mus, blech(n, 2.2), z("s12"), .6) for n in (50, 57, 62, 66)]; jagd(z("s12") + .5, z("s13"), "DG", .8)
tuer(z("s13") - .6, .8); flat(z("s13"), z("s14"), (43, 49, 55), .5); pauke(z("s13") + .9, 1.4); schlag_holz(z("s13") + .9, 1.5); [rein(mus, blech(n, .7), z("s13") + .9 + .2 * i, .7) for i, n in enumerate((55, 54, 53))]; jagd(z("s14"), z("s15"), "FC", .6, .17, True, False); [rein(mus, cemb(74 + i, .4), z("s14") + .5 + 1.5 * i / 8, .5) for i in range(9)]; flat(z("s15"), z("s16"), (50, 57, 62, 66), .8); lied(z("s15") + .1, ((74, .4), (78, .4), (81, .9)), .9)
# Die heimliche Reise
jagd(z("s16"), z("s17"), "dB", .8, .15); flat(z("s17"), z("s18"), (43, 50), .4); pauke(z("s17") + .7, 1.3); schlag_holz(z("s17") + .7, 1.6); jagd(z("s18"), z("s19"), "dgCFBgA", 1.0, .13); hufe(z("s18"), z("s19"), .9); wind(z("s18"), 4.2, .5); lied(z("s18") + .2, ((74, .5), (77, .5), (76, .5), (74, .5), (72, .5), (77, 1.0)), .8)
# Uraufführung
flat(z("s19"), z("s20"), (45, 52, 57, 61), .7); menge_ruf(z("s19"), 4.2, .4); stoff(z("s19") + .3, .9, 1.7); [schlag_holz(z("s19") + .1 + i * .5, 1.0) for i in range(3)]; wirbel(z("s20") - 1.3, z("s20"), .2, 1.1); sog(z("s20"), .4)
pauke(z("s20"), 1.5); ostinato([(0, 0, (38,)), (z("s21"), 0, (43,)), (z("s23"), 0, (45,))], z("s20"), z("s24"), .9, 1.4, .13); menge_ruf(z("s20"), 8, 1.2); jagd(z("s20"), z("s24"), "dgAA", .7, .13, False, False); [pauke(W_("geballte") + .28 * i, 1.0) for i in range(4)]; [rein(mus, blech(n, 2.6), z("s23"), .6) for n in (57, 61, 64, 70)]
jagd(z("s24"), z("s25"), "DG", .8, .17, True, False); lied(z("s24") + .1, ((78, .6), (81, .6), (79, .5), (78, .8)), .9); pauke(z("s25"), 1.3); [rein(mus, blech(n, 2.4), z("s25"), .6) for n in (50, 62, 66, 69, 74)]; jagd(z("s25") + .4, z("s26"), "DA", 1.0, .13); menge_ruf(z("s24"), 5, .7)
menuett(z("s26"), z("s27"), -3, .5, .32); schritte(z("s26"), 5, 1.0, .5); [rein(mus, cemb(n, .7), z("s27") + i * .4, .7) for i, n in enumerate((62, 69, 65, 69, 61, 69, 64))]; [rein(ger, fil(rau(1.0), [140, 420], "band") * np.sin(np.pi * zeit(1.0)) ** 2, z("s27") + i * 1.4, 1.0) for i in range(2)]
jagd(z("s28"), z("s29"), "FCF", .8, .14); hufe(z("s28"), z("s29"), .9); pauke(z("s29"), 1.6); [rein(mus, blech(n, 1.6), z("s29"), .7) for n in (44, 50, 56, 59)]; rein(mus, geige(80, 1.3), z("s29"), .7)
# Arrest und Verbot
[rein(ger, fil(rau(.1), [1500, 5000], "band") * np.exp(-zeit(.1) / .02), z("s30") + .15 + .12 * i, .9) for i in range(14)]; tuer(z("s30") - .9, 1.0); flat(z("s30"), z("s32"), (38, 45, 53), .7); kette(z("s31") + .1, 1.4); kette(z("s31") + .4, 1.2); schlag_holz(z("s31") + .5, 1.6); lied(z("s31") + .7, ((65, .7), (64, .6), (62, 1.0)), .9)
# Entscheidung: Uhr und zwei Stimmen
[rein(ger, fil(rau(.05), [1400, 5200] if k % 2 else [900, 3400], "band") * np.exp(-zeit(.05) / .008), z("s32") + k * .5, 1.0, .4 + .2 * (k % 2)) for k in range(int((z("s37") - z("s32")) / .5))]; flat(z("s32"), z("s33"), (45, 50, 57), .5); menuett(z("s33"), z("s34"), 0, .5, .3); flat(z("s34"), z("s35"), (43, 49, 55), .5); rein(mus, glas(86, 2.6), z("s34"), .6); pauke(z("s35"), 1.2); schlag_holz(z("s35") + .1, 1.2); jagd(z("s35"), z("s36"), "dg", .7, .15)
flat(z("s36"), z("s37"), (46, 53, 58, 62), .6); lied(z("s36") + .1, ((69, .7), (74, .6), (72, .4), (70, .6), (69, 1.3)), 1.1, cello)
# Fest und Flucht
[bumm(z("s37") + .05 + d, g) for d, g in ((0, 1.2), (.7, .8), (1.5, 1.1), (2.2, .8), (2.9, 1.1), (3.9, .9), (4.8, .8))]; menuett(z("s37"), z("s39"), 7, .9, .22); flat(z("s39"), z("s40"), (38, 45, 50), .7); herz(z("s39"), z("s40"), .9, .72); bumm(z("s39") + 1.0, .45); jagd(z("s39") + .8, z("s40"), "dA", .45, .15, False); wirbel(z("s40") - .7, z("s40"), .2, .8); pauke(z("s40"), 1.3); jagd(z("s40"), z("s41"), "dgBA", 1.2, .125); hufe(z("s40"), z("s41"), 1.1, .27); bumm(z("s40") + .9, .4); lied(z("s40"), ((74, .5), (77, .5), (81, .7), (79, .4), (77, .8)), 1.0)
# Armut
[rein(mus, zupf(n, .8), z("s41") + .1 + i * .36, .8) for i, n in enumerate((62, 65, 69, 65, 61, 64, 67, 64, 62, 57))]; flat(z("s41"), z("s42"), (38, 45), .4); flat(z("s42"), z("s43"), (43, 50, 58), .5); [rein(mus, zupf(n, .5), z("s42") + i * .3, .7) for i, n in enumerate((55, 0, 58, 57, 55, 0, 54, 55, 0, 62, 61, 62)) if n]; schritte(z("s42") + .2, 7, .6, .45); pauke(W_("Doktor Ritter"), 1.0); [schlag_holz(z("s43") + .1 + i * .3, 1.0) for i in range(4)]; jagd(z("s43"), z("s44"), "A", .6, .12, True, False); flat(z("s44"), z("s45"), (38, 44, 50), .6); lied(z("s44") + .1, ((68, .6), (65, .9)), .8, cello)
pauke(z("s45"), 1.1); jagd(z("s45"), z("s46"), "DG", 1.0, .14); lied(z("s45"), ((74, .4), (78, .4), (81, .9)), 1.0)
# Weimar: Hammerklavier in D-Dur
def hammer(a, b, folge, g=.7, ach=.24):
    s, i = a, 0
    while s < b - .1: ba, ak = AK[folge[(i // 6) % len(folge)]]; k = i % 6; rein(mus, klavier(ba if k == 0 else ak[(0, 0, 1, 2, 1, 2)[k]], 1.8), s, g * (1 if k == 0 else .6), .45 + .05 * (k % 3)); s += ach; i += 1
hammer(z("s46"), z("s49"), "DGADhGA"); lied(z("s46") + .2, ((78, .7), (76, .35), (74, .7), (81, .9), (79, .5), (78, .9), (76, .5), (74, 1.2)), .7); [rein(mus, blech(n, 1.5), z("s48"), .45) for n in (62, 66, 69)]; hammer(z("s49"), z("s51"), "heg", .6, .3); [rein(mus, cello(n, .9), z("s49") + i * .45, .6) for i, n in enumerate((54, 52, 50, 47))]
hammer(z("s51"), z("s52"), "hed", .5, .3); lied(z("s51") + .1, ((66, .9), (64, .7), (62, .8), (61, .7), (59, 1.4)), 1.0, cello); pauke(z("s52"), .9); hammer(z("s52"), z("s53"), "DGD", .8, .2); [rein(mus, blech(n, 2.2), z("s52"), .5) for n in (50, 57, 62, 66)]
menuett(z("s53"), z("s54"), -5, .5, .36); knarz(z("s53"), 1.5, .8); jagd(z("s54"), z("s55"), "dA", 1.1, .13); schritte(z("s54"), 9, .9, .24); hammer(z("s55"), z("s56"), "DhGA", .7, .2); rein(mus, glocke(hz(86), 1.5), z("s55"), .4)
pauke(z("s56"), 1.1); jagd(z("s56"), R.ENDE + .4, "DGDA", .9, .15); E_ = R.ENDE + .45; pauke(E_, 1.4); [rein(mus, blech(n, 2.4), E_, .6) for n in (38, 50, 57, 62, 66, 74)]; [rein(mus, cemb(n, 1.4), E_ + i * .07, .9) for i, n in enumerate((62, 66, 69, 74, 78, 81, 86))]
mischen(stille=[(z("s32") - .3, z("s32"))], abstand=23)
