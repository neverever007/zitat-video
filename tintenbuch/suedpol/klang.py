"""Komposition Südpol: tiefer Chor, einzelne Harfe, klagendes Cello, viel Polarwind (h-Moll), am Schluss Aufhellung nach D-Dur. Kein Marsch, kein Klavier, keine Orgel."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
kreuz = W_("Und ein Kreuz") + .4; buch_ = W_("Und das Tagebuch")
# Beginn, Grundton, Akkord
AB = [(0, 35, [47, 54, 62]), (Z["s02"], 31, [43, 50, 59]), (Z["s03"], 35, [47, 54, 62]), (Z["s04"], 28, [40, 47, 55]), (Z["s05"], 38, [50, 57, 66]), (Z["s06"], 30, [42, 48, 54]), (Z["s08"], 31, [43, 50, 59]), (Z["s09"], 30, [42, 49, 57]), (Z["s10"], 35, [47, 53, 59]), (Z["s11"], 28, [40, 47, 55]), (Z["s12"], 31, [43, 50, 58]), (Z["s13"], 30, [42, 49, 57]),
      (Z["s14"], 35, [47, 54, 62]), (Z["s16"], 28, [40, 46, 55]), (Z["s18"], 31, [43, 50, 59]), (Z["s19"], 35, [47, 54, 62]), (Z["s20"], 28, [40, 47, 55]), (Z["s22"], 30, [42, 48, 54]), (Z["s24"], 31, [43, 50, 59]), (Z["s25"], 35, [47, 54, 62]), (Z["s26"], 28, [40, 47, 55]), (Z["s27"], 30, [42, 48, 57]), (Z["s29"], 31, [43, 50, 59]), (Z["s30"], 33, [45, 52, 61]), (kreuz, 38, [50, 57, 66]), (Z["s32"], 31, [43, 50, 59]), (Z["s34"], 35, [47, 54, 62]), (W_("langsam"), 38, [50, 57, 66])]
akk = lambda z: next(x[2] for x in reversed(AB) if x[0] <= z + .01)
for i, (s, g, ak) in enumerate(AB):
    e = AB[i + 1][0] if i + 1 < len(AB) else T; l = e - s + 1.4; rein(mus, flaeche([g, g + 12], l, 200), s, .55); rein(mus, chor(ak, l, i % 2), s, .30 if s < Z["s26"] else .42)
# Harfe: wenige, weit fallende Töne
def harfe(a, b, g, sch=.62, muster=(2, 1, 0, 2, 0, 1)):
    z, k = a, 0
    while z < b - .3: rein(mus, zupf(akk(z)[muster[k % 6]] + 12, 3.2, .3), z, g * (1.25 if k % 3 == 0 else .8), .3 + .4 * (k % 2)); z += sch; k += 1
harfe(.1, Z["s02"], .5); harfe(Z["s03"], Z["s06"], .46, .5); harfe(Z["s09"], Z["s10"], .4, .72); harfe(Z["s11"], Z["s13"], .42, .74); harfe(Z["s14"], Z["s15"], .4, .8); harfe(Z["s18"] + .6, Z["s20"], .42, .92); harfe(Z["s24"], Z["s26"], .4, .86); harfe(Z["s26"], Z["s27"], .44, .6); harfe(Z["s29"], T - 2.4, .46, .7, (0, 1, 2, 1, 2, 0))
for s, n, l, g in ((Z["s05"], 62, 3.4, .45), (Z["s09"], 57, 2.8, .45), (Z["s12"], 58, 2.7, .5), (Z["s14"], 59, 3.6, .5), (Z["s18"], 62, 3.0, .5), (Z["s18"] + 2.8, 59, 3.6, .5), (Z["s24"], 55, 2.4, .45), (Z["s25"], 54, 3.2, .5), (Z["s29"], 59, 3.4, .45), (Z["s30"] + .2, 57, 2.3, .45), (kreuz, 62, 3.0, .5), (Z["s32"], 59, 3.2, .45), (Z["s34"], 54, 3.0, .45), (Z["s34"] + 3.0, 50, 4.0, .4)): rein(mus, cello(n, l), s, g, .42)
# ferne dumpfe Schläge auf die harten Wechsel
for s, g in ((Z["s02"], .9), (Z["s06"], 1.1), (Z["s10"], 1.2), (Z["s16"], 1.2), (Z["s22"], .9), (Z["s27"], 1.0), (kreuz, .9), (R.ENDE + .5, .5)): rein(tro, trommel(32, 2.8, .35), s, g)
for s in (Z["s06"], Z["s10"], Z["s16"], Z["s27"]): sog(s, .3, 1.0)
herz(Z["s13"], Z["s15"], .5, 1.05); herz(Z["s22"], Z["s25"], .5, 1.25)
# Geräusche: Wind in allen Stärken, Schritte im Schnee, Plane, Eis
def schnee(s, n, g, sch=.6): [rein(ger, fil(rau(.3), [900, 5200], "band") * np.sin(np.pi * zeit(.3) / .3) ** 2 * (.5 + .5 * np.abs(fil(rau(.3), 60, "low")) * 12).clip(0, 1.3), s + i * sch, g * (1, .8)[i % 2], .35 + .3 * (i % 2)) for i in range(n)]
def plane(s, l, g):   # flatternde Zeltplane
    for z in np.arange(s, s + l - .3, .17): rein(ger, fil(rau(.13), [140, 1300], "band") * np.exp(-zeit(.13) / .03), z + rng.uniform(-.03, .03), g * rng.uniform(.4, 1), rng.uniform(.3, .7))
def eis(s, g): q = zeit(2.2); rein(ger, np.sin(TAU * np.cumsum(70 + 420 * np.exp(-q / .10)) / SR) * np.exp(-q / .5) + .4 * fil(rau(2.2), [300, 2400], "band") * np.exp(-q / .05), s, g)
wind(0, Z["s09"], .45); wind(Z["s09"], Z["s10"] - Z["s09"], .2); wind(Z["s10"], Z["s13"] - Z["s10"], .6); wind(Z["s13"], Z["s16"] - Z["s13"], .28); wind(Z["s16"], Z["s18"] - Z["s16"], 1.1); wind(Z["s18"], Z["s20"] - Z["s18"], .8); wind(Z["s20"], Z["s22"] - Z["s20"], .7); wind(Z["s22"], Z["s24"] - Z["s22"], .9); wind(Z["s24"], Z["s26"] - Z["s24"], .35); wind(Z["s26"], Z["s32"] - Z["s26"], .3)
schnee(Z["s04"], 8, .5, .56); plane(Z["s06"], 2.2, .5); plane(Z["s08"], 2.2, .4); schnee(Z["s11"], 4, .5); plane(Z["s16"], Z["s17"] - Z["s16"], .7); schnee(Z["s18"] + .3, 6, .5, .62); schnee(Z["s20"], 3, .5); plane(Z["s22"], Z["s24"] - Z["s22"], .7); schnee(Z["s26"], 6, .5, .6); stoff(Z["s29"] + .5, .5, 2.4); stoff(Z["s17"], .5); schlag_holz(kreuz, .7)
eis(Z["s32"], .45); eis(Z["s32"] + 1.9, .3); wasser(Z["s34"], T - .4 - Z["s34"], .5); eis(Z["s34"] + .1, .5)

mischen(stille=[(Z["s19"] - .1, Z["s19"] + 1.6), (Z["s25"] - .5, Z["s25"])], abstand=23.0)
