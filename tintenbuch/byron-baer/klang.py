"""Komposition Byron: englischer Kontratanz in G für Hammerklavier, Pizzicato und ein brummendes Fagott (der Bär). Für Boatswain bleiben nur Cello und einzelne Klaviertöne; in Italien kommt ein Zoo-Tanz in A-Dur mit Kastagnetten dazu."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
z = lambda s: Z[s]
def fagott(n, l=.4, g=1.0, zu=0.0):
    q = zeit(l); p = np.cumsum(hz(n + zu * (q / l) ** 2) * (1 + .004 * np.sin(TAU * 5 * q))) / SR; x = ((p % 1) < .22) * 1.0 - .22; return (fil(x, [90, 620], "band") * 1.2 + .5 * fil(x, [900, 1500], "band")) * np.minimum(1, np.minimum(q / .025, (l - q) / .06)).clip(0) * g
def hammer(n, l=.9, g=1.0): return klavier(n, max(l, .5)) * np.minimum(1, (max(l, .5) - zeit(max(l, .5))[:int(max(l, .5) * SR)]) / .08) * g
klick = lambda s, g=.5, h=2600: rein(tro, np.sin(TAU * h * zeit(.06)) * np.exp(-zeit(.06) / .008), s, g, .6)
pauke = lambda s, g=1.0, f=42: rein(tro, trommel(f, 1.6), s, g)
brumm = lambda s, l=.9, g=1.0: rein(mus, fagott(31, l, g, -2), s, .9, .6)
flat = lambda a, b, n, g=.45, h=420: rein(mus, flaeche(list(n), b - a + .8, h, .08), a, g)
harfe = lambda s, f, sch=.08, g=.5: [rein(mus, zupf(n, 2.4, .7), s + i * sch, g, .3 + .4 * i / len(f)) for i, n in enumerate(f)]
MEL = (74, 79, 78, 79, 83, 81, 79, 0, 76, 81, 80, 81, 84, 83, 81, 0, 83, 86, 83, 79, 81, 84, 81, 78, 79, 83, 79, 74, 76, 78, 79, 0)
BASS = (43, 43, 48, 45, 50, 48, 50, 43); QU = ((55, 59, 62), (55, 59, 62), (55, 60, 64), (57, 60, 64), (57, 62, 66), (55, 60, 64), (54, 57, 62), (55, 59, 62))
def tanz(a, b, g=.7, sch=.19, solo="kl", tr=0, von=0, kast=False):
    s, i = a, von
    while s < b - .12:
        t_ = (i // 4) % 8
        if i % 4 == 0: rein(mus, zupf(BASS[t_] + tr, 1.0, .3), s, g * 1.2, .4)
        if i % 4 == 2: [rein(mus, zupf(n + tr, .6, .5), s, g * .42, .6) for n in QU[t_]]
        n = MEL[i % 32]
        if n and solo == "kl": rein(mus, hammer(n + tr, .55), s, g * .8, .4)
        if n and solo == "fa" and i % 2 == 0: rein(mus, fagott(n - 24 + tr, sch * 1.7), s, g * .85, .6)
        if n and solo == "beide": rein(mus, hammer(n + tr, .5), s, g * .65, .35); (i % 2 == 0) and rein(mus, fagott(n - 24 + tr, sch * 1.6), s, g * .6, .7)
        if kast and i % 4 in (0, 2, 3): klick(s, g * .6, 2100 if i % 4 else 1500)
        i += 1; s += sch
def klage(a, folge, g=.8): [rein(mus, cello(n, l + .25), a + s, g, .45) for s, n, l in folge]
wuff = lambda s, g=1.0: [rein(ger, fil(saege(150 - 30 * i, int(.16 * SR), 4, .5), [300, 1300], "band") * np.sin(np.pi * zeit(.16) / .16), s + i * .24, g, .5) for i in range(2)]
# Cambridge
brumm(.05, 1.0, 1.2); pauke(.02, 1.0); tanz(z("s02") - .55, z("s05"), .75); schritte(z("s02") + .1, 3, .7); harfe(z("s04"), (67, 71, 74, 79, 83, 86), .07, .4)
tanz(z("s05"), z("s06"), .8, .18, "beide", 5); wuff(z("s05") + .25, 1.0); flat(z("s06"), z("s07"), (43, 50, 56), .5); [rein(mus, hammer(n, .8), z("s06") + .1 + i * .4, .5) for i, n in enumerate((67, 66, 63, 62, 60, 59))]; V = W_("verboten"); schlag_holz(V, 1.4); pauke(V, 1.2, 38)
tanz(z("s07"), z("s08"), .5, .21, None); [rein(mus, fagott(n, .3), z("s07") + .1 + i * .42, .6) for i, n in enumerate((43, 47, 50, 47, 45, 48, 50))]; stoff(z("s07"), .6, .6); V = W_("Über Bären"); tanz(z("s08"), V, .5, .19); brumm(W_("nichts") + .1, .9, 1.1)
tanz(z("s09"), z("s10"), .55, .2, "kl", -5); [stoff(z("s09") + .5 + i * .8, .3, .4) for i in range(4)]
flat(z("s10"), z("s12"), (43, 50, 55, 59), .5); [rein(mus, hammer(n, 1.4), z("s10") + .1 + i * .46, .5, .4) for i, n in enumerate((74, 71, 67, 71, 72, 76, 74, 71, 67, 74))]; brumm(z("s11") + .7, 1.2, .9)
[rein(mus, fagott(n, .26), z("s12") + .1 + i * .3, .8) for i, n in enumerate((55, 55, 54, 0, 55, 55, 54, 0, 50, 51, 50)) if n]; tanz(z("s13"), z("s14"), .7, .17); tanz(z("s14"), z("s15"), .85, .19, "fa", 0, 0, True); pauke(z("s15"), 1.3, 40); menge_ruf(z("s15") + .2, 2.6, .5); tanz(z("s15"), z("s16"), .5, .2, None, -2)
flat(z("s16"), z("s17"), (43, 50, 55, 62), .5); [rein(mus, glocke(hz(n), 2), z("s16") + .2 + i * .55, .3) for i, n in enumerate((83, 79, 86, 81))]; [brumm(z("s16") + .3 + i * 1.3, 1.0, .7) for i in range(2)]; tanz(z("s17"), z("s18"), .6, .17); tanz(z("s18"), z("s19") - .2, .75, .19, "beide"); schlag_holz(z("s18") + 1.6, 1.0)
# Newstead und Boatswain
flat(z("s19"), z("s21"), (40, 47, 55, 59), .55); [rein(mus, hammer(n, 1.6), z("s19") + .2 + i * .6, .5) for i, n in enumerate((71, 76, 79, 78, 76, 71, 74, 72, 71))]; schritte(z("s19") + .2, 5, .5); regen(z("s20"), z("s21") - z("s20"), .6); wind(z("s20"), 2.6, .6)
tanz(z("s21"), z("s22") - .1, .9, .165, "beide", 5, 0, True); wuff(z("s21") + .3); wuff(z("s21") + 1.7)
regen(z("s22"), z("s23") - z("s22"), .8); klage(z("s22"), ((.1, 52, 1.2), (1.3, 51, 1.0), (2.3, 47, 1.7))); flat(z("s22"), z("s25"), (40, 46, 52), .55); herz(z("s23"), z("s25"), 1.0, .85); donner(z("s23"), .7, 2.4); pauke(z("s24"), 1.4, 36); rein(mus, blech(34, 1.8), z("s24") + .5, .7)
klage(z("s25"), ((.1, 55, .8), (.9, 59, .8), (1.7, 57, .6), (2.3, 52, .9))); flat(z("s25"), z("s27"), (40, 47, 55), .45); klage(z("s26"), ((.3, 50, .9), (1.2, 47, 1.4))); rein(mus, glocke(hz(76), 4), z("s26") + .1, .5); kette(z("s26") + .1, .4)
tanz(z("s27"), z("s28"), .5, .22, "fa", -3); [stoff(z("s27") + i * .22, .7, .4) for i in range(6)]; flat(z("s28"), z("s30"), (43, 50, 55, 59), .5); [rein(ger, sum(np.sin(TAU * f * zeit(.3)) * np.exp(-zeit(.3) / d) for f, d in ((2900, .05), (4300, .03), (1450, .04))) * .3, z("s28") + .26 + i * 1.047, 1.0) for i in range(4)]; wind(z("s29"), 3.2, .5); rein(mus, glocke(hz(67), 5), z("s29"), .5)
# Die Inschrift: Cello und Chor
flat(z("s30"), z("s34"), (43, 50, 59, 62), .5); rein(mus, chor((62, 67, 71), z("s34") - z("s30"), 1), z("s30"), .7); d_ = z("s31") - z("s30"); klage(z("s30"), ((.1, 62, 1.0), (1.1, 59, d_ - 1.1), (d_, 60, 1.0), (d_ + 1.0, 64, 1.1), (z("s32") - z("s30"), 66, 1.3), (z("s33") - z("s30"), 67, 1.6), (z("s33") - z("s30") + 1.6, 62, 1.0), (z("s33") - z("s30") + 2.6, 55, 1.2))); wasser(z("s31"), d_, .8); donner(z("s32"), .7, 1.4)
tanz(z("s34"), z("s36") - .15, .55, .2, "kl")
# Italien und der Zoo
S_ = z("s36"); pauke(S_, 1.2); [rein(mus, hammer(n, .8), S_ + i * .22, .8) for i, n in enumerate((69, 73, 76, 81, 85, 88))]; brumm(S_ + 1.3, .5, .8); harfe(z("s37"), (57, 61, 64, 69, 73, 76, 81), .1, .5); tanz(z("s37") + .3, z("s38"), .75, .185, "kl", 2, 0, True); tanz(z("s38"), z("s40"), .7, .18, "beide", 2, 8, True); schlag_holz(z("s38") + .05, 1.0)
tanz(z("s40"), z("s46"), .7, .165, "kl", 7, 0, True); [schlag_holz(z("s40") + .05 + i * .19, .8) for i in range(7)]; wuff(z("s41") + .1); [rein(ger, np.sin(TAU * np.cumsum(900 + 500 * np.sin(TAU * 7 * zeit(.5))) / SR) * np.sin(np.pi * zeit(.5) / .5) * .16, z("s42") + .1 + i * .55, .9) for i in range(2)]; rein(ger, np.sin(TAU * np.cumsum(620 + 260 * np.sin(np.pi * zeit(.7) / .7)) / SR) * np.sin(np.pi * zeit(.7) / .7) * .2, z("s42") + 1.4, .9)
[rein(ger, fil(saege(420, int(.2 * SR), 4, .7), [700, 2200], "band") * np.sin(np.pi * zeit(.2) / .2), W_("eine Krähe") + i * .3, .8) for i in range(2)]
tanz(z("s46"), z("s47"), 1.0, .14, "beide", 7, 0, True); wuff(z("s46") + .4); wuff(z("s46") + 1.9, .7); [rein(mus, hammer(n, .6), z("s47") + .1 + i * .3, .6) for i, n in enumerate((76, 0, 74, 0, 73, 0, 71, 70, 69)) if n]; harfe(z("s48"), (57, 61, 64, 69, 73, 76, 81, 85), .13, .55); tanz(z("s48") + .4, z("s50") - .3, .75, .185, "fa", 2, 0, True); klick(z("s49") + 1.6, 1.0, 1300)
# Heimkehr
flat(z("s50"), z("s52"), (40, 47, 55, 59), .5); klage(z("s50") + .1, ((0, 59, 1.2), (1.2, 57, 1.2), (2.4, 55, 1.2))); [rein(mus, hammer(n, 1.8), z("s50") + .3 + i * .7, .4) for i, n in enumerate((71, 67, 71, 74, 72))]; rein(mus, glocke(262, 5), z("s51") + .1, .8); rein(mus, glocke(220, 5), z("s51") + 1.6, .7); wind(z("s51"), 3, .5)
tanz(z("s52"), z("s54") - .2, .7, .2, "kl"); wuff(z("s52") + 1.5, .8); [rein(mus, hammer(n, .7), z("s53") + .6 + i * .13, .6) for i, n in enumerate((67, 71, 74, 79, 83, 86))]
tanz(z("s54"), z("s55"), .75, .19, "beide"); wuff(z("s54") + .3, .7); E_ = z("s55"); flat(E_, T - .6, (43, 50, 55, 59, 62), .5); [rein(mus, hammer(n, 1.8), E_ + .1 + i * .34, .55) for i, n in enumerate((79, 83, 81, 79, 74, 76, 78, 79, 0, 83, 86, 91)) if n]; rein(mus, chor((62, 67, 71, 74), T - E_ - .2, 1), E_, .5); brumm(R.ENDE + 1.3, 1.2, 1.2); pauke(R.ENDE + 1.3, .9, 38)
mischen(stille=[(z("s26") - .5, z("s26"))], abstand=23)
