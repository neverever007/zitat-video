"""Bildsprache der Wort-Filme: Aus einer Zeile Drehbuch wird eine Einstellung im Tintenbuch-Stil.
  <grund>[/<kulisse>]: <ding> [angaben] [l|m|r|lo|ro|hinten] [~bewegung]; <ding> ...
Beispiel: abend/dorf: opa froh l; buch r ~fall
Angaben in "Anführungszeichen" sind Text im Bild, "/" trennt Zeilen. Verfügbares steht in GRUND, KULISSE, MENSCH und DING."""
import re, zlib
from figuren import *

EIS, WEISS, GRAU, GRUEN_ = (206, 226, 236), (246, 246, 240), (120, 124, 136), (88, 150, 96)
GRUND = {"tag": lambda s: suedsee(1.0, s), "blau": lambda s: tuerk(1.0, s), "gelb": lambda s: papaya(.95, s), "rot": lambda s: hibis(.95, s), "nacht": lambda s: nachtb(1.15, s),
         "abend": lambda s: abend(1.0, s), "gruen": lambda s: gruen(1.1, s), "honig": lambda s: honig(1.0, s), "rose": lambda s: rose(1.0, s),
         "grau": lambda s: grund((122, 138, 164), (66, 64, 92), s, .38), "eis": lambda s: grund((150, 192, 214), (222, 232, 236), s, .22)}


def fl(e, f, pts, col, rund=False, k=.62, an=.3):
    """Fläche mit Schattenseite rechts"""
    q = np.asarray(pts, float); p = e.f(f(pts), col, rund); x0, x1 = q[:, 0].min(), q[:, 0].max(); xa = x0 + (x1 - x0) * (1 - an); y0, y1 = q[:, 1].min() - 9, q[:, 1].max() + 9
    e.in_(p, f([(xa, y0), (x1 + 9, y0), (x1 + 9, y1), (xa - (x1 - x0) * .08, y1)]), mal(col, k), False); return p
rk = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def passt(t, b, von=150, bis=30, fo=FB): return next((g for g in range(von, bis, -4) if fo(g).getlength(t) <= b), bis)


# ── Dinge, Mitte (0, 0), rund 480 groß ──
def buch(e, f, *a):
    for v in (-1, 1): e.f(f([(0, -120), (v * 150, -170), (v * 300, -130), (v * 300, 170), (v * 150, 130), (0, 180)]), HIB2 if v < 0 else mal(HIB2, .7), False); q = e.f(f([(0, -140), (v * 140, -186), (v * 278, -150), (v * 278, 140), (v * 140, 104), (0, 156)]), PAPIER if v < 0 else mal(PAPIER, .82), False); [e.s(f([(v * 40, y), (v * 140, y - 34), (v * 246, y - 10)]), 7 * f.s, TINTE) for y in range(-80, 110, 40)]
    e.s(f([(0, -140), (0, 170)]), 9 * f.s, PAPIER2, False, False)
def stapel(e, f, *a):
    for i, (x, b, c) in enumerate(((0, 230, HIB), (20, 210, SEE), (-20, 220, PAP2), (10, 180, PALM))): y = 200 - i * 86; fl(e, f, rk(x - b, y - 80, x + b, y), c); e.f(f(rk(x + b - 26, y - 68, x + b + 4, y - 12)), CREME, False); e.f(f(rk(x - b + 40, y - 80, x - b + 64, y)), OCKER, False)
def brief(e, f, *a): fl(e, f, rk(-270, -170, 270, 170), PAPIER, k=.86); e.s(f([(-270, -170), (0, 40), (270, -170)]), 10 * f.s, PAPIER2, False, False); e.f(f(kreis(0, 40, 46)), HIB); e.f(f(kreis(0, 40, 30)), HIB2)
def kerze_(e, f, *a): x, y = f([(0, -60)])[0]; e.f(f(kreis(0, 215, 130, 30)), OCKER); kerze(e, None, x, y, 270 * f.s, 90 * f.s); e.f(f([(-24, -80), (-34, -140), (0, -230), (34, -140), (24, -80), (0, -62)]), (255, 176, 70)); e.f(f([(-12, -84), (-14, -124), (0, -170), (14, -124), (12, -84)]), (255, 240, 200))
def uhr(e, f, t="12:00", *a):
    h, m = [int(x) for x in t.split(":")]; e.f(f(kreis(8, 10, 236, n=40)), SCHWARZ); fl(e, f, kreis(0, 0, 230, n=40), OCKER, True); e.f(f(kreis(0, 0, 196, n=40)), CREME)
    for i in range(12): q = i * math.pi / 6; e.s(f([(math.sin(q) * 160, -math.cos(q) * 160), (math.sin(q) * 184, -math.cos(q) * 184)]), 12 * f.s, TINTE, False, False)
    for w, l, d in (((h % 12 + m / 60) * math.pi / 6, 100, 22), (m * math.pi / 30, 150, 14)): e.s(f([(0, 0), (math.sin(w) * l, -math.cos(w) * l)]), d * f.s, HIB2, False, False)
    e.f(f(kreis(0, 0, 18)), TINTE)
def glas(e, f, *a):
    e.f(f([(-90, -230), (90, -230), (76, -40), (30, 20), (-30, 20), (-76, -40)]), (226, 236, 236), False); q = e.f(f([(-80, -170), (80, -170), (70, -46), (26, 10), (-26, 10), (-70, -46)]), (250, 206, 96), False); [e.f(f(kreis(x, y, 9)), CREME) for x, y in ((-30, -60), (10, -110), (36, -80), (-10, -140), (-40, -120))]; e.s(f([(0, 14), (0, 200)]), 18 * f.s, (226, 236, 236), False, False); e.f(f(kreis(0, 206, 100, 20)), (226, 236, 236))
