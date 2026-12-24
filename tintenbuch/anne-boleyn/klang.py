"""Komposition Anne Boleyn: einsame Laute, Kirchenorgel, geriebenes Glas, ferne Totenglocke (d-Moll), am Schluss Orgel in D-Dur. Kein Trommelmarsch, kein Klavier."""
import os, sys
from pathlib import Path
os.environ["TINTE_ORDNER"] = str(Path(__file__).resolve().parent); sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from toene import *
hieb = W_("Hieb"); lach = W_("Und lacht") + .36
# Beginn, Grundton, Akkord
AB = [(0, 38, [50, 57, 65]), (Z["a02"], 38, [50, 53, 57]), (Z["a03"], 34, [46, 53, 62]), (Z["a04"], 31, [43, 50, 58]), (Z["a05"], 33, [45, 52, 61]), (Z["a06"], 38, [50, 57, 65]), (Z["a07"], 34, [46, 52, 58]), (Z["a08"], 31, [43, 50, 58]), (Z["a10"], 33, [45, 52, 60]), (Z["a11"], 33, [45, 51, 57]),
      (Z["a13"], 38, [50, 57, 62]), (Z["a14"], 36, [48, 55, 63]), (Z["a15"], 34, [46, 53, 62]), (Z["a16"], 31, [43, 50, 58]), (Z["a18"], 33, [45, 52, 61]), (lach, 32, [44, 50, 56]), (Z["a19"], 38, [50, 57, 65]), (Z["a20"], 36, [48, 55, 64]), (Z["a21"], 34, [46, 53, 62]), (Z["a22"], 31, [43, 50, 58]), (Z["a23"], 33, [45, 52, 57]), (Z["a24"], 33, [45, 52, 61]),
      (hieb, 26, [38, 45, 50]), (Z["a26"], 38, [50, 53, 57]), (Z["a27"], 34, [46, 53, 58]), (Z["a28"], 31, [43, 50, 58]), (Z["a29"], 33, [45, 52, 61]), (Z["a30"], 34, [46, 53, 62]), (W_("England"), 33, [45, 52, 61]), (Z["a31"], 38, [50, 57, 66])]
akk = lambda z: next(x[2] for x in reversed(AB) if x[0] <= z + .01)
for i, (s, g, ak) in enumerate(AB):
    e = AB[i + 1][0] if i + 1 < len(AB) else T; l = e - s + 1.2; rein(mus, flaeche([g, g + 12], l, 220), s, .42)
    if Z["a07"] <= s < Z["a14"] or s >= Z["a19"] and s < Z["a24"] or s >= Z["a30"]: rein(mus, orgel([g, *ak], l), s, .34 if s < Z["a30"] else .46)
# Laute: gebrochene Akkorde im Dreiertakt; schweigt vor dem Hieb
def laute(a, b, g, sch=.34, muster=(0, 1, 2, 1, 2, 1)):
    z, k = a, 0
    while z < b - .2: n = akk(z)[muster[k % 6]] + 12 * (k % 6 != 0); rein(mus, zupf(n, 2.4, .45), z, g * (1.35 if k % 6 == 0 else .8), .3 + .4 * (k % 2)); z += sch * rng.uniform(.97, 1.03); k += 1
laute(.05, Z["a02"], .5, .30); laute(Z["a02"], Z["a07"], .46); laute(Z["a14"], Z["a16"], .42, .42); laute(Z["a16"], Z["a18"], .34, .5, (0, 2, 1, 2, 1, 2)); laute(Z["a26"], Z["a28"], .4, .42); laute(Z["a28"], Z["a30"], .44, .46, (0, 1, 2, 2, 1, 2)); laute(Z["a30"], T - 2.6, .42, .34)
# Melodie der Laute oben, klagend
for s, n in ((Z["a02"] + .2, 74), (Z["a02"] + 1.2, 77), (Z["a02"] + 2.0, 76), (Z["a03"] + .2, 74), (Z["a03"] + 1.4, 70), (Z["a05"] + .1, 73), (Z["a05"] + 1.1, 76), (Z["a16"] + .3, 74), (Z["a16"] + 2.0, 70), (Z["a16"] + 3.3, 69), (Z["a28"] + .3, 74), (Z["a28"] + 1.6, 70), (Z["a29"], 73), (Z["a30"] + .2, 77), (Z["a30"] + 1.4, 74), (Z["a31"] + .1, 78), (Z["a31"] + 1.3, 81)): rein(mus, zupf(n, 3, .6), s, .6, .6)
for s, n, l, g in ((0, 86, 4, .22), (Z["a08"], 81, 5, .26), (lach, 92, 2.4, .4), (Z["a23"], 85, 3.4, .34), (Z["a24"], 88, 2.4, .36), (hieb + .1, 86, 5, .3), (Z["a30"], 86, 5, .2)): rein(mus, glas(n, l), s, g, .7)
rein(mus, chor([50, 57, 62], Z["a23"] - Z["a21"], 0), Z["a21"], .5); rein(mus, chor([50, 57, 62, 66], T - Z["a31"], 1), Z["a31"], .6)
# Totenglocke und Schläge
for s, g in ((Z["a02"], .55), (Z["a08"], .6), (Z["a19"], .8), (Z["a20"], .7), (Z["a26"] + .1, .8), (R.ENDE + .55, .6)): rein(tro, glocke(146.8, 6), s, g * .7)
for s, g in ((W_("Ehebruch"), .7), (W_("Inzest"), .8), (W_("Verrat"), 1.0), (Z["a11"], .8), (W_("enthaupten"), 1.0), (Z["a13"], 1.0), (hieb, 1.5), (Z["a31"], .9)): rein(tro, trommel(36, 2.4, .5), s, g)
br = Z["a08"]; [rein(tro, trommel(44, 1.2, .4), s, .55) for s in (br + .7, br + 1.15, br + 1.55, br + 1.95, W_("Bruder") + .35)]
herz(Z["a23"], hieb - .5, .6, .86); [sog(s, .3, .9) for s in (Z["a11"], Z["a13"], Z["a31"])]
# Geräusche
wind(0, 3.8, .3); wasser(Z["a02"], Z["a03"] - Z["a02"], .3); kette(Z["a03"] + .2, .6); stoff(W_("Rom gebrochen") + .24, 1.5, .8); [knarz(Z["a05"] + .1 + k * 1.15, .9, .7) for k in range(2)]
feuer(Z["a11"], Z["a13"] - Z["a11"], .7); klinge(W_("enthaupten"), .8); klinge(Z["a13"] + .1, .7); wind(Z["a14"], Z["a15"] - Z["a14"], .6); schritte(Z["a14"] + .1, 4, .5, .62); tuer(Z["a15"] - .3, .4); schritte(Z["a19"] + .1, 6, .6, .5)
for a, b, g in (("a19", "a21", .5), ("a21", "a23", .3), ("a23", "a25", .45)): wind(Z[a], Z[b] - Z[a], g)
stoff(Z["a24"] + .2, .7); klinge(hieb - .06, 1.5)
for i in range(18): z = hieb + .45 + rng.uniform(0, 1.0); rein(ger, sum(np.sin(TAU * f * zeit(.12)) for f in rng.uniform(1800, 4200, 3)) * np.exp(-zeit(.12) / .014) * .3, z, rng.uniform(.3, .8), rng.uniform(.2, .8))       # Perlen auf Holz
schlag_holz(Z["a26"] + .15, .8); schritte(Z["a29"] + .2, 3, .4, .6)

mischen(stille=[(Z["a25"], hieb), (Z["a16"] - .5, Z["a16"] + .1)], abstand=23.0)
