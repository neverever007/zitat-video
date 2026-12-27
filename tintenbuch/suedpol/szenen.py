"""Scotts Rückweg vom Südpol, 1912: Eisblau und Knochen. Eigene Figuren (polarkopf, mann, rueck), Zelte, Schlitten, Eis und Sturm."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nacht import *
weich = lambda u: min(1, max(0, u)) ** 2 * (3 - 2 * min(1, max(0, u)))
E = Ebene
EIS, EIS2, EIS3, EIS4 = (206, 226, 232), (122, 160, 178), (58, 88, 108), (26, 42, 56)
TIEF = (9, 15, 22); BEIN, BEIN2 = (232, 224, 200), (150, 142, 122)
LODEN, LODEN2 = (74, 84, 84), (34, 41, 44); OCKER, OCKER2 = (150, 112, 62), (78, 56, 32); BRAUN = (92, 62, 42); WOLLE, WOLLE2 = (128, 132, 124), (66, 70, 68)
KALT, KALT2 = (196, 158, 134), (112, 84, 78); TOT, TOT2 = (166, 184, 190), (92, 112, 124); ROT, ROT2 = (178, 34, 30), (96, 16, 18); ZELT, ZELT2 = (150, 140, 106), (72, 70, 58)
mal = lambda c, k: tuple(int(min(255, v * k)) for v in c)


# ── Landschaft ──
def himmel(hell=1.0, seed=3): return grund(mal((84, 122, 146), hell), mal((13, 22, 32), hell), seed, .6)


def schneefeld(e, y, col=EIS2, kante=EIS, dunkel=EIS3, seed=2, n=26, neig=0):
    """Windgepresster Schnee mit harten Kanten (Sastrugi)"""
    r = np.random.default_rng(seed); e.f([(-80, y + neig), (250, y - 12), (560, y + 8), (860, y - 10), (1160, y - neig), (1160, 2000), (-80, 2000)], col)
    for i in range(n):
        u = (i + 1) / n; yy = y + 14 + u ** 1.5 * 520; x = r.uniform(-120, 1000); l = r.uniform(110, 270) * (.5 + u); h = 8 + 26 * u
        e.f([(x, yy), (x + l * .4, yy - h), (x + l, yy - h * .2), (x + l * .55, yy + h * .3)], kante if i % 3 else mal(kante, .85)); e.f([(x + l * .1, yy + 2), (x + l, yy - h * .2), (x + l * 1.1, yy + h * .5), (x + l * .4, yy + h * .6)], dunkel)


def sturm(L, n=4, v=1500, k=16, col=(222, 236, 240), al=120, seed=1, tiefe=1.3, dick=1.0):
    """Waagerechter Schneesturm, endlos"""
    r = np.random.default_rng(seed)
    for j in range(n):
        vv = v * (1 + .17 * j); e = E(tiefe + .05 * j, weg=lambda t, j=j, vv=vv: (1200 - (t * vv + j * 2400 / n) % 2400, .16 * ((t * vv + j * 2400 / n) % 2400) - 190, 1, 0, 1))
        for i in range(k): x, y, l = r.uniform(0, 1000), r.uniform(-60, 1500), r.uniform(90, 380); e.s([(x, y), (x - l * .5, y + l * .10), (x - l, y + l * .13)], r.uniform(3, 9) * dick, col + (al,))
        L.append(e)


def treiben(L, y, v=240, seed=4, col=(196, 216, 224), al=95, n=3):
    """Schneefahnen dicht über dem Boden"""
    r = np.random.default_rng(seed)
    for j in range(n):
        e = E(1.1 + .06 * j, unschaerfe=7, weg=lambda t, j=j: (700 - (t * v * (1 + .3 * j) + j * 500) % 1500, 0, 1, 0, 1))
        for i in range(7): x = r.uniform(-300, 1300); l = r.uniform(260, 520); yy = y + r.uniform(-20, 130); e.s([(x, yy), (x + l * .5, yy - 26), (x + l, yy + 8)], r.uniform(14, 40), col + (al,))
        L.append(e)


def sonne(L, x, y, r=60, k=.6, ring=True):
    L.append(E(.1, True).schein(x, y, r * 8, (150, 200, 225), k)); s = E(.12)
    if ring:
        for q, w, c in ((4.4, 6, (120, 158, 176)), (4.0, 3, (90, 124, 144))): s.s([(x + r * q * math.cos(a), y + r * q * math.sin(a)) for a in np.linspace(0, 6.283, 60)], w, c, False, False)
        for v in (-1, 1): s.f(kreis(x + v * r * 4.4, y, r * .26), EIS)
    s.f(kreis(x, y, r), (244, 246, 232)); L.append(s)


# ── Köpfe ──
def polarkopf(e, f, seite=1, blick="starr", mantel=LODEN, haut=KALT, haut2=KALT2, bart=(74, 58, 46), frost=.6, wolle=WOLLE, auge=(150, 200, 220), zapfen=True, fell=False, mund=0.0, seed=3):
    """Kopf von vorn in Kapuze und Wollhaube. blick: starr, bitte, zu, unten"""
    r = np.random.default_rng(seed); s = f.s
    if fell:
        for a in np.linspace(0, 6.283, 40)[:-1]: x, y = 218 * math.sin(a), 20 - 282 * math.cos(a); e.f(f([(x * .84, y * .84), (x * .95 + 22 * math.cos(a), y * .95 + 22 * math.sin(a)), (x * r.uniform(1.12, 1.24), y * r.uniform(1.1, 1.2)), (x * .95 - 22 * math.cos(a), y * .95 - 22 * math.sin(a))]), fell if a < 3.14 and seite < 0 or a > 3.14 and seite > 0 else mal(fell, .5))
    k = e.f(f(sp([(0, -270), (118, -248), (192, -160), (212, 0), (204, 150), (160, 262), (70, 312), (0, 320)])), mantel); e.in_(k, f([(seite * 60, -320), (seite * 110, -120), (seite * 100, 120), (seite * 40, 360), (seite * 300, 360), (seite * 300, -320)]), mal(mantel, .42)); e.rillen(k, .3, 24 * s, 6 * s, SCHWARZ, 1.0 if seite > 0 else 0, .4, 4)
    e.f(f(sp([(0, -206), (96, -190), (148, -100), (154, 30), (138, 150), (84, 232), (0, 248)])), SCHWARZ)
    w = e.f(f(sp([(0, -190), (84, -174), (132, -90), (138, 30), (122, 146), (72, 216), (0, 230)])), wolle); e.in_(w, f([(seite * 30, -240), (seite * 60, 0), (seite * 20, 260), (seite * 300, 260), (seite * 300, -240)]), mal(wolle, .5)); [e.in_(w, f([(-150, y + 16), (0, y), (150, y + 16), (150, y + 24), (0, y + 8), (-150, y + 24)]), mal(wolle, .36)) for y in range(-172, 200, 20)]; e.in_(w, f([(-150, -92), (-70, -132), (0, -142), (70, -132), (150, -92), (150, -66), (70, -104), (0, -114), (-70, -104), (-150, -66)]), mal(wolle, 1.35))
    p = e.f(f(sp([(0, -104), (62, -100), (100, -62), (106, 10), (98, 90), (64, 160), (0, 180)])), haut)
    e.in_(p, f([(seite * 16, -140), (seite * 30, -40), (seite * 14, 40), (seite * 34, 100), (seite * 10, 200), (seite * 260, 200), (seite * 260, -140)]), haut2); e.in_(p, f([(seite * 78, -140), (seite * 90, 0), (seite * 62, 60), (seite * 50, 200), (seite * 260, 200), (seite * 260, -140)]), SCHWARZ)
    for v in (-1, 1): e.in_(p, f([(v * 104, 26), (v * 66, 44), (v * 50, 92), (v * 76, 130), (v * 110, 90)]), mal(haut2, .55))
    if bart:
        b = e.f(f([(-108, 40), (-78, 74), (-50, 82), (-24, 70), (0, 78), (24, 70), (50, 82), (78, 74), (108, 40), (112, 120), (84, 196), (40, 236), (0, 250), (-40, 236), (-84, 196), (-112, 120)]), bart); e.in_(b, f([(seite * 30, 0), (seite * 40, 260), (seite * 300, 260), (seite * 300, 0)]), mal(bart, .4))
        for i in range(int(46 * frost)): x = r.uniform(-100, 100); y = r.uniform(80, 215 - abs(x) * .5); e.s(f([(x, y), (x * 1.04, y + r.uniform(18, 44))]), 6 * s, EIS if x * seite < 20 else EIS2)
        if zapfen: [e.f(f([(x - 7, 84 + abs(x) * .1), (x + 7, 84 + abs(x) * .1), (x + r.uniform(-3, 3), 84 + l)]), EIS if x * seite < 20 else EIS2, False) for x, l in ((-58, 52), (-40, 78), (-22, 46), (20, 60), (38, 86), (58, 44))]
    for v in (-1, 1):
        q = e.f(f([(v * x, y) for x, y in ((14, -20), (30, -48), (74, -54), (98, -28), (84, 12), (40, 14))]), mal(haut2, .4))
        if blick == "zu": e.s(f([(v * 22, -14), (v * 54, 2), (v * 86, -14)]), 10 * s, SCHWARZ); [e.s(f([(v * x, -8 + abs(x - 54) * -.1), (v * (x + 2), 10)]), 5 * s, EIS) for x in (36, 54, 72)]
        else:
            dy = {"starr": 0, "bitte": -2, "unten": 7}[blick]; g = {"starr": .72, "bitte": 1.0, "unten": .5}[blick]
            e.f(f([(v * 54 + 32 * math.cos(a), -16 + dy + 21 * g * math.sin(a)) for a in np.linspace(0, 6.283, 17)[:-1]]), (236, 240, 232)); e.f(f(kreis(v * 54, -16 + dy, 14, 14 * min(1, g * 1.25))), auge); e.f(f(kreis(v * 54, -16 + dy, 7)), SCHWARZ); e.f(f(kreis(v * 54 - 5, -21 + dy, 3.4)), (255, 255, 250)); e.s(f([(v * 20, -18 + dy), (v * 54, -18 + dy - 24 * g), (v * 88, -14 + dy)]), 9 * s, SCHWARZ)
        br = [(v * 14, -44), (v * 50, -66), (v * 98, -52)] if blick != "bitte" else [(v * 14, -76), (v * 50, -70), (v * 98, -44)]; e.s(f(br), 19 * s, bart or (80, 70, 60)); e.s(f([(a, b_ - 5) for a, b_ in br]), 8 * s, EIS)
    e.f(f([(seite * -4, -34), (seite * 8, 20), (seite * 28, 52), (seite * 10, 66), (seite * -20, 62), (seite * -8, 48), (seite * 4, 10)]), SCHWARZ); e.s(f([(-seite * 8, -20), (-seite * 10, 30)]), 7 * s, mal(haut, 1.2)); e.f(f(kreis(-seite * 6, 48, 9, 8)), (214, 120, 104) if haut == KALT else EIS)
    if mund > .05: e.f(f([(-30, 104), (0, 98), (30, 104), (24, 112 + 32 * mund), (0, 116 + 36 * mund), (-24, 112 + 32 * mund)]), SCHWARZ); e.f(f([(-18, 105), (18, 105), (15, 112), (-15, 112)]), (214, 214, 200), False)
    else: e.s(f([(-34, 110), (0, 104), (34, 110)]), 10 * s, SCHWARZ)
    for i in range(int(26 * frost)): a = r.uniform(0, 6.283); q = r.uniform(.86, 1.0); e.f(f(kreis(204 * q * math.sin(a), 20 - 280 * q * math.cos(a), r.uniform(3, 9), n=7)), EIS if math.sin(a) * seite < .2 else EIS3)


def brust(e, f, farbe=LODEN, seite=1, gurt=True, lang=1100, schnee=True):
    """Schultern im Windzeug, mit Zuggeschirr"""
    p = e.f(f([(-110, 236), (-230, 280), (-330, 370), (-390, 580), (-410, lang), (410, lang), (390, 580), (330, 370), (230, 280), (110, 236)]), farbe); e.in_(p, f([(seite * 50, 200), (seite * 100, 480), (seite * 60, lang), (seite * 600, lang), (seite * 600, 200)]), mal(farbe, .48)); e.in_(p, f([(seite * 250, 200), (seite * 240, 520), (seite * 210, lang), (seite * 600, lang), (seite * 600, 200)]), SCHWARZ)
    for x in (-270, -180, -90, 40, 130): e.f(f([(x * .7, 370 + abs(x) * .2), (x + 12, 620), (x + 4, lang), (x - 18, lang), (x - 8, 620)]), SCHWARZ if x > 0 else mal(farbe, .5))
    e.rillen(p, .2, 26 * f.s, 8 * f.s, SCHWARZ, 1.0 if seite > 0 else 0, .55, 3)
    if gurt:
        for v in (-1, 1): e.s(f([(v * 200, 270), (v * 150, 420), (v * 60, 600), (0, 680)]), 40 * f.s, BEIN2 if v == seite else BEIN, True, False); e.s(f([(v * 200, 270), (v * 150, 420), (v * 60, 600), (0, 680)]), 5 * f.s, SCHWARZ, True, False)
    if schnee: [e.f(f([(v * 120, 250), (v * 230, 268), (v * 330, 350), (v * 350, 400), (v * 270, 340), (v * 180, 300)]), EIS if v != seite else EIS3) for v in (-1, 1)]


# ── Ganze Figuren ──
def mann(e, f, farbe=LODEN, kopf=(0, -186), hals=(0, -136), arm1=((-38, -84), (-30, -24)), arm2=((38, -84), (34, -24)), bein1=((-18, 78), (-24, 160)), bein2=((18, 78), (24, 160)), blick=1, seil=None, licht=EIS, schal=None):
    """Mann im Polarzeug von der Seite, Hüfte bei (0, 0)"""
    s = f.s; d = mal(farbe, .45); hx, hy = hals; kx, ky = kopf; b = blick
    if seil: e.s([f([(0, -30)])[0], seil], 6 * s, BEIN2, False, False)
    def glied(p, w, c): e.s(f(p), w * s, c, len(p) > 2, False); [e.f(f(kreis(q[0], q[1], w * .5, n=12)), c) for q in p]
    glied([(hx, hy + 20), arm1[0], arm1[1]], 32, d); e.f(f(kreis(*arm1[1], 20, 18, 10)), mal(BRAUN, .6))
    for g, c, c2 in ((bein1, mal(d, .8), mal(BEIN2, .6)), (bein2, mal(farbe, .75), BEIN2)): glied([(0, 6), g[0], g[1]], 36, c); x, y = g[1]; e.f(f([(x - b * 20, y - 22), (x + b * 18, y - 22), (x + b * 40, y + 4), (x + b * 42, y + 18), (x - b * 20, y + 18)]), c2)
    m = (bein1[0][0] + bein2[0][0]) * .35; p = e.f(f([(hx - 18, hy - 4), (hx - 50, hy + 16), (-46, -50), (-50, 20), (m - 56, 66), (m + 56, 66), (50, 20), (46, -50), (hx + 50, hy + 16), (hx + 18, hy - 4)]), farbe)
    e.in_(p, f([(hx + b * 8, hy - 40), (b * 8, 0), (b * 4, 90), (-b * 200, 90), (-b * 200, hy - 40)]), d, False); e.s(f([(-46, -14), (0, -6), (46, -14)]), 13 * s, BEIN2, True, False); e.s(f([(hx - b * 26, hy + 10), (hx + b * 6, (hy - 10) * .5), (b * 40, -14)]), 11 * s, BEIN2, True, False)
    k = e.f(f([(kx - b * 34, ky + 34), (kx - b * 46, ky - 4), (kx - b * 34, ky - 44), (kx + b * 4, ky - 54), (kx + b * 34, ky - 40), (kx + b * 40, ky - 8), (kx + b * 32, ky + 34), (kx, ky + 50)]), farbe); e.in_(k, f(kreis(kx - b * 34, ky + 4, 32, 60)), d)
    e.f(f([(kx + b * 14, ky - 28), (kx + b * 36, ky - 26), (kx + b * 42, ky - 6), (kx + b * 48, ky + 6), (kx + b * 38, ky + 12), (kx + b * 32, ky + 30), (kx + b * 12, ky + 26), (kx + b * 6, ky)]), KALT); e.f(f([(kx + b * 12, ky + 12), (kx + b * 36, ky + 12), (kx + b * 32, ky + 38), (kx + b * 12, ky + 34)]), (120, 116, 106)); e.f(f([(kx + b * 16, ky - 16), (kx + b * 42, ky - 15), (kx + b * 41, ky - 3), (kx + b * 17, ky - 3)]), SCHWARZ)
    if schal: e.s(f([(hx - b * 26, hy - 2), (hx, hy + 8), (hx + b * 28, hy - 4)]), 20 * s, schal, True, False); e.s(f([(hx - b * 22, hy), (hx - b * 70, hy - 6), (hx - b * 120, hy - 26)]), 16 * s, schal)
    glied([(hx, hy + 22), arm2[0], arm2[1]], 32, farbe); e.f(f(kreis(*arm2[1], 20, 18, 10)), BRAUN)
    if licht: e.s(f([(hx - 40, hy + 8), (hx - 10, hy - 4), (hx + 30, hy + 6)]), 8 * s, licht); e.s(f([(kx - 34, ky - 38), (kx, ky - 54), (kx + 30, ky - 42)]), 9 * s, licht)


def zieht(e, f, farbe, b=1, phase=0, **k):
    a = dict(kopf=(b * 96, -146), hals=(b * 66, -106), arm1=((b * 30, -46), (b * 66, 6)), arm2=((b * 96, -50), (b * 128, -8)), bein1=((-b * 20, 72), (-b * 84, 132)), bein2=((b * 52, 62), (b * 36, 150)), blick=b)
    if phase: a.update(bein1=((b * 10, 78), (-b * 30, 150)), bein2=((b * 24, 76), (b * 8, 156)))
    a.update(k); mann(e, f, farbe, **a)


def rueck(e, f, farbe=LODEN, licht=EIS):
    """Mann von hinten, geht fort, ohne Schuhe an den dick umwickelten Füßen"""
    s = f.s; d = mal(farbe, .5)
    for v, y in ((-1, 176), (1, 158)): e.s(f([(v * 20, 40), (v * 26, 110), (v * 28, y)]), 38 * s, d, True, False); e.f(f([(v * 28 - 26, y - 20), (v * 28 + 26, y - 20), (v * 28 + 32, y + 20), (v * 28 - 32, y + 20)]), BEIN2)
    for v in (-1, 1): e.s(f([(v * 52, -112), (v * 78, -50), (v * 74, 18)]), 34 * s, d if v > 0 else mal(farbe, .8), True, False); e.f(f(kreis(v * 74, 28, 20, 22, 12)), BRAUN)
    p = e.f(f([(-20, -146), (-62, -120), (-62, -20), (-70, 74), (70, 74), (62, -20), (62, -120), (20, -146)]), farbe); e.in_(p, f([(10, -160), (16, 100), (200, 100), (200, -160)]), d, False); [e.s(f([(x, -40), (x * 1.3, 70)]), 7 * s, SCHWARZ) for x in (-34, -6, 26)]; e.s(f([(-64, -26), (0, -18), (64, -26)]), 11 * s, BEIN2, True, False)
    k = e.f(f(sp([(0, -250), (34, -240), (50, -200), (42, -154), (0, -138)])), farbe); e.in_(k, f([(8, -260), (12, -130), (90, -130), (90, -260)]), d); e.s(f([(0, -246), (4, -200), (0, -142)]), 5 * s, SCHWARZ)
    if licht: e.s(f([(-46, -190), (-34, -236), (0, -250), (34, -238)]), 9 * s, licht); e.s(f([(-22, -146), (-60, -122), (-66, -60)]), 9 * s, licht)


# ── Dinge ──
def schlitten(e, f, b=1):
    s = f.s; e.s(f([(-b * 260, 60), (b * 210, 60), (b * 280, 30), (b * 300, -10)]), 16 * s, BRAUN, True, False); [e.s(f([(x, 56), (x, 10)]), 12 * s, BRAUN, False, False) for x in (-200, -70, 70, 190)]; e.s(f([(-240, 10), (240, 10)]), 14 * s, BRAUN, False, False)
    for x, w, h, c in ((-230, 150, 90, ZELT), (-76, 160, 130, LODEN), (90, 130, 80, OCKER)): p = e.f(f([(x, 4), (x + 4, -h), (x + w * .5, -h - 14), (x + w - 4, -h), (x + w, 4)]), c); e.in_(p, f([(x + w * .55, 20), (x + w * .5, -h - 40), (x + w + 40, -h - 40), (x + w + 40, 20)]), mal(c, .45), False); e.s(f([(x + w * .3, -h - 8), (x + w * .34, 4)]), 6 * s, BEIN2, False, False); e.s(f([(x + 4, -h), (x + w * .5, -h - 15), (x + w - 4, -h)]), 13 * s, EIS)


def zelt(e, f, col=ZELT, licht=0, eingang=True, schnee=.0, seite=1, innen=None):
    """Pyramidenzelt; licht: von innen erleuchtet"""
    s = f.s; c = col if not licht else tuple(int(a * (1 - licht) + b * licht) for a, b in zip(col, (230, 150, 62)))
    for x in (-34, 6, 40): e.s(f([(0, -440), (x, -520)]), 12 * s, BRAUN, False, False)
    p = e.f(f([(0, -470), (-120, -270), (-230, -90), (-300, 20), (300, 20), (230, -90), (120, -270)]), c); e.in_(p, f([(seite * 6, -500), (seite * 60, -200), (seite * 90, 40), (seite * 400, 40), (seite * 400, -500)]), mal(c, .5), False)
    for x in (-190, -90, 90, 200): e.s(f([(x * .05, -440), (x * .5, -220), (x, 14)]), 8 * s, mal(c, .35))
    e.rillen(p, .1, 26 * s, 6 * s, SCHWARZ, 1.0 if seite > 0 else 0, .5, 5)
    if eingang: e.f(f(kreis(-20, -70, 74, 84)), innen or SCHWARZ); e.s(f([(-20 + 78 * math.cos(a), -70 + 88 * math.sin(a)) for a in np.linspace(0, 6.283, 30)]), 11 * s, mal(c, .4), False, False)
    if schnee: e.f(f([(-420, 40), (-330, -60 * schnee), (-200, -130 * schnee), (-60, -40 * schnee), (120, -90 * schnee), (260, -150 * schnee), (360, -40 * schnee), (440, 40)]), EIS); e.f(f([(-380, 46), (-200, -40 * schnee), (0, 6), (240, -60 * schnee), (420, 46)]), EIS2)


def norwegen(e, f, w=360, h=250, welle=22):
    """Norwegische Flagge, im Wind; Mast links bei (0, 0)"""
    g = lambda x, y: (x * w, y * h + welle * math.sin(x * 5.2 + .5) * x ** .5)
    def feld(x0, y0, x1, y1, c): e.f(f([g(a, y0) for a in np.linspace(x0, x1, 14)] + [g(a, y1) for a in np.linspace(x1, x0, 14)]), c, False)
    feld(0, 0, 1, 1, ROT); feld(.26, 0, .48, 1, BEIN); feld(0, .36, 1, .64, BEIN); feld(.32, 0, .42, 1, (24, 40, 82)); feld(0, .43, 1, .57, (24, 40, 82))


def buch(e, f, zeilen=8, ende=1.0, seed=2):
    """Aufgeschlagenes Tagebuch von oben, Maße 720 x 460"""
    r = np.random.default_rng(seed); s = f.s; e.f(f([(-376, -236), (376, -236), (384, 246), (-384, 246)]), (62, 34, 26), False)
    for v in (-1, 1):
        p = e.f(f([(0, -206), (v * 120, -228), (v * 352, -216), (v * 358, 222), (v * 120, 214), (0, 236)]), BEIN if v < 0 else mal(BEIN, .82)); e.in_(p, f([(0, -240), (v * 44, -220), (v * 36, 230), (0, 250)]), BEIN2)
        for i in range(zeilen):
            if (i + (v > 0) * zeilen) / (2 * zeilen) >= ende: continue
            x = 64 if v > 0 else -326; y = -168 + i * 340 / (zeilen - 1); 
            while x < (320 if v > 0 else -70): l = r.uniform(26, 62); e.s(f([(x + q * l, y + 9 * math.sin(q * l * .5 + x)) for q in np.linspace(0, 1, 9)]), 6 * s, (40, 36, 40), True, False); x += l + 16


def handschuh(e, f, stift=True, col=BRAUN):
    """Fäustling mit Bleistift, Spitze bei (0, 0), Arm nach rechts unten"""
    s = f.s
    if stift: e.s(f([(0, 0), (150, -210)]), 18 * s, OCKER, False, False); e.f(f([(0, 0), (22, -12), (10, -26)]), SCHWARZ, False)
    e.f(f([(120, 40), (210, 0), (520, 250), (420, 400)]), LODEN, False); e.f(f([(300, 210), (520, 250), (420, 400), (260, 260)]), LODEN2, False)
    p = e.f(f([(20, -56), (60, -112), (140, -124), (220, -70), (240, 20), (190, 80), (110, 84), (50, 40)]), col); e.in_(p, f([(60, 20), (160, -10), (240, -90), (320, 0), (200, 140), (60, 120)]), mal(col, .5)); e.f(f([(26, -40), (76, -84), (120, -66), (96, -24), (48, -2)]), mal(col, 1.35)); e.s(f([(112, 76), (180, 60), (236, 0)]), 30 * s, BEIN2, True, False)


def laterne(e, L, x, y, s=1.0, k=.5, r=420):
    """Kleiner Brenner aus einer Blechdose"""
    f = form(x, y, s); p = e.f(f([(-44, 0), (-40, 70), (40, 70), (44, 0)]), (110, 112, 108), False); e.in_(p, f([(8, -10), (8, 90), (90, 90), (90, -10)]), (44, 46, 48), False); e.s(f([(-46, 0), (46, 0)]), 11 * s, (150, 150, 140), False, False)
    e.f(f([(-17, -2), (-24, -40), (-4, -76), (4, -112), (22, -62), (20, -24), (14, 0)]), (255, 150, 54)); e.f(f([(-9, -4), (-12, -34), (2, -72), (12, -34), (8, -2)]), (255, 238, 190))
    if L is not None: L.schein(x, y - 40 * s, r, GLUT, k)


def zeltinnen(L, seed=5, warm=.5, hell=1.0):
    """Blick ins Zelt: Planen, die oben zusammenlaufen"""
    L.append(grund(mal((36, 48, 54), hell), (6, 8, 10), seed, .45)); e = E(.35)
    for i, (a, b) in enumerate(((-420, 130), (130, 400), (400, 690), (690, 960), (960, 1500))): e.f([(540, -120), (a, 1300), (b, 1300)], mal((104, 102, 82), hell * (.36, .62, .5, .34, .22)[i]), False)
    for a in (130, 400, 690, 960): e.s([(540, -120), (a, 1300)], 16, mal(BRAUN, .6 * hell), False, False)
    L.append(e)
    if warm: L.append(E(.4, True, flacker=.25).schein(540, 900, 760, GLUT, warm))


def schlafsack(e, f, col=OCKER, kopf=True, **k):
    """Schlafsack von oben, Kopf oben bei (0, 0)"""
    p = e.f(f(sp([(0, -250), (110, -236), (178, -140), (196, 60), (190, 420), (150, 800), (0, 840)])), col); e.in_(p, f([(40, -300), (80, 200), (50, 900), (400, 900), (400, -300)]), mal(col, .45)); e.s(f([(0, 300), (4, 560), (0, 800)]), 10 * f.s, SCHWARZ); [e.s(f([(-150, y), (0, y + 22), (150, y)]), 12 * f.s, mal(col, .4)) for y in (380, 520, 660)]
    for a in np.linspace(0, 6.283, 34)[:-1]: x, y = 176 * math.sin(a), -20 - 226 * math.cos(a); e.f(f([(x * .84, y * .84), (x + 18 * math.cos(a), y + 18 * math.sin(a)), (x * 1.16, y * 1.14), (x - 18 * math.cos(a), y - 18 * math.sin(a))]), mal(BEIN2, .9 if x < 30 else .45))
    if kopf: g = f([(0, -10)])[0]; polarkopf(e, form(g[0], g[1], f.s * .74), **k)


def skikreuz(e, f):
    """Kreuz aus Skiern"""
    s = f.s
    for a, b in (((0, 300), (0, -330)), ((-190, -150), (190, -150))): e.s(f([a, b]), 34 * s, BRAUN, False, False); e.s(f([(a[0] - 7, a[1] - 5), (b[0] - 7, b[1] - 5)]), 10 * s, (176, 130, 88), False, False)
    e.s(f([(0, -320), (6, -360), (26, -390)]), 26 * s, BRAUN); e.s(f([(184, -150), (222, -156), (250, -176)]), 26 * s, BRAUN); [e.s(f([(-24, -174 + d), (24, -126 + d)]), 8 * s, BEIN, False, False) for d in (0, 14)]; e.s(f([(-190, -170), (190, -170)]), 9 * s, EIS, False)


def huegel(e, f, seed=3):
    """Schneehügel aus Blöcken"""
    r = np.random.default_rng(seed); p = e.f(f([(-420, 60), (-330, -80), (-210, -220), (-90, -320), (0, -346), (90, -320), (210, -220), (330, -80), (420, 60)]), EIS2); e.in_(p, f([(40, -400), (110, -100), (90, 100), (600, 100), (600, -400)]), EIS3)
    for j in range(6):
        y = 40 - j * 66; b = 390 - j * 62; n = 8 - j
        for i in range(n): x = -b + 2 * b * i / n; w = 2 * b / n - 10; q = [(x + r.uniform(0, 8), y), (x + r.uniform(0, 8), y - 54), (x + w, y - 56 + r.uniform(-5, 5)), (x + w, y)]; e.in_(p, f(q), mal(EIS if x < -20 else (150, 184, 198) if x < 130 else EIS3, r.uniform(.84, 1.05)), False)


# ── Einstellungen ──
def s01():  # Scott mit dem Brief
    L = [himmel(1.0), E(.2, True).schein(420, 420, 860, (120, 180, 210), .55)]; e = E(1.0); f = form(540, 500, 1.42); brust(e, form(540, 500, 1.3), gurt=False); polarkopf(e, f, 1, "starr", frost=1.0); L.append(e)
    b = E(1.2, weg=lambda t: (0, 26 * (1 - weich(t / 1.2)), 1, .012 * math.sin(1.3 * t), 1), mitte=(540, 1010)); g = form(540, 1000, 1.0, dreh=-.05); p = b.f(g([(-290, -150), (290, -150), (290, 170), (-290, 170)]), BEIN, False); b.in_(p, g([(80, -200), (120, 200), (400, 200), (400, -200)]), mal(BEIN, .74), False)
    b.s(g([(-290, -150), (0, 30), (290, -150)]), 9, BEIN2, False, False); b.f(g(kreis(0, 26, 56, 52, 13)), ROT); b.f(g(kreis(0, 26, 36, 33)), ROT2); b.s(g([(-14, 44), (0, 6), (14, 44)]), 8, ROT, False, False)
    for v in (-1, 1): q = b.f(g([(v * 400, 210), (v * 380, 20), (v * 300, -50), (v * 226, -40), (v * 216, 10), (v * 262, 40), (v * 250, 120), (v * 290, 220)]), BRAUN if v < 0 else mal(BRAUN, .6)); b.s(g([(v * 232, -14), (v * 270, 4), (v * 300, 30)]), 7, SCHWARZ)
    L.append(b); sturm(L, 3, 900, 8, al=90, seed=5); return L


def s02():  # Amundsen, der Sieger
    L = [grund((96, 26, 26), (12, 8, 12), 7, .6)]; w = E(.4, weg=lambda t: (8 * math.sin(1.4 * t), 0, 1 + .01 * math.sin(2 * t), 0, 1)); norwegen(w, form(-120, 120, 1.0), 1400, 900, 50); L.append(w); d = E(.45); d.f([(-80, -80), (1160, -80), (1160, 2000), (-80, 2000)], (8, 6, 12, 120), False); L.append(d)
    e = E(1.05); f = form(540, 560, 1.36); brust(e, form(540, 560, 1.3), BRAUN, gurt=False, schnee=False); polarkopf(e, f, 1, "starr", mantel=BRAUN, bart=None, frost=.5, wolle=(60, 50, 46), auge=(130, 170, 190), fell=(196, 176, 142), mund=0); L.append(e); return L


def s03():  # Titel: die Eiswüste, fünf Punkte
    L = [himmel(1.35, 9)]; sonne(L, 700, 560, 46, .7); b = E(.3); b.f([(-60, 900), (120, 850), (300, 884), (520, 840), (800, 880), (1140, 846), (1140, 1100), (-60, 1100)], EIS3); L.append(b); m = E(.6); schneefeld(m, 900, (92, 128, 148), EIS2, EIS3, 5); L.append(m)
    e = E(.9, weg=lambda t: (13 * t, 0, 1, 0, 1)); [zieht(e, form(330 + i * 72, 958, .30), LODEN2, 1, i % 2) for i in range(5)]; schlitten(e, form(180, 974, .30)); e.s([(262, 962), (660, 950)], 3, SCHWARZ, False, False); L.append(e); treiben(L, 1000); return L


def s04():  # fünf Männer am Schlitten, nah
    L = [himmel(1.0, 11), E(.2, True).schein(800, 400, 800, (130, 180, 205), .5)]; m = E(.5); schneefeld(m, 980, (96, 132, 152), EIS2, EIS3, 6); L.append(m)
    h = E(.85, weg=lambda t: (22 * t - 40, 6 * abs(math.sin(4 * t)), 1, 0, 1)); [zieht(h, form(x, 800, 1.0), c, 1, q) for x, c, q in ((400, mal(LODEN, .7), 1), (650, mal(OCKER, .6), 0))]; L.append(h)
    e = E(1.05, weg=lambda t: (30 * t - 50, 8 * abs(math.sin(4.2 * t + 1)), 1, 0, 1)); schlitten(e, form(-20, 960, .95)); [zieht(e, form(x, 850, 1.38), c, 1, q, seil=(220, 930), schal=sc) for x, c, q, sc in ((290, LODEN, 0, None), (520, OCKER, 1, None), (755, LODEN, 0, ROT))]; L.append(e); treiben(L, 1040, 420); sturm(L, 3, 1100, 10, al=100, seed=7); return L


def s05():  # Scott will der Erste sein
    L = [himmel(1.2, 13)]; sonne(L, 830, 330, 56, .7, False); m = E(.4); schneefeld(m, 960, EIS3, EIS2, EIS4, 7, 14); L.append(m)
    e = E(1.05); f = form(470, 590, 1.3); brust(e, form(470, 590, 1.25)); polarkopf(e, f, 1, "starr", frost=.35, zapfen=False, bart=(84, 64, 50)); L.append(e); treiben(L, 1080); return L


def s06():  # die schwarze Fahne
    L = [himmel(1.5, 15), E(.2, True).schein(540, 480, 900, (170, 210, 225), .5)]; m = E(.5); schneefeld(m, 930, (130, 164, 180), EIS, EIS3, 8); L.append(m); w = E(.6); [mann(w, form(x, 880, .40), LODEN2, blick=1, licht=None) for x in (120, 178, 232, 290, 346)]; L.append(w)
    p = E(1.0); p.s([(560, 1330), (572, 260)], 24, BRAUN, False, False); p.s([(554, 1330), (566, 260)], 7, (150, 110, 76), False, False); p.f([(440, 1200), (520, 1140), (570, 1126), (640, 1146), (720, 1210)], EIS); L.append(p)
    for q, am in ((0, 1.0),):
        f = E(1.05, weg=lambda t: (0, 0, 1 + .025 * math.sin(5.2 * t), .05 * math.sin(4.1 * t), 1), mitte=(572, 420)); a = f.f([(572, 270), (700, 250), (820, 300), (930, 270), (1000, 300), (960, 420), (1010, 520), (900, 560), (800, 530), (690, 580), (572, 556)], (8, 8, 11)); [f.s(z, 12, (44, 56, 66)) for z in ([(610, 290), (640, 420), (620, 540)], [(720, 270), (760, 400), (730, 550)], [(850, 300), (880, 410), (860, 540)])]; f.s([(572, 270), (700, 250), (820, 300), (930, 270), (1000, 300)], 9, EIS2); L.append(f)
    sturm(L, 3, 1300, 9, al=110, seed=9); return L


def pfote(e, x, y, s, dreh=0, col=EIS4):
    f = form(x, y, s, dreh=dreh); e.f(f([(0, -10), (30, 6), (36, 36), (14, 46), (-14, 46), (-36, 36), (-30, 6)]), col); [e.f(f(kreis(a, b, 13, 18, 12)), col) for a, b in ((-40, -18), (-16, -42), (16, -42), (40, -18))]; [e.f(f([(a - 4, b), (a + 4, b), (a * 1.1, b - 16)]), col, False) for a, b in ((-42, -34), (-17, -58), (17, -58), (42, -34))]


def s07():  # Hundespuren von oben
    L = [grund((150, 184, 198), (52, 78, 94), 17, .35)]; m = E(.5); r = np.random.default_rng(4)
    for i in range(16): x, y, l = r.uniform(-80, 1000), r.uniform(0, 1300), r.uniform(160, 380); m.s([(x, y), (x + l * .5, y - 22), (x + l, y + 6)], r.uniform(8, 20), EIS if i % 2 else EIS2)
    L.append(m); e = E(1.0, weg=lambda t: (0, 60 * t - 90, 1, 0, 1))
    for v in (-1, 1): e.s([(540 + v * 62, -200), (536 + v * 66, 600), (540 + v * 74, 1500)], 16, EIS3, True, False)
    for i in range(13):
        y = -120 + i * 118
        for j, x in enumerate((210, 400, 690, 880)): pfote(e, x + r.uniform(-34, 34), y + (j % 2) * 56 + r.uniform(-14, 14), r.uniform(.84, 1.05), r.uniform(-.25, .25), mal(EIS4, r.uniform(.7, 1.2)))
    L.append(e); return L


def s08():  # Amundsens Zelt am Pol
    L = [himmel(1.5, 19)]; sonne(L, 300, 430, 50, .8); m = E(.5); schneefeld(m, 960, (126, 160, 176), EIS, EIS3, 9); L.append(m); z = E(1.0); f = form(560, 1010, 1.02); zelt(z, f, (120, 96, 66)); z.s([(566, 560), (572, 150)], 15, BRAUN, False, False); L.append(z)
    g = E(1.05, weg=lambda t: (0, 0, 1 + .02 * math.sin(5 * t), .04 * math.sin(4.3 * t), 1), mitte=(572, 270)); norwegen(g, form(572, 160, 1.0), 340, 230, 26); L.append(g)
    h = E(1.1); mann(h, form(190, 850, 1.05), LODEN, blick=1, arm2=((44, -90), (20, -30))); mann(h, form(930, 860, 1.05), OCKER, kopf=(-10, -180), blick=-1); L.append(h); treiben(L, 1040); return L


def s09():  # Scott schreibt
    L = []; zeltinnen(L, 21, .5); li = E(1.15, True, flacker=.25); e = E(1.0); f = form(500, 470, 1.08); brust(e, form(500, 470, 1.08), schnee=False, gurt=False); polarkopf(e, f, 1, "unten", frost=.5); L.append(e)
    t = E(1.1); t.f([(-80, 930), (1160, 930), (1160, 1990), (-80, 1990)], (64, 44, 30), False); t.s([(-80, 930), (1160, 930)], 16, (134, 96, 62), False, False); [t.s([(-80, y), (1160, y)], 6, (34, 24, 18), False, False) for y in (1030, 1140, 1260)]; buch(t, form(480, 960, .82, dreh=-.04), 7, .7); laterne(t, li, 900, 890, 1.1, .6, 560); L.append(t); h = E(1.16, weg=lambda t: (26 * math.sin(3 * t), 5 * math.sin(11 * t), 1, 0, 1)); handschuh(h, form(610, 960, .85)); L += [h, li]; return L


def s10():  # Zitat 1: der furchtbare Ort, ein Gesicht im Sturm
    L = [himmel(.95, 23), E(.15, True).schein(540, 430, 760, (150, 200, 225), .6)]; k = E(.3, unschaerfe=2.0, weg=lambda t: (0, 0, 1 + .022 * t, 0, .35 + .65 * weich(t / 2.0)), mitte=(540, 440)); schaedel(k, form(540, 440, 1.75), 1, .8, False, licht=EIS); L.append(k)
    q = E(.4, weg=lambda t: (0, 0, 1, 0, .45)); q.f([(-80, -80), (1160, -80), (1160, 2000), (-80, 2000)], (30, 52, 68), False); L.append(q); n = E(.45, unschaerfe=26); r = np.random.default_rng(3); [n.f(kreis(r.uniform(0, 1080), r.uniform(720, 900), r.uniform(120, 220), r.uniform(40, 80)), (96, 132, 152)) for _ in range(12)]; L.append(n)
    m = E(.8); schneefeld(m, 900, (100, 136, 156), EIS2, EIS3, 10); L.append(m); e = E(1.0); [mann(e, form(x, 838, .52), LODEN2, blick=1 if x < 540 else -1) for x in (300, 400, 540, 680, 780)]; L.append(e); sturm(L, 4, 1200, 12, al=110, seed=11); return L


def s11():  # zurück
    L = [himmel(.8, 25), E(.2, True).schein(540, 640, 560, (150, 195, 215), .6)]; m = E(.5); schneefeld(m, 820, (86, 120, 140), EIS2, EIS3, 11); [m.f(kreis(x + v * (14 + 10 * i), 960 + i * 62 + v * 14, 17 + 4 * i, 9 + 2.4 * i, 12), EIS4) for i in range(5) for v in (-1, 1) for x in (290 - 26 * i, 540, 800 + 26 * i)]; L.append(m)
    e = E(1.0, weg=lambda t: (4 * math.sin(3 * t), -7 * t, 1 - .03 * t, 0, 1), mitte=(540, 860)); [rueck(e, form(x, y, s), c) for x, y, s, c in ((540, 700, .72, LODEN2), (410, 740, .86, LODEN), (690, 740, .86, OCKER), (290, 800, 1.06, OCKER), (800, 800, 1.06, LODEN))]; L.append(e); sturm(L, 3, 1200, 10, al=100, seed=13); return L


def s12():  # Evans bleibt liegen
    L = [himmel(.75, 27)]; L.append(E(.2, True).schein(540, 500, 700, (120, 170, 195), .5)); m = E(.5); schneefeld(m, 860, (92, 126, 146), EIS2, EIS3, 12); L.append(m); g = E(.7); [mann(g, form(x, 780, .92), c, kopf=(v * 22, -170), hals=(v * 8, -132), blick=v) for x, c, v in ((190, LODEN, 1), (370, OCKER, 1), (730, LODEN, -1), (900, LODEN2, -1))]; L.append(g)
    e = E(1.05); f = form(540, 1030, 1.5); e.f(f([(-300, 40), (-160, 6), (120, 0), (300, 44)]), EIS3); e.f(f([(-60, 14), (-70, -50), (20, -84), (120, -60), (220, -20), (230, 20)]), OCKER); e.f(f([(30, -10), (120, -30), (240, 0), (230, 24), (20, 24)]), OCKER2); e.f(f([(210, -30), (262, -44), (290, -20), (270, 20), (214, 20)]), BEIN2)
    e.f(f([(-60, 16), (-66, -44), (-104, -76), (-150, -72), (-180, -40), (-176, 6), (-130, 24)]), OCKER); e.f(f([(-104, -64), (-140, -66), (-160, -40), (-150, -8), (-112, -14), (-96, -40)]), TOT); e.s(f([(-140, -44), (-124, -38), (-112, -46)]), 6, SCHWARZ); e.f(f([(-150, -30), (-166, -4), (-146, 12), (-126, 0), (-128, -22)]), (110, 90, 74)); e.s(f([(-20, -36), (-90, 14), (-190, 30)]), 42, mal(OCKER, .8)); e.f(f(kreis(-198, 30, 20, 15)), BRAUN)
    [e.f(f(z), EIS) for z in ([(-70, -46), (20, -86), (120, -62), (60, -58), (0, -50)], [(-110, -78), (-150, -74), (-182, -40), (-150, -58)], [(130, -56), (230, -20), (290, -22), (210, -8)])]; e.f(f([(-330, 60), (-190, 26), (-40, 34), (140, 22), (330, 60)]), EIS); L.append(e); sturm(L, 4, 1200, 10, al=110, seed=15); return L


def s13():  # erfrorene Füße
    L = []; zeltinnen(L, 29, .35, .9); li = E(1.15, True, flacker=.25); d = E(.8); p = d.f([(-60, 1330), (-60, 1010), (260, 960), (820, 970), (1140, 1010), (1140, 1330)], OCKER2); [d.s([(x, 990), (x + 50, 1080), (x + 30, 1300)], 14, (40, 28, 18)) for x in (80, 330, 600, 860)]; L.append(d)
    for v, x0 in ((-1, 345), (1, 735)):
        e = E(1.0 + .04 * v, weg=lambda t, v=v: (3 * math.sin(16 * t + v), 0, 1, .006 * math.sin(13 * t + v), 1), mitte=(x0, 1000)); f = form(x0, 640, 1.18, v > 0); a = e.f(f([(-96, 330), (-88, 160), (-106, 20), (-104, -120), (-60, -170), (20, -180), (86, -150), (108, -60), (92, 60), (72, 180), (80, 330)]), KALT); e.in_(a, f([(20, -220), (40, 0), (10, 160), (30, 360), (240, 360), (240, -220)]), KALT2); e.in_(a, f([(-240, -240), (240, -240), (240, -56), (120, -30), (40, -62), (-40, -34), (-240, -50)]), (52, 50, 70)); e.in_(a, f([(-240, -240), (240, -240), (240, -110), (60, -122), (-240, -104)]), (20, 20, 30))
        for x, y, r1, r2 in ((-72, -206, 44, 58), (-8, -218, 29, 44), (38, -206, 25, 39), (76, -182, 22, 34), (106, -148, 19, 28)): e.f(f(kreis(x, y, r1, r2)), (20, 20, 30)); e.f(f(kreis(x - 4, y - r2 * .34, r1 * .56, r2 * .36)), (86, 96, 116)); e.s(f([(x - r1 * .7, y - r2 * .5), (x - r1 * .8, y + r2 * .3)]), 5, EIS2)
        e.rillen(a, .1, 22, 6, SCHWARZ, 1.0, .45, 5); [e.f(f([(-108, y), (92, y - 26), (92, y + 26), (-108, y + 52)]), BEIN if i % 2 else BEIN2, False) for i, y in enumerate((150, 200, 250, 300))]; L.append(e)
    t = E(1.1); laterne(t, li, 540, 1000, 1.0, .5, 520); L += [t, li]; return L


def s14():  # Oates bittet
    L = []; zeltinnen(L, 31, .45); li = E(1.15, True, flacker=.25); s = E(.9); s.f([(60, 1990), (120, 900), (300, 760), (780, 760), (960, 900), (1020, 1990)], OCKER); [s.s([(x, 1000), (x + 10, 1400)], 14, OCKER2) for x in (230, 400, 700, 860)]; L.append(s)
    e = E(1.05, weg=lambda t: (0, 5 * math.sin(2 * t), 1, .008 * math.sin(1.7 * t), 1)); polarkopf(e, form(540, 560, 1.32), 1, "bitte", mantel=OCKER, bart=(52, 40, 34), frost=.8, mund=.5, seed=8, haut=(188, 160, 142)); L.append(e)
    L.append(li.schein(200, 960, 520, GLUT, .5)); return L


def s15():  # die drei weigern sich
    L = []; zeltinnen(L, 33, .5); L.append(E(.5, True, flacker=.25).schein(540, 1000, 700, GLUT, .5))
    for i, (x, y, s, v, m, b, w) in enumerate(((210, 520, .86, 1, LODEN2, (60, 46, 38), WOLLE2), (870, 520, .86, -1, LODEN, (120, 86, 54), WOLLE), (540, 600, 1.12, 1, LODEN, (74, 58, 46), WOLLE))): e = E(.8 + .12 * i, weg=lambda t, i=i: (15 * math.sin(3.1 * t + i), 0, 1, .012 * math.sin(3.1 * t + i), 1), mitte=(x, y + 300)); brust(e, form(x, y, s), m, v, gurt=False, schnee=False); polarkopf(e, form(x, y, s), v, "starr", mantel=m, bart=b, wolle=w, frost=.6, seed=3 + i); L.append(e)
    return L


def s16():  # das Zelt im Sturm
    L = [grund((58, 88, 108), (12, 20, 30), 35, .8), E(.2, True).schein(540, 800, 560, (120, 165, 190), .5)]; m = E(.5); schneefeld(m, 970, (74, 106, 126), EIS2, EIS4, 13); L.append(m)
    e = E(1.0, weg=lambda t: (4 * math.sin(17 * t), 0, 1, .012 * math.sin(13 * t), 1), mitte=(540, 1020)); zelt(e, form(540, 1030, 1.1), licht=.45, schnee=1.0, innen=(255, 176, 84)); L.append(e); L.append(E(1.05, True, flacker=.3).schein(518, 950, 330, GLUT, .5)); sturm(L, 7, 1900, 22, al=150, seed=17, dick=1.3); treiben(L, 1020, 600); return L


def s17():  # Oates steht im Zelteingang
    L = [grund((20, 26, 30), (4, 5, 7), 37, .4)]; w = E(.3); w.f([(300, 1160), (330, 420), (420, 230), (540, 170), (660, 230), (750, 420), (780, 1160)], (176, 208, 220)); L.append(w); L.append(E(.35, True).schein(540, 600, 640, (150, 200, 225), .6)); sturm(L, 3, 1500, 12, al=150, seed=19, tiefe=.4)
    z = E(.8); z.f([(-80, -80), (1160, -80), (1160, 1990), (800, 1990), (780, 1160), (750, 420), (660, 230), (540, 170), (420, 230), (330, 420), (300, 1160), (280, 1990), (-80, 1990)], (40, 42, 38), False); [z.s(q, 22, (86, 84, 66)) for q in ([(296, 1200), (326, 430), (416, 236), (540, 176)], [(784, 1200), (754, 430), (664, 236), (540, 176)])]; [z.s([(x0, 1300), (x1, -40)], 12, (18, 19, 18), True, False) for x0, x1 in ((40, 330), (180, 420), (900, 660), (1040, 750))]; L.append(z)
    e = E(1.0, weg=lambda t: (0, 90 * (1 - weich(t / 1.4)), 1, .03 * math.sin(2 * t), 1), mitte=(540, 1100)); rueck(e, form(540, 830, 1.75), (46, 48, 48)); L.append(e)
    v = E(1.2); [polarkopf(v, form(x, 960, .74), s, "bitte", mantel=mal(LODEN, .6), haut=mal(KALT, .6), haut2=mal(KALT2, .5), frost=.3, zapfen=False) for x, s in ((150, -1), (930, 1))]; L.append(v); return L


def s18():  # Zitat 2: er geht in das Weiß
    L = [grund((150, 184, 198), (54, 82, 98), 39, .45), E(.2, True).schein(540, 520, 700, (190, 220, 230), .5)]; m = E(.5); schneefeld(m, 840, (128, 162, 178), EIS, EIS3, 14); L.append(m); p = E(.8); r = np.random.default_rng(3)
    for i in range(12): u = i / 11; y = 800 + u ** 1.6 * 560; p.f(kreis(540 + (-1) ** i * (8 + 50 * u) + 20 * math.sin(i), y, 7 + 28 * u, 4 + 13 * u, 12), EIS4)
    L.append(p); e = E(1.0, weg=lambda t: (9 * math.sin(3.4 * t) * (1 - .1 * t), -20 * t, max(.28, 1 - .125 * t), .045 * math.sin(3.4 * t), max(.12, 1 - max(0, t - 1.4) * .17)), mitte=(540, 830)); rueck(e, form(540, 560, 1.72)); L.append(e)
    n = E(1.1, unschaerfe=40, weg=lambda t: (0, 0, 1, 0, min(.62, .13 * t))); n.f([(-200, 60), (1280, 60), (1280, 900), (-200, 900)], (188, 210, 218)); L.append(n); sturm(L, 6, 1500, 18, (236, 244, 246), 150, 21, dick=1.2); return L


def s19():  # leere Spur
    L = [grund((96, 130, 150), (20, 32, 44), 41, .7)]; L.append(E(.2, True).schein(540, 640, 600, (160, 205, 225), .5)); m = E(.6); schneefeld(m, 740, (104, 140, 160), EIS2, EIS3, 15); L.append(m); p = E(1.0)
    for i in range(9): u = i / 8; y = 1240 - u ** .7 * 410; g = 1 - u; p.f(kreis(540 + (-1) ** i * (14 + 66 * g) + 30 * math.sin(i * .7), y, 11 + 46 * g, 6 + 24 * g, 14), mal(EIS4, .8 + .9 * u)); p.s([(540 + (-1) ** i * (14 + 66 * g) + 30 * math.sin(i * .7) + q * (12 + 46 * g), y - (6 + 20 * g) * math.sqrt(max(0, 1 - q * q))) for q in np.linspace(-1, 1, 9)], 4 + 6 * g, EIS)
    L.append(p); treiben(L, 860, 500, 6, al=130, n=4); sturm(L, 4, 1500, 12, al=110, seed=23); return L


def s20():  # nur noch drei
    L = [himmel(.7, 43), E(.2, True).schein(760, 420, 700, (120, 170, 195), .5)]; m = E(.5); schneefeld(m, 980, (82, 114, 134), EIS2, EIS4, 16, neig=30); L.append(m)
    e = E(1.05, weg=lambda t: (16 * t - 20, 9 * abs(math.sin(3 * t)), 1, 0, 1)); schlitten(e, form(20, 990, .9)); [zieht(e, form(x, y, 1.5), c, 1, q, seil=(240, 960)) for x, y, c, q in ((290, 860, LODEN, 0), (510, 850, OCKER, 1), (735, 840, LODEN, 0))]; L.append(e); sturm(L, 5, 1500, 14, al=130, seed=25); treiben(L, 1050, 500); return L


def s21():  # Karte: Zelt, achtzehn Kilometer, Lager
    L = [grund((120, 156, 174), (30, 48, 62), 45, .4)]; m = E(.4); r = np.random.default_rng(6); [m.s([(x, y), (x + l * .5, y - 20), (x + l, y + 6)], w, EIS if i % 2 else EIS2) for i, (x, y, l, w) in enumerate(zip(r.uniform(-80, 1000, 18), r.uniform(0, 1300, 18), r.uniform(160, 380, 18), r.uniform(6, 16, 18)))]; L.append(m)
    e = E(1.0); zelt(e, form(270, 1010, .60), licht=.3, innen=(255, 176, 84)); f = form(830, 440, .50); huegel(e, f); e.s(f([(0, -300), (0, -640)]), 18, BRAUN, False, False); e.f(f([(0, -640), (220, -600), (190, -540), (230, -470), (0, -480)]), (8, 8, 11)); [(e.f(f([(x, 60), (x, -50), (x + 120, -50), (x + 120, 60)]), OCKER, False), e.s(f([(x, 4), (x + 120, 4)]), 8, OCKER2, False, False)) for x in (-330, -190)]
    P = np.array(kurve([(400, 900), (540, 800), (600, 680), (740, 540)], False)); [e.s([P[i], P[min(len(P) - 1, i + 2)]], 22, (226, 52, 40), False, False) for i in range(0, len(P) - 1, 4)]; e.text((350, 640), "18 km", schrift("GARABD.TTF", 140), (250, 246, 232)); L.append(e); w = E(1.1, unschaerfe=30, weg=lambda t: (420 - 120 * t, 0, 1, 0, .75)); [w.f(kreis(700 + q, 660 + q * .4, 300, 110), (206, 222, 228)) for q in (-160, 60, 280)]; L.append(w); sturm(L, 3, 1300, 10, al=130, seed=27); return L


def s22(t0=1.8):  # der Sturm hält sie fest, Striche für die Tage
    L = [grund((56, 60, 52), (10, 12, 13), 47, .5), E(.2, True, flacker=.3).schein(300, 900, 760, GLUT, .55)]; w = E(.6, weg=lambda t: (5 * math.sin(13 * t), 0, 1 + .012 * math.sin(9 * t), .004 * math.sin(11 * t), 1)); w.f([(-80, -80), (1160, -80), (1160, 1400), (-80, 1400)], (116, 108, 82), False); [w.s([(x, -60), (x + 40 * math.sin(x), 500), (x + 26, 1400)], q, (58, 56, 46)) for x, q in ((60, 30), (250, 16), (470, 22), (700, 14), (880, 30), (1030, 18))]; L.append(w)
    for i in range(9):
        z = max(.0, t0 - 1.5) + i * .33; e = E(1.0, weg=lambda t, z=z: (0, 0, 1, 0, 1 if t >= z else 0)); x, y = (270 + (i % 5) * 92, 390) if i < 5 else (270 + (i - 5) * 92, 730)
        if i == 4: e.s([(226, 590), (420, 500), (610, 400)], 24, SCHWARZ, False)
        else: e.s([(x, y), (x + 8, y + 120), (x - 4, y + 230)], 24, SCHWARZ)
        L.append(e)
    li = E(1.15, True, flacker=.35); t = E(1.1); t.f([(650, 1070), (1010, 1070), (1010, 1990), (650, 1990)], (74, 52, 34), False); t.s([(640, 1070), (1020, 1070)], 18, (140, 100, 64), False, False); laterne(t, li, 830, 980, 1.3, .55, 520); L += [t, li]; return L


def s24():  # Scott, am Ende
    L = []; zeltinnen(L, 49, .22, .8); li = E(1.15, True, flacker=.35); e = E(1.0); f = form(500, 480, 1.16); brust(e, form(500, 480, 1.12), schnee=True, gurt=False); polarkopf(e, f, 1, "unten", frost=1.7, haut=(170, 160, 152), haut2=(92, 88, 92), bart=(100, 96, 92), seed=5); L.append(e)
    t = E(1.1); t.f([(-80, 930), (1160, 930), (1160, 1990), (-80, 1990)], (64, 44, 30), False); t.s([(-80, 930), (1160, 930)], 16, (134, 96, 62), False, False); [t.s([(-80, y), (1160, y)], 6, (34, 24, 18), False, False) for y in (1030, 1140, 1260)]; buch(t, form(470, 990, .80, dreh=.04), 7, .95); laterne(t, li, 910, 900, .9, .4, 420); L.append(t); h = E(1.16, weg=lambda t: (30 * t - 30 + 4 * math.sin(23 * t), 4 * math.sin(19 * t), 1, 0, 1)); handschuh(h, form(640, 1010, .85)); L += [h, li]; return L


def s25():  # Zitat 3: das Tagebuch, das Licht geht aus
    L = [grund((44, 42, 34), (5, 7, 9), 51, .5)]; aus = lambda t: 1 - weich((t - 1.6) / 2.2); e = E(.9); [e.d.polygon(e._x([(-80, y), (1160, y), (1160, y + 142), (-80, y + 142)]), fill=c + (255,)) for y, c in zip(range(-60, 1500, 150), ((66, 46, 32), (56, 39, 27)) * 6)]; buch(e, form(500, 450, 1.12, dreh=-.05), 7, .93, 4); [e.f(kreis(x, y, a, a * .5), EIS) for x, y, a in ((120, 250, 34), (900, 690, 46), (840, 240, 22), (180, 700, 30))]; L.append(e)
    d = E(1.0, weg=lambda t: (0, 0, 1, 0, .62 * (1 - aus(t)))); d.f([(-200, -200), (1300, -200), (1300, 2100), (-200, 2100)], (6, 12, 20), False); L.append(d); t = E(1.05); f = form(890, 640, 1.2); p = t.f(f([(-44, 0), (-40, 70), (40, 70), (44, 0)]), (110, 112, 108), False); t.s(f([(-46, 0), (46, 0)]), 13, (150, 150, 140), False, False); L.append(t)
    g = E(1.06, weg=lambda t: (0, 0, .25 + .75 * aus(t), 0, min(1, 1.6 * aus(t))), mitte=(890, 640)); g.f(f([(-17, -2), (-24, -40), (-4, -76), (4, -112), (22, -62), (20, -24), (14, 0)]), (255, 150, 54)); g.f(f([(-9, -4), (-12, -34), (2, -72), (12, -34), (8, -2)]), (255, 238, 190)); L.append(g)
    L.append(E(1.1, True, flacker=.35, weg=lambda t: (0, 0, 1, 0, aus(t))).schein(860, 560, 800, GLUT, .6)); r_ = E(1.12, unschaerfe=5, weg=lambda t: (0, -30 * max(0, t - 3), 1, 0, min(.7, max(0, t - 3)))); r_.s([(890, 620), (870, 540), (910, 460), (880, 380)], 16, (150, 166, 174)); L.append(r_); return L


def s26():  # der Suchtrupp
    L = [himmel(1.6, 53)]; sonne(L, 250, 380, 52, .8, False); m = E(.5); schneefeld(m, 900, (140, 172, 186), EIS, EIS3, 17); L.append(m); z = E(1.0); f = form(700, 1120, .95); zelt(z, f, mal(ZELT, .8), eingang=False); L.append(z); z = E(1.02); z.f([(-80, 1110), (200, 1100), (400, 1060), (560, 950), (700, 905), (850, 950), (980, 1030), (1160, 1060), (1160, 2000), (-80, 2000)], EIS); [z.f(q, EIS2) for q in ([(720, 930), (850, 960), (980, 1040), (1160, 1070), (1160, 1120), (900, 1090)], [(300, 1130), (520, 1050), (700, 1070), (560, 1120)])]; L.append(z)
    e = E(1.05, weg=lambda t: (54 * weich(t / 2.4), 0, 1, 0, 1)); [mann(e, form(x, y, s), c, arm2=((60, -110), (116, -128)) if i == 2 else ((46, -84), (70, -40)), blick=1) or e.s([(x - 90 * s, y + 182 * s), (x + 110 * s, y + 182 * s), (x + 140 * s, y + 166 * s)], 11, BRAUN, False, False) for i, (x, y, s, c) in enumerate(((60, 850, .8, OCKER), (190, 870, .95, LODEN2), (340, 880, 1.1, LODEN)))]; L.append(e); return L


def s27(t0=2.2):  # drei Tote, das Tagebuch
    L = [grund((58, 76, 86), (14, 20, 26), 55, .5)]; L.append(E(.3, True).strahl([(420, -60), (660, -60), (980, 1300), (100, 1300)], (150, 200, 220), .5)); e = E(1.0)
    for i, (x, y, d, c, b) in enumerate(((200, 470, .06, OCKER2, (120, 86, 54)), (880, 470, -.06, mal(OCKER, .7), (60, 46, 38)), (540, 420, 0, OCKER, (100, 96, 92)))): schlafsack(e, form(x, y, 1.0, dreh=d), c, seite=1, blick="zu", mantel=LODEN2, haut=TOT, haut2=TOT2, bart=b, frost=1.8, wolle=WOLLE2, seed=i + 2)
    L.append(e); k = E(1.15, weg=lambda t: (0, 0, .8 + .2 * weich((t - t0) / .4), 0, weich((t - t0) / .3)), mitte=(560, 900)); g = form(560, 900, 1.0, dreh=-.12); p = k.f(g([(-130, -170), (130, -170), (130, 170), (-130, 170)]), (104, 48, 34), False); k.in_(p, g([(-130, -180), (-96, -180), (-96, 180), (-130, 180)]), (54, 24, 20), False); k.f(g([(-70, -110), (96, -110), (96, -40), (-70, -40)]), BEIN, False); k.s(g([(-50, -76), (0, -84), (76, -74)]), 8, SCHWARZ); [k.s(g([(-96, y), (130, y)]), 7, BEIN2, False, False) for y in (30, 60)]; k.s(g([(-126, -170), (126, -170)]), 13, EIS); L.append(k)
    L.append(E(1.2, True, weg=lambda t: (0, 0, 1, 0, weich((t - t0) / .4))).schein(560, 880, 420, (220, 225, 200), .5)); return L


def s29():  # das Zelt sinkt über ihnen zusammen
    L = [himmel(1.1, 57), E(.2, True).schein(540, 430, 760, (160, 205, 222), .6)]; m = E(.5); schneefeld(m, 900, (120, 154, 172), EIS2, EIS3, 18); L.append(m); w = E(.6); [mann(w, form(x, 830, 1.0), c, kopf=(v * 20, -172), hals=(v * 8, -132), blick=v, arm2=((v * 20, -80), (v * 4, -20))) for x, c, v in ((130, OCKER, 1), (270, LODEN, 1), (820, LODEN2, -1), (960, OCKER, -1))]; L.append(w)
    e = E(1.0, weg=lambda t: (0, 330 * weich((t - .3) / 3.0), 1, .10 * weich((t - .3) / 2.6), 1), mitte=(540, 1040)); zelt(e, form(540, 1040, 1.12), eingang=False); L.append(e)
    v = E(1.05); schneefeld(v, 1040, (150, 182, 196), EIS, EIS3, 19); v.f([(120, 1080), (300, 1020), (540, 1000), (780, 1020), (960, 1080)], EIS); L.append(v); return L


def s30(t0=2.4):  # Hügel, dann das Kreuz aus Skiern
    L = [himmel(1.3, 59)]; sonne(L, 540, 420, 84, .9); m = E(.5); schneefeld(m, 980, (110, 144, 162), EIS2, EIS3, 20); L.append(m); k = E(.95, weg=lambda t: (0, -700 * (1 - weich((t - t0) / .55)), 1, 0, 1 if t > t0 else 0)); skikreuz(k, form(540, 520, .95)); L.append(k); h = E(1.0); huegel(h, form(540, 1040, .96)); L.append(h)
    g = E(1.1); mann(g, form(110, 900, 1.05), LODEN2, kopf=(18, -172), hals=(6, -132)); mann(g, form(970, 900, 1.05), LODEN2, kopf=(-18, -172), hals=(-6, -132), blick=-1); L.append(g); treiben(L, 1060); return L


def s32():  # tief im Eis: die Fahrt hinab
    L = [grund((30, 58, 78), (5, 10, 16), 61, .4)]; e = E(1.0, weg=lambda t: (0, -330 * weich((t - .5) / 3.2), 1, 0, 1)); e.f([(-80, -80), (1160, -80), (1160, 330), (-80, 330)], (88, 122, 142), False); e.f([(-80, 320), (240, 300), (540, 316), (860, 298), (1160, 320), (1160, 390), (-80, 390)], EIS); skikreuz(e, form(540, 220, .34)); huegel(e, form(540, 316, .26))
    r = np.random.default_rng(4)
    for i in range(15): y = 440 + i * 76; e.s([(-80, y + r.uniform(-14, 14)), (300, y + r.uniform(-20, 20)), (700, y + r.uniform(-20, 20)), (1160, y + r.uniform(-14, 14))], r.uniform(5, 13), mal(EIS2, .95 - .05 * i), True, False)
    for i in range(12): x, y = r.uniform(20, 1060), r.uniform(420, 1500); e.s([(x, y), (x + r.uniform(-30, 30), y + 60), (x + r.uniform(-50, 50), y + 130)], 7, EIS3)
    f = form(540, 1200, 1.0); e.f(f([(-400, 80), (-360, -110), (-150, -190), (160, -180), (370, -100), (400, 80)]), (12, 24, 34)); e.s(f([(-400, 80), (-360, -110), (-150, -190), (160, -180), (370, -100), (400, 80)]), 10, EIS2, True, False)
    for i, (y, c) in enumerate(((-86, OCKER2), (-16, mal(OCKER, .75)), (54, OCKER))): x = (-20, 20, -10)[i]; p = e.f(f([(x - 210, y + 24), (x - 190, y - 30), (x - 60, y - 38), (x + 180, y - 30), (x + 300, y - 10), (x + 300, y + 24)]), c); e.in_(p, f([(-400, y + 6), (400, y + 6), (400, y + 60), (-400, y + 60)]), mal(c, .5), False); e.f(f(kreis(x - 244, y - 6, 38, 34)), LODEN2); e.f(f([(x - 262, y - 28), (x - 232, y - 34), (x - 222, y - 8), (x - 244, y + 10), (x - 266, y - 4)]), TOT); e.s(f([(x - 254, y - 14), (x - 246, y - 10), (x - 238, y - 14)]), 5, SCHWARZ)
    L.append(e); L.append(E(1.05, True, weg=lambda t: (0, -330 * weich((t - .5) / 3.2), 1, 0, 1)).schein(540, 1160, 520, (110, 170, 200), .5)); return L


def s34():  # der Eisberg auf dem Meer, die drei darin
    L = [grund((22, 40, 58), (4, 8, 14), 63, .7)]; st = E(.05); r = np.random.default_rng(2); [st.f(kreis(r.uniform(0, 1080), r.uniform(0, 560), r.uniform(1.5, 4), n=6), EIS) for _ in range(70)]; L.append(st); L.append(E(.2, True).schein(540, 640, 720, (90, 150, 185), .6))
    w = lambda t: (10 * t, 6 * math.sin(1.1 * t), 1, .008 * math.sin(.9 * t), 1); u = E(.7); u.f([(-80, 760), (1160, 760), (1160, 2000), (-80, 2000)], (10, 26, 38), False); L.append(u); e = E(1.0, weg=w, mitte=(540, 760)); o = [(150, 762), (200, 560), (330, 520), (400, 400), (520, 430), (640, 380), (760, 500), (850, 540), (930, 762)]
    b = e.f([(110, 756), (970, 756), (930, 900), (820, 1060), (640, 1180), (470, 1190), (280, 1080), (160, 920)], (44, 88, 110), False); e.in_(b, [(600, 700), (640, 900), (560, 1250), (1100, 1250), (1100, 700)], (24, 52, 70), False); p = e.f(o, EIS, False); e.in_(p, [(640, 380), (600, 560), (680, 800), (1100, 800), (1100, 300)], EIS3, False); e.in_(p, [(400, 400), (380, 560), (460, 790), (560, 790), (520, 430)], EIS2, False); [e.s(q, 9, (90, 130, 150)) for q in ([(200, 900), (330, 1000), (420, 1130)], [(300, 540), (330, 640), (290, 750)], [(760, 810), (730, 950), (640, 1090)])]
    for i, y in enumerate((826, 890, 954)): x = 540 + (-14, 16, -4)[i]; e.f([(x - 130, y + 16), (x - 120, y - 18), (x, y - 24), (x + 160, y - 8), (x + 160, y + 16)], (8, 18, 26)); e.f(kreis(x - 152, y - 2, 23), (8, 18, 26))
    L.append(e); L.append(E(1.05, True, weg=w).schein(540, 890, 330, (120, 200, 230), .55)); v = E(1.1); r = np.random.default_rng(7); v.s([(-60, 762), (160, 756), (540, 766), (900, 756), (1140, 762)], 9, EIS2, True, False)
    for i in range(26): x, y, l = r.uniform(-60, 1000), 780 + r.uniform(0, 1) ** 1.4 * 420, r.uniform(50, 150); (x + l < 130 or x > 950 or y > 1130) and v.s([(x, y), (x + l / 2, y - 7), (x + l, y)], 5, EIS3)
    L.append(v); return L


PLAN = [("s01", None, "schnee", ""), ("s02", "Geschrieben hat", "schnee", "schlag"), ("s03", "Antarktis im", "schnee", "blende"), ("s04", "Fünf Männer", "schnee", "hart"), ("s05", "Robert Scott", "schnee", "hart"), ("s06", "Dann sehen", "schnee", "schlag"), ("s07", "Und die Spuren", "", "hart"), ("s08", "Der Norweger", "schnee", "hart"),
        ("s09", "Scott schreibt", "staub", "blende"), ("s10", "Großer Gott", "schnee", "tinte"), ("s11", "Jetzt müssen", "schnee", "blende"), ("s12", "Edgar Evans", "schnee", "hart"), ("s13", "Dann erfrieren", "staub", "hart"), ("s14", "Er bittet", "staub", "hart"), ("s15", "Sie weigern", "staub", "hart"), ("s16", "Am nächsten", "schnee", "schlag"),
        ("s17", "Oates steht", "schnee", "hart"), ("s18", "Ich gehe", "schnee", "blende"), ("s19", "Man hat", "schnee", "tinte"), ("s20", "Drei sind", "schnee", "blende"), ("s21", "Kilometer vor", "schnee", "hart"), ("s22", "hält der Sturm", "staub", "schlag"), ("s24", "Scotts letzter", "staub", "blende"), ("s25", "Um Gottes", "", "hart"),
        ("s26", "Im November", "schnee", "tinte"), ("s27", "Darin liegen", "staub", "schlag"), ("s29", "Die Retter", "schnee", "blende"), ("s30", "Darauf bauen", "schnee", "hart"), ("s32", "Dort liegen", "", "blende"), ("s34", "Und das Eis", "", "tinte")]
ZITATE = [("Großer Gott", "Ort", "Robert Scott am Südpol", "Tagebuch, 17. Januar 1912"), ("Ich gehe", "dauern", "Lawrence Oates", "nach Scotts Tagebuch, März 1912"), ("Um Gottes", "Leute", "Robert Scott, letzter Eintrag", "Tagebuch, 29. März 1912")]
TITEL = ("s03", [("SÜDPOL", 236, "GARABD.TTF", 120, 26, False), ("JANUAR 1912", 328, "GARABD.TTF", 44, 9, True)]); SCHLUSS = [("Hättest du Oates", 210, "GARAIT.TTF", 76, 0, False), ("gehen lassen?", 296, "GARAIT.TTF", 76, 0, False)]
ZEITEN = {"s22": ("Tag für Tag", 0, 0), "s27": ("Und das Tagebuch", 0, 0), "s30": ("Und ein Kreuz", 0, -.1)}
STOESSE = [("Und ein Kreuz", 0, .4)]; ERSETZEN = {"neunzehnhundertzwölf": "1912"}; STICH = (.95, 1.0, 1.06)