def krug(e, f, *a): e.s(f([(150, -90), (260, -70), (250, 90), (150, 110)]), 40 * f.s, OCKER, True, False); p = fl(e, f, rk(-150, -150, 150, 210), (226, 160, 60)); [e.in_(p, f(rk(x, -140, x + 22, 200)), mal((226, 160, 60), .75), False) for x in (-90, -20, 50)]; [e.f(f(kreis(x, -160 + (i % 2) * 20, 62, 50)), CREME) for i, x in enumerate((-120, -50, 20, 90, 140))]
def handy(e, f, t="", *a): e.f(f(rk(-150, -270, 150, 270)), TINTE, False); fl(e, f, rk(-130, -240, 130, 230), (222, 240, 236), k=.9); schreib(e, f, t or "?", 220, 0, HIB2)
def schreib(e, f, t, b, y=0, col=TINTE, von=150, fo=FB):
    Z = t.split("/"); g = min(passt(z, b, von, 30, fo) for z in Z); [ft(e, f, 0, y + (i - (len(Z) - 1) / 2) * g * 1.06, z, g, col, fo=fo) for i, z in enumerate(Z)]
def krone(e, f, *a): p = fl(e, f, [(-200, 150), (-240, -120), (-110, 0), (0, -190), (110, 0), (240, -120), (200, 150)], (255, 206, 90)); [e.f(f(kreis(x, y, 26)), c) for x, y, c in ((-240, -130, HIB), (0, -200, SEE), (240, -130, HIB))]; [e.f(f(kreis(x, 100, 24)), c) for x, c in ((-110, SEE), (0, HIB), (110, SEE))]
def kreuz_(e, f, *a): [e.s(f([(-190 * v, -190), (190 * v, 190)]), 76 * f.s, HIB, False, False) for v in (-1, 1)]
def haken(e, f, *a): e.s(f([(-200, 10), (-60, 160), (210, -180)]), 76 * f.s, PALM, False, False)
def frage(e, f, t="?", *a): ft(e, f, 6, 8, t, 460, SCHWARZ); ft(e, f, 0, 0, t, 460, PAP)
def herz(e, f, *a): fl(e, f, [(0, 210), (-230, -20), (-210, -170), (-90, -210), (0, -110), (90, -210), (210, -170), (230, -20)], HIB, True)
def note(e, f, *a): e.s(f([(-60, 140), (-60, -190), (170, -240), (170, 90)]), 26 * f.s, TINTE, False, False); e.s(f([(-60, -150), (170, -200)]), 44 * f.s, TINTE, False, False); [e.f(f(kreis(x, y, 70, 52)), TINTE) for x, y in ((-116, 150), (114, 100))]
def stern_(e, f, *a): q = [((230 if k % 2 == 0 else 100) * math.sin(k * math.pi / 5), -(230 if k % 2 == 0 else 100) * math.cos(k * math.pi / 5)) for k in range(10)]; fl(e, f, q, (255, 214, 110))
def flocke(e, f, *a):
    for i in range(6):
        g = lambda p, i=i: f([(x * math.cos(i * 1.0472) - y * math.sin(i * 1.0472), x * math.sin(i * 1.0472) + y * math.cos(i * 1.0472)) for x, y in p]); e.s(g([(0, 0), (0, -230)]), 22 * f.s, WEISS, False, False)
        for y in (-90, -160): [e.s(g([(0, y), (v * 60, y - 56)]), 16 * f.s, WEISS, False, False) for v in (-1, 1)]
def zapfen(e, f, *a): e.f(f(rk(-280, -250, 280, -190)), WEISS, False); [fl(e, f, [(x - 38, -200), (x + 38, -200), (x + 6, -200 + l), (x - 6, -200 + l)], EIS, k=.7) for x, l in ((-230, 230), (-140, 380), (-50, 280), (40, 440), (130, 260), (220, 350))]
def schneemann(e, f, *a):
    fl(e, f, kreis(0, 130, 170, 150), WEISS, True, .78); fl(e, f, kreis(0, -110, 110, 104), WEISS, True, .78); [e.f(f(kreis(x, y, 13)), TINTE) for x, y in ((-36, -130), (36, -130), (0, 60), (0, 120), (0, 180))]; e.f(f([(0, -112), (100, -92), (0, -84)]), PAP2, False); e.s(f([(-40, -60), (0, -44), (40, -60)]), 9 * f.s, TINTE); e.f(f(rk(-80, -310, 80, -196)), TINTE, False); e.f(f(rk(-130, -210, 130, -186)), TINTE, False); [e.s(f([(v * 150, 80), (v * 260, -20), (v * 290, -80)]), 14 * f.s, BRETT2) for v in (-1, 1)]
def haus_(e, f, *a):
    fl(e, f, rk(-210, -60, 210, 230), (222, 178, 120)); fl(e, f, [(-260, -50), (0, -270), (260, -50)], HIB); e.f(f([(-262, -52), (0, -272), (262, -52), (240, -40), (0, -226), (-240, -40)]), WEISS, False); fl(e, f, rk(-50, 70, 50, 230), BRETT2); [(e.f(f(rk(x - 44, -10, x + 44, 80)), (255, 214, 120), False), e.s(f([(x, -10), (x, 80)]), 9 * f.s, BRETT2, False, False)) for x in (-130, 130)]; e.f(f(rk(110, -250, 160, -130)), BRETT2, False)
