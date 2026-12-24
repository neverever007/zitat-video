"""Vesuv, 79 n. Chr.: Schwefelgelb und Asche. Eigene Figuren (gesicht, mensch), Schiffe, Berg und Aschewolke."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nacht import *
weich = lambda u: min(1, max(0, u)) ** 2 * (3 - 2 * min(1, max(0, u)))
E = Ebene
SCHWEFEL, SCHWEFEL2, SCHWEFEL3 = (222, 184, 62), (138, 108, 34), (62, 50, 20)
ASCHE, ASCHE2, ASCHE3 = (176, 172, 158), (104, 102, 94), (52, 51, 48)
LEINEN, LEINEN2, LAVA = (226, 214, 180), (150, 136, 104), (255, 122, 36)
HAUT_, HAUT_2 = (206, 156, 112), (128, 82, 54)
MEER, MEER2 = (20, 30, 32), (74, 82, 66)
TUNIKA, TUNIKA2 = (196, 188, 160), (104, 98, 80)
MANTEL, MANTEL2 = (120, 34, 24), (66, 18, 14)
mal = lambda c, k: tuple(int(min(255, v * k)) for v in c)


# ── Bausteine ──
def himmel(hell=1.0, seed=3): return grund(mal((96, 76, 26), hell), mal((14, 12, 9), hell), seed, .6)


def puff(e, x, y, r, col, licht, vx=-.35, vy=.35):
    p = e.f(kreis(x, y, r, r * .9, 18), col); e.in_(p, kreis(x + vx * r * .5, y + vy * r * .5, r * .82, r * .72, 16), licht); e.in_(p, kreis(x - vx * r * .35, y - vy * r * .35, r * .84, r * .76, 16), col)


def pinie(e, x, y, s=1.0, seed=1, col=(44, 40, 33), licht=SCHWEFEL2, hoch=420):
    """Aschewolke wie eine Pinie: Stamm und breite Krone"""
    r = np.random.default_rng(seed); e.f([(x - 40 * s, y + 20), (x - 34 * s, y - hoch * .6 * s), (x - 90 * s, y - hoch * s), (x + 90 * s, y - hoch * s), (x + 34 * s, y - hoch * .6 * s), (x + 40 * s, y + 20)], col)
    for i in range(34):
        q = i / 33; a = r.uniform(-1, 1); puff(e, x + a * 330 * s * (1 - .3 * q), y - (hoch + 150 * (1 - a * a) * r.uniform(0, 1) + 10) * s, r.uniform(54, 98) * s, col, licht)
    for i in range(12): q = i / 11; puff(e, x + r.uniform(-24, 24) * s, y - q * hoch * .9 * s, (32 + 26 * q) * s, col, mal(licht, 1.25 - .4 * q))


def berg(e, x, y, b, h, col=(30, 27, 23), licht=(120, 92, 36), krater=54, lava=False):
    p = e.f([(x - b, y), (x - b * .62, y - h * .22), (x - b * .32, y - h * .62), (x - krater, y - h), (x + krater, y - h), (x + b * .30, y - h * .60), (x + b * .64, y - h * .24), (x + b, y)], col, False)
    e.in_(p, [(x - b, y), (x - b * .62, y - h * .22), (x - b * .32, y - h * .62), (x - krater, y - h), (x - krater * .3, y - h), (x - b * .16, y - h * .5), (x - b * .3, y - h * .2), (x - b * .45, y)], mal(licht, .55), False)
    r = np.random.default_rng(4)
    for i in range(15): v = -1 + 2 * i / 14; e.s([(x + v * krater, y - h + 6), (x + v * b * .30 + r.uniform(-9, 9), y - h * .60), (x + v * b * .72, y - h * r.uniform(.12, .3))], 7, SCHWARZ if v > -.2 else mal(licht, .9))
    if lava:
        for v, l in ((-.55, .5), (-.1, .72), (.4, .58), (.8, .4)): e.s([(x + v * krater, y - h - 4), (x + v * b * .22 - 12, y - h * (1 - l * .5)), (x + v * b * .38 + 10, y - h * (1 - l))], 20, LAVA); e.s([(x + v * krater, y - h - 4), (x + v * b * .22 - 12, y - h * (1 - l * .5))], 8, (255, 226, 130))
    e.f(kreis(x, y - h, krater, 13), LAVA if lava else (190, 120, 40)); return p


def meer(e, y, col=MEER, kante=MEER2, seed=2):
    e.f([(-60, y), (1140, y), (1140, 1990), (-60, 1990)], col, False); r = np.random.default_rng(seed)
    for i in range(46): yy = y + 6 + (i / 45) ** 1.6 * 560; x = r.uniform(-40, 1080); l = r.uniform(40, 150) * (.6 + i / 45); e.s([(x, yy), (x + l / 2, yy - 7), (x + l, yy)], 5 + 3 * i / 45, kante)


def steine(L, n=4, v=1500, gr=1.0, seed=1, von=0.0, quer=-.16, k=7):
    """Fallende Bimssteine auf mehreren Ebenen, endlos"""
    r = np.random.default_rng(seed)
    for j in range(n):
        e = E(1.25 + .12 * j, weg=lambda t, j=j: (quer * (((max(0, t - von) * v * (1 + .13 * j) + j * 610) % 2700) - 700), ((max(0, t - von) * v * (1 + .13 * j) + j * 610) % 2700) - 700, 1, 0, 1 if t >= von else 0))
        for i in range(k):
            x, y, g = r.uniform(40, 1180), r.uniform(0, 560), r.uniform(15, 40) * gr; e.f([(x - g * .5, y), (x + g * .5, y), (x + g * .1 + 34, y - g * 6)], (92, 78, 40, 120), False)
            p = e.f([(x + g * q * math.cos(a), y + g * q * math.sin(a)) for a, q in zip(np.linspace(0, 6.28, 8)[:-1], r.uniform(.75, 1.15, 7))], ASCHE2, False); e.in_(p, kreis(x - g * .3, y - g * .3, g * .75), ASCHE); e.f(kreis(x + g * .25, y + g * .2, g * .16), ASCHE3)
        L.append(e)


def kissen(e, f, band=True):
    """Kissen, mit Leinen auf dem Kopf festgebunden (Kopfmaße wie gesicht)"""
    p = e.f(f([(-226, -262), (-120, -286), (0, -300), (120, -286), (226, -262), (206, -190), (228, -108), (110, -122), (0, -128), (-110, -122), (-228, -108), (-206, -190)]), LEINEN)
    e.in_(p, f([(-260, -150), (0, -166), (260, -150), (260, -80), (-260, -80)]), LEINEN2); e.in_(p, f([(120, -320), (150, -200), (120, -80), (280, -80), (280, -320)]), (92, 80, 58))
    for x in (-160, -80, 80, 160): e.in_(p, f([(x - 11, -330), (x + 11, -330), (x * 1.04 + 11, -80), (x * 1.04 - 11, -80)]), MANTEL, False)
    for v in (-1, 1): e.s(f([(v * 222, -258), (v * 170, -240)]), 7 * f.s, SCHWARZ); e.s(f([(v * 222, -112), (v * 176, -138)]), 7 * f.s, SCHWARZ)
    if band:
        e.f(f([(-32, -306), (32, -306), (36, -120), (-36, -120)]), (240, 232, 206), False)
        for v in (-1, 1): e.f(f([(v * 30, -304), (v * 6, -304), (v * 118, -120), (v * 134, 20), (v * 104, 132), (v * 26, 214), (v * 34, 238), (v * 128, 150), (v * 158, 20), (v * 142, -130)]), (240, 232, 206) if v < 0 else LEINEN2)
        e.f(f(kreis(0, 226, 26, 20)), (240, 232, 206)); e.f(f([(-8, 234), (-46, 300), (-20, 304), (6, 240)]), (240, 232, 206)); e.f(f([(4, 234), (40, 290), (18, 302), (-4, 240)]), LEINEN2)


def gesicht(e, f, seite=1, blick="angst", haar="jung", haut=HAUT_, haut2=HAUT_2, haarfarbe=(38, 28, 22), mund=None):
    """Kopf von vorn. blick: angst ruhig zu; haar: jung alt frau keins"""
    if haar == "frau": e.f(f(sp([(0, -196), (110, -176), (164, -80), (166, 60), (178, 200), (150, 290), (84, 250), (70, 0)])), haarfarbe)
    e.f(f([(-58, 120), (58, 120), (74, 300), (-74, 300)]), haut2, False); e.f(f([(seite * 4, 190), (seite * 58, 150), (seite * 74, 300), (seite * 4, 300)]), SCHWARZ, False)
    if haar != "frau": [e.f(f([(v * 112, -24), (v * 146, -40), (v * 150, 6), (v * 128, 52), (v * 108, 40)]), haut if v != seite else haut2) for v in (-1, 1)]
    p = e.f(f(sp([(0, -160), (80, -150), (120, -90), (126, 0), (114, 84), (80, 158), (36, 200), (0, 206)])), haut)
    e.in_(p, f([(seite * 34, -200), (seite * 44, -60), (seite * 30, 30), (seite * 50, 90), (seite * 24, 240), (seite * 260, 240), (seite * 260, -200)]), haut2); e.in_(p, f([(seite * 92, -200), (seite * 100, -20), (seite * 80, 80), (seite * 58, 240), (seite * 260, 240), (seite * 260, -200)]), SCHWARZ)
    e.rillen(p, .15, 15 * f.s, 4 * f.s, SCHWARZ, 1.0 if seite > 0 else 0, .7, 8)
    for v in (-1, 1):
        if blick == "zu": e.s(f([(v * 24, -10), (v * 56, 6), (v * 92, -12)]), 11 * f.s, SCHWARZ); e.s(f([(v * 34, 14), (v * 58, 22), (v * 84, 10)]), 5 * f.s, haut2); e.s(f([(v * 20, -50), (v * 56, -62), (v * 100, -46)]), 13 * f.s, mal(haarfarbe, .8))
        else:
            g = 1.0 if blick == "angst" else .62
            e.f(f([(v * 56 + 38 * math.cos(q), -14 + 28 * g * math.sin(q)) for q in np.linspace(0, 6.28, 17)[:-1]]), SCHWARZ); e.f(f([(v * 56 + 31 * math.cos(q), -13 + 21 * g * math.sin(q)) for q in np.linspace(0, 6.28, 17)[:-1]]), (244, 236, 212)); e.f(f(kreis(v * 56 - 3, -14, 10 if blick == "angst" else 13, (10 if blick == "angst" else 13) * min(1, g * 1.3))), SCHWARZ); e.f(f(kreis(v * 56 - 7, -18, 3.4)), (255, 255, 240))
            if blick == "angst": e.s(f([(v * 16, -72), (v * 52, -74), (v * 104, -46)]), 14 * f.s, haarfarbe if haar != "alt" else (120, 114, 100)); e.s(f([(v * 26, 26), (v * 56, 34), (v * 84, 20)]), 5 * f.s, haut2)
            else: e.s(f([(v * 18, -48), (v * 56, -62), (v * 104, -48)]), 15 * f.s, haarfarbe if haar != "alt" else (150, 144, 128)); e.s(f([(v * 24, -22), (v * 56, -34), (v * 92, -20)]), 8 * f.s, SCHWARZ)
    e.f(f([(seite * -4, -30), (seite * 10, 30), (seite * 32, 66), (seite * 12, 80), (seite * -22, 76), (seite * -10, 60), (seite * 4, 20)]), haut2 if blick == "zu" else SCHWARZ)
    if mund is None: mund = .9 if blick == "angst" else 0
    if mund > .1: e.f(f([(-38, 116), (0, 108), (38, 116), (32, 130 + 38 * mund), (0, 136 + 44 * mund), (-32, 130 + 38 * mund)]), SCHWARZ); e.f(f([(-24, 117), (0, 113), (24, 117), (20, 126), (-20, 126)]), (230, 220, 196), False)
    else: e.s(f([(-44, 126), (-12, 121), (0, 125), (12, 121), (44, 126)]), 10 * f.s, SCHWARZ); e.s(f([(-20, 146), (0, 150), (20, 146)]), 6 * f.s, haut2)
    if haar == "alt":
        for y in (-104, -86): e.s(f([(-66, y), (0, y - 7), (66, y)]), 5 * f.s, haut2)
        for v in (-1, 1): e.s(f([(v * 34, 78), (v * 60, 108), (v * 56, 142)]), 6 * f.s, haut2)
        h = e.f(f([(-128, -10), (-134, -80), (-104, -150), (-50, -184), (0, -192), (50, -184), (104, -150), (134, -80), (128, -10), (112, -40), (106, -92), (66, -134), (22, -126), (-14, -140), (-66, -130), (-106, -92), (-112, -40)]), (168, 162, 146)); e.in_(h, f([(seite * 50, -240), (seite * 60, -100), (seite * 90, 0), (seite * 240, 0), (seite * 240, -240)]), (76, 72, 64))
        for x in (-90, -56, -20, 20, 56): e.s(f([(x * .9, -180 + abs(x) * .2), (x + 6, -146 + abs(x) * .3)]), 5 * f.s, (76, 72, 64))
    if haar == "jung":
        h = e.f(f([(-126, 0), (-140, -80), (-112, -164), (-50, -206), (10, -212), (70, -198), (124, -150), (140, -70), (126, 0), (114, -50), (100, -92), (74, -78), (52, -106), (24, -84), (0, -110), (-26, -84), (-52, -108), (-76, -80), (-102, -94), (-114, -50)]), haarfarbe, False)
        for x in (-96, -64, -30, 6, 40, 78): e.s(f([(x * .7, -200 + abs(x) * .3), (x * .95, -150), (x, -110)]), 6 * f.s, mal(haarfarbe, 2.0))
    if haar == "frau":
        e.f(f([(-124, 20), (-136, -80), (-100, -172), (0, -204), (100, -172), (136, -80), (124, 20), (108, -60), (60, -128), (0, -152), (-60, -128), (-108, -60)]), haarfarbe); e.s(f([(-118, -110), (-50, -168), (0, -178), (50, -168), (118, -110)]), 11 * f.s, SCHWEFEL)


def brust(e, f, farbe=TUNIKA, dunkel=TUNIKA2, seite=1, mantel=None, lang=1100):
    p = e.f(f([(-76, 236), (-190, 280), (-300, 350), (-360, 540), (-390, lang), (390, lang), (360, 540), (300, 350), (190, 280), (76, 236), (0, 330)]), farbe)
    e.in_(p, f([(seite * 60, 200), (seite * 100, 480), (seite * 60, lang), (seite * 600, lang), (seite * 600, 200)]), dunkel); e.in_(p, f([(seite * 230, 200), (seite * 220, 520), (seite * 190, lang), (seite * 600, lang), (seite * 600, 200)]), SCHWARZ)
    for x in (-250, -160, -70, 60, 150): e.f(f([(x * .7, 350 + abs(x) * .2), (x + 12, 600), (x + 4, lang), (x - 20, lang), (x - 8, 600)]), SCHWARZ if x > 0 else dunkel)
    e.rillen(p, .2, 26 * f.s, 8 * f.s, SCHWARZ, 1.0 if seite > 0 else 0, .6, 3)
    if mantel:
        m = e.f(f([(-196, 262), (-330, 340), (-400, 560), (-420, lang), (60, lang), (150, 640), (250, 440), (270, 320), (190, 268), (120, 400), (-60, 470), (-160, 380)]), mantel); e.in_(m, f([(-20, 400), (-90, 700), (-60, lang), (500, lang), (500, 200), (180, 220)]), mal(mantel, .5))
        for a in ((-300, 420), (-220, 470), (-120, 520), (0, 520)): e.s(f([a, (a[0] - 20, a[1] + 200), (a[0] - 30, lang)]), 13 * f.s, mal(mantel, .3))
        e.f(f(kreis(-206, 318, 34)), SCHWEFEL); e.f(f(kreis(-206, 318, 19)), SCHWEFEL2)


def mensch(e, f, farbe=TUNIKA, kopf=(0, -190), hals=(0, -140), arm1=((-36, -80), (-26, -20)), arm2=((36, -80), (30, -20)), bein1=((-18, 84), (-24, 170)), bein2=((18, 84), (24, 170)), blick=1, haut=HAUT_, haar=(38, 28, 22), kissen_=False, robe=False, licht=None, mund=False):
    """Ganze Figur aus Gelenken, Hüfte bei (0, 0)"""
    s = f.s; d = mal(farbe, .45); hd = mal(haut, .6); hx, hy = hals; kx, ky = kopf
    def glied(p, w, c): e.s(f(p), w * s, c, len(p) > 2, False); [e.f(f(kreis(q[0], q[1], w * .5, n=12)), c) for q in p]
    glied([(hx, hy + 14), arm1[0], arm1[1]], 21, hd); e.f(f(kreis(*arm1[1], 13, n=10)), hd)
    if not robe:
        for b, c in ((bein1, hd), (bein2, haut)): glied([(0, 6), b[0], b[1]], 25, c); v = blick * 20; e.f(f([(b[1][0] - blick * 13, b[1][1] - 10), (b[1][0] + v * .4, b[1][1] - 10), (b[1][0] + v * 1.5, b[1][1] + 9), (b[1][0] - blick * 14, b[1][1] + 10)]), SCHWARZ, False)
    ks = sorted((bein1[0], bein2[0])); u = 168 if robe else 66; sx = (hx * .0)
    p = e.f(f([(hx - 14, hy - 6), (hx - 44, hy + 10), (-40, -60), (-36, 0), (ks[0][0] - 30, u), (ks[1][0] + 30, u), (36, 0), (40, -60), (hx + 44, hy + 10), (hx + 14, hy - 6)]), farbe, False)
    e.in_(p, f([(hx + blick * 6, hy - 40), (blick * 10, 0), (blick * 2, u + 20), (-blick * 200, u + 20), (-blick * 200, hy - 40)]), d, False)
    for x in (-18, 4, 22): e.s(f([(x * .8, 4), (x + (ks[0][0] + ks[1][0]) * .3, u - 4)]), 6 * s, mal(farbe, .3), False)
    e.s(f([(-38, -8), (38, -8)]), 9 * s, MANTEL2, False, False)
    glied([(hx, hy + 12), (kx, ky + 14)], 20, hd)
    k = e.f(f(kreis(kx, ky, 27, 32)), haut); e.in_(k, f(kreis(kx - blick * 22, ky + 4, 24, 40)), hd); e.f(f([(kx + blick * 24, ky - 6), (kx + blick * 38, ky + 7), (kx + blick * 23, ky + 9)]), haut, False); e.f(f(kreis(kx + blick * 13, ky - 5, 3.6, n=8)), SCHWARZ)
    if mund: e.f(f(kreis(kx + blick * 14, ky + 17, 6, 8, 8)), SCHWARZ)
    e.f(f([(kx + blick * 22, ky - 20), (kx + blick * 6, ky - 15), (kx - blick * 8, ky - 8), (kx - blick * 12, ky + 14), (kx - blick * 29, ky + 12), (kx - blick * 33, ky - 14), (kx - blick * 16, ky - 36), (kx + blick * 10, ky - 37)]), haar)
    glied([(hx + 2, hy + 16), arm2[0], arm2[1]], 21, haut); e.f(f(kreis(*arm2[1], 13, n=10)), haut); glied([(hx - 2, hy + 18), (hx + (arm2[0][0] - hx) * .55, hy + 18 + (arm2[0][1] - hy - 18) * .55)], 31, farbe)
    if kissen_: q = e.f(f([(kx - 62, ky - 64), (kx, ky - 72), (kx + 62, ky - 64), (kx + 56, ky - 42), (kx + 64, ky - 20), (kx, ky - 26), (kx - 64, ky - 20), (kx - 56, ky - 42)]), LEINEN); e.in_(q, f([(kx - 80, ky - 38), (kx + 80, ky - 38), (kx + 80, ky), (kx - 80, ky)]), LEINEN2, False); e.s(f([(kx, ky - 70), (kx - blick * 6, ky - 20), (kx - blick * 2, ky + 32)]), 9 * s, (244, 236, 212), False, False)
    if licht: e.s(f([(hx + blick * 42, hy + 12), (blick * 38, -60), (blick * 34, 0)]), 6 * s, licht)


def rennt(e, f, farbe, blick=1, **k):
    b = blick; a = dict(kopf=(b * 34, -186), hals=(b * 22, -138), arm1=((-b * 30, -86), (-b * 62, -122)), arm2=((b * 60, -90), (b * 92, -140)), bein1=((-b * 26, 70), (-b * 96, 116)), bein2=((b * 56, 62), (b * 48, 150)), blick=b); a.update(k); mensch(e, f, farbe, **a)


def schiff(e, f, segel=LEINEN, rumpf=(52, 38, 26), licht=SCHWEFEL2, ruder=True, segel2=None):
    """Kriegsschiff von der Seite, Bug nach rechts"""
    s = f.s
    e.f(f([(-10, -20), (4, -20), (4, -420), (-8, -420)]), (40, 28, 20), False); e.s(f([(-170, -392), (0, -400), (170, -392)]), 13 * s, (40, 28, 20), False, False)
    p = e.f(f([(-160, -388), (160, -388), (186, -240), (150, -110), (-140, -110), (-120, -250)]), segel); e.in_(p, f([(20, -420), (70, -240), (30, -80), (260, -80), (260, -420)]), segel2 or mal(segel, .5))
    for x in (-90, -20, 50, 110): e.s(f([(x, -386), (x + 24, -240), (x, -112)]), 5 * s, mal(segel, .4))
    [e.s(f([(0, -418), (x, -40)]), 4 * s, (24, 19, 15), False, False) for x in (-290, 300)]
    h = e.f(f([(-360, -170), (-330, -186), (-330, -90), (-280, -36), (300, -36), (350, -90), (366, -60), (340, 20), (430, 46), (340, 66), (270, 80), (-240, 80), (-330, 10), (-372, -90)]), rumpf); e.in_(h, f([(-400, -20), (420, -20), (420, 4), (-400, 4)]), licht, False); e.rillen(h, .02, 17 * s, 5 * s, SCHWARZ, 0, 1, 3)
    e.f(f(kreis(322, -2, 17, 13)), (240, 230, 200)); e.f(f(kreis(326, -2, 7)), SCHWARZ)
    for i in range(9): e.f(f(kreis(-220 + i * 56, -46, 24)), MANTEL if i % 2 else SCHWEFEL2); e.f(f(kreis(-220 + i * 56, -46, 8)), SCHWARZ)
    if ruder: [e.s(f([(-230 + i * 40, 36), (-280 + i * 40, 138)]), 8 * s, (120, 96, 60), False, False) for i in range(13)]


def lampe(e, L, x, y, s=1.0, k=.5, r=360):
    f = form(x, y, s); e.f(f([(-60, 0), (-40, -24), (30, -24), (74, -12), (80, 2), (40, 20), (-30, 24)]), (150, 92, 50)); e.s(f([(-52, -8), (-86, -26), (-80, 10), (-50, 8)]), 10 * s, (150, 92, 50)); e.f(f([(62, -14), (56, -44), (70, -86), (84, -44), (78, -14)]), (255, 176, 70)); e.f(f([(65, -16), (63, -36), (70, -58), (77, -36), (75, -16)]), (255, 240, 200))
    if L is not None: L.schein(x + 70 * s, y - 40 * s, r, GLUT, k)


def raum(L, seed, wand=(70, 34, 22), fenster=None):
    """Pompejanisches Zimmer: rote Wand mit gelben Feldern"""
    L.append(grund(mal(wand, .8), (8, 6, 5), seed, .45)); e = E(.35)
    e.f([(-60, 0), (1140, 0), (1140, 150), (-60, 150)], (40, 34, 20), False); e.s([(-60, 152), (1140, 152)], 9, SCHWEFEL2, False, False)
    for x in (60, 420, 780): e.s([(x, 210), (x + 250, 210), (x + 250, 930), (x, 930), (x, 210)], 7, SCHWEFEL2, False, False)
    e.f([(-60, 990), (1140, 990), (1140, 1990), (-60, 1990)], (18, 14, 11), False); e.s([(-60, 990), (1140, 990)], 8, SCHWEFEL2, False, False)
    if fenster:
        x, y, b, h = fenster; e.f([(x, y), (x + b, y), (x + b, y + h), (x, y + h)], (92, 70, 24), False); q = E(.36); berg(q, x + b / 2, y + h, b * .62, h * .52, (24, 20, 16), (120, 80, 30), 22, True); g = np.array([(x, y), (x + b, y), (x + b, y + h), (x, y + h)])
        pinie(q, x + b / 2, y + h * .48, .30, 3, (48, 42, 32), (170, 124, 44), 300); m = Image.new("L", q.im.size); ImageDraw.Draw(m).rectangle((x * 2, y * 2, (x + b) * 2, (y + h) * 2), fill=255); q.im.putalpha(ImageChops.multiply(q.im.getchannel("A"), m)); L += [e, q]; e = E(.37)
        e.s([(x, y), (x + b, y), (x + b, y + h), (x, y + h), (x, y)], 22, (44, 28, 18), False, False)
    L.append(e)


# ── Einstellungen ──
def a01():  # das Kissen auf dem Kopf
    L = [himmel(1.5), E(.2, True, flacker=.1).schein(540, 520, 820, (230, 170, 50), .55)]; b = E(.4); berg(b, 860, 1180, 560, 560, (40, 34, 24), SCHWEFEL2); L.append(b)
    e = E(1.0, mitte=(540, 900)); f = form(540, 690, 1.42); brust(e, form(540, 640, 1.25)); gesicht(e, f, 1, "angst", "keins"); kissen(e, f); L.append(e); steine(L, 2, 1300, .8, 5, k=5); return L


def a02():  # Steine vom Himmel
    L = [himmel(1.7, 7), E(.2, True).schein(540, 300, 900, (240, 180, 60), .45)]; w = E(.4); r = np.random.default_rng(2); [puff(w, r.uniform(-20, 1100), r.uniform(-20, 250), r.uniform(110, 190), (50, 44, 34), SCHWEFEL2) for _ in range(22)]; L.append(w)
    b = E(.6); b.f([(-60, 1090), (1140, 1070), (1140, 1990), (-60, 1990)], (34, 31, 25), False); L.append(b)
    e = E(1.0); rennt(e, form(250, 890, 1.35), TUNIKA, 1, kissen_=True, mund=True); rennt(e, form(560, 860, 1.5), MANTEL, 1, kissen_=True, mund=True); rennt(e, form(850, 900, 1.3), (120, 122, 92), 1, kissen_=True); L.append(e); steine(L, 5, 1700, 1.35, 9); return L


def a03():  # der Golf, Titel
    L = [grund((120, 96, 36), (20, 18, 13), 9, .5), E(.1, True).schein(540, 700, 700, (240, 190, 70), .5)]; b = E(.3); pinie(b, 540, 640, .62, 2, (58, 50, 36), SCHWEFEL2, 200); berg(b, 540, 1000, 560, 380); L.append(b)
    m = E(.6); meer(m, 985, (30, 36, 32), (150, 126, 56)); [m.f([(x, 1000), (x, 1000 - h), (x + 34, 1000 - h - 18), (x + 68, 1000 - h), (x + 68, 1000)], (196, 176, 122), False) for x, h in ((60, 44), (140, 60), (220, 38), (800, 46), (884, 64), (966, 40))]; L.append(m)
    s = E(1.0, weg=lambda t: (14 * t, 5 * math.sin(1.6 * t), 1, .015 * math.sin(1.3 * t), 1), mitte=(330, 1090)); schiff(s, form(330, 1110, .42)); L.append(s); return L


def a04():  # Ausbruch
    L = [grund((110, 74, 22), (16, 10, 7), 11, .7), E(.2, True, flacker=.3).schein(540, 700, 900, (255, 130, 40), .8)]; w = E(.45, weg=lambda t: (0, -26 * t, 1 + .05 * t, 0, 1), mitte=(540, 700)); pinie(w, 540, 740, 1.12, 5, (52, 42, 32), (190, 122, 44), 380); L.append(w)
    f = E(.6, weg=lambda t: (0, 0, .75 + .3 * weich(t / .5) + .03 * math.sin(9 * t), 0, 1), mitte=(540, 760)); r = np.random.default_rng(3)
    for i in range(26): a = r.uniform(-1.0, 1.0); l = r.uniform(180, 520); f.s([(540 + 60 * a, 750), (540 + math.sin(a) * l * .6, 750 - math.cos(a) * l * .8), (540 + math.sin(a) * l * 1.1, 750 - math.cos(a) * l * .78 + 60)], r.uniform(9, 22), LAVA if i % 3 else (255, 220, 120))
    L.append(f); b = E(.8); berg(b, 540, 1330, 900, 580, (30, 22, 18), (190, 96, 32), 120, True); L.append(b); L.append(E(.9, True, flacker=.35).schein(540, 740, 420, (255, 170, 70), .7)); return L


def a05():  # alle fliehen, von links nach rechts
    L = [himmel(1.6, 13), E(.2, True, flacker=.2).schein(160, 640, 760, (255, 150, 50), .7)]; b = E(.35); pinie(b, 170, 500, .55, 4, (56, 48, 36), SCHWEFEL2, 240); berg(b, 170, 1000, 420, 520, lava=True); L.append(b)
    h = E(.6); [h.f([(x, 1000), (x, 1000 - y), (x + w / 2, 960 - y), (x + w, 1000 - y), (x + w, 1000)], c, False) for x, y, w, c in ((560, 150, 170, (70, 58, 34)), (730, 210, 190, (56, 46, 30)), (920, 170, 200, (76, 62, 36)))]; h.f([(-60, 1000), (1140, 1000), (1140, 1990), (-60, 1990)], (36, 31, 22), False); L.append(h)
    e = E(1.0, weg=lambda t: (30 * t, 8 * abs(math.sin(8 * t)), 1, 0, 1)); [rennt(e, form(x, y, s), c, 1, mund=i % 2 == 0, licht=None) for i, (x, y, s, c) in enumerate(((100, 880, 1.15, (120, 122, 92)), (330, 900, 1.3, MANTEL), (590, 880, 1.2, TUNIKA), (840, 910, 1.35, (150, 110, 40))))]; L.append(e)
    v = E(1.4, weg=lambda t: (70 * t, 10 * abs(math.sin(7 * t)), 1, 0, 1)); v.f([(-200, 1990), (-200, 1180), (0, 1130), (240, 1170), (500, 1120), (760, 1180), (1000, 1130), (1300, 1180), (1300, 1990)], SCHWARZ); L.append(v); return L


def a06():  # ein Schiff fährt auf den Berg zu
    L = [himmel(1.6, 15), E(.2, True, flacker=.2).schein(780, 560, 760, (250, 150, 50), .75)]; b = E(.3); pinie(b, 780, 470, .66, 6, (54, 46, 34), SCHWEFEL2, 230); berg(b, 780, 900, 520, 440, lava=True); L.append(b)
    m = E(.6); meer(m, 890, (24, 30, 28), (140, 112, 48)); L.append(m); k = E(.7, weg=lambda t: (-55 * t, 0, 1, 0, 1))
    for x, y, s in ((700, 930, .8), (900, 960, 1.0), (1040, 925, .7), (520, 925, .6)): f = form(x, y, s, True); k.f(f([(-60, -14), (60, -14), (84, -26), (56, 16), (-50, 16), (-76, -20)]), (20, 16, 12)); k.f(f([(-4, -14), (-4, -100), (46, -30)]), ASCHE2, False); [k.f(f(kreis(q, -26, 9)), (20, 16, 12)) for q in (-40, -22, 28)]
    L.append(k); s = E(1.1, weg=lambda t: (46 * t, 7 * math.sin(1.8 * t), 1, .02 * math.sin(1.5 * t), 1), mitte=(330, 1060)); schiff(s, form(320, 1090, .80), segel=(200, 64, 40)); L.append(s); return L


def a07():  # Plinius der Ältere
    L = [himmel(1.3, 17), E(.2, True).schein(420, 520, 760, (220, 170, 60), .6)]; m = E(.3); meer(m, 900, (26, 30, 26), (120, 100, 46)); schiff(m, form(860, 880, .42)); schiff(m, form(200, 890, .38)); L.append(m)
    e = E(1.05); f = form(540, 610, 1.36); brust(e, form(540, 590, 1.30), mantel=MANTEL); gesicht(e, f, 1, "ruhig", "alt", (214, 164, 124), (142, 92, 62)); L.append(e); return L


def a08():  # Rectina ruft am Fuß des Berges
    L = [himmel(1.5, 19), E(.2, True, flacker=.25).schein(540, 330, 760, (255, 140, 46), .8)]; b = E(.35); pinie(b, 540, 240, .6, 8, (54, 44, 32), (190, 122, 44), 200); berg(b, 540, 1000, 700, 770, lava=True, krater=70); L.append(b)
    h = E(.7); h.f([(60, 1990), (60, 800), (1020, 800), (1020, 1990)], (120, 100, 62), False); h.f([(20, 810), (540, 640), (1060, 810)], (96, 50, 30), False); h.rillen(np.array([(20, 810), (540, 640), (1060, 810)], float), 1.57, 30, 9, SCHWARZ, 0, 1, 3)
    for x in (110, 250, 780, 920): h.f([(x, 830), (x + 56, 830), (x + 50, 1500), (x + 6, 1500)], LEINEN, False); h.f([(x + 34, 830), (x + 56, 830), (x + 50, 1500), (x + 34, 1500)], LEINEN2, False)
    h.f([(370, 1500), (370, 850), (710, 850), (710, 1500)], (20, 14, 10), False); L.append(h)
    e = E(1.05); f = form(540, 930, 1.75); mensch(e, f, (176, 150, 70), kopf=(0, -120), hals=(0, -72), arm1=((-66, -110), (-84, -196)), arm2=((66, -110), (88, -200)), robe=True, haar=(60, 30, 16), mund=True); L.append(e); return L


def a09(t0=2.0):  # Vogelblick auf die Flotte, erst Asche, dann Steine
    L = [grund((44, 50, 44), (18, 22, 20), 21, .5)]; m = E(.3); r = np.random.default_rng(6)
    for i in range(70): x, y = r.uniform(-40, 1080), r.uniform(0, 1900); m.s([(x, y), (x + 40, y - 9), (x + 90, y)], 5, (92, 94, 74))
    L.append(m)
    for i, (x, y, s) in enumerate(((300, 480, 1.0), (770, 330, .8), (690, 860, 1.12))):
        e = E(.8 + .1 * i, weg=lambda t, i=i: (3 * math.sin(t + i), -26 * t, 1, .012 * math.sin(1.4 * t + i), 1), mitte=(x, y)); f = form(x, y, s)
        for v in (-1, 1): [e.s(f([(v * 50, q), (v * 150, q + 40)]), 9 * s, (170, 140, 86), False, False) for q in range(-130, 170, 34)]
        for v in (-1, 1): e.s(f([(v * 30, 250), (v * 90, 360), (v * 170, 470)]), 9 * s, (120, 124, 104))
        p = e.f(f([(0, -300), (40, -210), (66, -80), (66, 120), (40, 230), (0, 262), (-40, 230), (-66, 120), (-66, -80), (-40, -210)]), (84, 60, 38)); e.rillen(p, 1.57, 17 * s, 5 * s, SCHWARZ, 0, 1, 4); e.in_(p, f([(20, -320), (30, 280), (120, 280), (120, -320)]), (44, 31, 21), False)
        e.f(f([(-128, -60), (0, -100), (128, -60), (120, -10), (0, -40), (-120, -10)]), LEINEN); e.f(f([(0, -100), (128, -60), (120, -10), (0, -40)]), LEINEN2, False); [e.f(f(kreis(a, b, 12)), ASCHE) for a, b in ((-28, 60), (22, 100), (-20, 150), (18, 190), (0, -180), (-26, 10))]; L.append(e)
    steine(L, 5, 1500, 1.5, 12, von=t0); return L


def a11():  # der Steuermann
    L = [himmel(1.2, 23), E(.2, True, flacker=.2).schein(860, 420, 700, (240, 140, 44), .6)]; m = E(.4); meer(m, 940, (24, 28, 26), (120, 98, 44)); L.append(m); s = E(.7); s.f([(-60, 1990), (-60, 930), (240, 990), (1140, 1010), (1140, 1990)], (56, 40, 27), False); s.s([(-60, 930), (240, 990), (1140, 1010)], 16, SCHWEFEL2, False, False); L.append(s)
    r = E(.95, weg=lambda t: (0, 0, 1, -.05 + .06 * math.sin(2.2 * t), 1), mitte=(880, 1100)); r.s([(790, 420), (960, 1500)], 42, (120, 88, 52), False, False); r.s([(778, 420), (948, 1500)], 12, (190, 150, 92), False, False); L.append(r)
    e = E(1.05); brust(e, form(440, 640, 1.05), (110, 112, 84), (58, 58, 44), -1); gesicht(e, form(440, 630, 1.22), -1, "angst", "jung", mund=.6); e.s([(700, 1090), (800, 960), (826, 800)], 92, HAUT_2); [e.f(kreis(836 + q * 5, 712 + q * 32, 62, 21), HAUT_ if q < 3 else HAUT_2) for q in range(4)]; L.append(e); steine(L, 2, 1500, .9, 15, k=5); return L


def a12():  # Plinius am Bug: Zitat 1
    L = [himmel(1.8, 25), E(.2, True, flacker=.2).schein(800, 420, 760, (255, 150, 50), .85)]; b = E(.3); pinie(b, 820, 330, .52, 9, (58, 48, 34), (190, 130, 48), 200); berg(b, 820, 760, 420, 430, lava=True); L.append(b); m = E(.5); meer(m, 750, (28, 30, 26), (150, 116, 48)); L.append(m)
    e = E(1.05, weg=lambda t: (0, 8 * math.sin(1.7 * t), 1, .012 * math.sin(1.4 * t), 1), mitte=(300, 1000)); e.f([(-60, 1990), (-60, 850), (380, 830), (560, 740), (620, 700), (600, 800), (480, 1000), (420, 1990)], (52, 38, 26)); e.s([(-60, 850), (380, 830), (560, 740), (620, 700)], 18, SCHWEFEL2)
    f = form(270, 580, 1.55); e.f(f([(-10, -150), (-50, -120), (-100, 0), (-130, 160), (-30, 172), (10, 0)]), MANTEL); mensch(e, f, TUNIKA, arm1=((-38, -80), (-34, -14)), arm2=((66, -130), (142, -146)), haar=(170, 164, 148), haut=(214, 164, 124)); L.append(e); steine(L, 2, 1500, .8, 17, k=4); return L


def a13():  # Landung in Stabiae
    L = [himmel(1.0, 27), E(.2, True, flacker=.2).schein(200, 420, 600, (240, 130, 44), .5)]; b = E(.3); pinie(b, 200, 440, .5, 10, (44, 38, 29), (150, 104, 40), 200); berg(b, 200, 900, 420, 460, lava=True); L.append(b)
    h = E(.55); r = np.random.default_rng(5); h.f([(420, 1010), (520, 760), (760, 640), (1140, 600), (1140, 1010)], (34, 29, 22), False)
    for x, y, w, q in ((500, 830, 130, 120), (640, 740, 150, 130), (800, 670, 150, 130), (950, 620, 170, 150), (600, 900, 140, 100), (760, 850, 160, 130), (930, 820, 180, 150)):
        h.f([(x, y + q), (x, y), (x + w, y), (x + w, y + q)], (128, 108, 66), False); h.f([(x + w * .6, y + q), (x + w * .6, y), (x + w, y), (x + w, y + q)], (70, 58, 36), False); h.f([(x - 12, y + 4), (x + w / 2, y - 44), (x + w + 12, y + 4)], (110, 54, 32), False); [h.f([(x + a, y + 74), (x + a, y + 36), (x + a + 22, y + 36), (x + a + 22, y + 74)], (255, 190, 90), False) for a in (22, 64)]
    L.append(h); m = E(.6); meer(m, 1000, (22, 25, 23), (120, 96, 42)); L.append(m); s = E(1.0, weg=lambda t: (60 * weich(t / 2.2), 6 * math.sin(1.7 * t), 1, .015 * math.sin(1.4 * t), 1), mitte=(300, 1080)); schiff(s, form(290, 1090, .66), segel=(200, 64, 40)); L.append(s); return L


def a15():  # das Bad
    L = []; raum(L, 29, (58, 60, 44), (650, 230, 320, 400)); L.append(E(.4, True, flacker=.25).schein(810, 420, 460, (255, 140, 46), .45))
    e = E(1.0, weg=lambda t: (0, 6 * math.sin(1.5 * t), 1, 0, 1)); f = form(400, 610, 1.06); q = e.f(f([(-76, 236), (-200, 270), (-290, 350), (-320, 560), (320, 560), (290, 350), (200, 270), (76, 236)]), (214, 164, 124)); e.in_(q, f([(70, 200), (90, 600), (500, 600), (500, 200)]), (142, 92, 62)); gesicht(e, f, 1, "zu", "alt", (214, 164, 124), (142, 92, 62)); L.append(e)
    w = E(1.1); w.f([(40, 1000), (1040, 1000), (1000, 1990), (80, 1990)], (150, 140, 112), False); w.f([(40, 990), (1040, 990), (1060, 1050), (20, 1050)], (216, 206, 172), False); w.f([(80, 996), (180, 966), (540, 956), (900, 966), (1000, 996), (900, 1020), (540, 1030), (180, 1020)], (70, 116, 112)); [w.s([(x, 990), (x + 50, 984), (x + 100, 990)], 6, (180, 210, 196)) for x in (170, 330, 560, 760)]
    L.append(w); d = E(1.2, unschaerfe=14, weg=lambda t: (12 * math.sin(t), -34 * t, 1, 0, .8)); [d.s([(x, 960), (x - 36, 860), (x + 30, 760), (x - 16, 640)], 40, (190, 196, 180, 120)) for x in (140, 720, 900)]; L.append(d); return L


def a16():  # das Abendessen
    L = []; raum(L, 31, (96, 34, 22), (120, 230, 280, 360)); li = E(1.12, True, flacker=.2); L.append(E(.4, True, flacker=.25).schein(260, 400, 400, (255, 140, 46), .4))
    g = E(.8); gesicht(g, form(230, 760, .62), -1, "angst", "jung", mund=.5); brust(g, form(230, 750, .62), (110, 112, 84), (58, 58, 44), -1); gesicht(g, form(870, 750, .62), 1, "angst", "frau", mund=.5); brust(g, form(870, 740, .62), (150, 110, 40), (80, 58, 24)); L.append(g)
    e = E(1.0); f = form(550, 560, .98); brust(e, f, mantel=MANTEL); gesicht(e, f, 1, "ruhig", "alt", (214, 164, 124), (142, 92, 62)); L.append(e)
    t = E(1.1); t.f([(-60, 1010), (1140, 1010), (1140, 1990), (-60, 1990)], (74, 46, 28), False); t.s([(-60, 1010), (1140, 1010)], 16, (170, 116, 66), False, False)
    t.f(kreis(330, 990, 130, 26), ASCHE); t.f([(230, 984), (300, 946), (390, 950), (430, 982), (470, 954), (466, 1010), (430, 990), (380, 1008), (290, 1008)], (128, 140, 130)); t.f(kreis(278, 976, 6), SCHWARZ)
    b = t.f(kreis(780, 960, 104, 54), (190, 128, 62)); [t.s([(780, 962), (780 + 100 * math.cos(a), 960 + 52 * math.sin(a))], 7, (92, 54, 26), False) for a in np.linspace(0, 6.28, 9)[:-1]]
    [t.f(kreis(560 + (i % 5) * 25 - (i // 5) * -12, 996 - (i // 5) * 24, 15), (92, 40, 84) if i % 2 else (126, 60, 112)) for i in range(5)]; [t.f(kreis(572 + i * 25, 972, 15), (126, 60, 112)) for i in range(4)]; [t.f(kreis(584 + i * 25, 949, 15), (92, 40, 84)) for i in range(3)]
    lampe(t, li, 960, 994, .9, .4, 420); L += [t, li]; return L


def a17():  # der Schlaf
    L = [grund((40, 32, 22), (6, 6, 7), 33, .5)]; w = E(.3); w.s([(80, 230), (1000, 230), (1000, 1000), (80, 1000), (80, 230)], 7, SCHWEFEL3, False, False); L.append(w); li = E(1.1, True, flacker=.2); b = E(.9)
    b.f([(60, 1180), (60, 640), (110, 600), (150, 640), (150, 1180)], (110, 70, 38)); b.f([(930, 1180), (930, 800), (975, 770), (1020, 800), (1020, 1180)], (110, 70, 38)); b.f([(80, 1000), (1000, 1000), (1000, 1080), (80, 1080)], (86, 54, 30), False); p = b.f([(140, 870), (260, 820), (440, 840), (480, 930), (430, 1000), (150, 1000)], LEINEN); b.in_(p, [(130, 940), (500, 950), (500, 1020), (130, 1020)], LEINEN2); L.append(b)
    e = E(1.0, weg=lambda t: (0, 0, 1 + .018 * math.sin(2.4 * t), 0, 1), mitte=(700, 1000)); q = e.f([(420, 1004), (430, 900), (520, 800), (660, 700), (790, 720), (880, 830), (960, 900), (990, 1004)], MANTEL); e.in_(q, [(420, 1010), (560, 900), (760, 850), (1000, 900), (1000, 1010)], MANTEL2); [e.s([(x, 1000), (x + 30, 880), (x + 10 + (700 - x) * .2, 770 + abs(700 - x) * .35)], 9, mal(MANTEL, .35)) for x in (520, 610, 700, 790, 880)]; L.append(e)
    k = E(1.02); gesicht(k, form(340, 800, .92, dreh=-1.05), 1, "zu", "alt", (214, 164, 124), (142, 92, 62), mund=.55); L.append(k); t = E(1.05); lampe(t, li, 830, 560, .9, .55, 560); t.f([(740, 582), (960, 582), (960, 604), (740, 604)], (110, 70, 38), False); L += [t, li]; return L


def a18():  # vor der Tür
    L = []; raum(L, 35, (70, 30, 20)); t = E(.7); t.f([(330, 1010), (330, 260), (750, 260), (750, 1010)], (30, 20, 13), False); [t.f([(x, 1000), (x, 290), (x + 178, 290), (x + 178, 1000)], (112, 70, 38), False) for x in (356, 546)]; [t.s([(x + a, 300), (x + a, 990)], 6, (54, 33, 20), False, False) for x in (356, 546) for a in (45, 90, 134)]; [t.f(kreis(x, 650, 24), SCHWEFEL) for x in (504, 576)]; [t.f(kreis(x, 650, 13), (112, 70, 38)) for x in (504, 576)]
    [t.f(kreis(x, y, 9), SCHWARZ) for x in (376, 514, 566, 704) for y in (330, 500, 800, 960)]; t.f([(356, 1000), (724, 1000), (724, 1016), (356, 1016)], (255, 190, 90), False); L.append(t); L.append(E(.75, True, flacker=.2).schein(540, 1010, 380, GLUT, .6, .5))
    e = E(1.0); mensch(e, form(200, 800, 1.5), (120, 122, 92), kopf=(26, -190), hals=(12, -140), arm1=((60, -100), (84, -160)), arm2=((40, -84), (66, -126)), blick=1); mensch(e, form(890, 800, 1.5), TUNIKA, kopf=(-26, -190), hals=(-12, -140), arm1=((-60, -100), (-84, -160)), arm2=((-40, -84), (-66, -126)), blick=-1); L.append(e)
    for i in range(3):   # Schnarchwellen
        s = E(1.1, weg=lambda t, i=i: (0, -40 * ((t * .8 + i / 3) % 1), 1 + .35 * ((t * .8 + i / 3) % 1), 0, math.sin(math.pi * ((t * .8 + i / 3) % 1))), mitte=(540, 560)); s.s([(440 - i * 6, 480), (490, 440), (540, 480), (590, 520), (640 + i * 6, 480)], 13, LEINEN); L.append(s)
    return L


def a19():  # der brennende Berg in der Nacht
    L = [grund((34, 20, 14), (6, 5, 6), 37, .7), E(.2, True, flacker=.3).schein(540, 640, 900, (255, 110, 34), .85)]; b = E(.4); pinie(b, 540, 430, .85, 12, (34, 27, 23), (150, 72, 28), 180); berg(b, 540, 1060, 760, 640, (22, 16, 14), (150, 66, 24), 80, True); L.append(b); f = E(.5)
    r = np.random.default_rng(8)
    for i in range(20):
        x = r.uniform(160, 920); y = 1050 - max(0, 1 - abs(x - 540) / 520) * 470 * r.uniform(.1, .9); s = r.uniform(.6, 1.4); q = form(x, y, s); f.f(q([(-26, 6), (-30, -30), (-12, -64), (2, -100), (14, -58), (32, -28), (26, 6)]), LAVA); f.f(q([(-13, 4), (-12, -26), (2, -56), (14, -24), (12, 4)]), (255, 222, 120))
    L.append(f); d = E(1.0); [d.f([(x, 1990), (x, 1070 - h), (x + w / 2, 1030 - h), (x + w, 1070 - h), (x + w, 1990)], (10, 8, 8), False) for x, h, w in ((-60, 30, 260), (200, 0, 200), (400, 40, 220), (620, 10, 190), (810, 50, 330))]; L.append(d); return L


def a20():  # Morgen ohne Licht
    L = [grund((24, 23, 20), (7, 7, 7), 39, .8)]; s = E(.15); p = s.f(kreis(540, 380, 130, n=40), (92, 76, 36)); L.append(s); w = E(.3, unschaerfe=5, weg=lambda t: (16 * t, 0, 1, 0, 1)); r = np.random.default_rng(3); [puff(w, r.uniform(-60, 1100), r.uniform(330, 620), r.uniform(90, 150), (30, 29, 26), (58, 54, 42)) for _ in range(20)]; L.append(w)
    b = E(.7); b.f([(-60, 1080), (1140, 1080), (1140, 1990), (-60, 1990)], (34, 33, 29), False); L.append(b); li = E(1.1, True, flacker=.3); e = E(1.0)
    for x, y, s, c, v in ((200, 890, 1.25, (120, 122, 92), 1), (530, 870, 1.35, MANTEL, 1), (850, 890, 1.25, TUNIKA, -1)): mensch(e, form(x, y, s), c, arm2=((v * 50, -96), (v * 78, -150)), blick=v, kissen_=True); fackel(e, li, x + v * 80 * s, y - 236 * s, .62, 0, .5)
    L += [e, li]; return L


def liegend(e, f, haut=(214, 164, 124), kissen_=False, gross=1):
    """Plinius auf dem Rücken, Kopf links"""
    if kissen_: p = e.f(f([(-300, 12), (-290, -46), (-190, -62), (-120, -40), (-116, 14)]), LEINEN); e.in_(p, f([(-310, -14), (-110, -14), (-110, 30), (-310, 30)]), LEINEN2, False)
    e.f(f([(230, -26), (330, -30), (392, -34), (400, -66), (418, -64), (420, 0), (230, 6)]), haut)
    p = e.f(f([(-130, 8), (-140, -40), (-90, -78), (0, -104), (90, -96), (170, -62), (260, -46), (270, 8)]), TUNIKA); e.in_(p, f([(-150, -26), (0, -46), (280, -20), (280, 20), (-150, 20)]), TUNIKA2); [e.s(f([(x, -80 + abs(x - 20) * .2), (x + 16, -30), (x + 6, 4)]), 6 * f.s, mal(TUNIKA, .35)) for x in (-60, 0, 60, 130, 190)]
    m = e.f(f([(-120, 6), (-130, -44), (-70, -72), (-30, -30), (-50, 8)]), MANTEL); e.s(f([(-80, -56), (-20, -28), (60, -54)]), 25 * f.s, haut); e.f(f(kreis(66, -56, 16)), haut)
    e.s(f([(-128, -22), (-160, -20)]), 32 * f.s, mal(haut, .7), False, False); k = e.f(f([(-160, 2), (-150, -32), (-158, -60), (-176, -76), (-190, -73), (-198, -92), (-208, -74), (-236, -66), (-250, -36), (-236, -4), (-200, 8)]), haut); e.in_(k, f([(-260, -20), (-140, -14), (-140, 20), (-260, 20)]), mal(haut, .65), False); e.f(f([(-212, -76), (-240, -72), (-264, -36), (-246, 0), (-214, 6), (-222, -20), (-216, -44)]), (176, 170, 154)); e.s(f([(-206, -58), (-198, -52), (-196, -62)]), 5 * f.s, SCHWARZ); e.s(f([(-178, -62), (-174, -48)]), 5 * f.s, SCHWARZ)


def strand(L, seed, hell=1.0, y=930):
    L.append(grund(mal((70, 60, 34), hell), mal((14, 13, 11), hell), seed, .7)); m = E(.4); meer(m, y - 170, mal((34, 40, 36), hell), mal((120, 108, 66), hell)); L.append(m); s = E(.8); s.f([(-60, y + 10), (300, y - 18), (700, y + 6), (1140, y - 24), (1140, 1990), (-60, 1990)], mal((92, 86, 68), hell)); r = np.random.default_rng(seed); [s.f(kreis(r.uniform(0, 1080), r.uniform(y + 30, y + 420), r.uniform(5, 16), r.uniform(4, 9), 9), mal(ASCHE2, hell * r.uniform(.5, 1.1))) for _ in range(60)]; L.append(s)


def a21():  # kaltes Wasser
    L = []; strand(L, 41, .9, 880); L.append(E(.9, True, flacker=.25).schein(880, 560, 620, GLUT, .5)); e = E(.95); f = form(330, 620, .98); brust(e, f, mantel=MANTEL); gesicht(e, f, -1, "ruhig", "alt", (206, 160, 126), (132, 88, 62), mund=.4); [e.f(f([(x, y), (x + 8, y + 18), (x, y + 28), (x - 8, y + 18)]), (190, 214, 206)) for x, y in ((84, -84), (-60, -110), (100, 40))]; L.append(e)
    h = E(1.15, weg=lambda t: (120 - 120 * weich(t / 1.0), 0, 1, 0, 1)); h.s([(1200, 940), (980, 900), (800, 860)], 104, HAUT_, True, False); h.f([(520, 690), (900, 690), (850, 810), (780, 860), (640, 860), (570, 810)], (150, 82, 44)); h.f([(720, 700), (900, 690), (850, 810), (780, 860), (720, 860)], (84, 44, 26)); h.f(kreis(710, 690, 190, 34), (190, 110, 62)); h.f(kreis(710, 694, 168, 25), (96, 150, 150)); h.s([(600, 690), (680, 684), (770, 692)], 8, (214, 236, 226)); [h.f(kreis(850 - i * 6, 790 + i * 30, 56, 20), HAUT_ if i < 2 else HAUT_2) for i in range(3)]; L.append(h); return L


def a22(t0=2.0):  # gestützt, dann der Zusammenbruch
    L = []; strand(L, 43, .85, 1060); L.append(E(.5, True, flacker=.25).schein(540, 640, 760, (240, 130, 50), .5)); b = E(.45); berg(b, 540, 900, 460, 420, lava=True); L.insert(2, b); fall = lambda t: weich((t - t0) / .75) ** 1.5
    p = E(1.0, weg=lambda t: (150 * fall(t), 200 * fall(t), 1, 1.45 * fall(t), 1), mitte=(540, 960)); f = form(540, 800, 1.75); p.f(f([(-20, -150), (-54, -110), (-66, 60), (-50, 130), (20, 120), (0, -60)]), MANTEL); mensch(p, f, TUNIKA, kopf=(10, -178), hals=(0, -136), arm1=((-60, -116), (-108, -112)), arm2=((60, -116), (108, -112)), bein1=((-26, 76), (-20, 150)), bein2=((24, 78), (36, 150)), haar=(170, 164, 148), haut=(206, 160, 126), mund=True)
    h = E(1.05, weg=lambda t: (-26 * fall(t), 0, 1, -.05 * fall(t), 1), mitte=(280, 1050)); mensch(h, form(290, 820, 1.65), (120, 122, 92), kopf=(10, -188), arm1=((40, -100), (84, -112)), arm2=((52, -80), (104, -72)), blick=1); g = E(1.05, weg=lambda t: (26 * fall(t), 0, 1, .05 * fall(t), 1), mitte=(800, 1050)); mensch(g, form(800, 820, 1.65), (150, 110, 40), kopf=(-10, -188), arm1=((-40, -100), (-84, -112)), arm2=((-52, -80), (-104, -72)), blick=-1); return L + [h, g, p]


def a24():  # der Neffe mit der Mutter in der Finsternis
    L = [grund((34, 33, 29), (6, 6, 6), 45, .7), E(.2, True).schein(540, 560, 640, (120, 112, 80), .5)]; b = E(.7); b.f([(-60, 1090), (1140, 1070), (1140, 1990), (-60, 1990)], (44, 42, 36), False); L.append(b); m = E(.5, unschaerfe=3); menge(m, 860, 9, 74, (22, 21, 19), 5, 0); L.append(m)
    e = E(1.0, weg=lambda t: (26 * t - 30, 7 * abs(math.sin(6 * t)), 1, 0, 1)); rennt(e, form(660, 850, 1.75), (176, 150, 70), 1, arm1=((-40, -80), (-110, -66)), mund=True); rennt(e, form(350, 880, 1.6), ASCHE, 1, robe=True, haar=(96, 88, 78), arm2=((50, -80), (106, -100)), bein1=((-34, 80), (-40, 160)), bein2=((26, 80), (40, 160))); L.append(e); return L


def a25():  # der Neffe, siebzehn
    L = [grund((44, 42, 34), (7, 7, 7), 47, .7), E(.2, True, flacker=.2).schein(300, 600, 640, (190, 140, 60), .55)]; e = E(1.05); f = form(540, 620, 1.42); brust(e, form(540, 610, 1.3), (176, 150, 70), (96, 80, 38)); gesicht(e, f, 1, "angst", "jung", mund=.25); [e.s(f(q), 7 * f.s, ASCHE2) for q in ([(-90, 40), (-60, 66)], [(-70, 90), (-44, 104)], [(-30, -120), (0, -112)])]; L.append(e); return L


def a26():  # schreiende Gesichter
    L = [grund((30, 28, 24), (5, 5, 5), 49, .7), E(.2, True, flacker=.35).schein(540, 640, 760, (220, 130, 50), .6)]
    for i, (x, y, s, d, h, v) in enumerate(((190, 360, .74, -.12, "jung", 1), (880, 380, .76, .14, "frau", -1), (550, 330, .66, .03, "alt", 1), (260, 800, 1.0, .10, "frau", 1), (800, 820, 1.02, -.08, "jung", -1))):
        e = E(.6 + .1 * i, weg=lambda t, i=i: (7 * math.sin(9 * t + i), 5 * math.sin(11 * t + 2 * i), 1, .02 * math.sin(7 * t + i), 1), mitte=(x, y)); brust(e, form(x, y, s), mal(TUNIKA, .28 + .06 * i), mal(TUNIKA2, .25)); gesicht(e, form(x, y, s, dreh=d), v, "angst", h, mal(HAUT_, .62 + .09 * i), mal(HAUT_2, .55 + .08 * i), mund=1.7); L.append(e)
    return L


def a27():  # Jahre später schreibt er
    L = []; raum(L, 51, (50, 40, 26)); li = E(1.12, True, flacker=.15); e = E(1.0); f = form(440, 560, 1.12); brust(e, f, LEINEN, LEINEN2); gesicht(e, f, 1, "ruhig", "jung", haarfarbe=(74, 62, 50)); L.append(e)
    t = E(1.1); t.f([(-60, 1010), (1140, 1010), (1140, 1990), (-60, 1990)], (74, 46, 28), False); t.s([(-60, 1010), (1140, 1010)], 16, (170, 116, 66), False, False); t.f([(270, 1000), (330, 880), (720, 880), (780, 1000)], LEINEN, False); [t.s([(360 - i * 12, 904 + i * 24), (690 + i * 12 - (i == 3) * 200, 904 + i * 24)], 6, (70, 52, 36), False, False) for i in range(4)]; t.s([(760, 1090), (700, 1010), (640, 950)], 66, HAUT_); t.f(kreis(630, 940, 46, 36), HAUT_); t.s([(720, 740), (606, 976)], 14, (50, 34, 22), False, False); lampe(t, li, 880, 994, 1.1, .6, 520); L += [t, li]; return L


def a28(t0=3.0):  # Zitat 2: Götterbilder, danach verlischt das letzte Licht
    L = [grund((40, 38, 32), (5, 5, 5), 53, .7)]; aus = lambda t: 1 - weich((t - t0 - 1.2) / 2.4); L.append(E(.2, True, weg=lambda t: (0, 0, 1, 0, .12 + .88 * aus(t))).schein(540, 460, 760, (210, 160, 60), .75))
    for i, (x, y, s) in enumerate(((190, 330, .74), (890, 330, .74), (540, 290, .92))):
        e = E(.6 + .12 * (i == 2), weg=lambda t, i=i: (0, 12 * weich((t - .6 - i * .3) / 2), 1, (-.05, .06, .02)[i] * weich((t - .6 - i * .3) / 2), 1), mitte=(x, 900)); f = form(x, y, s); brust(e, f, ASCHE, ASCHE2, lang=700); gesicht(e, f, 1, "zu", "jung" if i < 2 else "keins", ASCHE, ASCHE2, (136, 132, 120))
        if i == 2: h = e.f(f([(-122, 10), (-140, -80), (-112, -164), (-50, -200), (0, -208), (50, -200), (112, -164), (140, -80), (122, 10), (106, -70), (56, -126), (0, -136), (-56, -126), (-106, -70)]), (136, 132, 120)); [e.f(f([(v * a, b), (v * (a + 34), b - 22), (v * (a + 10), b + 16)]), SCHWEFEL2) for v in (-1, 1) for a, b in ((30, -190), (64, -172), (94, -140), (110, -104))]
        e.s(f([(-30, -156), (-10, -110), (-34, -70), (-14, -40)]), 7 * s, SCHWARZ); e.f(f([(-420, 700), (420, 700), (450, 780), (-450, 780)]), ASCHE3, False); L.append(e)
    d = E(1.6, weg=lambda t: (0, 0, 1, 0, .62 * (1 - aus(t)))); d.f([(-300, -300), (1400, -300), (1400, 2200), (-300, 2200)], SCHWARZ, False); L.append(d); return L


def a30():  # das Licht kehrt zurück
    L = [grund((196, 160, 74), (60, 54, 38), 55, .35), E(.15, True).schein(540, 560, 900, (255, 220, 120), .7)]; s = E(.15); s.f(kreis(540, 560, 104, n=40), (255, 240, 190)); L.append(s); b = E(.3); berg(b, 540, 960, 700, 300, (96, 86, 62), (190, 160, 86), 130); L.append(b); m = E(.5); meer(m, 950, (92, 92, 74), (226, 200, 120)); L.append(m)
    for v in (-1, 1):
        w = E(.8, weg=lambda t, v=v: (v * 190 * weich(t / 2.6), 0, 1, 0, 1)); r = np.random.default_rng(5 + v); [puff(w, 540 + v * r.uniform(150, 660), r.uniform(100, 860), r.uniform(100, 170), (74, 70, 60), (176, 150, 84), -v * .35, .1) for _ in range(20)]; L.append(w)
    L.append(E(.9, True).strahl([(500, 560), (580, 560), (900, 1300), (180, 1300)], (255, 220, 130), .4)); return L


def a31():  # Fund am Strand, Männer mit Blick auf den Liegenden
    L = []; strand(L, 57, 1.6, 860); L.append(E(.2, True).schein(760, 300, 700, (255, 220, 130), .5)); g = E(.9); [mensch(g, form(x, y, 1.15), c, kopf=(v * 14, -178), hals=(v * 6, -136), blick=v) for x, y, c, v in ((170, 700, (120, 122, 92), 1), (900, 690, (150, 110, 40), -1), (760, 670, TUNIKA, -1))]; L.append(g); e = E(1.05); f = form(500, 1050, 1.12); e.f(f([(-300, 20), (0, 2), (440, 14), (400, 40), (0, 52), (-280, 42)]), (60, 56, 44)); liegend(e, f); L.append(e); return L


def a32():  # das Gesicht
    L = [grund((150, 134, 92), (40, 37, 30), 59, .5)]; e = E(.9); e.f([(-60, 1990), (-60, 300), (260, 180), (820, 190), (1140, 320), (1140, 1990)], (120, 112, 90)); r = np.random.default_rng(3); [e.f(kreis(r.uniform(0, 1080), r.uniform(230, 1100), r.uniform(8, 22), r.uniform(6, 14), 9), mal(ASCHE2, r.uniform(.6, 1.2))) for _ in range(46)]; L.append(e)
    k = E(1.05); f = form(540, 640, 1.45, dreh=-.14); brust(k, form(540, 640, 1.35), mantel=MANTEL); gesicht(k, f, 1, "zu", "alt", (212, 176, 144), (150, 112, 84), mund=0); r = np.random.default_rng(9); [k.f(f(kreis(r.uniform(-100, 60), r.uniform(-120, 170), r.uniform(3, 7), n=7)), ASCHE) for _ in range(30)]; L.append(k); L.append(E(1.1, True).schein(300, 380, 700, (255, 220, 140), .32)); return L


def a33():  # wie schlafend, unter dem stillen Berg
    L = [grund((170, 140, 66), (30, 27, 20), 61, .4), E(.15, True).schein(540, 640, 800, (255, 214, 110), .55)]; b = E(.3); berg(b, 540, 880, 640, 290, (74, 66, 48), (150, 126, 70), 150); b.s([(540, 590), (560, 520), (520, 440), (560, 340), (530, 260)], 26, (110, 98, 70)); L.append(b); m = E(.5); meer(m, 870, (72, 74, 60), (220, 190, 104)); L.append(m); s = E(.8); s.f([(-60, 970), (300, 950), (700, 966), (1140, 944), (1140, 1990), (-60, 1990)], (120, 110, 84)); L.append(s)
    e = E(1.05); f = form(490, 1080, 1.18); e.f(f([(-320, 16), (0, 2), (440, 14), (400, 40), (0, 52), (-300, 42)]), (62, 57, 44)); liegend(e, f, kissen_=True); L.append(e); return L


PLAN = [("a01", None, "schnee", ""), ("a02", "Denn vom Himmel", "schnee", "schlag"), ("a03", "Der Golf", "", "blende"), ("a04", "Der Vesuv bricht", "funken", "schlag"), ("a05", "Alle fliehen", "funken", "hart"), ("a06", "Nur ein Mann", "staub", "tinte"), ("a07", "Plinius der Ältere", "staub", "hart"), ("a08", "Eine Frau am", "funken", "hart"),
        ("a09", "Asche fällt", "schnee", "blende"), ("a11", "Der Steuermann", "schnee", "hart"), ("a12", "Doch Plinius", "funken", "hart"), ("a13", "Er landet", "schnee", "tinte"), ("a15", "Er nimmt", "", "hart"), ("a16", "Er isst", "staub", "hart"), ("a17", "Dann schläft", "staub", "blende"), ("a18", "Man hört", "staub", "hart"),
        ("a19", "Draußen brennt", "glut", "schlag"), ("a20", "Am Morgen", "schnee", "blende"), ("a21", "Am Strand bittet", "schnee", "hart"), ("a22", "Zwei Sklaven", "schnee", "hart"), ("a24", "Auf der anderen", "schnee", "blende"), ("a25", "Er ist siebzehn", "schnee", "hart"), ("a26", "Um ihn herum", "schnee", "hart"), ("a27", "Später schreibt", "staub", "blende"),
        ("a28", "Viele glaubten", "schnee", "tinte"), ("a30", "Doch das Licht", "gold", "blende"), ("a31", "Am Strand findet", "gold", "hart"), ("a32", "Er sieht nicht", "staub", "hart"), ("a33", "Er sieht aus als", "gold", "blende")]
ZITATE = [("Den Mutigen", "Glück", "Plinius der Ältere auf See", "Plinius der Jüngere, Briefe VI 16"), ("Viele glaubten", "Welt", "Plinius der Jüngere", "Briefe VI 20, an Tacitus")]
TITEL = ("a03", [("VESUV", 236, "GARABD.TTF", 120, 26, False), ("79 NACH CHRISTUS", 328, "GARABD.TTF", 44, 9, True)]); SCHLUSS = [("Wärst du umgekehrt?", 470, "GARAIT.TTF", 78, 0, False)]
ZEITEN = {"a09": ("Dann fallen", 1, 0), "a22": ("bricht er zusammen", 0, .05), "a28": ("Und dies sei", 0, 0)}
STOESSE = [("Dann fallen", 1, .1), ("bricht er zusammen", 0, .7)]; ERSETZEN = {"neunundsiebzig": "79"}; STICH = (1.02, 1.0, .90)
