"""Komposition Titanic, Teil 1: Ein Salonwalzer der Bordkapelle in Es-Dur (Klavier, Geige, Cello) über dem Puls der Schiffsmaschine. Mit jeder überhörten Warnung fehlt dem Walzer ein Instrument; Morsezeichen werden zum Rhythmus. Auf dem spiegelglatten Meer bleiben nur gläserne Töne, nach dem Stoß steht die Maschine still, und der Walzer kehrt in c-Moll verlangsamt zurück."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
huel = lambda q, l, a=.03, b=.08: np.minimum(1, np.minimum(q / a, (l - q) / b)).clip(0)
pauke = lambda s, g=1.0, f=44: rein(tro, trommel(f, 1.6), s, g)
flat = lambda a, b, n, g=.45, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
def glasig(a, b, n, g=.5): [rein(mus, glas(k, b - a + 1.2), a - .2, g, .3 + .4 * (i % 2)) for i, k in enumerate(n)]
def geige(n, l): q = zeit(l); f = hz(n) * (1 + .006 * np.sin(TAU * 5.6 * q) * np.minimum(1, q / .25)); p = np.cumsum(f) / SR; return fil(2 * (p % 1) - 1, [420, 3400], "band") * huel(q, l, .06, .12) * .42
AK = ((51, (67, 70, 75)), (51, (67, 70, 75)), (48, (67, 72, 75)), (48, (67, 72, 75)), (53, (68, 72, 77)), (46, (68, 74, 77)), (51, (67, 70, 75)), (46, (68, 70, 74)))
MO = ((48, (63, 67, 72)), (48, (63, 67, 72)), (53, (65, 68, 72)), (53, (65, 68, 72)), (55, (62, 65, 71)), (55, (62, 65, 71)), (48, (63, 67, 72)), (43, (62, 65, 71)))
MD = ((79, 2), (82, 1), (87, 2), (86, 1), (84, 2), (79, 1), (75, 3), (77, 1), (80, 1), (84, 1), (82, 2), (80, 1), (79, 3), (0, 3))
MM = ((75, 2), (79, 1), (84, 2), (83, 1), (80, 2), (77, 1), (72, 3), (74, 1), (77, 1), (80, 1), (79, 2), (74, 1), (72, 3), (0, 3))
def walzer(a, b, sch=.33, g=.8, ak=AK, mel=MD, gei=True, kl=True, ce=True, takt=0):
    """Dreivierteltakt: Bass auf eins, Akkord auf zwei und drei"""
    s, i = a, takt * 3
    while s < b - .1:
        ba, k = ak[(i // 3) % 8]; u = i % 3
        if kl: [rein(mus, klavier(n, 1.1), s + j * .008, g * (.55 if u == 0 else .24), .35) for j, n in enumerate((ba - 12, ba) if u == 0 else k)]
        if ce and u == 0: rein(mus, cello(ba, min(sch * 2.9, b - s + .3)), s, g * .45, .6)
        i += 1; s += sch
    s, i, n0 = a - takt * 3 * sch, 0, 0
    while s < b - .1 and mel:
        n, d = mel[i % len(mel)]
        if n and s >= a - .01: rein(mus, geige(n, d * sch * .98) if gei else klavier(n, 1.6), s, g * (.75 if gei else .6), .65)
        s += d * sch; i += 1
def maschine(a, b, g=.6, sch=.52):
    """Kolbenschlag der Schiffsmaschine"""
    s, i = a, 0
    while s < b - .2: rein(tro, trommel(40 if i % 2 == 0 else 47, .5, .25), s, g * (1 if i % 2 == 0 else .6), .5); s += sch; i += 1
MC = dict(a=".-", e=".", i="..", s="...", o="---", d="-..", r=".-.", c="-.-.", p=".--.", m="--", g="--.", y="-.--")
def morse(s, wort, g=.8, f=720, d=.055, bis=1e9):
    for c in wort:
        for x in MC[c]:
            l = d * (1 if x == "." else 3)
            if s + l < bis: rein(ger, (np.sin(TAU * f * zeit(l)) + .3 * np.sin(TAU * 2 * f * zeit(l))) * huel(zeit(l), l, .004, .004) * .3, s, g)
            s += l + d
        s += 2 * d
def tick(a, b, g=1.0, sch=.5): [rein(ger, fil(rau(.05), [1400, 5200], "band") * np.exp(-zeit(.05) / .008), a + i * sch, g) for i in range(int((b - a) / sch))]
# Der Eisberg, dann Bordmusik
pauke(.02, 1.3, 38); glasig(0, z("s02"), (63, 70, 78), .6); wasser(0, z("s02"), .5); [rein(mus, blech(n, 3.4), .05, .35) for n in (39, 46)]; [rein(mus, klavier(n, 2), .5 + i * .6, .7) for i, n in enumerate((87, 82, 79, 75, 70, 67))]
for i in range(6): schlag_holz(z("s02") + i * .32, .9); rein(mus, klavier(63 + i * 2, 1.0), z("s02") + i * .32, .7)
glasig(z("s02") + 1.6, z("s03"), (63, 69), .5); walzer(z("s03"), z("s06"), .33, .95); maschine(z("s04"), z("s09"), .5); pauke(z("s04"), 1.2); rein(mus, orgel((39, 46, 51, 58), 2.2), z("s04"), .5); wasser(z("s04"), 3, .5)
walzer(z("s06"), z("s08"), .33, .7, takt=3); [morse(z("s06") + t_, w, .7, f) for t_, w, f in ((.1, "ice", 640), (.8, "ice", 760), (1.5, "ice", 880))]; maschine(z("s08"), z("s10"), 1.0, .38); walzer(z("s08"), z("s10"), .30, .8, takt=1); rein(mus, glocke(hz(87), 1.4), z("s08") + .3, .5)
flat(z("s10"), z("s12"), (51, 58, 67, 74), .6); [rein(mus, klavier(n, 2), z("s10") + i * .6, .6) for i, n in enumerate((79, 82, 86, 87, 86, 82, 79, 75, 70)) if z("s10") + i * .6 < z("s12") - .2]
# Funkraum: Morse wird Rhythmus
maschine(z("s12"), z("s19"), .4); morse(z("s12"), "misscape", .5, 700, .07, z("s13")); walzer(z("s12"), z("s14"), .33, .6, gei=False, ce=False); flat(z("s13"), z("s14"), (51, 58, 63), .5)
pauke(z("s14"), 1.2, 60); [rein(ger, fil(rau(.12), [1800, 8000], "band") * np.exp(-zeit(.12) / .03), z("s14") + d, 1.6) for d in (0, .12, .2, .55, .9, 1.05, 1.6, 2.1)]; rein(mus, cello(50, 2.4), z("s14"), .8); rein(mus, cello(44, 2.4), z("s14"), .6)
[stoff(z("s15") + i * .26, .8, .25) for i in range(9)]; [rein(mus, zupf(n, .7, .7), z("s15") + i * .21, .8) for i, n in enumerate((63, 67, 70, 75, 65, 68, 72, 77, 67, 70, 75, 79))]; walzer(z("s16"), z("s18"), .29, 1.0, takt=0)
glasig(z("s18"), z("s20"), (60, 66, 72), .6); maschine(z("s18"), z("s19"), .8, .5); morse(z("s18") + .2, "ice", .8, 600, .09); rein(mus, cello(48, 3), z("s18") + .2, .8); tick(z("s19"), z("s20"), 1.1, .6); [rein(mus, klavier(n, 2.4), z("s19") + .2 + i * .75, .7) for i, n in enumerate((75, 74, 72, 66))]
# Die Californian
tick(z("s20"), z("s21"), 1.4); [rein(mus, glocke(hz(n), 2.6), z("s20") + i * .8, .5) for i, n in enumerate((75, 70, 67))]; flat(z("s20"), z("s23"), (48, 55, 63), .55); wind(z("s21"), z("s23") - z("s21"), .7); [rein(mus, cello(n, 1.5), z("s21") + .1 + i * 1.1, .8) for i, n in enumerate((63, 60, 58, 55))]; knarz(z("s22"), 1.2, 1.1)
morse(z("s23"), "ice", .8, 820, .07); rein(mus, klavier(70, 1.4), z("s23"), .6); pauke(z("s24"), 1.5, 50); [rein(ger, np.tanh(3 * np.sin(TAU * 900 * zeit(l))) * huel(zeit(l), l, .004, .01) * .35, z("s24") + d, 1.3, .8 if i % 2 else .2) for i, (d, l) in enumerate(((0, .25), (.35, .1), (.52, .25), (.9, .1), (1.1, .25), (1.5, .25), (1.9, .1), (2.1, .3), (2.6, .2)))]; [rein(mus, blech(n, 2.6), z("s24"), .5) for n in (42, 48)]
morse(z("s25"), "pscper", .9, 700, .06, z("s26")); ostinato([(0, 0, (36,))], z("s25"), z("s26"), .7, 1.0, .18); pauke(z("s26"), 1.7, 46); [rein(mus, blech(n, 2.2), z("s26"), .5) for n in (48, 51, 54)]; pauke(W_("Ich arbeite"), 1.0, 60)
flat(z("s27"), z("s28"), (51, 58, 63, 67), .6); wasser(z("s27"), 3.6, .7); morse(z("s27") + .6, "cr", .45, 560, .08); walzer(z("s27"), z("s28"), .36, .6, gei=False, ce=False); [rein(mus, geige(n, .9), z("s28") + i * .95, .5) for i, n in enumerate((75, 74, 70))]; morse(z("s28") + .2, "mgm", .3, 560, .08)
schlag_holz(z("s29") + .42, 2.0); rein(mus, cello(43, 2), z("s29") + .45, .7); [rein(mus, glocke(hz(n), 2), z("s30") + i * .5, .35) for i, n in enumerate((79, 75, 70))]
# Mastkorb: Kälte und Glas
wind(z("s31"), z("s34") - z("s31"), 1.0); glasig(z("s31"), z("s32"), (63, 70, 79), .6); rein(mus, cello(51, 2.8), z("s31"), .7); [pauke(z("s32") + d, .8, 66) for d in (.05, .6)]; [rein(mus, klavier(n, 2), z("s32") + i * .5, .6) for i, n in enumerate((72, 71))]; kette(z("s33") + .1, 1.0); glasig(z("s33"), z("s34"), (60, 66), .5)
glasig(z("s34"), z("s36"), (63, 70, 75, 82), .5); [rein(mus, klavier(n, 3), z("s34") + .2 + i * .7, .55) for i, n in enumerate((87, 82, 79))]; rein(mus, klavier(75, 1.6), z("s35") + .2, .7); rein(mus, klavier(79, 1.6), z("s35") + .45, .7); pauke(W_("ist aber schlecht"), 1.2, 40); rein(mus, cello(42, 2), W_("ist aber schlecht"), .9)
wasser(z("s36"), 2.4, 1.0); glasig(z("s36"), z("s37"), (60, 66, 73), .6); herz(z("s36") + 2, z("s37"), .8, .9)
# 23:40 Uhr
tick(z("s37"), z("s38"), 1.8, .375); herz(z("s37"), z("s38"), 1.0, .75); T1 = W_("dreimal") - .05; [rein(ger, glocke(hz(81), 2.6), T1 + i * .42, 1.5) for i in range(3)]; ostinato([(0, 0, (36,))], z("s38"), z("s40"), .6, 1.2, .17, (0, 12, 3, 12, 0, 12, 6, 12)); schlag_holz(z("s39") + .4, 1.4)
pauke(z("s40"), 1.9, 36); [rein(mus, blech(n, 3.4), z("s40"), .6) for n in (36, 42, 51)]; donner(z("s40"), .9, 3); ostinato([(0, 0, (36,))], z("s41"), z("s42"), .9, 1.2, .16, (0, 12, 3, 12, 0, 12, 6, 12)); maschine(z("s41"), z("s42"), 1.0, .34); wasser(z("s41"), 3.3, 1.0)
pauke(z("s42"), 1.7, 34); stein(z("s42"), 2.9, 2.4); [knarz(z("s42") + d, 1.3, 1.5) for d in (.1, 1.0, 1.8)]; [rein(mus, cello(n, 2.8), z("s42"), .8) for n in (36, 42)]
[rein(ger, np.sin(TAU * f * zeit(.5)) * np.exp(-zeit(.5) / .1) * .18, z("s43") + d, .9) for d, f in ((0, 2300), (.18, 2420), (.33, 2300), (.5, 2510), (.66, 2300), (.9, 2420), (1.2, 2300))]; flat(z("s43"), z("s45"), (48, 55, 63), .4); walzer(z("s44"), z("s45"), .4, .5, MO, MM, False, True, False)
# Die Maschine steht, der Walzer kehrt in Moll zurück
walzer(z("s45"), z("s48"), .42, .65, MO, MM, False, True, True); tick(z("s46"), z("s47"), .8, .42); [rein(mus, klavier(n, 1.6), z("s47") + .3 + i * .4, .7) for i, n in enumerate((72, 75, 79, 84))]; [wasser(z("s47") + .3 + i * .4, 1.2, 1.0) for i in range(4)]
pauke(z("s48"), 1.3, 40); wasser(z("s48"), 2.6, 1.8); pauke(W_("fünf Damit"), 1.5, 34); rein(mus, cello(42, 2.6), z("s48"), .9); glasig(z("s49"), z("s50"), (60, 63, 67), .5); rein(mus, cello(48, 2.6), z("s49"), .9); herz(z("s49"), z("s50"), .8, .95); tick(z("s50"), z("s51"), 1.3, .45); [rein(mus, klavier(n, 2), z("s50") + i * .9, .7) for i, n in enumerate((79, 75, 72))]
walzer(z("s51"), z("s53"), .42, .9, MO, MM, True, True, True); menge_ruf(z("s51") + .3, 2.8, .35); pauke(W_("elfhundertachtundsiebzig"), 1.3, 40); knarz(z("s52") + .4, 1.4, .9)
flat(z("s53"), R.ENDE + .4, (36, 43, 51, 60), .7); wasser(z("s53"), 3.6, .8); knarz(z("s53") + .5, 1.8, 1.3); [rein(mus, geige(n, 1.2), z("s53") + .1 + i * 1.15, .9) for i, n in enumerate((75, 79, 84))]; [morse(z("s54") + i * 1.15, "sos", .6, 700, .05) for i in range(3)]
E_ = R.ENDE + .4; pauke(E_, 1.3, 36); [rein(mus, klavier(n, 3), E_ + i * .16, .9) for i, n in enumerate((48, 60, 67, 75, 84))]; [rein(mus, cello(n, 2.6), E_, .6) for n in (36, 43)]
mischen(stille=[(z("s26") - .3, z("s26")), (z("s40") - .4, z("s40"))], abstand=23)