def kirche(e, f, *a): fl(e, f, rk(-60, -30, 250, 230), (226, 208, 176)); fl(e, f, [(-80, -30), (40, -150), (240, -150), (280, -30)], (120, 60, 56)); fl(e, f, rk(-210, -120, -50, 230), (238, 222, 190)); fl(e, f, [(-230, -120), (-130, -330), (-30, -120)], (72, 74, 104)); [e.s(f(p), 12 * f.s, OCKER, False, False) for p in ([(-130, -400), (-130, -325)], [(-155, -378), (-105, -378)])]; [e.f(f(bogen(x, y, 24, 90)), (72, 60, 84)) for x, y in ((-130, 0), (20, 130), (100, 130), (180, 130))]; e.f(f(bogen(-130, 230, 36, 130)), BRETT2)
def zelt(e, f, *a): fl(e, f, [(-290, 210), (0, -230), (290, 210)], PAP2); e.f(f([(-80, 210), (0, -120), (80, 210)]), (60, 34, 44), False); e.s(f([(-20, -260), (0, -230), (20, -260)]), 12 * f.s, BRETT2, False, False); [e.s(f([(v * 200, 70), (v * 330, 220)]), 7 * f.s, CREME, False, False) for v in (-1, 1)]
def koffer(e, f, *a): e.s(f([(-80, -130), (-70, -210), (70, -210), (80, -130)]), 26 * f.s, BRETT2, False, False); fl(e, f, rk(-260, -130, 260, 190), BRETT); [e.f(f(rk(x - 22, -130, x + 22, 190)), OCKER, False) for x in (-150, 150)]; e.f(f(rk(-60, -20, 50, 60)), SEE, False); e.f(f(kreis(60, 110, 46)), HIB)
def schild(e, f, a="Alt", b="Neu", *r):
    e.f(f(rk(-16, -250, 16, 260)), BRETT2, False)
    for v, y, t, c in ((-1, -160, a, PAP), (1, -20, b, CREME)): fl(e, f, [(-v * 160, y - 60), (v * 170, y - 60), (v * 260, y), (v * 170, y + 60), (-v * 160, y + 60)], c, k=.85); ft(e, f, v * 14, y, t, passt(t, 290, 90), TINTE)
def kompass(e, f, *a): e.f(f(kreis(8, 10, 240, n=40)), SCHWARZ); fl(e, f, kreis(0, 0, 232, n=40), OCKER, True); e.f(f(kreis(0, 0, 194, n=40)), CREME); [ft(e, f, x, y, t, 66) for x, y, t in ((0, -146, "N"), (0, 146, "S"), (146, 0, "O"), (-146, 0, "W"))]; e.f(f([(-26, 14), (90, -110), (26, -14)]), HIB, False); e.f(f([(-26, 14), (-90, 110), (26, -14)]), TINTE, False)
def erde(e, f, *a):
    p = fl(e, f, kreis(0, 0, 240, n=44), SEE, True, .66)
    for q in ([(-60, -230), (60, -170), (30, -60), (-70, -20), (-150, -90), (-160, -180)], [(-60, 20), (50, 60), (60, 160), (-20, 230), (-80, 130)], [(140, -120), (260, -60), (250, 90), (150, 60), (110, -40)]): e.in_(p, f(q), (124, 158, 88))
def lupe(e, f, *a): e.s(f([(90, 90), (230, 240)]), 58 * f.s, BRETT2, False, False); e.f(f(kreis(-40, -40, 190, n=40)), OCKER); e.f(f(kreis(-40, -40, 158, n=40)), (206, 232, 236)); e.s(f([(-150, -60), (-120, -130), (-60, -150)]), 16 * f.s, WEISS)
def birne(e, f, *a): e.f(f([(-60, 90), (-150, -20), (-150, -150), (0, -250), (150, -150), (150, -20), (60, 90)]), (255, 226, 120)); e.s(f([(-40, 80), (-30, -60), (0, -20), (30, -60), (40, 80)]), 10 * f.s, PAP2, False, False); [e.f(f(rk(-60, y, 60, y + 30)), GRAU if i % 2 else mal(GRAU, .7), False) for i, y in enumerate((96, 130, 164))]; [e.s(f([(math.cos(q) * 210, -70 + math.sin(q) * 220), (math.cos(q) * 270, -70 + math.sin(q) * 280)]), 14 * f.s, PAP, False, False) for q in (3.3, 3.9, 4.71, 5.5, 6.1)]
def schluessel(e, f, *a): e.s(f([(-60, 0), (250, 0)]), 40 * f.s, OCKER, False, False); [e.f(f(rk(x, 0, x + 34, 90)), OCKER, False) for x in (150, 210)]; e.f(f(kreis(-140, 0, 110)), OCKER); e.f(f(kreis(-140, 0, 60)), mal(OCKER, .4))
def truhe(e, f, *a): fl(e, f, [(-260, -40), (-220, -210), (220, -210), (260, -40)], BRETT); e.f(f(kreis(0, -40, 230, 40)), (255, 214, 110)); fl(e, f, rk(-260, -30, 260, 200), BRETT); [e.f(f(rk(x - 20, -30, x + 20, 200)), OCKER, False) for x in (-180, 180)]; e.f(f(rk(-44, -30, 44, 60)), OCKER, False)
def vase(e, f, *a):
    [e.s(f([(v * 60, -170), (v * 170, -150), (v * 150, -30)]), 26 * f.s, mal(PAP2, .7), True, False) for v in (-1, 1)]; p = fl(e, f, [(-70, -200), (70, -200), (56, -140), (170, -20), (130, 150), (60, 240), (-60, 240), (-130, 150), (-170, -20), (-56, -140)], PAP2, True); e.in_(p, f(rk(-300, 0, 300, 24)), TINTE, False); e.in_(p, f(rk(-300, 90, 300, 114)), TINTE, False); [e.f(f([(x - 26, 86), (x, 34), (x + 26, 86)]), TINTE, False) for x in (-100, -40, 20, 80)]; e.f(f(rk(-90, -226, 90, -190)), TINTE, False)
