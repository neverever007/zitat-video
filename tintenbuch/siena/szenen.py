"""Siena 1348: Pestgrün, Pech, Leinen und Rost. Eigene Figuren (kopf, agnolo, leut), Leichentücher, Dom, Gruben."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nacht import *
weich = lambda u: min(1, max(0, u)) ** 2 * (3 - 2 * min(1, max(0, u)))
mal = lambda c, k: tuple(int(min(255, v * k)) for v in c)
E = Ebene
GIFT, GIFT2, GIFT3 = (176, 200, 84), (92, 112, 44), (40, 52, 24)
PECH, ERDE, ERDE2 = (8, 10, 7), (44, 36, 24), (24, 20, 14)
LEINEN, LEINEN2, LEINEN3 = (228, 220, 192), (156, 150, 122), (84, 82, 62)
ROST, ROST2, MOOS, MOOS2 = (150, 66, 30), (84, 34, 18), (70, 82, 44), (36, 44, 26)
FAHL, FAHL2, TINTE = (202, 164, 122), (122, 90, 62), (30, 26, 24)
himmel = lambda hell=1.0, seed=3: grund(mal((104, 122, 48), hell), mal((13, 17, 10), hell), seed, .62)


def mond(L, x, y, r, col=(214, 222, 150), k=.55):
    e = E(.12, leben=.4); p = e.f(kreis(x, y, r, n=40), col)
    for a, b, q in ((-.3, -.2, .26), (.25, .1, .2), (-.1, .42, .16), (.42, -.42, .13), (-.52, .3, .12)): e.in_(p, kreis(x + a * r, y + b * r, q * r), mal(col, .84))
    L += [E(.12, True).schein(x, y, r * 3.4, GIFT, k), e]


def erde(e, y, col=ERDE2, kante=GIFT2, seed=2, welle=16):
    r = np.random.default_rng(seed); o = [(x, y + r.uniform(-welle, welle)) for x in range(-80, 1200, 90)]; e.f(o + [(1200, 1990), (-80, 1990)], col, False); e.s(o, 8, kante, False, False)
    for _ in range(46): x, yy = r.uniform(-20, 1080), y + 30 + r.uniform(0, 1) ** 1.4 * 520; l = r.uniform(24, 120); e.s([(x, yy), (x + l / 2, yy - 5), (x + l, yy)], 7, mal(kante, .55))


def raben(L, pts, v=60):
    e = E(1.4, weg=lambda t: (v * t, -10 * t, 1, 0, 1))
    for x, y, s in pts: f = form(x, y, s); e.f(f([(-70, -26), (-40, -36), (-12, -8), (0, -12), (12, -8), (44, -40), (76, -24), (44, -18), (16, 10), (0, 18), (-16, 10), (-42, -16)]), PECH)
    L.append(e)


# ── Figuren ──
def kopf(e, f, seite=1, blick="starr", mund=0.0, haut=FAHL, haut2=FAHL2, breit=1.0, bart=None, traene=False, braue=TINTE):
    """Gesicht von vorn, breit > 1 = füllig. blick: starr unten zu leer"""
    b = breit; g = lambda p: f([(x * b, y) for x, y in p])
    if b > 1: k = e.f(g(kreis(0, 186, 100, 62)), haut2); e.in_(k, g([(-120, 210), (0, 226), (120, 210), (120, 300), (-120, 300)]), mal(haut2, .5))
    p = e.f(g(sp([(0, -160), (80, -150), (118, -90), (122, 0), (124, 84), (92, 156), (44, 196), (0, 204)])), haut)
    e.in_(p, g([(seite * 34, -200), (seite * 44, -60), (seite * 28, 30), (seite * 52, 90), (seite * 24, 240), (seite * 260, 240), (seite * 260, -200)]), haut2); e.in_(p, g([(seite * 90, -200), (seite * 98, -20), (seite * 80, 80), (seite * 58, 240), (seite * 260, 240), (seite * 260, -200)]), PECH)
    e.rillen(p, .15, 15 * f.s, 4 * f.s, PECH, 1.0 if seite > 0 else 0, .7, 8)
    if bart:
        q = e.f(g([(-122, 30), (-100, 78), (-62, 92), (-34, 84), (0, 88), (34, 84), (62, 92), (100, 78), (122, 30), (124, 110), (96, 176), (46, 222), (0, 232), (-46, 222), (-96, 176), (-124, 110)]), bart); e.in_(q, g([(seite * 40, 0), (seite * 50, 120), (seite * 20, 260), (seite * 200, 260), (seite * 200, 0)]), mal(bart, .4))
        for x in range(-90, 91, 20): e.s(g([(x, 128 + 10 * (x % 40 > 0)), (x * .92, 170), (x * .8, 204)]), 5 * f.s, mal(bart, .55 if x * seite < 30 else 1.1))
    for v in (-1, 1):
        m = v * 54
        if blick == "zu": e.s(g([(m - 34, -8), (m, 10), (m + 34, -8)]), 12 * f.s, PECH); e.s(g([(m - 24, 16), (m, 26), (m + 24, 14)]), 5 * f.s, haut2)
        elif blick == "leer": e.f(g(kreis(m, -8, 38, 32)), PECH); e.f(g(kreis(m, -6, 27, 20)), (206, 208, 176)); e.f(g(kreis(m, -6, 6)), PECH)
        else:
            e.f(g(kreis(m, -12, 40, 27)), PECH); e.f(g(kreis(m, -10, 31, 18)), (240, 234, 208)); d = 7 if blick == "unten" else 0; e.f(g(kreis(m, -10 + d, 13, 13)), PECH); e.f(g(kreis(m - 5, -16 + d, 3.4)), (255, 255, 240))
            if blick == "unten": e.f(g([(m - 42, -22), (m, -44), (m + 42, -22), (m + 34, -8), (m, -13), (m - 34, -8)]), haut if v != seite else haut2); e.s(g([(m - 34, -8), (m, -14), (m + 34, -8)]), 6 * f.s, PECH)
        e.s(g([(v * 16, -78), (v * 52, -70), (v * 102, -40)] if blick != "leer" else [(v * 18, -58), (v * 56, -68), (v * 100, -52)]), 16 * f.s, braue); e.s(g([(v * 28, 30), (v * 58, 42), (v * 88, 24)]), 6 * f.s, haut2)
    e.f(g([(seite * -4, -30), (seite * 10, 26), (seite * 34, 60), (seite * 14, 78), (seite * -24, 74), (seite * -12, 56), (seite * 4, 20)]), PECH if blick != "zu" else haut2)
    if mund > .1: e.f(g([(-34, 122), (0, 114), (34, 122), (28, 134 + 36 * mund), (0, 140 + 40 * mund), (-28, 134 + 36 * mund)]), PECH)
    else: e.s(g([(-46, 134), (-14, 122), (0, 124), (14, 122), (46, 134)]), 11 * f.s, PECH)
    if traene:
        for v, y in ((-1, 60), (-1, 104), (1, 78)): e.f(g([(v * 62, y - 18), (v * 62 + 9, y + 4), (v * 62, y + 14), (v * 62 - 9, y + 4)]), (206, 226, 214))
        e.s(g([(-62, 16), (-64, 60), (-62, 104)]), 5 * f.s, (206, 226, 214))


def agnolo(e, f, seite=1, blick="unten", mund=0.0, bart=(96, 78, 58), traene=False, lang=1300, kap=ROST):
    """Agnolo der Dicke: volles Gesicht, rostrote Gugel, grüner Rock"""
    k2 = mal(kap, .55); p = e.f(f([(-130, 210), (-340, 300), (-470, 480), (-510, lang), (510, lang), (470, 480), (340, 300), (130, 210)]), MOOS)
    e.in_(p, f([(seite * 80, 150), (seite * 130, 480), (seite * 80, lang), (seite * 700, lang), (seite * 700, 150)]), MOOS2); e.in_(p, f([(seite * 290, 150), (seite * 280, 520), (seite * 250, lang), (seite * 700, lang), (seite * 700, 150)]), PECH)
    for x in (-360, -240, -110, 40, 170): e.f(f([(x * .8, 430), (x + 14, 640), (x + 6, lang), (x - 22, lang), (x - 8, 640)]), PECH if x > 0 else MOOS2)
    h = e.f(f(sp([(0, -262), (104, -240), (178, -150), (200, -20), (196, 110), (226, 210), (360, 320), (398, 430), (330, 420), (286, 492), (214, 446), (150, 520), (76, 462), (0, 530)])), kap)
    e.in_(h, f([(seite * 60, -300), (seite * 140, -60), (seite * 120, 200), (seite * 170, 600), (seite * 600, 600), (seite * 600, -300)]), k2); e.in_(h, f([(seite * 160, -300), (seite * 176, 60), (seite * 250, 300), (seite * 260, 600), (seite * 600, 600), (seite * 600, -300)]), PECH)
    e.rillen(h, .5 * seite, 24 * f.s, 8 * f.s, PECH, 1.0 if seite > 0 else 0, .6, 4); e.f(f(kreis(0, 26, 158, 214)), PECH); [e.s(f([(v * 60, 260), (v * 130, 330), (v * 170, 420)]), 13 * f.s, k2) for v in (-1, 1)]
    kopf(e, f, seite, blick, mund, breit=1.12, bart=bart, traene=traene)


def tuch(e, f, l=300, band=ROST2):
    """Kind im Leichentuch, Kopf oben, Mitte (0, 0)"""
    h = l / 2; b = 46 + l * .10; p = e.f(f([(0, -h - 6), (b * .62, -h + 18), (b * .70, -h + 66), (b * .52, -h + 104), (b * .96, -h + 150), (b, -h * .1), (b * .74, h * .55), (b * .42, h - 16), (0, h), (-b * .42, h - 16), (-b * .74, h * .55), (-b, -h * .1), (-b * .96, -h + 150), (-b * .52, -h + 104), (-b * .70, -h + 66), (-b * .62, -h + 18)]), LEINEN)
    e.in_(p, f([(b * .2, -h - 20), (b * .34, 0), (b * .1, h + 20), (b * 3, h + 20), (b * 3, -h - 20)]), LEINEN2); e.in_(p, f([(b * .72, -h - 20), (b * .7, 0), (b * .4, h + 20), (b * 3, h + 20), (b * 3, -h - 20)]), LEINEN3); e.rillen(p, .35, 20 * f.s, 6 * f.s, mal(LEINEN3, .6), 1, .5)
    for y, w in ((-h + 104, .54), (-h * .02, 1.0), (h * .56, .74)): e.s(f([(-b * w, y - 6), (0, y + 8), (b * w, y - 4)]), 12 * f.s, band)


def leut(e, f, farbe=MOOS, blick=1, kopf_=(6, -190), arme=(((30, -84), (52, -40)),), kap=ROST, haut=FAHL, rock=180, licht=GIFT, weit=1.0, gehen=0):
    """Ganze Figur im langen Kittel mit Gugel, von der Seite, Hüfte bei (0, 0)"""
    s = f.s; b = blick; kx, ky = kopf_; hx, hy = kx * .7, ky + 52; d = mal(farbe, .45); fl = lambda p: f([(x * b, y) for x, y in p])
    for x in (-24 - gehen, 22 + gehen): e.f(fl([(x - 14, rock - 40), (x + 14, rock - 40), (x + 14, rock + 26), (x + 40, rock + 40), (x - 16, rock + 40)]), PECH, False)
    p = e.f(fl([(hx - 16, hy - 4), (hx - 48 * weit, hy + 16), (-48 * weit, -50), (-60 * weit, 60), (-72 * weit - gehen, rock), (66 * weit + gehen, rock), (58 * weit, 40), (48 * weit, -50), (hx + 42 * weit, hy + 16), (hx + 16, hy - 4)]), farbe, False)
    e.in_(p, fl([(hx + 8, hy - 20), (10, 0), (0, rock + 10), (-240, rock + 10), (-240, hy - 20)]), d, False); [e.s(fl([(x * .7, 6), (x * weit, rock - 6)]), 9 * s, mal(farbe, .28)) for x in (-36, -8, 26)]; e.s(fl([(-52 * weit, -6), (52 * weit, -2)]), 11 * s, PECH, False, False)
    k = e.f(fl(kreis(kx, ky, 27, 33)), haut); e.in_(k, fl(kreis(kx - 20, ky + 4, 26, 42)), mal(haut, .55)); e.f(fl([(kx + 23, ky - 8), (kx + 40, ky + 8), (kx + 22, ky + 10)]), haut, False); e.f(fl(kreis(kx + 13, ky - 6, 4, n=8)), PECH); e.s(fl([(kx + 10, ky + 18), (kx + 24, ky + 17)]), 4 * s, PECH, False)
    q = e.f(fl([(kx + 24, ky - 22), (kx + 8, ky - 42), (kx - 18, ky - 46), (kx - 42, ky - 20), (kx - 44, ky + 20), (hx - 58 * weit, hy + 24), (hx - 20, hy + 40), (hx + 44 * weit, hy + 28), (kx + 20, ky + 34), (kx - 4, ky + 22), (kx - 6, ky - 8)]), kap); e.in_(q, fl([(kx - 14, ky - 60), (kx - 20, ky + 60), (hx - 100, hy + 80), (hx - 140, ky - 60)]), mal(kap, .45))
    for a, c in arme: P = fl([(hx, hy + 30), a, c]); e.s(P, 40 * s, mal(farbe, .3), False, False); e.s(P, 30 * s, mal(farbe, 1.25), False, False); e.f(fl(kreis(a[0], a[1], 15, n=12)), mal(farbe, 1.25)); e.f(fl(kreis(c[0], c[1], 15, n=12)), haut)
    if licht: e.s(fl([(hx + 42 * weit, hy + 22), (48 * weit, -50), (58 * weit, 40), (66 * weit + gehen, rock)]), 6 * s, licht, False)


def hand(e, f, haut=FAHL, aermel=MOOS):
    """Rechte Hand mit Federkiel, Spitze bei (0, 0), Arm nach rechts unten"""
    s = f.s; e.f(f([(130, 20), (220, -40), (620, 210), (520, 400)]), aermel, False); e.f(f([(180, 90), (520, 400), (560, 320), (230, 60)]), mal(aermel, .45), False)
    q = e.f(f([(60, -118), (150, -330), (290, -470), (268, -350), (290, -330), (230, -230), (92, -92)]), LEINEN); e.in_(q, f([(70, -100), (290, -470), (330, -300), (100, -60)]), LEINEN2, False); e.s(f([(0, 0), (90, -130), (280, -450)]), 9 * s, LEINEN3); e.f(f([(0, 0), (20, -36), (32, -28)]), PECH, False)
    p = e.f(f([(34, -52), (62, -92), (130, -112), (200, -70), (240, -10), (200, 70), (130, 74), (84, 48), (60, 10)]), haut); e.in_(p, f([(60, 20), (150, 6), (230, -60), (300, 60), (160, 140), (70, 90)]), mal(haut, .55))
    for a in ([(36, -48), (90, -50), (128, -30)], [(58, 4), (110, 0), (140, 12)], [(82, 44), (124, 36), (150, 42)]): e.s(f(a), 7 * s, PECH)


def buch(e, f, zeilen=8, ende=1.0, seed=2, col=LEINEN):
    r = np.random.default_rng(seed); s = f.s; e.f(f([(-380, -240), (380, -240), (390, 250), (-390, 250)]), ROST2, False)
    for v in (-1, 1):
        p = e.f(f([(0, -206), (v * 120, -228), (v * 352, -216), (v * 358, 222), (v * 120, 214), (0, 236)]), col if v < 0 else mal(col, .84)); e.in_(p, f([(0, -240), (v * 44, -220), (v * 36, 230), (0, 250)]), LEINEN2)
        for i in range(zeilen):
            if (i + (v > 0) * zeilen) / (2 * zeilen) >= ende: continue
            x = 64 if v > 0 else -326; y = -168 + i * 340 / (zeilen - 1)
            while x < (300 if v > 0 else -90): l = r.uniform(26, 60); e.s(f([(x + q * l, y + 9 * math.sin(q * l * .5 + x)) for q in np.linspace(0, 1, 9)]), 7 * s, TINTE, True, False); x += l + 16


def turm(e, x, y0, y1, w, col, licht, streifen=False, haube="zinne"):
    e.f([(x - w, y1), (x - w, y0), (x + w, y0), (x + w, y1)], col, False)
    if streifen: [e.f([(x - w, y), (x + w, y), (x + w, y + w * .34), (x - w, y + w * .34)], licht, False) for y in np.arange(y0 + 6, y1, w * .7)]
    if haube == "zinne": e.f([(x - w * 1.5, y0), (x - w * 1.5, y0 - w * 1.4), (x + w * 1.5, y0 - w * 1.4), (x + w * 1.5, y0)], licht, False); [e.f([(x + d * w - w * .3, y0 - w * 1.3), (x + d * w - w * .3, y0 - w * 2), (x + d * w + w * .3, y0 - w * 2), (x + d * w + w * .3, y0 - w * 1.3)], licht, False) for d in (-1.2, 0, 1.2)]; e.f([(x - w * .6, y0 - w * 2), (x - w * .6, y0 - w * 3.6), (x + w * .6, y0 - w * 3.6), (x + w * .6, y0 - w * 2)], col, False)
    else: e.f([(x - w * 1.1, y0), (x, y0 - w * 3), (x + w * 1.1, y0)], licht, False)
    e.f([(x + w * .4, y1), (x + w * .4, y0), (x + w, y0), (x + w, y1)], PECH, False)


def stadt(e, y=960, col=(30, 38, 22), licht=(98, 112, 58), fenster=True, seed=4):
    """Siena auf dem Hügel: Torre del Mangia, gestreifter Campanile, Domkuppel"""
    r = np.random.default_rng(seed); turm(e, 330, y - 430, y, 24, mal(col, 1.3), licht); turm(e, 760, y - 330, y, 30, PECH, mal(licht, 1.25), True, "spitz")
    e.f(kreis(650, y - 200, 78, 88), mal(col, 1.5)); e.f([(642, y - 280), (658, y - 280), (658, y - 330), (642, y - 330)], licht, False); e.f([(560, y), (560, y - 180), (850, y - 180), (850, y)], mal(col, 1.3), False)
    for i, x in enumerate(range(-40, 1120, 74)):
        h = 120 * math.exp(-((x - 540) / 420) ** 2) + r.uniform(10, 70); w = r.uniform(74, 100); c = mal(col, r.uniform(.8, 1.35)); e.f([(x, y + 60), (x, y - h), (x + w / 2, y - h - 28), (x + w, y - h), (x + w, y + 60)], c, False); e.s([(x - 4, y - h), (x + w / 2, y - h - 28), (x + w + 4, y - h)], 6, licht, False, False)
        if fenster: [e.f([(x + a, y - h + b), (x + a + 14, y - h + b), (x + a + 14, y - h + b + 22), (x + a, y - h + b + 22)], (240, 176, 70) if r.random() < .5 else PECH, False) for a, b in ((18, 26), (50, 40))]
    e.f([(-60, y + 40), (200, y + 10), (540, y - 6), (900, y + 14), (1140, y + 44), (1140, 1990), (-60, 1990)], PECH)


def huegelland(e, y, col, kante, seed=1):
    r = np.random.default_rng(seed); q = [(x, y + r.uniform(-50, 50)) for x in range(-120, 1300, 200)]; e.f(np.vstack([kurve(q, False), [(1300, 1990), (-120, 1990)]]), col, False); e.s(q, 7, kante, True, False)


def kreuz(e, x, y, s=1.0, col=(70, 60, 40), dreh=0.0):
    f = form(x, y, s, False, dreh); e.f(f([(-8, 10), (-8, -130), (8, -130), (8, 10)]), col, False); e.f(f([(-44, -98), (44, -98), (44, -82), (-44, -82)]), col, False); e.s(f([(-8, 6), (-8, -130)]), 4 * s, GIFT2, False, False)


def geruest(e, x0, x1, y0, y1, col=(92, 70, 40), schief=0):
    for x in np.linspace(x0, x1, 4): e.s([(x, y1), (x + schief, y0)], 11, col, False, False)
    for y in np.linspace(y0 + 20, y1 - 70, 5): e.s([(x0 - 20, y), (x1 + 20, y + schief * .4)], 10, mal(col, 1.25), False, False)
    e.s([(x0, y1), (x1, (y0 + y1) / 2)], 7, col, False, False); e.s([(x1, (y0 + y1) / 2), (x0, y0)], 7, col, False, False)


def marmor(e, pts, h=34, hell=(178, 180, 140), dunkel=(40, 48, 32)):
    """Wand mit den schwarzweißen Streifen des Doms"""
    p = np.asarray(pts, float); e.f(p, hell, False); y0, y1, x0, x1 = p[:, 1].min(), p[:, 1].max(), p[:, 0].min(), p[:, 0].max()
    for y in np.arange(y0, y1, h * 2): e.in_(p, [(x0 - 5, y), (x1 + 5, y), (x1 + 5, y + h), (x0 - 5, y + h)], dunkel, False)
    e.in_(p, [(x0 + (x1 - x0) * .72, y0 - 5), (x1 + 5, y0 - 5), (x1 + 5, y1 + 5), (x0 + (x1 - x0) * .66, y1 + 5)], (18, 22, 15), False); return p


def kran(L, x, y, last=True):
    k = E(.75); k.s([(x, y + 520), (x, y)], 22, (72, 54, 32), False, False); k.s([(x - 40, y + 60), (x + 330, y - 70)], 20, (92, 70, 40), False, False); k.s([(x, y + 200), (x + 170, y - 10)], 12, (72, 54, 32), False, False); L.append(k)
    s = E(.8, mitte=(x + 318, y - 66), weg=lambda t: (0, 0, 1, .07 * math.sin(t * 1.7), 1)); s.s([(x + 318, y - 66), (x + 318, y + 190)], 6, LEINEN2, False, False)
    if last: s.f([(x + 262, y + 190), (x + 374, y + 190), (x + 374, y + 262), (x + 262, y + 262)], (190, 190, 150), False); s.f([(x + 330, y + 190), (x + 374, y + 190), (x + 374, y + 262), (x + 330, y + 262)], (70, 76, 52), False)
    else: s.s([(x + 318, y + 188), (x + 340, y + 214), (x + 318, y + 236), (x + 298, y + 218)], 9, LEINEN2)
    L.append(s)


# ── Einstellungen ──
def s01():  # Agnolo trägt ein Kind im Leichentuch
    L = [himmel(1.0, 3)]; mond(L, 800, 300, 190); e = E(1.0, mitte=(540, 900)); agnolo(e, form(540, 470, 1.22), blick="unten"); L.append(e)
    k = E(1.25, mitte=(540, 980), weg=lambda t: (0, 7 * math.sin(t * 1.5), 1, .012 * math.sin(t * 1.5), 1))
    for v in (-1, 1): p = k.f([(540 + v * 620, 900), (540 + v * 420, 880), (540 + v * 200, 1010), (540 + v * 180, 1120), (540 + v * 430, 1230), (540 + v * 640, 1300)], MOOS if v < 0 else MOOS2); k.rillen(p, .6 * v, 30, 10, PECH, 1 if v < 0 else 0, .5)
    tuch(k, form(540, 1000, 1.5, dreh=-1.45), 470)
    for x, v in ((330, -1), (770, 1)):
        for i in range(4): k.s([(x + i * 30 * -v, 1094), (x + i * 30 * -v + 4, 1050), (x + i * 30 * -v + 2, 1010)], 30, PECH); k.s([(x + i * 30 * -v, 1090), (x + i * 30 * -v + 4, 1050), (x + i * 30 * -v + 2, 1016)], 22, FAHL if v < 0 else FAHL2)
    return L + [k, E(1.2, True).schein(330, 700, 640, GIFT, .20)]


def s02():  # fünf Bündel von oben, darüber der Schatten des Vaters
    L = [grund((58, 50, 32), (26, 22, 15), 6, .6)]; e = E(.6); e.f([(60, 250), (1020, 230), (1040, 1130), (50, 1150)], PECH, False); e.f([(92, 290), (992, 270), (1006, 1130), (86, 1130)], (26, 24, 15), False); e.s([(60, 250), (1020, 230)], 14, (110, 98, 60), False, False); e.s([(60, 250), (50, 1150)], 12, (90, 80, 48), False, False)
    r = np.random.default_rng(3); [e.f(kreis(x, y, r.uniform(8, 26), n=7), (72, 62, 40)) for x, y in zip(r.uniform(20, 1060, 30), r.choice([200, 215, 230], 30))]; L.append(e)
    k = E(1.0); [tuch(k, form(196 + i * 178, 690 + (i % 2) * 10, 1.0, dreh=(.03, -.04, .02, -.02, .05)[i]), l) for i, l in enumerate((700, 600, 500, 400, 290))]; L.append(k)
    s = E(1.3, unschaerfe=9, weg=lambda t: (-120 + 70 * weich(t / 2.4), 0, 1, 0, .5)); f = form(560, 330, 1.35, dreh=.22); s.f(f([(-60, 60), (-190, 130), (-230, 700), (230, 700), (190, 130), (60, 60)]), PECH); s.f(f(kreis(0, -20, 100, 120)), PECH); s.s(f([(250, -200), (290, 620)]), 30, PECH, False, False); s.f(f([(200, -200), (300, -200), (290, -380), (210, -380)]), PECH)
    return L + [s, E(1.0, True).schein(760, 560, 620, GIFT, .28)]


def s03():  # Siena, Titel
    L = [himmel(1.0, 8)]; mond(L, 560, 610, 170); h = E(.25); huegelland(h, 860, (34, 44, 24), GIFT2, 3); L.append(h); e = E(.7); stadt(e, 1010); L.append(e); raben(L, ((240, 560, .9), (420, 480, .6), (120, 440, .7)))
    v = E(1.6); [v.f([(x - 24, 1300), (x - 34, 1180), (x, 1180 - q), (x + 34, 1180), (x + 24, 1300)], PECH) for x, q in ((60, 300), (130, 200), (1010, 340), (940, 220))]; return L + [v]


def muenze(e, x, y, r):
    e.f(kreis(x, y, r, r * .62), GOLD2); p = e.f(kreis(x, y - r * .16, r, r * .62), GOLD); e.s(kreis(x, y - r * .16, r * .74, r * .44) + [(x + r * .74, y - r * .16)], r * .09, GOLD2, True, False); e.f(kreis(x - r * .1, y - r * .16, r * .2, r * .24, 8), GOLD2)


def s04():  # Reichtum: das schwarzweiße Banner, der Haufen Gold
    L = [grund((70, 60, 26), (12, 11, 7), 9, .5), E(.2, True, flacker=.1).schein(540, 860, 760, (255, 190, 80), .6)]; b = E(.5, mitte=(540, 60), weg=lambda t: (0, 0, 1, .012 * math.sin(t * 2), 1)); b.s([(180, 90), (900, 90)], 24, HOLZ, False, False)
    p = b.f([(270, 90), (810, 90), (810, 620), (540, 780), (270, 620)], LEINEN, False); b.in_(p, [(200, 390), (900, 390), (900, 900), (200, 900)], (22, 24, 18), False); b.in_(p, [(690, 60), (720, 400), (690, 800), (900, 800), (900, 60)], mal(LEINEN3, .8), False); b.in_(p, [(690, 390), (705, 800), (900, 800), (900, 390)], PECH, False); b.s([(270, 90), (270, 620), (540, 780), (810, 620), (810, 90)], 12, GOLD, False, False); L.append(b)
    e = E(1.1); r = np.random.default_rng(2)
    for j in range(9):
        y = 860 + j * 38; w = 90 + j * 62; [muenze(e, 540 + x + r.uniform(-20, 20), y + r.uniform(-10, 10), 54) for x in np.linspace(-w, w, 3 + j)]
    L.append(e)
    for i in range(6): m = E(1.2, mitte=(540, 0), weg=lambda t, i=i: (0, ((t * 900 + i * 190) % 1140) - 240, 1, 0, 1)); muenze(m, 420 + (i * 97) % 260, 100, 48); L.insert(-1, m)
    return L


def s05():  # die Baustelle des Doms
    L = [himmel(1.05, 11)]; mond(L, 220, 330, 100); d = E(.55); marmor(d, [(260, 1130), (260, 560), (420, 470), (580, 330), (740, 470), (900, 560), (900, 1130)]); marmor(d, [(800, 1130), (800, 150), (940, 150), (940, 1130)], 26); d.f([(790, 150), (870, 40), (950, 150)], (150, 152, 116), False)
    for x, w, y in ((580, 74, 760), (380, 48, 850), (720, 48, 850)): d.f([(x - w, 1130), (x - w, y), (x - w * .6, y - w * .9), (x, y - w * 1.3), (x + w * .6, y - w * .9), (x + w, y), (x + w, 1130)], PECH)
    d.f(kreis(580, 530, 62), PECH); [d.s([(580, 530), (580 + 60 * math.cos(a), 530 + 60 * math.sin(a))], 7, LEINEN2, False, False) for a in np.arange(0, 6.2, .785)]; L.append(d)
    g = E(.7); geruest(g, 240, 470, 520, 1130); geruest(g, 690, 920, 440, 1130); [leut(g, form(x, y, .30, False), (60, 50, 32), b, licht=None) for x, y, b in ((300, 640, 1), (420, 772, -1), (760, 580, -1), (860, 716, 1))]; L.append(g); kran(L, 90, 520)
    b = E(1.1); erde(b, 1120); L.append(b); return L


def tod(e, f, mund=.5):
    """Der Schnitter in der Kutte"""
    p = e.f(f([(0, -330), (120, -300), (206, -190), (226, 0), (240, 170), (420, 330), (560, 700), (600, 1300), (-600, 1300), (-560, 700), (-420, 330), (-240, 170), (-226, 0), (-206, -190), (-120, -300)]), (14, 17, 11)); e.rillen(p, 1.3, 40 * f.s, 12 * f.s, (44, 54, 26), 0, .7, 3)
    e.s(f([(-240, 170), (-226, 0), (-206, -190), (-120, -300), (0, -330), (120, -300), (206, -190)]), 15 * f.s, GIFT2); e.f(f(kreis(0, -10, 180, 250)), (3, 4, 3)); schaedel(e, form(*f([(0, 10)])[0], f.s * .84), 1, mund, False, GIFT, licht=(206, 208, 164))


def s06():  # die Pest über der Stadt
    L = [himmel(1.25, 13), E(.1, True).schein(540, 420, 800, GIFT, .6)]; t = E(.4, mitte=(540, 1100), weg=lambda q: (0, 150 * (1 - weich(q / 1.5)), 1, 0, 1)); tod(t, form(540, 440, 1.0)); L.append(t)
    for v in (-1, 1): h = E(.8, mitte=(540, 900), weg=lambda q, v=v: (v * 70 * (1 - weich(q / 1.7)), -60 * (1 - weich(q / 1.7)), 1, 0, 1)); knochenhand(h, form(540 + v * 350, 760, 1.05, v > 0, math.pi - v * .25)); L.append(h)
    e = E(1.0); stadt(e, 1080, (22, 28, 16), (84, 98, 48)); L.append(e); n = E(1.3, unschaerfe=26, weg=lambda q: (40 * q - 60, 0, 1, 0, .5)); [n.f(kreis(x, y, 260, 60), GIFT2) for x, y in ((120, 1060), (480, 1100), (860, 1050), (1120, 1110))]; return L + [n]


def s07():  # die Beulen unter der Achsel
    L = [grund((58, 66, 30), (8, 10, 7), 15, .6), E(.2, True, flacker=.12).schein(700, 560, 620, GIFT, .45)]; e = E(1.0); kr, kr2 = (196, 176, 126), (118, 100, 66)
    p = e.f([(-60, 1990), (-40, 900), (120, 800), (300, 760), (520, 740), (640, 640), (720, 420), (760, 120), (790, -80), (1010, -80), (980, 160), (930, 460), (880, 720), (850, 900), (860, 1200), (880, 1990)], kr)
    e.in_(p, [(690, 760), (760, 560), (860, 300), (880, -100), (1100, -100), (1100, 1990), (700, 1990), (740, 1100)], kr2); e.in_(p, [(820, 860), (880, 560), (950, 200), (960, -100), (1100, -100), (1100, 1990), (800, 1990), (810, 1100)], PECH); e.rillen(p, .2, 26, 7, PECH, 1, .62, 5)
    for y in (960, 1050, 1140): e.s([(420, y), (560, y + 34), (700, y + 20)], 12, kr2)
    e.s([(560, 760), (640, 740), (700, 660)], 14, PECH); e.f([(160, 700), (400, 690), (420, 800), (300, 850), (160, 820)], kr2); kopf(e, form(280, 560, 1.18, dreh=-.24), 1, "zu", .5, kr, kr2, bart=(60, 48, 34)); e.f(form(280, 560, 1.18, dreh=-.24)([(-124, 0), (-140, -90), (-100, -180), (0, -206), (100, -180), (140, -90), (124, 0), (104, -84), (40, -130), (-30, -122), (-100, -84)]), (40, 32, 22)); L.append(e)
    b = E(1.05, mitte=(735, 800), weg=lambda t: (0, 0, .92 + .10 * weich(t / 1.6) + .012 * math.sin(t * 7), 0, 1))
    for x, y, r in ((700, 770, 62), (790, 800, 74), (730, 880, 50), (812, 910, 38), (650, 850, 30)): b.f(kreis(x, y, r * 1.22, r * 1.12), (92, 44, 40)); b.f(kreis(x, y, r, r * .92), (40, 22, 34)); b.f(kreis(x - r * .3, y - r * .34, r * .32, r * .22), (150, 164, 90))
    return L + [b]


def gasse(L, seed, hell=.8, y=1080):
    L.append(himmel(hell, seed)); e = E(.45)
    for v in (-1, 1):
        for i, (x, h) in enumerate(((560, 40), (400, 260), (270, 430))): c = mal((46, 54, 30), 1.2 - .35 * i); a, b = 540 + v * x, 540 + v * (x - 170); e.f([(a, y), (a, h), (b, h + 40), (b, y)], c, False); e.s([(b, y), (b, h + 40), (a, h)], 8, GIFT2, False, False); [e.f([(a - v * 90 - 20, h + q), (a - v * 90, h + q - 26), (a - v * 90 + 20, h + q), (a - v * 90 + 20, h + q + 70), (a - v * 90 - 20, h + q + 70)], PECH, False) for q in (150, 340, 530) if h + q < y - 120]
    erde(e, y, (24, 26, 17)); L.append(e)


def s08(t0=1.2):  # mitten im Reden
    L = []; gasse(L, 17); L.append(E(.5, True).schein(540, 560, 560, GIFT, .35)); a = E(1.0); leut(a, form(230, 830, 1.65), (92, 58, 34), 1, arme=(((40, -96), (76, -150)),), kap=MOOS2); L.append(a)
    b = E(1.05, mitte=(590, 1100), weg=lambda t: (0, 0, 1, 1.42 * weich((t - t0 + .25) / .5) ** 1.5, 1)); leut(b, form(590, 830, 1.65), ROST, -1, arme=(((34, -84), (70, -100)),), kap=(120, 110, 70), haut=(168, 160, 112)); L.append(b); return L


def pult(L, blick="unten", warm=.6, seed=19, bart=(96, 78, 58), ende=.6):
    L += [grund((44, 36, 20), (7, 7, 5), seed, .6), E(.2, True, flacker=.2).schein(820, 760, 760, GLUT, warm)]; w = E(.4); w.f([(90, 640), (90, 220), (150, 130), (230, 90), (310, 130), (370, 220), (370, 640)], (92, 108, 46), False); [w.f([(x, 640), (x, 90), (x + 12, 90), (x + 12, 640)], PECH, False) for x in (224,)]; w.f([(90, 360), (370, 360), (370, 374), (90, 374)], PECH, False); L.append(w)
    e = E(.95); agnolo(e, form(560, 430, 1.0), -1, blick, bart=bart); L.append(e); t = E(1.1); p = t.f([(-60, 960), (1140, 960), (1140, 1990), (-60, 1990)], (52, 34, 20), False); t.rillen(p, 0, 40, 10, PECH, 0, 1); t.s([(-60, 960), (1140, 960)], 9, (150, 96, 44), False, False); buch(t, form(430, 1000, .86), 6, ende); L.append(t)
    li = E(1.15, True, flacker=.25); k = E(1.15); kerze(k, li, 930, 760, 210, 40, .5, 460); k.f([(880, 966), (980, 966), (964, 1000), (896, 1000)], GOLD2, False); L.append(k)
    h = E(1.2, weg=lambda q: (34 * ((q * .55) % 1) - 10 + 3 * math.sin(q * 13), 5 * math.sin(q * 17), 1, 0, 1)); hand(h, form(560, 960, .8)); L += [h, li]


def s09(): L = []; pult(L); return L


def s10():  # Zitat 1: der Vater geht, das Kind bleibt
    L = [himmel(.9, 21), E(.2, True).schein(300, 460, 620, GIFT, .5)]; h = E(.5); h.f([(-60, 760), (-60, 60), (430, 20), (450, 760)], (44, 48, 28), False); h.s([(450, 760), (430, 20), (-60, 60)], 10, GIFT2, False, False); h.f([(150, 740), (150, 330), (190, 260), (260, 230), (330, 260), (370, 330), (370, 740)], (214, 150, 60), False); L.append(h); L.append(E(.5, True, flacker=.15).schein(260, 520, 420, GLUT, .5))
    b = E(.8); erde(b, 740, (22, 24, 15)); L.append(b); k = E(.95); leut(k, form(270, 610, .74), (120, 112, 74), 1, arme=(((44, -112), (96, -124)), ((40, -96), (92, -92))), kap=(96, 84, 50), licht=GLUT); L.append(k)
    v = E(1.15, weg=lambda t: (46 * t, 6 * abs(math.sin(t * 3)), 1, .01 * math.sin(t * 3), 1)); leut(v, form(700, 450, 1.5), (48, 40, 30), 1, kopf_=(22, -178), arme=(((-10, -80), (30, -30)),), kap=ROST2, gehen=18); return L + [v]


def s11():  # die Tür schließt sich vor der ausgestreckten Hand
    L = [grund((70, 60, 26), (8, 8, 5), 23, .5), E(.2, True, flacker=.2).schein(520, 440, 560, GLUT, .8)]; h = E(.7); g = form(520, 520, 1.15, dreh=.05); h.f(g([(-64, 90), (64, 90), (96, 460), (-96, 460)]), (120, 112, 74), False); p = h.f(g([(-66, 110), (-78, 20), (-128, -40), (-136, -84), (-108, -88), (-68, -40), (-70, -150), (-66, -226), (-44, -228), (-34, -150), (-26, -60), (-20, -250), (0, -270), (18, -250), (18, -60), (30, -150), (46, -228), (68, -220), (62, -130), (58, -40), (80, -110), (98, -164), (118, -152), (104, -60), (84, 20), (66, 110)]), FAHL); h.in_(p, g([(14, -300), (20, 0), (0, 130), (200, 130), (200, -300)]), FAHL2)
    [h.s(g(q), 8, PECH) for q in ([(-40, 20), (0, 40), (46, 10)], [(-50, -20), (-20, 40), (-30, 90)])]; L.append(h)
    for v in (-1, 1):
        d = E(1.1, weg=lambda t, v=v: (v * 190 * (1 - weich(t / 2.6)), 0, 1, 0, 1)); x0, x1 = (-300, 400) if v < 0 else (655, 1400); p = d.f([(x0, -60), (x1, -60), (x1, 1990), (x0, 1990)], (58, 42, 26), False); d.rillen(p, 1.57, 60, 12, PECH, 0, 1, 3); [d.f([(x0, y), (x1, y), (x1, y + 60), (x0, y + 60)], (30, 32, 26), False) for y in (150, 640)]; [d.f(kreis(x, y + 30, 13), GIFT2) for y in (150, 640) for x in (range(20, 390, 100) if v < 0 else range(700, 1080, 100))]
        d.s([(x1, -60), (x1, 1990)] if v < 0 else [(x0, -60), (x0, 1990)], 16, (236, 160, 66), False, False); L.append(d)
    return L


def s12():  # verriegeltes Kirchentor
    L = [himmel(.8, 25)]; w = E(.6); marmor(w, [(-60, 1990), (-60, -60), (1140, -60), (1140, 1990)], 56, (128, 130, 98), (34, 42, 26)); w.f([(210, 1130), (210, 520), (280, 330), (400, 210), (540, 160), (680, 210), (800, 330), (870, 520), (870, 1130)], (18, 22, 14)); w.s([(210, 1130), (210, 520), (280, 330), (400, 210), (540, 160), (680, 210), (800, 330), (870, 520), (870, 1130)], 26, LEINEN2, True, False)
    p = w.f([(260, 1130), (260, 530), (330, 370), (430, 270), (540, 232), (650, 270), (750, 370), (820, 530), (820, 1130)], (74, 46, 24)); w.rillen(p, 1.57, 52, 12, PECH, 0, 1); w.s([(540, 232), (540, 1130)], 12, PECH, False, False); f = form(540, 470, 1.0); w.f(f([(-17, -150), (17, -150), (17, -70), (92, -70), (92, -36), (17, -36), (17, 170), (-17, 170), (-17, -36), (-92, -36), (-92, -70), (-17, -70)]), GOLD, False); L.append(w)
    b = E(1.0); [(b.f([(150, y + d), (930, y - d), (936, y + 66 - d), (156, y + 66 + d)], (112, 82, 46), False), b.f([(153, y + 46 + d), (934, y + 46 - d), (936, y + 66 - d), (156, y + 66 + d)], (46, 32, 18), False), [b.f(kreis(x, y + 32 + (d if x < 540 else -d), 13), PECH) for x in (190, 230, 850, 890)]) for y, d in ((730, 26), (900, -30))]; L.append(b)
    s = E(1.2); s.f([(-60, 1130), (1140, 1130), (1140, 1990), (-60, 1990)], (16, 19, 12), False); s.s([(-60, 1130), (1140, 1130)], 10, GIFT2, False, False); L.append(s); return L + [E(1.0, True).strahl([(-60, -60), (420, -60), (1000, 1200), (380, 1200)], GIFT, .42)]


def s13():  # die stumme Glocke
    L = [himmel(1.1, 27)]; mond(L, 800, 260, 130); w = E(.5); [w.f([(540 + v * 700, 1990), (540 + v * 700, -60), (540 + v * 430, -60), (540 + v * 430, 1990)], (30, 36, 22), False) for v in (-1, 1)]; [w.s([(540 + v * 430, -60), (540 + v * 430, 1990)], 12, GIFT2, False, False) for v in (-1, 1)]; w.f([(-60, 120), (1140, 120), (1140, 210), (-60, 210)], (74, 52, 30), False); w.s([(-60, 120), (1140, 120)], 8, (140, 100, 50), False, False); L.append(w)
    e = E(1.0); e.f([(480, 200), (600, 200), (590, 300), (490, 300)], (40, 38, 26), False); e.f(kreis(540, 1010, 60, 74), (40, 34, 20)); p = e.f([(540, 280), (650, 300), (720, 380), (750, 560), (780, 760), (860, 910), (884, 960), (540, 1000), (196, 960), (220, 910), (300, 760), (330, 560), (360, 380), (430, 300)], (146, 116, 52)); e.in_(p, [(590, 240), (640, 600), (660, 1020), (1000, 1020), (1000, 240)], (74, 58, 28)); e.in_(p, [(730, 240), (740, 700), (790, 1020), (1000, 1020), (1000, 240)], PECH); e.rillen(p, .05, 28, 8, PECH, 1, .55)
    [e.s([(a, y), (540, y + 26), (1080 - a, y)], 13, (74, 58, 28), True, False) for a, y in ((338, 520), (326, 580), (232, 900))]; L.append(e)
    n = E(1.15, leben=1.4)                      # Spinnweben von der Glocke zum Balken
    for x0, x1, v in ((40, 400, 1), (1040, 700, -1)):
        for q in np.linspace(0, 1, 6): n.s([(x0 + v * 10, 210), (x0 + (x1 - x0) * q, 210 + 400 * (1 - .55 * q) * (.35 + .65 * (1 - q)) + 60 * q)], 4, (190, 196, 160), False, False)
        for k in (.3, .5, .7, .9): n.s([(x0 + v * 10 + ((x0 + (x1 - x0) * q) - x0 - v * 10) * k, 210 + (400 * (1 - .55 * q) * (.35 + .65 * (1 - q)) + 60 * q) * k) for q in np.linspace(0, 1, 6)], 4, (190, 196, 160), True, False)
    L.append(n); r = E(1.2, mitte=(540, 1040), weg=lambda t: (0, 0, 1, .04 * math.sin(t * 1.2), 1)); r.s([(540, 1070), (536, 1180), (544, 1300)], 16, (150, 116, 74), True, False); return L + [r]


def s14():  # Geld nützt nichts mehr
    L = []; gasse(L, 29, .8, 800); a = E(.75, weg=lambda t: (34 * t, 0, 1, 0, 1)); [leut(a, form(x, y, s), c, 1, kopf_=(18, -182), arme=(((-6, -80), (34, -34)),), kap=k, gehen=14) for x, y, s, c, k in ((650, 560, 1.25, (60, 50, 34), ROST2), (850, 590, 1.3, MOOS2, (60, 52, 34)))]; L.append(a)
    t = E(.9); tuch(t, form(420, 850, 1.0, dreh=-1.62), 460); L.append(t)
    h = E(1.3, weg=lambda t: (40 * weich(t / 1.2) - 40, 6 * math.sin(t * 2.4), 1, 0, 1)); h.f([(-80, 960), (150, 950), (190, 1160), (-80, 1260)], ROST, False); h.f([(-80, 1090), (180, 1070), (190, 1160), (-80, 1260)], ROST2, False); p = h.f([(130, 980), (260, 960), (380, 1000), (520, 990), (640, 1000), (650, 1030), (560, 1050), (640, 1066), (636, 1096), (540, 1096), (590, 1120), (570, 1146), (440, 1140), (300, 1160), (150, 1130)], FAHL); h.in_(p, [(130, 1080), (400, 1090), (660, 1080), (660, 1200), (130, 1200)], FAHL2); h.f([(250, 970), (330, 900), (420, 890), (430, 924), (370, 950), (350, 1000)], FAHL)
    [muenze(h, x, y, 44) for x, y in ((360, 1010), (440, 1020), (510, 1010), (400, 976), (474, 980), (440, 942))]; return L + [h, E(1.3, True).schein(420, 960, 330, (255, 190, 90), .35)]


def s15():  # die Familien tragen ihre Toten
    L = [himmel(1.25, 31)]; mond(L, 540, 560, 290, k=.7); h = E(.4); huegelland(h, 960, (30, 38, 22), GIFT2, 5); L.append(h)
    b = E(.9); q = [(-80, 860), (240, 880), (540, 920), (820, 980), (1160, 1060)]; b.f(np.vstack([kurve(q, False), [(1160, 1990), (-80, 1990)]]), (13, 16, 10), False); b.s(q, 10, GIFT2, True, False); L.append(b)
    z = E(1.0, weg=lambda t: (30 * t - 40, 7 * t + 5 * abs(math.sin(t * 4)), 1, 0, 1))
    for x, y, s, l in ((230, 700, .92, 250), (640, 755, 1.0, 330)):
        for d in (-1, 1): leut(z, form(x + d * (l * .5 + 14) * s, y + d * 14, s), (24, 26, 17), 1, kopf_=(16, -180), arme=(((26 if d < 0 else -26, -96), (54 if d < 0 else -54, -60)),), kap=(34, 32, 20), haut=(120, 104, 70), gehen=14)
        tuch(z, form(x + 6, y - 60 * s, s, dreh=-1.5), l)
    leut(z, form(935, 872, .62), (24, 26, 17), 1, arme=(((-10, -80), (20, -40)),), kap=(34, 32, 20), haut=(120, 104, 70)); L.append(z); return L


def s16():  # die volle Grube von oben
    L = [grund((52, 46, 28), (24, 21, 13), 33, .6)]; e = E(.7); e.f([(90, 200), (540, 160), (980, 210), (1010, 700), (980, 1180), (540, 1220), (100, 1180), (70, 700)], PECH); e.s([(90, 200), (540, 160), (980, 210), (1010, 700), (980, 1180)], 16, (112, 100, 60), True, False); L.append(e); k = E(1.0); r = np.random.default_rng(6)
    for j in range(5):
        for i in range(5): tuch(k, form(214 + i * 164 + r.uniform(-16, 16), 350 + j * 180 + r.uniform(-12, 12), .82, dreh=(1.57 if (i + j) % 2 else 0) + r.uniform(-.2, .2)), r.uniform(230, 330), (ROST2, MOOS2)[(i * j) % 2])
    L.append(k); s = E(1.3, weg=lambda t: (0, 500 * t - 200, 1, 0, 1)); [s.f(kreis(x, y, q, q * .8, 7), (70, 58, 36)) for x, y, q in zip(r.uniform(80, 1000, 60), r.uniform(-700, 900, 60), r.uniform(5, 17, 60))]; L.append(s); return L + [E(1.0, True).schein(400, 560, 640, GIFT, .28)]


def s17():  # die nächste Grube wird gegraben
    L = [himmel(1.0, 35)]; mond(L, 240, 330, 110); h = E(.4); huegelland(h, 800, (30, 38, 22), GIFT2, 7); [kreuz(h, x, 830 + (x % 60), .7, dreh=.06 * ((x % 3) - 1)) for x in range(40, 1080, 105)]; L.append(h)
    a = E(1.0, mitte=(520, 900), weg=lambda t: (0, 0, 1, .16 * math.sin(t * 3.6), 1)); leut(a, form(520, 790, 1.7), (84, 60, 36), 1, kopf_=(46, -168), arme=(((52, -70), (112, -20)), ((30, -60), (84, 34))), kap=ROST2); a.s([(620, 610), (800, 1010)], 20, (112, 82, 46), False, False); a.f([(770, 980), (850, 950), (890, 1060), (850, 1090), (800, 1070)], (120, 126, 104)); L.append(a)
    b = E(1.1); b.f([(-60, 1010), (260, 990), (330, 1080), (860, 1090), (930, 960), (1140, 940), (1140, 1990), (-60, 1990)], ERDE2, False); b.s([(-60, 1010), (260, 990), (330, 1080), (860, 1090), (930, 960), (1140, 940)], 12, (120, 106, 62), False, False); b.f([(880, 970), (960, 850), (1050, 820), (1140, 850), (1140, 990)], ERDE); L.append(b)
    r = np.random.default_rng(4)
    for i in range(3): s = E(1.2, weg=lambda t, i=i: (170 * ((t * .57 + i / 3) % 1), -430 * ((t * .57 + i / 3) % 1) + 520 * ((t * .57 + i / 3) % 1) ** 2, 1, 0, 1)); [s.f(kreis(830 + x, 1000 + y, q, n=7), (92, 76, 46)) for x, y, q in zip(r.uniform(-40, 40, 9), r.uniform(-40, 40, 9), r.uniform(8, 20, 9))]; L.append(s)
    return L


def s18():  # fünf Fenster, eines nach dem anderen wird dunkel
    L = [himmel(.75, 37)]; mond(L, 870, 180, 80); h = E(.7); h.f([(150, 1130), (150, 360), (930, 360), (930, 1130)], (54, 52, 32), False); h.f([(100, 370), (540, 90), (980, 370)], ROST2, False); h.s([(100, 370), (540, 90), (980, 370)], 14, GIFT2, False, False); h.f([(760, 1130), (770, 360), (930, 360), (930, 1130)], (24, 24, 15), False); r = np.random.default_rng(3); [h.s([(x, y), (x + 60, y)], 6, (34, 33, 20), False, False) for x, y in zip(r.uniform(160, 700, 40), r.uniform(390, 1110, 40))]
    F = [(290, 440), (540, 440), (790, 440), (290, 760), (790, 760)]; [h.f([(x - 62, y + 160), (x - 62, y), (x - 34, y - 40), (x, y - 54), (x + 34, y - 40), (x + 62, y), (x + 62, y + 160)], (10, 12, 8), False) for x, y in F]; h.f([(460, 1130), (460, 800), (490, 740), (540, 716), (590, 740), (620, 800), (620, 1130)], (40, 26, 15), False); L.append(h)
    for i, (x, y) in enumerate(F):
        aus = .45 + i * .42; z = E(.7, weg=lambda t, a=aus: (0, 0, 1, 0, 1 - weich((t - a) / .16))); z.f([(x - 54, y + 154), (x - 54, y), (x - 30, y - 34), (x, y - 46), (x + 30, y - 34), (x + 54, y), (x + 54, y + 154)], (250, 180, 76), False); z.f(kreis(x, y + 62, 21, 25), (70, 40, 18)); z.f([(x - 40, y + 154), (x - 30, y + 100), (x, y + 84), (x + 30, y + 100), (x + 40, y + 154)], (70, 40, 18)); L.append(z)
    k = E(.7); [(k.s([(x, y - 50), (x, y + 158)], 9, (30, 24, 14), False, False), k.s([(x - 60, y + 40), (x + 60, y + 40)], 9, (30, 24, 14), False, False)) for x, y in F]; L.append(k); b = E(1.0); erde(b, 1120); L.append(b); return L


def seite(L, seed, warm=.55): L += [grund((60, 42, 22), (12, 9, 6), seed, .5), E(.2, True, flacker=.2).schein(860, 300, 760, GLUT, warm)]


def s19():  # die Feder zögert
    L = []; seite(L, 39); e = E(.9); p = e.f([(-60, 240), (980, 170), (1060, 1990), (-60, 1990)], LEINEN, False); e.in_(p, [(700, 100), (780, 1990), (1200, 1990), (1200, 100)], LEINEN2, False); r = np.random.default_rng(5)
    for y in (340, 440, 540):
        x = 90
        while x < 860: l = r.uniform(50, 110); e.s([(x + q * l, y - x * .06 + 15 * math.sin(q * l * .3 + x)) for q in np.linspace(0, 1, 12)], 11, TINTE, True, False); x += l + 30
    L.append(e); h = E(1.2, weg=lambda t: (4 * math.sin(t * 19), 5 * math.sin(t * 23) - 14, 1, 0, 1)); hand(h, form(300, 800, 1.35)); L.append(h); return L


def s20():  # Zitat 2: sein Gesicht
    L = [himmel(.7, 41), E(.2, True).schein(300, 380, 640, GIFT, .5)]; e = E(1.1); agnolo(e, form(540, 385, 1.18), 1, "starr", traene=True); L.append(e); return L


def s21():  # Zitat 2: fünf kleine Gräber
    L = [himmel(1.1, 43)]; mond(L, 780, 230, 120); h = E(.4); huegelland(h, 640, (32, 40, 22), GIFT2, 9); L.append(h); b = E(.8); erde(b, 690, (20, 22, 14)); L.append(b); e = E(1.0)
    for i in range(5): x, s = 420 + i * 138, 1.0 - i * .09; e.f([(x - 62 * s, 760), (x - 44 * s, 712), (x, 694), (x + 44 * s, 712), (x + 62 * s, 760)], (70, 56, 34)); e.s([(x - 62 * s, 756), (x - 44 * s, 712), (x, 694), (x + 44 * s, 712)], 7, GIFT2); kreuz(e, x, 704, 1.15 * s, (130, 98, 54), dreh=.05 * (i % 3 - 1))
    f = form(210, 640, 1.65); leut(e, form(210, 600, 1.6), MOOS, 1, kopf_=(44, -150), arme=(((52, -66), (84, -96)),), rock=96, weit=1.35); L.append(e); return L


def schuh(e, f, col):
    for x, d in ((-44, 0), (44, 14)): p = e.f(f([(x - 30, d - 20), (x - 34, d - 96), (x + 26, d - 100), (x + 30, d - 40), (x + 74, d - 24), (x + 88, d + 4), (x + 70, d + 16), (x - 28, d + 16)]), col); e.in_(p, f([(x - 60, d - 6), (x + 120, d - 6), (x + 120, d + 40), (x - 60, d + 40)]), mal(col, .4)); e.f(f(kreis(x - 4, d - 98, 31, 11)), PECH); e.s(f([(x - 30, d - 58), (x + 28, d - 60)]), 9 * f.s, mal(col, .45), False, False)


def s22():  # fünf Paar Schuhe
    L = [grund((44, 42, 24), (9, 9, 6), 45, .6), E(.8, True).strahl([(-40, -60), (330, -60), (1020, 1160), (260, 1160)], GIFT, .7)]; w = E(.5); [w.s([(x, -60), (x, 470)], 9, (22, 22, 13), False, False) for x in range(60, 1080, 150)]; w.f([(-60, 470), (1140, 470), (1140, 1990), (-60, 1990)], (54, 40, 24), False); [w.s([(-60, y), (1140, y)], 8, (26, 20, 12), False, False) for y in (580, 720, 900, 1110)]; w.s([(-60, 470), (1140, 470)], 10, (120, 98, 54), False, False); L.insert(1, w); e = E(1.0)
    for i, (x, y, s, c) in enumerate(((270, 470, 1.9, ROST), (730, 480, 1.6, (120, 96, 50)), (210, 800, 1.4, MOOS), (550, 805, 1.12, (150, 90, 46)), (830, 810, .86, ROST))):
        y += 200; e.f(kreis(x + 14 * s, y + 18 * s, 128 * s, 18 * s), (16, 14, 9)); schuh(e, form(x, y, s * 1.05), c)
    L.append(e); return L


def s23():  # ein einziger Satz auf leerem Blatt
    L = []; seite(L, 47, .7); e = E(1.0, mitte=(540, 640)); p = e.f([(130, 130), (960, 110), (980, 1160), (110, 1180)], LEINEN, False); e.in_(p, [(760, 60), (800, 1250), (1100, 1250), (1100, 60)], LEINEN2, False); r = np.random.default_rng(8); x = 200
    while x < 840: l = r.uniform(44, 96); e.s([(x + q * l, 520 + 14 * math.sin(q * l * .32 + x)) for q in np.linspace(0, 1, 12)], 12, TINTE, True, False); x += l + 26
    e.f(kreis(870, 530, 13), TINTE); L.append(e); t = E(1.05, mitte=(420, 720), weg=lambda q: (0, 0, .1 + .9 * weich((q - .3) / .35), 0, 1 if q > .3 else 0)); t.f([(420, 640), (470, 690), (486, 740), (440, 790), (380, 780), (352, 730), (380, 676)], (170, 160, 128)); t.f([(420, 664), (452, 700), (464, 738), (436, 768), (392, 762), (374, 728), (394, 690)], (194, 186, 154)); L.append(t); return L


def s24():  # Gesichter ohne Tränen
    L = [himmel(.75, 49), E(.2, True).schein(320, 420, 700, GIFT, .45)]
    for i, (x, y, s, b, kap, bart, z) in enumerate(((200, 420, .86, 1.0, MOOS2, None, .6), (890, 440, .86, 1.0, (70, 60, 38), (70, 58, 40), .6), (540, 560, 1.22, .94, (96, 88, 60), None, 1.05))):
        e = E(z); f = form(x, y, s); p = e.f(f([(-90, 190), (-280, 300), (-340, 500), (-360, 1400), (360, 1400), (340, 500), (280, 300), (90, 190)]), mal(kap, .8)); e.in_(p, f([(60, 150), (90, 500), (60, 1400), (600, 1400), (600, 150)]), mal(kap, .35)); h = e.f(f(sp([(0, -250), (96, -226), (160, -130), (172, 20), (166, 160), (200, 280), (120, 350), (0, 380)])), kap); e.in_(h, f([(70, -300), (120, 0), (80, 400), (400, 400), (400, -300)]), mal(kap, .4)); e.rillen(h, .3, 24 * s, 7 * s, PECH, 1, .6); e.f(f(kreis(0, 20, 136, 206)), PECH); kopf(e, f, 1, "leer", 0, (190, 178, 128), (112, 102, 66), b, bart); L.append(e)
    return L


def s25():  # die Sanduhr
    L = [grund((62, 60, 28), (8, 9, 6), 51, .6), E(.2, True, flacker=.1).schein(540, 640, 720, GIFT, .6)]; e = E(1.0); [e.f([(230, y), (850, y), (870, y + 34), (850, y + 68), (230, y + 68), (210, y + 34)], (92, 60, 32), False) for y in (110, 1080)]; [e.f([(230, y + 40), (860, y + 40), (850, y + 68), (230, y + 68)], ROST2, False) for y in (110, 1080)]; [(e.f([(x - 18, 170), (x + 18, 170), (x + 18, 1084), (x - 18, 1084)], (112, 76, 42), False), e.f([(x + 4, 170), (x + 18, 170), (x + 18, 1084), (x + 4, 1084)], ROST2, False)) for x in (262, 818)]
    g = lambda v: [(-220, v * 440), (-216, v * 300), (-150, v * 140), (-26, v * 20), (26, v * 20), (150, v * 140), (216, v * 300), (220, v * 440)]; f = form(540, 630, 1.0); [e.f(f(np.asarray(g(v))), (44, 54, 32)) for v in (-1, 1)]; e.f(f([(-14, -40), (14, -40), (14, 40), (-14, 40)]), (44, 54, 32), False); L.append(e)
    o = E(1.02, mitte=(540, 610), weg=lambda t: (0, 0, 1 - .05 * t, 0, 1)); p = o.f(f([(-168, -230), (-60, -206), (60, -214), (168, -232), (120, -120), (20, -26), (-20, -26), (-120, -120)]), GIFT2); o.in_(p, f([(30, -260), (30, 0), (240, 0), (240, -260)]), GIFT3); L.append(o)
    u = E(1.03); schaedel(u, form(540, 900, .74), 1, .3, False, licht=(196, 204, 140)); p = u.f(f([(-214, 440), (-170, 400), (-60, 420), (60, 416), (170, 396), (214, 440)]), GIFT2); L.append(u)
    s = E(1.04, weg=lambda t: (0, (t * 160) % 24, 1, 0, 1)); [s.f(kreis(540 + 3 * math.sin(y), y, 5, 9, 8), GIFT) for y in range(600, 716, 12)]; L.append(s)
    z = E(1.1); [z.s(f([(v * 190, -400), (v * 186, -290), (v * 130, -150)]), 13, (190, 206, 150)) for v in (-1,)]; [z.s(f([(v * 190, 410), (v * 186, 290), (v * 130, 160)]), 11, (150, 168, 116)) for v in (-1,)]; return L + [z]


def s26():  # Zitat 3: Kreuze bis zum Horizont
    L = [himmel(1.15, 53)]; mond(L, 540, 300, 120, k=.8); h = E(.3); huegelland(h, 470, (44, 54, 28), GIFT2, 11); L.append(h); r = np.random.default_rng(7)
    for j, (y, s, n) in enumerate(((500, .34, 22), (545, .5, 17), (610, .75, 13), (700, 1.1, 9), (830, 1.7, 6))):
        e = E(.4 + j * .22); c = mal((70, 74, 42), 1 - j * .19); e.f([(-80, y - 8), (1160, y - 8 + r.uniform(-8, 8)), (1160, 1990), (-80, 1990)], mal((40, 46, 26), 1 - j * .19), False); [kreuz(e, x + r.uniform(-14, 14), y + r.uniform(-6, 8), s * r.uniform(.85, 1.1), c, r.uniform(-.12, .12)) for x in np.linspace(20, 1060, n)]; L.append(e)
    raben(L, ((200, 240, .8), (360, 190, .5), (90, 330, .6)), 50); return L


def s27():  # Zitat 3: die schwarze Sonne
    L = [grund((150, 158, 60), (18, 22, 11), 55, .55), E(.1, True, flacker=.12).schein(540, 330, 760, (230, 240, 120), .9)]; e = E(.3, leben=1.4); r = np.random.default_rng(9)
    for i in range(36): a = i * math.pi / 18; q = r.uniform(240, 390); e.f([(540 + 165 * math.cos(a - .05), 300 + 165 * math.sin(a - .05)), (540 + q * math.cos(a), 300 + q * math.sin(a)), (540 + 165 * math.cos(a + .05), 300 + 165 * math.sin(a + .05))], (216, 224, 116), False)
    e.f(kreis(540, 300, 176, n=40), (228, 232, 140)); e.f(kreis(540, 300, 160, n=40), PECH); L.append(e)
    for x, d, v in ((190, -.30, 1), (900, .34, -1)): t = E(.7, mitte=(x, 760), weg=lambda q, d=d: (0, 0, 1, d * weich(q / 3.5), 1)); turm(t, x, 470, 800, 40, (24, 28, 16), (84, 94, 42)); L.append(t)
    b = E(1.0); erde(b, 740, (12, 14, 9), GIFT); [leut(b, form(x, 700, .62), (14, 16, 10), v, kopf_=(18, -160), arme=(((44, -130), (70, -190)), ((36, -120), (52, -196))), rock=62, kap=(20, 22, 13), haut=(90, 84, 50)) for x, v in ((330, 1), (440, 1), (650, -1), (760, -1))]; L.append(b); return L


def s28():  # der Morgen danach
    L = [grund((214, 176, 92), (66, 62, 30), 57, .35), E(.1, True).schein(540, 760, 900, (255, 210, 120), .7)]; s = E(.15, leben=.3, weg=lambda t: (0, -34 * t, 1, 0, 1)); s.f(kreis(540, 770, 150, n=40), (255, 234, 170)); L.append(s); h = E(.3); huegelland(h, 800, (112, 106, 52), (236, 206, 124), 3); L.append(h); e = E(.7); stadt(e, 1010, (58, 58, 32), (206, 180, 104), False); L.append(e); raben(L, ((300, 420, .8), (700, 340, .6), (820, 460, .9)), -40); return L


def s29():  # Agnolo überlebt, grau geworden
    L = [grund((186, 156, 84), (40, 38, 22), 59, .4), E(.2, True).schein(200, 380, 760, (255, 214, 130), .6)]; h = E(.4); huegelland(h, 860, (92, 88, 46), (206, 180, 104), 5); L.append(h); e = E(1.05); agnolo(e, form(540, 520, 1.28), 1, "starr", bart=(196, 190, 166)); L.append(e); return L


def s30():  # er schreibt weiter
    L = []; seite(L, 61, .7); e = E(.9, mitte=(500, 640)); buch(e, form(500, 620, 1.22), 8, .72, 4); L.append(e); h = E(1.2, weg=lambda q: (60 * ((q * .8) % 1) - 20, 6 * math.sin(q * 21), 1, 0, 1)); hand(h, form(690, 640, 1.15)); L.append(h); return L


def s31():  # die verlassene Baustelle
    L = [himmel(.85, 63)]; mond(L, 800, 240, 90); d = E(.55); marmor(d, [(220, 1130), (220, 640), (300, 620), (330, 520), (410, 540), (440, 440), (520, 470), (560, 700), (650, 720), (690, 860), (800, 880), (830, 990), (930, 1000), (930, 1130)])
    for x, w, y in ((390, 62, 800), (590, 50, 900)): d.f([(x - w, 1130), (x - w, y), (x - w * .6, y - w * .9), (x, y - w * 1.3), (x + w * .6, y - w * .9), (x + w, y), (x + w, 1130)], PECH)
    L.append(d); g = E(.7); geruest(g, 210, 430, 420, 1130, (74, 58, 36), -26); g.s([(700, 1120), (860, 700)], 12, (74, 58, 36), False, False); g.s([(640, 900), (940, 980)], 11, (92, 70, 40), False, False); L.append(g); kran(L, 640, 420, False); b = E(1.1); erde(b, 1115); r = np.random.default_rng(3)
    [b.f([(x, 1150), (x + 4, y), (x + 80, y - 10), (x + 84, 1150)], (120, 122, 92), False) for x, y in ((90, 1090), (900, 1080), (520, 1100))]; [b.s([(x, 1130), (x + r.uniform(-14, 14), 1130 - r.uniform(40, 100))], 8, GIFT2) for x in r.uniform(0, 1080, 40)]; L.append(b); raben(L, ((420, 330, .7), (180, 300, .5)), 30); return L


def wand(e, f):
    """Der Facciatone: eine Wand ohne Kirche, durch die Öffnungen sieht man den Himmel"""
    p = f([(-330, 640), (-330, -420), (-250, -430), (-240, -520), (-120, -540), (0, -600), (120, -590), (190, -520), (330, -500), (330, 640)]); e.f(p, (204, 200, 158), False); s = f.s
    for y in np.arange(-560, 640, 64): e.in_(p, f([(-400, y), (400, y), (400, y + 9), (-400, y + 9)]), (120, 118, 84), False)
    e.in_(p, f([(150, -700), (130, 0), (160, 700), (500, 700), (500, -700)]), (112, 110, 76), False); e.in_(p, f([(280, -700), (276, 700), (500, 700), (500, -700)]), (34, 36, 22), False); e.rillen(p, 0, 32 * s, 6 * s, (60, 60, 40), 1, .7)
    B = lambda w, y0, y1: [(-w, y1), (-w, y0), (-w * .87, y0 - w * .5), (-w * .5, y0 - w * .87), (0, y0 - w), (w * .5, y0 - w * .87), (w * .87, y0 - w * .5), (w, y0), (w, y1)]
    for w, y0, y1 in ((170, -180, 40), (120, 330, 660)): e.f(f(B(w + 26, y0, y1 + (26 if y1 < 600 else 0))), (92, 90, 60), False); e.f(f(B(w, y0, y1)), (0, 0, 0, 0), False)
    e.s(f([(-330, 640), (-330, -420), (-250, -430), (-240, -520), (-120, -540), (0, -600), (120, -590), (190, -520), (330, -500)]), 9 * s, (238, 232, 190), False, False)


def s32():  # die leere Wand heute
    L = [grund((112, 140, 128), (40, 52, 40), 65, .5), E(.1, True).schein(540, 460, 700, (210, 226, 180), .45)]; e = E(.7); wand(e, form(540, 600, .88)); L.append(e); b = E(1.0); [b.f([(x, 1160), (x, y), (x + 75, y - 40), (x + 150, y), (x + 150, 1160)], (52, 44, 26), False) for x, y in ((-40, 960), (90, 1010), (850, 990), (960, 930))]; [b.s([(x - 6, y), (x + 75, y - 40), (x + 156, y)], 9, ROST, False, False) for x, y in ((-40, 960), (90, 1010), (850, 990), (960, 930))]; b.f([(-60, 1130), (1140, 1130), (1140, 1990), (-60, 1990)], (18, 21, 13), False); leut(b, form(540, 1088, .24), (24, 24, 16), 1, licht=None); L.append(b); raben(L, ((330, 170, .6), (760, 130, .5)), 40); return L


def s33():  # durch das Fenster: nur der Himmel
    L = [grund((44, 66, 78), (120, 136, 92), 67, .55)]; s = E(.1, leben=.2); r = np.random.default_rng(5); [s.f(kreis(x, y, q, n=8), (236, 238, 206)) for x, y, q in zip(r.uniform(200, 880, 60), r.uniform(120, 900, 60), r.uniform(1.6, 4.6, 60))]; L.append(s); L.append(E(.1, True).schein(540, 900, 620, (220, 226, 150), .5)); v = E(.3, weg=lambda t: (70 * t - 200, -26 * t, 1, 0, 1)); [v.f(form(x, y, q)([(-70, -26), (-40, -36), (-12, -8), (0, -12), (12, -8), (44, -40), (76, -24), (44, -18), (16, 10), (0, 18), (-16, 10), (-42, -16)]), PECH) for x, y, q in ((330, 840, .7), (450, 780, .5), (400, 920, .45), (250, 760, .4), (540, 870, .55))]; L.append(v)
    e = E(1.1, mitte=(540, 620), weg=lambda t: (0, 0, 1 + .02 * t, 0, 1)); p = np.array([(-200, -200), (1280, -200), (1280, 2100), (-200, 2100)], float); e.f(p, (74, 74, 50), False)
    for j, y in enumerate(range(-160, 2000, 118)): e.s([(-200, y), (1280, y)], 8, (30, 32, 20), False, False); [e.s([(x + (j % 2) * 110, y), (x + (j % 2) * 110, y + 118)], 7, (30, 32, 20), False, False) for x in range(-180, 1280, 220)]
    e.rillen(p, 0, 40, 7, (30, 32, 20), 0, .9); B = lambda w: [(540 - w, 1080 + (w - 380)), *[(540 - w * math.cos(a), 560 - w * math.sin(a)) for a in np.linspace(0, math.pi, 40)], (540 + w, 1080 + (w - 380))]
    e.f(B(436), (150, 148, 108), False); e.f(B(402), (46, 48, 30), False); e.f(B(380), (0, 0, 0, 0), False); L.append(e); return L


PLAN = [("s01", None, "nebel", ""), ("s02", "Es sind seine", "staub", "hart"), ("s03", "Siena im Jahr", "nebel", "tinte"), ("s04", "Die Stadt ist", "gold", "hart"), ("s05", "Sie baut an", "staub", "tinte"), ("s06", "Im Mai kommt", "nebel", "schlag"), ("s07", "Unter den Achseln", "staub", "hart"), ("s08", "Manche fallen", "nebel", "hart"), ("s09", "Agnolo di Tura schreibt", "glut", "tinte"),
        ("s10", "Der Vater verließ", "nebel", "tinte"), ("s11", "die Frau den", "staub", "hart"), ("s12", "Kein Priester", "staub", "tinte"), ("s13", "Keine Glocke", "staub", "hart"), ("s14", "Niemand will", "nebel", "tinte"), ("s15", "Also schleppen", "nebel", "blende"), ("s16", "Ist eine Grube", "staub", "schlag"), ("s17", "gräbt man", "nebel", "hart"),
        ("s18", "Dann trifft", "nebel", "tinte"), ("s20", "Und ich Agnolo", "staub", "tinte"), ("s21", "begrub meine", "nebel", "blende"), ("s22", "Fünf Kinder Ein", "staub", "tinte"), ("s23", "Ein einziger Satz", "glut", "hart"), ("s24", "Niemand weint", "nebel", "tinte"), ("s25", "Denn jeder", "staub", "hart"),
        ("s26", "Es starben", "nebel", "tinte"), ("s27", "dass alle", "glut", "schlag"), ("s28", "Doch die Welt", "gold", "blende"), ("s29", "Agnolo überlebt", "gold", "hart"), ("s30", "Und er schreibt", "gold", "hart"), ("s31", "Der riesige Dom", "nebel", "tinte"), ("s32", "Seine leere", "staub", "blende"), ("s33", "Und durch", "", "blende")]
ZITATE = [("Der Vater", "anderen", "Agnolo di Tura, Siena 1348", "Chronik der Stadt"), ("Und ich", "Händen", "Agnolo di Tura, Siena 1348", "Chronik der Stadt"), ("Es starben", "Welt", "Agnolo di Tura, Siena 1348", "Chronik der Stadt")]
TITEL = ("s03", [("SIENA", 236, "GARABD.TTF", 120, 26, False), ("MAI 1348", 328, "GARABD.TTF", 44, 9, True)]); SCHLUSS = [("Hättest du", 330, "GARAIT.TTF", 76, 0, False), ("weitergeschrieben?", 416, "GARAIT.TTF", 76, 0, False)]
ZEITEN = {"s08": ("tot um", 0, 0)}; STOESSE = [("tot um", 0, .2)]; ERSETZEN = {"dreizehnhundertachtundvierzig": "1348"}; STICH = (1.0, 1.02, .95)