def muenzen(e, f, *a): [(e.f(f(kreis(x + 5, y + 14, 80, 30)), mal(OCKER, .5)), e.f(f(kreis(x, y, 80, 30)), (255, 206, 90)), e.f(f(kreis(x, y, 54, 18)), OCKER)) for x, n in ((-150, 4), (0, 9), (150, 6)) for y in [190 - i * 42 for i in range(n)]]
def tasse(e, f, *a): e.s(f([(130, -40), (230, -30), (210, 90), (110, 110)]), 34 * f.s, CREME, True, False); fl(e, f, [(-160, -80), (160, -80), (120, 160), (-120, 160)], CREME); e.f(f(kreis(0, -80, 160, 34)), BRETT2); e.f(f(kreis(0, 180, 230, 26)), HIB); [e.s(f([(x, -130), (x + 24, -180), (x - 14, -230), (x + 14, -280)]), 14 * f.s, CREME) for x in (-60, 10, 80)]
def feuer(e, f, *a): [e.s(f(p), 50 * f.s, BRETT2, False, False) for p in ([(-200, 220), (160, 150)], [(200, 220), (-160, 150)])]; [e.f(f([(x * k, 170 + (y - 170) * k) for x, y in ((-150, 150), (-190, -10), (-110, -90), (-90, -210), (10, -130), (50, -280), (130, -110), (190, 0), (150, 150), (0, 200))]), c) for k, c in ((1, (222, 78, 36)), (.7, (255, 150, 54)), (.42, (255, 226, 130)))]
def ohr(e, f, *a): p = fl(e, f, [(-30, 240), (-110, 150), (-150, -60), (-90, -210), (60, -240), (170, -140), (160, 20), (80, 120), (50, 220)], HR["h"], True); e.s(f([(-70, 60), (-90, -90), (0, -170), (100, -110), (90, 10), (10, 60), (30, 140)]), 26 * f.s, HR["s"])
def baum_(e, f, *a): x, y = f([(0, 250)])[0]; baum(e, x, y, .72 * f.s, BRETT2, False, PALM)
def tanne_(e, f, *a): tanne(e, form(*f([(0, 260)])[0], .62 * f.s))
def geschenk_(e, f, *a): geschenk(e, form(*f([(0, 200)])[0], f.s), 200, 240)
def torte_(e, f, *a): torte(e, form(*f([(0, 210)])[0], .85 * f.s), 5, 2)
def kugel(e, f, *a): e.s(f([(0, -300), (0, -200)]), 8 * f.s, OCKER, False, False); e.f(f(rk(-36, -214, 36, -160)), OCKER, False); p = fl(e, f, kreis(0, 20, 190, n=40), HIB, True); e.in_(p, f([(-300, 0), (0, 40), (300, 0), (300, 60), (0, 100), (-300, 60)]), PAP); e.f(f(kreis(-80, -70, 34, 50)), (250, 190, 180))
def hut_(e, f, *a): fl(e, f, [(-140, 70), (-126, -130), (-40, -170), (0, -140), (40, -170), (126, -130), (140, 70)], (108, 78, 60)); e.f(f(rk(-142, 10, 142, 66)), HIB2, False); fl(e, f, kreis(0, 86, 280, 46), (124, 90, 68), True)
def hund(e, f, *a):
    c = (190, 128, 72); [e.f(f([(v * 90, -170), (v * 210, -120), (v * 220, 60), (v * 150, 90), (v * 110, -40)]), mal(c, .55)) for v in (-1, 1)]; fl(e, f, sp([(0, -210), (110, -180), (150, -60), (120, 80), (70, 180), (0, 200)]), c, True); e.f(f(kreis(0, 100, 84, 70)), CREME); e.f(f(kreis(0, 60, 40, 28)), TINTE); e.s(f([(-50, 120), (0, 140), (50, 120)]), 11 * f.s, TINTE); e.f(f([(-24, 136), (24, 136), (18, 200), (-18, 200)]), HIB); [(e.f(f(kreis(v * 62, -40, 26, 30)), TINTE), e.f(f(kreis(v * 62 - 8, -50, 8)), WEISS)) for v in (-1, 1)]
def vogel(e, f, *a): c = (150, 98, 62); e.f(f([(110, 0), (230, -190), (190, -210), (60, -70)]), mal(c, .6), False); fl(e, f, kreis(0, 30, 180, 150), c, True); e.f(f(kreis(-30, 80, 120, 84)), (232, 204, 160)); fl(e, f, kreis(-120, -110, 104, 96), c, True); e.f(f([(-210, -120), (-300, -96), (-206, -80)]), PAP, False); e.f(f(kreis(-146, -126, 18)), TINTE); e.f(f(kreis(-151, -132, 6)), WEISS); e.f(f([(20, -30), (150, 10), (110, 100), (10, 70)]), mal(c, .6)); [e.s(f([(x, 160), (x, 250)]), 13 * f.s, PAP2, False, False) for x in (-40, 30)]
def wolke_(e, f, *a): x, y = f([(-20, 0)])[0]; wolke(e, x, y, 1.1 * f.s, (232, 236, 240))
def sonne_(e, f, *a): x, y = f([(0, 0)])[0]; [e.f(f([(math.cos(q - .09) * 190, math.sin(q - .09) * 190), (math.cos(q) * 290, math.sin(q) * 290), (math.cos(q + .09) * 190, math.sin(q + .09) * 190)]), PAP, False) for q in np.arange(0, 6.28, .5236)]; sonne(e, x, y, 170 * f.s)
def mond_(e, f, *a): x, y = f([(0, 0)])[0]; mond(e, x, y, 210 * f.s)
def tafel(e, f, t="?", *a):
    Z = t.split("/"); g = min(passt(z, 560, 150) for z in Z); h = len(Z) * g * .56 + 60; e.f(f(rk(-326, -h + 14, 346, h + 18)), (46, 28, 38), False); e.f(f(rk(-336, -h, 336, h)), OCKER, False); fl(e, f, rk(-318, -h + 18, 318, h - 18), CREME, k=.92, an=.2); schreib(e, f, t, 560, 0, TINTE)
def zahl(e, f, t="1", *a): g = passt(t, 620, 640); ft(e, f, 9, -20, t, g, SCHWARZ); ft(e, f, 0, -30, t, g, CREME)
def blase_(e, f, t="…", *a):
    Z = t.split("/"); g = min(passt(z, 400, 110) for z in Z); h = 70 + len(Z) * g * .55; e.f(f([(-40, h * .7), (-110, h + 130), (60, h * .8)]), TINTE, False); e.f(f(kreis(0, 0, 300, h + 8, 30)), TINTE); e.f(f(kreis(0, 0, 290, h, 30)), WEISS); e.f(f([(-30, h * .7), (-96, h + 108), (46, h * .8)]), WEISS, False); schreib(e, f, t, 400, 0, TINTE)
def zettel(e, f, t="", *a): blatt(e, f, 230, 290); (schreib(e, f, t, 380, 0, TINTE) if t else boegen(e, *f([(-170, -200)])[0], 330 * f.s, 56 * f.s, 8, w=7 * f.s))
def tuer(e, f, t="20*C+M+B+27", *a): fl(e, f, rk(-250, -330, 250, 330), (92, 58, 48)); fl(e, f, rk(-190, -190, 190, 330), PALM2); [e.f(f(rk(x, y, x + 140, y + 200)), mal(PALM2, 1.5), False) for x in (-160, 20) for y in (-150, 90)]; e.f(f(kreis(140, 80, 18)), OCKER); ft(e, f, 0, -262, t, passt(t, 460, 96), WEISS)
def gaben(e, f, *a): truhe(e, form(*f([(-170, 60)])[0], f.s * .5)); vase(e, form(*f([(60, 40)])[0], f.s * .62)); [e.f(f(kreis(x, y, 34)), c) for x, y, c in ((200, 150, OCKER), (240, 180, mal(OCKER, .7)), (220, 110, PAP))]
def schiff(e, f, *a): e.f(f(rk(-10, -260, 10, 90)), BRETT2, False); fl(e, f, [(16, -240), (230, 40), (16, 40)], CREME); e.f(f([(-16, -200), (-170, 40), (-16, 40)]), HIB, False); fl(e, f, [(-270, 70), (270, 70), (190, 210), (-190, 210)], BRETT)
def speck(e, f, *a): e.f(f(kreis(0, 60, 290, 130)), (214, 216, 224)); e.f(f(kreis(0, 52, 220, 90)), WEISS); [e.s(f([(-200, y + 20), (-100, y - 24), (0, y + 20), (100, y - 24), (200, y + 20)]), w * f.s, c, True, False) for y in (0, 80) for w, c in ((66, (178, 50, 52)), (36, (244, 190, 170)), (10, (178, 50, 52)))]
def schutt(e, f, *a): r = np.random.default_rng(4); [fl(e, form(*f([(x, y)])[0], f.s, False, r.uniform(-.5, .5)), rk(-58, -36, 58, 36), c) for y, X_ in ((190, (-230, -115, 0, 115, 230)), (110, (-170, -50, 70, 180)), (30, (-100, 20, 120)), (-50, (-30, 60))) for x, c in zip(X_, ((176, 92, 70), GRAU, (150, 74, 60), (206, 190, 160), (176, 92, 70)))]
def ski(e, f, *a): [e.s(f([(v * 40 - 100, 240), (v * 40 + 60, -200), (v * 40 + 110, -270)]), 34 * f.s, c, True, False) for v, c in ((-1, HIB), (1, HIB))]; [(e.s(f([(v * 170, 240), (v * 150, -160)]), 13 * f.s, TINTE, False, False), e.f(f(kreis(v * 168, 200, 40, 14)), SEE)) for v in (-1, 1)]
def staub(e, f, *a): r = np.random.default_rng(6); [e.f(f(kreis(x, y, q)), mal((214, 190, 156), k)) for x, y, q, k in zip(r.normal(0, 130, 34), r.normal(0, 90, 34), r.uniform(20, 86, 34), r.uniform(.75, 1.1, 34))]
def pfeil(e, f, *a): fl(e, f, [(-240, -50), (60, -50), (60, -150), (260, 0), (60, 150), (60, 50), (-240, 50)], HIB)
def spiegel(e, f, *a): fl(e, f, kreis(0, -20, 200, 260, 40), OCKER, True); e.f(f(kreis(0, -20, 164, 222, 40)), (186, 216, 222)); [e.s(f([(-90 + i * 40, 60 - i * 10), (20 + i * 40, -140 - i * 10)]), 16 * f.s, WEISS) for i in (0, 1)]
def statue(e, f, *a): C = dict(h=MARM, s=MARM2, t=mal(MARM2, .6), l=mal(MARM2, .9), b=MARM2); g = form(*f([(0, -40)])[0], f.s * .95); mann(e, form(*g([(0, 0)])[0], g.s), 1, "zu", "ernst", 0, MARM2, MARM, C, "kurz")
def janus(e, f, *a):
    C = dict(h=MARM, s=MARM2, t=mal(MARM2, .6)); 
    for v in (-1, 1): p = e.f(f([(0, -200), (v * 110, -170), (v * 150, -70), (v * 146, -30), (v * 214, 30), (v * 160, 50), (v * 164, 80), (v * 150, 100), (v * 156, 130), (v * 110, 190), (0, 190)]), MARM if v < 0 else MARM2, False); e.s(f([(v * 84, -40), (v * 110, -52), (v * 136, -40)]), 12 * f.s, TINTE); e.f(f(kreis(v * 112, -24, 11)), TINTE); e.s(f([(v * 110, 92), (v * 150, 90)]), 9 * f.s, TINTE); e.f(f([(0, 190), (v * 110, 190), (v * 96, 110), (v * 60, 280), (0, 290)]), mal(MARM2, .8 if v < 0 else .55))
    [e.f(f(kreis(math.cos(q) * 150, -90 + math.sin(q) * 120, 34, 20)), PALM) for q in np.linspace(3.3, 6.1, 9)]
def kalender_(e, f, a="JANUAR", b="1", *r):
    kalender(e, f, a, "" if len(b) > 2 else b)
    if len(b) > 2: ft(e, f, 0, 62, b, passt(b, 380, 330), TINTE)
def waage(e, f, *a): e.s(f([(0, -220), (0, 220)]), 26 * f.s, OCKER, False, False); e.f(f([(-120, 250), (120, 250), (80, 200), (-80, 200)]), OCKER, False); e.s(f([(-230, -160), (0, -200), (230, -160)]), 20 * f.s, OCKER, True, False); [(e.s(f([(x - 80, 40), (x, -160), (x + 80, 40)]), 6 * f.s, mal(OCKER, .7), False, False), e.f(f([(x - 100, 40), (x + 100, 40), (x + 50, 90), (x - 50, 90)]), OCKER)) for x in (-230, 230)]
def flugzeug(e, f, *a): e.f(f([(-60, 0), (60, -10), (-60, 190), (-120, 190)]), mal(GRAU, 1.3), False); fl(e, f, [(-280, -20), (-200, -60), (200, -60), (290, -10), (200, 40), (-200, 40)], WEISS, True); e.f(f([(-270, -30), (-300, -170), (-230, -170), (-160, -50)]), HIB, False); [e.f(f(kreis(x, -14, 14)), SEE2) for x in range(-130, 180, 50)]
def blume(e, f, *a): e.s(f([(0, 260), (10, 80), (0, -60)]), 22 * f.s, PALM); [e.f(f([(0, 170), (v * 90, 100), (v * 170, 120), (v * 90, 180)]), PALM) for v in (-1, 1)]; bluete(e, *f([(0, -90)])[0], 150 * f.s, HIB)
def maske(e, f, *a): p = fl(e, f, [(-250, -110), (-120, -140), (0, -90), (120, -140), (250, -110), (230, 40), (110, 110), (0, 40), (-110, 110), (-230, 40)], (110, 60, 130), True); [e.f(f(kreis(v * 110, -20, 58, 34)), TINTE) for v in (-1, 1)]; [e.s(f([(v * 200, -110), (v * 260, -230), (v * 230, -300)]), 34 * f.s, c) for v, c in ((-1, PAP), (1, SEE))]
def zahnrad(e, f, *a): fl(e, f, [((230 if (k // 2) % 2 else 180) * math.cos(k * math.pi / 16), (230 if (k // 2) % 2 else 180) * math.sin(k * math.pi / 16)) for k in range(32)], GRAU); e.f(f(kreis(0, 0, 80)), TINTE)
DING = dict(buch=buch, stapel=stapel, brief=brief, kerze=kerze_, uhr=uhr, glas=glas, krug=krug, handy=handy, krone=krone, kreuz=kreuz_, haken=haken, frage=frage, herz=herz, note=note, stern=stern_, flocke=flocke, zapfen=zapfen, schneemann=schneemann, haus=haus_, kirche=kirche, zelt=zelt,
            koffer=koffer, schild=schild, kompass=kompass, erde=erde, lupe=lupe, birne=birne, schluessel=schluessel, truhe=truhe, vase=vase, muenzen=muenzen, tasse=tasse, feuer=feuer, ohr=ohr, baum=baum_, tanne=tanne_, geschenk=geschenk_, torte=torte_, kugel=kugel, hut=hut_, hund=hund, vogel=vogel, wolke=wolke_,
            sonne=sonne_, mond=mond_, tafel=tafel, zahl=zahl, blase=blase_, zettel=zettel, tuer=tuer, gaben=gaben, schiff=schiff, speck=speck, schutt=schutt, ski=ski, staub=staub, pfeil=pfeil, spiegel=spiegel, statue=statue, janus=janus, kalender=kalender_, waage=waage, flugzeug=flugzeug, blume=blume, maske=maske, zahnrad=zahnrad)


# ── Menschen: (x, y) = Gesichtsmitte ──
KLEID = ((60, 104, 140), (150, 52, 66), (76, 122, 84), (196, 122, 56), (104, 78, 140), (52, 66, 128)); HAARE = ((74, 46, 38), (110, 70, 44), (52, 38, 40), (176, 112, 60), (206, 160, 92))
def bart(e, f, col, lang=300):
    p = e.f(f([(-122, 0), (-104, 60), (-62, 80), (0, 74), (62, 80), (104, 60), (122, 0), (124, 120), (84, 220), (30, lang), (-30, lang), (-84, 220), (-124, 120)]), col); e.in_(p, f([(40, -20), (60, lang + 20), (200, lang + 20), (200, -20)]), mal(col, .62)); e.rillen(p, 1.5, 22 * f.s, 6 * f.s, mal(col, .55), .1, .8, 4); e.s(f([(-40, 124), (0, 116), (40, 124)]), 13 * f.s, HG["l"])
def mensch(e, f, art, mi, z):
    au, mu = {"froh": ("offen", "froh"), "lach": ("offen", "lach"), "ernst": ("offen", "ernst"), "traurig": ("offen", "schmerz"), "staunt": ("gross", "auf"), "ruft": ("offen", "auf"), "zu": ("zu", "froh"), "denkt": ("eng", "ernst"), "wuetend": ("eng", "schmerz"), "schlaeft": ("zu", "ernst")}[mi]
    k, h = KLEID[z % 6], HAARE[(z // 6) % 5]; s = f.s
    if art in ("junge", "maedchen"):
        C = HA; m2 = {"schmerz": "traurig", "froh": "lach", "ernst": "auf"}.get(mu, mu)
        if art == "maedchen": return annie(e, f, 1, au if au != "gross" else "offen", mu if mu != "schmerz" else "ernst", 0, k)
        kind(e, *f([(0, 0)])[0], s, C, h, k, False, False, m2 if au != "zu" else "lach")
        return
    if art == "frau": return mann(e, f, 1, au, mu, 0, k, h, HA, "frau")
    if art == "oma": return annie(e, f, 1, au, mu, 0, k, art="alt")
    if art == "opa": return ide(e, f, 1, au, mu, 0, k)
    if art == "gelehrter": mann(e, f, 1, au, mu, 0, (70, 60, 84), (190, 184, 176), HG, "alt"); brille(e, f, 50, -14, 44, OCKER); return
    if art == "dichter": return stevenson(e, f, 1, au, mu, 0, True, (64, 78, 72))
    if art == "herr18":
        mann(e, f, 1, au, mu, 0, (52, 78, 104), (226, 222, 212), HG, "kurz"); [e.f(f(kreis(v * (136 + 3 * i), -80 + i * 56, 38, 30)), (226, 222, 212) if v < 0 else (150, 146, 140)) for v in (-1, 1) for i in range(3)]; return
    if art == "lincoln":
        mann(e, f, 1, au, mu, 0, (40, 40, 56), (44, 34, 34), HG | {"b": (44, 34, 34)}, "kurz", br=.88); p = e.f(f([(-108, -20), (-100, 70), (-60, 150), (0, 158), (60, 150), (100, 70), (108, -20), (122, 90), (84, 200), (0, 250), (-84, 200), (-122, 90)]), (44, 34, 34)); fl(e, f, [(-112, -140), (-104, -420), (104, -420), (112, -140)], (38, 36, 50)); e.f(f(rk(-112, -200, 112, -156)), (70, 66, 84), False); e.f(f(kreis(0, -138, 186, 28)), (38, 36, 50)); return
    if art == "roemer": mann(e, f, 1, au, mu, 0, (236, 228, 210), h, HR); [e.f(f(kreis(math.cos(q) * 140, -90 + math.sin(q) * 100, 34, 18)), PALM) for q in np.linspace(3.2, 6.2, 10)]; e.s(f([(-190, 270), (0, 520), (250, 760)]), 96 * s, HIB, True, False); e.s(f([(-150, 290), (40, 540), (270, 770)]), 9 * s, HIB2, True, False); return
    if art == "grieche": mann(e, f, 1, au, mu, 0, (232, 226, 212), (210, 206, 200), HG, "alt"); bart(e, f, (214, 210, 204)); return
    if art == "koenig": mann(e, f, 1, au, mu, 0, HIB, (120, 74, 44), HR); bart(e, f, (120, 74, 44), 270); krone(e, form(*f([(0, -220)])[0], s * .66)); return
    if art in ("caspar", "melchior", "balthasar"): c = {"caspar": SEE, "melchior": HIB, "balthasar": PAP}[art]; kind(e, *f([(0, 0)])[0], s, HA, h, c, False, False, "auf" if mu == "auf" else "lach"); krone(e, form(*f([(0, -190)])[0], s * .55)); return
    if art == "professor": return mensch(e, f, "gelehrter", mi, z)
    mann(e, f, 1, au, mu, 0, k, h, HR, "kurz")
    if art == "muetze": p = fl(e, f, [(-140, -70), (-124, -170), (0, -226), (124, -170), (140, -70), (0, -104)], HIB, True); e.s(f([(-140, -76), (0, -110), (140, -76)]), 50 * s, CREME, True, False); e.f(f(kreis(0, -232, 36)), CREME); e.f(f([(-120, 180), (120, 180), (150, 270), (-150, 270)]), SEE)
    if art == "bergmann": bart(e, f, h, 230)
MENSCH = ("mann", "frau", "opa", "oma", "junge", "maedchen", "gelehrter", "dichter", "herr18", "lincoln", "roemer", "grieche", "koenig", "caspar", "melchior", "balthasar", "muetze", "bergmann"); MIMIK = ("froh", "lach", "ernst", "traurig", "staunt", "ruft", "zu", "denkt", "wuetend", "schlaeft")


# ── Kulissen ──
def k_schnee(L, s): e = E(.4); e.f([(-80, 900), (240, 850), (640, 890), (1160, 840), (1160, 2000), (-80, 2000)], (226, 234, 240)); e.s([(-80, 960), (300, 920), (700, 960), (1160, 910)], 16, (180, 200, 220)); L.append(e); schneit(L, s)
def schneit(L, s):
    r = np.random.default_rng(s)
    for g in range(3):
        P = [(r.uniform(0, W), r.uniform(0, 640), r.uniform(4, 11)) for _ in range(34)]
        for v in (0, 1): e = E(.5 + g * .3, weg=lambda t, g=g, v=v: (30 * math.sin(t + g), ((60 + 50 * g) * t + v * 640) % 1280 - 640 + 320, 1, 0, 1)); [e.f(kreis(x, y, q, n=7), WEISS) for x, y, q in P]; L.append(e)
def k_dorf(L, s):
    r = np.random.default_rng(s); e = E(.35)
    for i, x in enumerate(np.linspace(-20, 1100, 7)): haus_(e, form(x, 850 - 40 * (i % 2), r.uniform(.5, .72)))
    e.f([(-80, 960), (400, 930), (1160, 970), (1160, 2000), (-80, 2000)], (214, 224, 236)); L.append(e); L.append(licht(540, 860, 620, (255, 200, 120), .3))
def k_berge(L, s): e = E(.3); [berg(e, 960, x, h, b, c) for x, h, b, c in ((240, 520, 420, (92, 108, 140)), (820, 640, 480, (74, 88, 122)))]; [e.f([(x - 90, 960 - h + 130), (x, 960 - h - 4), (x + 100, 960 - h + 140), (x + 40, 960 - h + 110), (x, 960 - h + 160), (x - 40, 960 - h + 110)], WEISS, False) for x, h in ((240, 520), (820, 640))]; L.append(e); g = E(.5); wiese(g, 940, (96, 140, 92)); L.append(g)
def k_meer(L, s): e = E(.3); sonne(e, 800, 330, 90); meer(e, 760); L.append(e)
def k_wiese(L, s): e = E(.4); wiese(e, 900, (104, 156, 88)); L.append(e)
def k_zimmer(L, s):
    e = E(.3); kasten(e, 640, 190, 980, 640, BRETT2); kasten(e, 664, 214, 956, 616, (64, 92, 140)); e.s([(810, 214), (810, 616)], 14, BRETT2, False, False); e.s([(664, 410), (956, 410)], 14, BRETT2, False, False); r = np.random.default_rng(s); [e.f(kreis(x, y, 6), WEISS) for x, y in zip(r.uniform(674, 946, 26), r.uniform(224, 606, 26))]; kasten(e, -60, 1000, 1140, 2000, (92, 56, 48)); L.append(e)
def k_buecher(L, s):
    w = E(.3); r = np.random.default_rng(s)
    for j, y in enumerate((330, 640, 950)): [kasten(w, x, y - h, x + 58, y, mal([HIB2, SEE2, (120, 74, 44), PALM2][(i + j) % 4], 1.05)) for i, (x, h) in enumerate(zip(range(-20, 1100, 64), r.uniform(190, 250, 20)))]; kasten(w, -60, y, 1140, y + 26, BRETT2)
    L.append(w)
def k_strahlen(L, s): e = E(.2, mitte=(540, 640), weg=lambda t: (0, 0, 1, .12 * t, 1)); [e.f([(540, 640), (540 + 1300 * math.cos(a), 640 + 1300 * math.sin(a)), (540 + 1300 * math.cos(a + .2), 640 + 1300 * math.sin(a + .2))], (255, 226, 160, 90), False) for a in np.arange(0, 6.28, .4488)]; L.append(e)
def k_sterne(L, s): r = np.random.default_rng(s); e = E(.1, weg=lambda t: (0, 0, 1, 0, .7 + .3 * math.sin(t * 3))); [e.f(kreis(x, y, q, n=6), CREME) for x, y, q in zip(r.uniform(0, W, 70), r.uniform(0, 1100, 70), r.uniform(2, 7, 70))]; L.append(e)
def k_feuerwerk(L, s):
    k_sterne(L, s)
    for i, (x, y, c) in enumerate(((250, 420, PAP), (820, 360, HIB), (560, 620, (120, 220, 230)))): e = E(.3, mitte=(x, y), weg=lambda t, i=i: (0, 0, .3 + .7 * weich(((t + i * .5) % 1.9) / .6), 0, max(0, 1 - ((t + i * .5) % 1.9) / 1.8))); [e.s([(x + math.cos(q) * 50, y + math.sin(q) * 50), (x + math.cos(q) * 190, y + math.sin(q) * 190)], 13, c) for q in np.arange(0, 6.28, .3927)]; L.append(e)
def k_tempel(L, s): e = E(.35); [fl(e, form(x, 640, 1), rk(-44, -260, 44, 330), MARM) for x in (90, 330, 750, 990)]; fl(e, form(540, 300, 1), [(-600, 80), (0, -140), (600, 80)], MARM); kasten(e, -60, 380, 1140, 420, MARM2); kasten(e, -60, 970, 1140, 2000, STEINH2); L.append(e)
KULISSE = dict(schnee=k_schnee, dorf=k_dorf, berge=k_berge, meer=k_meer, wiese=k_wiese, zimmer=k_zimmer, buecher=k_buecher, strahlen=k_strahlen, sterne=k_sterne, feuerwerk=k_feuerwerk, tempel=k_tempel, schneit=schneit, konfetti=lambda L, s: konfetti(L, s))

BEWEGUNG = {"fall": lambda t, d: (0, -700 * (1 - weich((t - d) / .3)), 1, .02 * math.sin(t * 2), 1 if t > d - .02 else 0), "zitter": lambda t, d: (5 * math.sin(t * 34), 3 * math.sin(t * 41), 1, 0, 1), "hoch": lambda t, d: (0, 160 * (1 - weich((t - d) / .4)), 1, 0, weich((t - d) / .2)),
            "dreh": lambda t, d: (0, 0, 1, .5 * t, 1), "schwing": lambda t, d: (0, 0, 1, .12 * math.sin(t * 2.6), 1), "steig": lambda t, d: (0, -46 * t, 1, .02 * math.sin(t * 2), 1), "zoom": lambda t, d: (0, 0, .86 + .1 * min(t, 3), 0, 1), "huepf": lambda t, d: (0, -30 * abs(math.sin(t * 5)), 1, 0, 1), "treib": lambda t, d: (-40 + 34 * t, 6 * math.sin(t * 2), 1, .02 * math.sin(t * 1.6), 1)}
ORT = {"l": (290, 640, .96), "m": (540, 700, 1.2), "r": (795, 660, .96), "lo": (250, 520, .62), "ro": (830, 520, .62), "hinten": (540, 520, 1.5)}


def lies(z):
    """Drehbuchzeile prüfen und zerlegen"""
    kopf, _, rest = z.partition(":"); g, _, k = kopf.strip().partition("/")
    assert g in GRUND, f"Grund unbekannt: {g!r} in {z!r}"; assert not k or k in KULISSE, f"Kulisse unbekannt: {k!r}"
    D = []
    for teil in re.findall(r'(?:"[^"]*"|[^;"])+', rest):
        w = re.findall(r'"[^"]*"|\S+', teil)
        if not w: continue
        n, a, o, b, m = w[0], [], None, None, "froh"; assert n in DING or n in MENSCH, f"Ding unbekannt: {n!r} in {z!r}"
        for x in w[1:]:
            if x[0] == '"': a.append(x.strip('"'))
            elif x[0] == "~": assert x[1:] in BEWEGUNG, x; b = x[1:]
            elif x in ORT: o = x
            elif x in MIMIK and n in MENSCH: m = x
            else: raise AssertionError(f"Angabe unbekannt: {x!r} in {z!r}")
        D.append((n, a, o, b, m))
    return g, k, D


def einstellung(z, nr=0, titel=False):
    """Eine Zeile wird zur Einstellung (Liste von Ebenen); titel: Platz für das große Wort lassen"""
    g, k, D = lies(z); s = zlib.crc32(z.encode()) % 997 + 3; L = [GRUND[g](s)]; L.append(licht(540, 620, 760, k=.42))
    if k: KULISSE[k](L, s)
    frei = {1: ["m"], 2: ["l", "r"], 3: ["l", "r", "m"]}.get(sum(d[2] is None for d in D), ["l", "r", "m", "lo", "ro"])
    feste = {d[2] for d in D}
    if len(D) == 2 and len(frei) == 1 and feste & {"l", "r"}: frei = ["r" if "l" in feste else "l"]
    for i, (n, a, o, b, m) in enumerate(D):
        x, y, q = ORT[o or frei.pop(0)]; mn = n in MENSCH
        if mn and o in (None, "m", "l", "r"): y, q = 640, q * (.98 if q > 1 else 1.0)
        elif o in (None, "m") and x == 540: q = 1.32 if n in ("tafel", "zettel", "tuer", "kalender", "handy") else 1.45
        elif x in (290, 795): q = .84
        if titel: y, q = y + (230 if mn else 180), q * .84
        d = .12 + .16 * i; w = (lambda t, b=b, d=d: BEWEGUNG[b](t, d)) if b else (wipp(.014, 2.1, i) if mn else (lambda t, d=d, i=i: (0, 0, (1 + .16 * math.sin(math.pi * weich((t - d) / .3))) * (.5 + .5 * weich((t - d) / .2)), .02 * math.sin(t * 2 + i), 1)))
        e = E((1.0 if mn else 1.1) + .03 * i, mitte=(x, 1050) if mn and not b else (x, y), weg=w); f = form(x, y, q)
        if mn: mensch(e, f, n, m, s + i * 7)
        else: DING[n](e, f, *a)
        L.append(e)
    return L
