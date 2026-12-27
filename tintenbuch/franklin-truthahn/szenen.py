"""Franklin und der Truthahn 1750: Grünspan, Kupfer und Blitzweiß. Eigene Figuren: Franklin mit Brille und wehendem Haar, der Truthahn, Gäste mit Perücke, Dreispitz und Haube; Leidener Flaschen, Kette, Blitze."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nacht import *
weich = lambda u: min(1, max(0, u)) ** 2 * (3 - 2 * min(1, max(0, u)))
E = Ebene
HAUTB, HAUTB2 = (236, 184, 142), (150, 88, 66)
HAAR, GRAU = (112, 66, 40), (214, 210, 200)
KUPFER, KUPFER2 = (196, 98, 50), (104, 46, 30)
KHAKI = KUPFER
GRUEN, GRUEN2, GRUEN3 = (70, 150, 134), (32, 82, 78), (12, 34, 36)
MESS, MESS2 = (230, 178, 82), (128, 84, 34)
PAPIER, PAPIER2, TINTE = (242, 230, 200), (176, 156, 120), (34, 28, 40)
BLITZ, BLITZ2 = (250, 250, 255), (156, 132, 255)
ROT, ROT2 = (200, 48, 40), (112, 20, 28)
STAHL, STAHL2 = (190, 198, 206), (96, 106, 120)
mal = lambda c, k: tuple(int(min(255, v * k)) for v in c)
_n = lambda s: re.sub(r"[^a-zäöüß0-9 ]", "", s.lower())
_W = json.load(open(Path(__file__).resolve().parent / "worte.json", encoding="utf8")); _w = [_n(x[0]) for x in _W]
def wz(p, v=0): q = _n(p).split(); return _W[next(i for i in range(len(_w)) if _w[i:i + len(q)] == q) + v][1]
seit = lambda szene, p, v=0: wz(p, v) - wz(szene) + .10
wand = lambda hell=1.0, seed=3: grund(mal((58, 132, 122), hell), mal((14, 34, 38), hell), seed, .42)
warm = lambda hell=1.0, seed=5: grund(mal((170, 96, 46), hell), mal((42, 18, 18), hell), seed, .45)
sturm_ = lambda hell=1.0, seed=7: grund(mal((74, 62, 128), hell), mal((16, 14, 34), hell), seed, .6)


def kopf(e, f, seite=1, haut=HAUTB, haut2=HAUTB2, br=1.0, augen="offen", mund="ernst", braue=HAAR, alt=False, blickx=0):
    """Gesicht von vorn, Mitte (0,0). augen: offen eng zu keine; mund: ernst lach auf schmal; br: Breite des Gesichts"""
    b = lambda q: [(x * br, y) for x, y in q]; dk = SCHWARZ
    p = e.f(f(b(sp([(0, -165), (78, -152), (112, -90), (118, -10), (104, 74), (70, 150), (30, 198), (0, 206)]))), haut)
    e.in_(p, f(b([(seite * 34, -220), (seite * 40, -60), (seite * 24, 24), (seite * 44, 90), (seite * 16, 240), (seite * 280, 240), (seite * 280, -220)])), haut2)
    e.in_(p, f(b([(seite * 88, -220), (seite * 94, -20), (seite * 72, 80), (seite * 46, 240), (seite * 280, 240), (seite * 280, -220)])), dk)
    e.rillen(p, .15, 15 * f.s, 4 * f.s, dk, 1.0 if seite > 0 else 0, .72, 8)
    for v in (-1, 1):
        a = v * 50 * br
        if augen == "zu": e.s(f([(a - 32, -14), (a, 2), (a + 32, -14)]), 10 * f.s, dk); e.s(f([(a - 24, 12), (a, 19), (a + 24, 12)]), 5 * f.s, haut2)
        elif augen != "keine":
            g = 1.0 if augen == "offen" else .52
            e.f(f([(a + 36 * math.cos(q), -14 + 25 * g * math.sin(q)) for q in np.linspace(0, 6.28, 17)[:-1]]), dk); e.f(f([(a + 29 * math.cos(q), -13 + 18 * g * math.sin(q)) for q in np.linspace(0, 6.28, 17)[:-1]]), (244, 238, 226))
            e.f(f(kreis(a + blickx, -14, 11.5, 14 * min(1, g * 1.25))), dk); e.f(f(kreis(a + blickx - 4, -18, 3.2)), (255, 255, 250)); e.s(f([(a - 38, -14), (a - 8, -14 - 27 * g), (a + 38, -14 - 4 * g)]), 9 * f.s, dk)
            e.s(f([(a - 26, 22), (a, 27), (a + 26, 20)]), 5 * f.s, haut2)
        if augen != "keine": h = 0 if augen != "eng" else 14; e.s(f([(v * 14 * br, -56 + h), (a, -74 + h * .4), (v * 100 * br, -54 - h * .4)]), (10 if not alt else 14) * f.s, braue)
    e.f(f([(seite * -4, -30), (seite * 8, 26), (seite * 26, 62), (seite * 10, 76), (seite * -20, 72), (seite * -8, 58), (seite * 2, 20)]), dk if augen != "zu" else haut2)
    if mund == "lach":
        b0 = b; b = lambda q: b0([(x * .84, 98 + (y - 98) * .74) for x, y in q]); q = e.f(f(b([(-66, 96), (-34, 104), (0, 106), (34, 104), (66, 96), (50, 142), (20, 168), (0, 171), (-20, 168), (-50, 142)])), (40, 6, 14)); e.in_(q, f(b([(-60, 96), (60, 96), (50, 122), (0, 128), (-50, 122)])), (246, 240, 226)); [e.s(f(b0([(x * .84, 98), (x * .84, 119)])), 3 * f.s, (120, 90, 90), False, False) for x in (-36, -18, 0, 18, 36)]
        e.in_(q, f(b([(-30, 160), (0, 148), (30, 160), (0, 180)])), (150, 40, 52)); e.s(f(b([(-70, 92), (-30, 99), (0, 101), (30, 99), (70, 92)])), 8 * f.s, (150, 34, 44)); e.s(f(b([(-52, 146), (0, 178), (52, 146)])), 10 * f.s, (150, 34, 44))
        for v in (-1, 1): e.s(f(b([(v * 44, 62), (v * 78, 84), (v * 76, 124)])), 7 * f.s, haut2)
    elif mund == "auf": e.f(f(b([(-34, 118), (0, 110), (34, 118), (24, 146), (0, 153), (-24, 146)])), (40, 6, 14)); e.s(f(b([(-40, 118), (-12, 108), (0, 111), (12, 108), (40, 118)])), 9 * f.s, (150, 40, 48)); e.s(f(b([(-26, 148), (0, 158), (26, 148)])), 9 * f.s, (150, 40, 48))
    else:
        e.f(f(b([(-40, 126), (-12, 114), (0, 118), (12, 114), (40, 126), (14, 143), (0, 145), (-14, 143)])) if mund == "ernst" else f(b([(-36, 126), (0, 120), (36, 126), (0, 133)])), (150, 40, 48) if mund == "ernst" else mal(haut2, .8)); e.s(f(b([(-44, 127), (0, 126), (44, 127)])), 6 * f.s, dk)
    if alt:
        for v in (-1, 1): e.s(f([(v * 32 * br, 72), (v * 58 * br, 104), (v * 56 * br, 146)]), 7 * f.s, dk); e.s(f([(v * 76 * br, 40), (v * 70 * br, 90)]), 7 * f.s, haut2)
        for y in (-112, -94): e.s(f([(-50, y), (0, y - 6), (50, y)]), 5 * f.s, haut2)
    return p



def finger(e, pts, w, haut=HAUTB): e.s(pts, w + 10, SCHWARZ); e.s(pts, w, haut)
def faust(e, f, haut=HAUTB, aermel=KHAKI, v=1):
    """Greifende Hand, Handmitte (0, 0), Ärmel nach unten"""
    s = f.s; m = lambda p: f([(x * v, y) for x, y in p]); q = e.f(m([(-70, 90), (70, 90), (110, 420), (-110, 420)]), aermel, False); e.in_(q, m([(20, 60), (150, 60), (150, 440), (20, 440)]), mal(aermel, .5), False); e.s(m([(-74, 104), (74, 104)]), 22 * s, mal(aermel, .7), False, False)
    p = e.f(m([(-64, 92), (-78, 10), (-66, -60), (0, -78), (66, -56), (78, 14), (60, 92)]), haut); e.in_(p, m([(24, -100), (30, 100), (140, 100), (140, -100)]), HAUTB2)
    for i, y in enumerate((-46, -10, 26, 58)): e.f(m([(-82, y - 16), (8, y - 20), (22, y), (8, y + 18), (-82, y + 16), (-94, y)]), haut); e.s(m([(-80, y + 18), (-20, y + 21), (14, y + 16)]), 6 * s, SCHWARZ)
    e.s(m([(66, 40), (50, -20), (6, -70)]), 40 * s, SCHWARZ); e.s(m([(66, 40), (50, -20), (6, -70)]), 30 * s, haut)




# ── Bausteine ──
def blitz(L, a, b, w=16, seed=1, tiefe=1.1, zweige=3, streu=.16, t0=0.0, t1=99, schein=.6):
    """Flackernder Blitz von a nach b, zwei Fassungen im Wechsel"""
    a, b = np.array(a, float), np.array(b, float); l = np.hypot(*(b - a)); nrm = np.array([-(b - a)[1], (b - a)[0]]) / l
    for v in (0, 1):
        r = np.random.default_rng(seed * 10 + v); an = lambda t, v=v: (0, 0, 1, 0, 0 if t < t0 or t > t1 else (1 if int(t * 11) % 2 == v else .12)); e = E(tiefe, weg=an, leben=1.5); n = max(5, int(l / 85))
        p = [a + (b - a) * i / n + nrm * (r.uniform(-1, 1) * l * streu * (0 if i in (0, n) else 1)) * min(1, 420 / l) for i in range(n + 1)]; Z = [(p, w)]
        for _ in range(zweige):
            i = int(r.integers(1, n)); q = [p[i]]; d = (b - a) / l * r.uniform(.3, 1) + nrm * r.choice([-1, 1]) * r.uniform(.5, 1.1)
            for _ in range(3): q.append(q[-1] + d * r.uniform(40, 80) + nrm * r.uniform(-32, 32))
            Z.append((q, w * .5))
        for q, k in Z: e.s(q, k * 2.5, BLITZ2, False)
        for q, k in Z: e.s(q, k, BLITZ, False)
        L.append(e)
    m = (a + b) / 2
    if schein: L.append(E(tiefe, True, weg=lambda t: (0, 0, 1, 0, 0 if t < t0 or t > t1 else .65 + .35 * math.sin(t * 41)), flacker=.2).schein(m[0], m[1], max(380, l * .9), (150, 140, 255), schein))


def flasche(e, f, inhalt=True):
    """Leidener Flasche, Boden bei (0, 0), Höhe rund 560 mit Kugel"""
    s = f.s; p = e.f(f(sp([(0, 0), (120, -4), (142, -40), (142, -300), (128, -350), (74, -384), (0, -386)])), (78, 142, 134)); e.in_(p, f([(50, 20), (70, -400), (200, -400), (200, 20)]), (30, 70, 72), False)
    q = e.f(f([(-142, -230), (0, -214), (142, -230), (142, -40), (118, -4), (0, 6), (-118, -4), (-142, -40)]), KUPFER, False); e.in_(q, f([(40, 20), (56, -260), (200, -260), (200, 20)]), KUPFER2, False); e.s(f([(-142, -206), (0, -190), (142, -206)]), 9 * s, KUPFER2, True, False); e.s(f([(-136, -56), (0, -40), (136, -56)]), 9 * s, KUPFER2, True, False)
    e.s(f([(-112, -76), (-116, -190)]), 16 * s, (246, 182, 124)); e.s(f([(-110, -262), (-108, -320), (-82, -352)]), 14 * s, (224, 250, 240)); e.f(f([(-80, -376), (80, -376), (74, -424), (-74, -424)]), HOLZ, False); e.f(f([(-80, -376), (-10, -376), (-10, -424), (-74, -424)]), (120, 76, 46), False)
    e.s(f([(0, -200), (0, -540)]), 13 * s, MESS2, False, False) if 0 else e.s(f([(0, -420), (0, -540)]), 16 * s, MESS, False, False); e.f(f(kreis(0, -560, 36)), MESS); e.in_(np.array(f(kreis(0, -560, 36))), f(kreis(22, -546, 34)), MESS2); e.f(f(kreis(-12, -572, 9)), (255, 244, 206))


def kette(e, pts, r=20, col=MESS):
    q = kurve(pts, False); c = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; n = int(c[-1] / (r * 1.5))
    for i, u in enumerate(np.linspace(0, c[-1], n)):
        x, y = np.interp(u, c, q[:, 0]), np.interp(u, c, q[:, 1]); x2, y2 = np.interp(u + 4, c, q[:, 0]), np.interp(u + 4, c, q[:, 1]); w = math.atan2(y2 - y, x2 - x) if u + 4 < c[-1] else w
        g = form(x, y, r / 20, dreh=w)
        if i % 2 == 0: e.s(g(kreis(0, 0, 22, 14) + [(22, 0)]), r * .52, SCHWARZ, True, False); e.s(g(kreis(0, 0, 22, 14) + [(22, 0)]), r * .36, col, True, False)
        else: e.s(g([(-22, 0), (22, 0)]), r * .62, SCHWARZ, False, False); e.s(g([(-20, 0), (20, 0)]), r * .4, mal(col, .7), False, False)


def tisch(e, y, col=(112, 64, 40), x0=-80, x1=1160):
    e.f([(x0, y), (x1, y), (x1, y + 60), (x0, y + 60)], col, False); e.f([(x0, y), (x1, y), (x1, y + 12), (x0, y + 12)], mal(col, 1.5), False); e.f([(x0, y + 60), (x1, y + 60), (x1, 1990), (x0, 1990)], mal(col, .4), False)
    for x in range(int(x0) + 60, int(x1), 170): e.s([(x, y + 70), (x + 5, 1990)], 9, mal(col, .2), False, False)


def fenster(L, x, y, b=250, h=380, schnee=True):
    e = E(.25); e.f([(x - b / 2 - 22, y - 22), (x + b / 2 + 22, y - 22), (x + b / 2 + 22, y + h + 22), (x - b / 2 - 22, y + h + 22)], (28, 52, 50), False); e.f([(x - b / 2, y), (x + b / 2, y), (x + b / 2, y + h), (x - b / 2, y + h)], (38, 52, 96), False); r = np.random.default_rng(int(x))
    for _ in range(26): e.f(kreis(x + r.uniform(-.47, .47) * b, y + r.uniform(.03, .95) * h, r.uniform(3, 7), n=8), (214, 224, 236))
    for q in ([(x, y), (x, y + h)], [(x - b / 2, y + h / 3), (x + b / 2, y + h / 3)], [(x - b / 2, y + 2 * h / 3), (x + b / 2, y + 2 * h / 3)]): e.s(q, 13, (28, 52, 50), False, False)
    e.f([(x - b / 2, y + h), (x - b * .3, y + h - 24), (x, y + h - 14), (x + b * .3, y + h - 28), (x + b / 2, y + h)], (226, 234, 240)); L.append(e)


def panel(L, y=980, hell=1.0): e = E(.2); e.f([(-80, y), (1160, y), (1160, 1990), (-80, 1990)], mal(GRUEN3, hell), False); e.s([(-80, y), (1160, y)], 16, mal(GRUEN2, 1.2 * hell), False, False); [e.s([(x, y + 40), (x, 1990)], 8, mal(GRUEN3, .5), False, False) for x in range(40, 1080, 200)]; L.append(e)


# ── Franklin ──
def haarkranz(e, f, schock=False):
    """Haar hinter dem Kopf: lang und glatt, nach dem Schlag senkrecht"""
    if schock:
        r = np.random.default_rng(4); q = []; W2 = np.linspace(math.radians(158), math.radians(382), 34)
        for i, a in enumerate(W2): R_ = (330 if i % 2 else 170) * r.uniform(.88, 1.12); q.append((R_ * .95 * math.cos(a), R_ * math.sin(a) - 20))
        h = e.f(f(q + [(90, 90), (-90, 90)]), HAAR, False); [e.s(f([(120 * math.cos(a), 130 * math.sin(a) - 20), (262 * math.cos(a), 280 * math.sin(a) - 20)]), 8 * f.s, mal(HAAR, .4)) for a in W2[1::2]]; [e.s(f([(140 * math.cos(a), 150 * math.sin(a) - 24), (250 * math.cos(a), 270 * math.sin(a) - 24)]), 6 * f.s, mal(HAAR, 1.7)) for a in W2[1:16:4]]; return
    h = e.f(f(sp([(0, -190), (86, -184), (142, -130), (160, -20), (172, 90), (206, 200), (160, 250), (90, 236), (60, 150)])), HAAR); e.rillen(h, 1.57, 22 * f.s, 8 * f.s, mal(HAAR, .42), 1, .3, 4)


def rock(e, f, seite=1, farbe=KUPFER, lang=1400):
    """Rock mit Weste und Halsbinde"""
    p = e.f(f([(-70, 160), (-130, 216), (-290, 280), (-384, 440), (-420, lang), (420, lang), (384, 440), (290, 280), (130, 216), (70, 160)]), farbe); e.in_(p, f([(seite * 60, 100), (seite * 100, 420), (seite * 70, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .5)); e.in_(p, f([(seite * 230, 100), (seite * 236, 480), (seite * 200, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .18)); e.rillen(p, .2, 30 * f.s, 9 * f.s, mal(farbe, .25), 1 if seite > 0 else 0, .5)
    e.f(f([(-96, 226), (96, 226), (124, lang), (-124, lang)]), (62, 104, 96) if farbe == KUPFER else mal(farbe, 1.4), False); e.f(f([(seite * 30, 226), (seite * 96, 226), (seite * 124, lang), (seite * 40, lang)]), (28, 52, 52) if farbe == KUPFER else mal(farbe, .7), False)
    for y in range(470, lang, 100): e.f(f(kreis(0, y, 15)), MESS2); e.f(f(kreis(-3, y - 3, 10)), MESS)
    for v in (-1, 1): e.s(f([(v * 96, 220), (v * 112, 520), (v * 124, lang)]), 12 * f.s, mal(farbe, .3), False, False)
    e.f(f([(-92, 176), (0, 214), (92, 176), (104, 226), (0, 262), (-104, 226)]), (244, 238, 224)); j = e.f(f([(-34, 236), (34, 236), (84, 330), (60, 420), (0, 440), (-60, 420), (-84, 330)]), (244, 238, 224)); e.in_(j, f([(seite * 14, 220), (seite * 30, 450), (seite * 200, 450), (seite * 200, 220)]), (150, 146, 140)); [e.s(f([(x * .4, 256), (x, 400)]), 6 * f.s, (110, 106, 106)) for x in (-50, -24, 6, 32, 56)]


def brille(e, f, br=1.08):
    for v in (-1, 1): a = v * 50 * br; e.s(f(kreis(a, -12, 46, 42) + [(a + 46, -12)]), 8 * f.s, MESS, True, False); e.s(f([(v * 98 * br, -16), (v * 124 * br, -24)]), 7 * f.s, MESS2, False, False)
    e.s(f([(-10, -18), (0, -26), (10, -18)]), 8 * f.s, MESS, True, False)


def spirale(e, x, y, r, w, col): e.s([(x + r * q / 13 * math.cos(q), y + r * q / 13 * math.sin(q)) for q in np.linspace(.6, 13, 40)], w, col, True, False)
def franklin(e, f, seite=1, augen="offen", mund="ernst", blickx=0, schock=False, koerper=True, haut=HAUTB, haut2=HAUTB2):
    haarkranz(e, f, schock); br = 1.10
    if koerper: e.f(f([(-62, 120), (62, 120), (80, 240), (-80, 240)]), haut2, False); rock(e, f, seite)
    kopf(e, f, seite, haut=haut, haut2=haut2, br=br, augen="keine" if augen == "spirale" else augen, mund=mund, braue=mal(HAAR, .7), blickx=blickx)
    if augen == "spirale":
        for v in (-1, 1): X, Y = f([(v * 54, -12)])[0]; e.f(f(kreis(v * 54, -12, 38, 34)), (246, 240, 224)); spirale(e, X, Y, 32 * f.s, 7 * f.s, SCHWARZ); e.s(f([(v * 20, -66), (v * 56, -88), (v * 104, -66)]), 11 * f.s, mal(HAAR, .7))
    if not schock:
        for v in (-1, 1): q = e.f(f([(v * x, y) for x, y in ((40, -186), (92, -176), (140, -120), (156, -10), (166, 90), (190, 180), (140, 200), (124, 110), (116, 0), (108, -84), (84, -132))]), HAAR if v != seite else mal(HAAR, .5)); e.rillen(q, 1.45, 17 * f.s, 6 * f.s, mal(HAAR, .4), 1, .3, 5)
    brille(e, f)


def profil(e, f):
    """Franklin im Profil, Blick nach rechts"""
    s = f.s; b = e.f(f([(-60, 130), (-190, 230), (-420, 330), (-560, 700), (-560, 1500), (300, 1500), (260, 520), (170, 300), (60, 190)]), KUPFER); e.in_(b, f([(-700, 200), (-160, 220), (-120, 600), (-140, 1500), (-700, 1500)]), mal(KUPFER, .35), False); e.rillen(b, .3, 30 * s, 9 * s, mal(KUPFER, .22), 0, .5); e.f(f([(-30, 160), (90, 170), (170, 280), (210, 420), (130, 440), (40, 300), (-60, 230)]), (244, 238, 224)); [e.s(f([(40 + i * 26, 220 + i * 26), (90 + i * 22, 300 + i * 34)]), 7 * s, (120, 116, 112)) for i in range(4)]
    p = e.f(f([(-60, -150), (30, -186), (88, -150), (106, -92), (100, -54), (116, -30), (160, 40), (150, 58), (114, 62), (112, 78), (130, 90), (112, 104), (124, 120), (106, 134), (108, 168), (70, 200), (0, 180), (-50, 150)]), HAUTB); e.in_(p, f([(-200, -220), (0, -200), (28, -60), (10, 60), (52, 130), (30, 240), (-200, 240)]), HAUTB2); e.rillen(p, .1, 15 * s, 4 * s, SCHWARZ, 0, .4, 8)
    h = e.f(f([(56, -186), (0, -206), (-90, -180), (-150, -90), (-160, 40), (-190, 170), (-150, 260), (-70, 250), (-30, 170), (-10, 60), (10, -50), (20, -130)]), HAAR); e.rillen(h, 1.7, 20 * s, 7 * s, mal(HAAR, .42), 1, .3, 4); e.f(f(kreis(-6, 10, 20, 34)), HAUTB); e.s(f([(-8, -10), (4, 6), (-6, 26)]), 6 * s, HAUTB2)
    e.f(f([(46, -34), (78, -50), (102, -34), (96, -8), (62, -8)]), (246, 240, 226)); e.f(f(kreis(86, -26, 10, 13)), SCHWARZ); e.s(f([(38, -72), (76, -90), (108, -70)]), 13 * s, mal(HAAR, .7)); e.s(f([(84, 104), (114, 105)]), 6 * s, SCHWARZ, False); e.s(f([(126, 54), (110, 44), (112, 30)]), 5 * s, HAUTB2); e.s(f(kreis(78, -24, 38, 44) + [(116, -24)]), 8 * s, MESS, True, False); e.s(f([(40, -26), (-6, -18)]), 7 * s, MESS, False, False)


# ── Der Truthahn ──
FED, FED2, FED3 = (126, 70, 38), (62, 32, 26), (226, 192, 138)
PUTE, PUTE2 = (126, 176, 192), (52, 84, 108)
def rad(e, f, von=-172, bis=-8, r=330, n=15):
    """aufgefächerter Schwanz um (0, 0)"""
    for a in np.radians(np.linspace(von, bis, n)):
        c, s_ = math.cos(a), math.sin(a); g = lambda u, w: (r * u * c - w * s_, r * u * s_ + w * c); w = r * 2.6 / n
        e.f(f([g(.1, -w * .2), g(.6, -w * .42), g(.92, -w * .56), g(1.03, 0), g(.92, w * .56), g(.6, w * .42), g(.1, w * .2)]), SCHWARZ); e.f(f([g(.12, -w * .14), g(.6, -w * .34), g(.9, -w * .46), g(1.0, 0), g(.9, w * .46), g(.6, w * .34), g(.12, w * .14)]), FED)
        e.f(f([g(.84, -w * .44), g(.92, -w * .44), g(1.0, 0), g(.92, w * .44), g(.84, w * .44), g(.89, 0)]), FED3); e.f(f([g(.70, -w * .37), g(.79, -w * .40), g(.83, 0), g(.79, w * .40), g(.70, w * .37), g(.75, 0)]), SCHWARZ); e.s(f([g(.2, 0), g(.7, 0)]), 6 * f.s, FED2)


def putenkopf(e, f, auge="offen", blick=-5, mund=0.0, dick=1.0):
    """Kopf und Hals im Profil, Blick nach links; Kopf bei (0, 0), Hals bis (90, 420)"""
    s = f.s; h = e.f(f([(-30, 60), (-56, 140), (-50, 240), (-80, 330), (-110, 460), (240, 460), (170, 300), (120, 160), (92, 20), (40, -10)]), PUTE); e.in_(h, f([(30, 0), (50, 200), (40, 460), (300, 460), (300, 0)]), PUTE2)
    for x, y, r in ((-46, 200, 32), (-10, 250, 36), (-66, 268, 36), (-28, 318, 42), (40, 300, 36), (-88, 350, 40), (20, 372, 44), (86, 366, 38), (-48, 402, 44), (60, 430, 42), (-100, 430, 38), (130, 430, 36)): e.f(f(kreis(x, y, r + 4, r)), ROT2); e.f(f(kreis(x - 5, y - 6, r * .8, r * .72)), ROT); e.f(f(kreis(x - 13, y - 14, r * .2)), (250, 150, 130))
    k = e.f(f([(-96, -14), (-84, -66), (-30, -104), (40, -100), (96, -56), (108, 10), (80, 66), (10, 84), (-54, 70), (-90, 34)]), PUTE); e.in_(k, f([(20, -120), (46, 0), (20, 100), (200, 100), (200, -120)]), PUTE2); e.rillen(k, .2, 17 * s, 5 * s, (24, 40, 60), 1, .5, 6)
    if mund: e.f(f([(-86, 24), (-176, 40 + 30 * mund), (-160, 58 + 46 * mund), (-80, 54)]), (184, 130, 60), False); e.f(f([(-84, 20), (-164, 34), (-156, 40 + 28 * mund), (-84, 40)]), (50, 10, 16), False)
    e.f(f([(-80, -34), (-140, -20), (-196, 26), (-190, 50), (-140, 34), (-78, 36)]), MESS); e.s(f([(-90, 20), (-140, 22), (-184, 38)]), 6 * s, MESS2)
    z = e.f(f([(-70, -62), (-104, -56), (-134, -20), (-140, 50), (-150, 116), (-128, 140), (-106, 116), (-108, 50), (-96, -6), (-66, -34)]), ROT); e.in_(z, f([(-112, -80), (-122, 20), (-124, 160), (0, 160), (0, -80)]), ROT2); e.f(f([(-60, 58), (-20, 74), (-14, 130), (-34, 196), (-62, 176), (-74, 116)]), ROT)
    if auge == "zu": e.s(f([(-46, -18), (-16, 0), (16, -20)]), 11 * s, SCHWARZ)
    else:
        e.f(f(kreis(-14, -20, 42, 38 if auge == "offen" else 27)), SCHWARZ); e.f(f(kreis(-14, -20, 33, 30 if auge == "offen" else 18)), (255, 236, 170)); e.f(f(kreis(-14 + blick, -20, 15, 16 if auge == "offen" else 14)), SCHWARZ); e.f(f(kreis(-20 + blick, -27, 5)), (255, 255, 255))
        if auge == "eng": e.s(f([(-62, -44), (-20, -42), (32, -28)]), 16 * s, PUTE2, False)


def bruststueck(e, f):
    """Gefiederte Brust unter dem Hals (vor putenkopf zeichnen)"""
    p = e.f(f([(-190, 520), (-130, 400), (20, 340), (240, 330), (400, 440), (460, 700), (460, 1300), (-240, 1300), (-230, 700)]), FED2); e.in_(p, f([(-300, 300), (60, 300), (20, 1300), (-300, 1300)]), FED); [e.s(f([(x - 34, y), (x, y + 32), (x + 34, y)]), 12 * f.s, FED3 if (x + y) % 3 else SCHWARZ) for j, y in enumerate(range(520, 900, 80)) for x in range(-150 + 40 * (j % 2), 400, 90)]


def truthahn(e, f, auge="offen", blick=-5, mund=0.0, beine=True):
    """Ganzer Truthahn, Blick nach links, Körpermitte (0, 0), Füße bei y 330"""
    s = f.s; rad(e, form(*f([(90, -10)])[0], s * 1.12))
    if beine:
        for x in (-10, 70): e.s(f([(x, 180), (x - 6, 316)]), 24 * s, SCHWARZ, False, False); e.s(f([(x, 180), (x - 6, 316)]), 15 * s, (214, 120, 84), False, False); [e.s(f([(x - 6, 310), (x + d, 334)]), 14 * s, (214, 120, 84), False, False) for d in (-60, -14, 40)]
    p = e.f(f([(-190, -60), (-150, -150), (-40, -170), (110, -130), (200, -20), (180, 120), (70, 210), (-70, 210), (-180, 110)]), FED2); e.in_(p, f([(-240, -200), (0, -190), (-60, 0), (-30, 230), (-240, 230)]), FED)
    r = np.random.default_rng(3)
    for j in range(5):
        for i in range(6): x, y = -160 + i * 52 + 24 * (j % 2), -100 + j * 58; e.s(f([(x - 22, y), (x, y + 22), (x + 22, y)]), 9 * s, FED3 if (i + j) % 3 == 0 else SCHWARZ) if (x / 180) ** 2 + (y / 190) ** 2 < .8 else None
    w = e.f(f([(-40, -70), (80, -90), (180, -20), (230, 90), (140, 110), (40, 100), (-40, 40)]), FED); [e.s(f([(-10 + i * 34, -56 + i * 6), (30 + i * 36, 30), (60 + i * 36, 96)]), 9 * s, SCHWARZ) for i in range(5)]; e.s(f([(-40, 40), (40, 100), (140, 110), (230, 90)]), 14 * s, FED3)
    c = f([(-214, -290)])[0]; putenkopf(e, form(c[0], c[1], s * .62), auge, blick, mund)


# ── Gäste ──
def dreispitz(e, f, col=(36, 40, 54)): p = e.f(f([(-226, -128), (-170, -178), (-120, -250), (0, -282), (120, -250), (170, -178), (226, -128), (110, -108), (0, -92), (-110, -108)]), col); e.in_(p, f([(40, -300), (60, -80), (300, -80), (300, -300)]), SCHWARZ); e.s(f([(-222, -130), (-150, -186), (0, -216), (150, -186), (222, -130)]), 13 * f.s, MESS)
def gast(e, f, art="dreispitz", farbe=GRUEN, seite=1, augen="offen", mund="lach", blickx=0, bauch=True):
    if art == "haube": e.f(f(sp([(0, -250), (110, -236), (176, -150), (180, -20), (150, 90), (100, 60)])), (238, 234, 224)); [e.f(f(kreis(180 * math.cos(a), -70 + 178 * math.sin(a), 34)), (238, 234, 224) if math.cos(a) * seite < .4 else (150, 150, 156)) for a in np.linspace(math.radians(150), math.radians(390), 13)]
    else: [e.f(f(kreis(v * 142, y, 50, 40)), GRAU if v != seite else (112, 112, 118)) for v in (-1, 1) for y in (-50, 14, 78)]; e.f(f(sp([(0, -200), (100, -186), (146, -110), (140, 0), (100, 10)])), GRAU)
    if bauch: e.f(f([(-56, 120), (56, 120), (76, 240), (-76, 240)]), HAUTB2, False); rock(e, f, seite, farbe)
    kopf(e, f, seite, br=.98 if art == "haube" else 1.04, augen=augen, mund=mund, braue=(96, 64, 44) if art == "haube" else (150, 146, 140), blickx=blickx)
    if art == "haube": e.f(f([(-118, -60), (-110, -130), (-50, -176), (0, -150), (50, -176), (110, -130), (118, -60), (70, -116), (0, -122), (-70, -116)]), (184, 104, 52)); e.s(f([(-120, -70), (-70, -150), (0, -176), (70, -150), (120, -70)]), 34 * f.s, (238, 234, 224), True, False); e.f(f([(-26, -196), (0, -180), (26, -196), (26, -160), (0, -172), (-26, -160)]), ROT, False)
    elif art == "peruecke": h = e.f(f([(-120, -40), (-130, -120), (-80, -196), (0, -214), (80, -196), (130, -120), (120, -40), (90, -110), (0, -132), (-90, -110)]), GRAU); e.rillen(h, 1.2, 18 * f.s, 6 * f.s, (100, 100, 108), 1, .4)
    else: dreispitz(e, f)


def offen(e, f, haut=HAUTB, haut2=HAUTB2, aermel=KUPFER, rand=SCHWARZ):
    """Offene Hand, Finger nach oben, Daumen links, Handmitte (0, 0)"""
    s = f.s; q = e.f(f([(-76, 150), (76, 150), (170, 1500), (-170, 1500)]), aermel, False); e.in_(q, f([(20, 140), (30, 1500), (300, 1500), (300, 140)]), mal(aermel, .45), False); e.f(f([(-66, 60), (60, 60), (62, 170), (-66, 170)]), haut, False); e.f(f([(-96, 146), (0, 160), (96, 146), (104, 206), (0, 222), (-104, 206)]), (244, 238, 224))
    F = [((-52, -40), (-74, -150), (-84, -214)), ((-18, -60), (-24, -180), (-26, -258)), ((20, -58), (24, -170), (30, -244)), ((54, -36), (70, -120), (82, -180)), ((-60, 60), (-124, 0), (-150, -66))]
    for p in F: e.s(f(p), 46 * s, rand, True, False); e.f(f(kreis(*p[2], 23)), rand)
    m = e.f(f([(-76, -50), (0, -72), (78, -44), (80, 40), (56, 110), (-60, 110), (-84, 40)]), haut)
    for p in F: e.s(f(p), 34 * s, haut, True, False); e.f(f(kreis(*p[2], 17)), haut)
    e.in_(m, f([(24, -100), (30, 130), (140, 130), (140, -100)]), haut2)
    for q in ([(-60, 0), (0, 14), (56, -10)], [(-54, 44), (0, 40), (40, 70)], [(-30, 90), (-40, 30), (-10, -30)]): e.s(f(q), 6 * s, mal(haut2, .7))


def blatt(e, f, b=300, h=380, zeilen=7, titel=None, ende=1.0, seed=1, col=PAPIER, gr=54, tcol=ROT2):
    p = e.f(f([(-b, -h), (b, -h + 10), (b - 8, h), (-b + 8, h - 8)]), col, False); e.in_(p, f([(b * .55, -h), (b * .7, h), (b * 2, h), (b * 2, -h)]), mal(col, .78), False); y0 = -h + 80; r = np.random.default_rng(seed)
    if titel: X, Y = f([(0, -h + 90)])[0]; e.text((X, Y), titel, schrift("GARABD.TTF", gr), tcol, dreh=0); y0 = -h + 190
    for i in range(zeilen):
        l = (r.uniform(.8, 1) if i < zeilen - 1 else .5) * (b * 2 - 110)
        if i / zeilen < ende: e.s(f([(-b + 56 + q * l, y0 + i * (2 * h - (y0 + h) - 60) / zeilen + 8 * math.sin(q * l * .22 + i)) for q in np.linspace(0, 1, 60)]), 7 * f.s, TINTE, False, False)
    return p


def kiel(e, x, y, s=1.0, dreh=0.0):
    """Schreibfeder, Spitze bei (x, y)"""
    f = form(x, y, s, dreh=dreh); e.f(f([(0, 0), (12, -40), (30, -150), (80, -300), (150, -420), (166, -300), (130, -190), (50, -100), (20, -36)]), (240, 238, 232)); e.s(f([(0, 0), (24, -100), (80, -240), (150, -410)]), 8 * s, (150, 146, 144)); [e.s(f([(40 + i * 22, -130 - i * 52), (74 + i * 20, -150 - i * 40)]), 6 * s, (120, 118, 122)) for i in range(5)]


def schreibhand(e, x, y, s=1.0, aermel=KUPFER): f = form(x, y, s); a = e.f(f([(60, 60), (130, -10), (520, 200), (470, 380)]), aermel, False); e.in_(a, f([(60, 90), (520, 300), (520, 420), (60, 200)]), mal(aermel, .45), False); e.s(f([(70, 70), (126, -4)]), 40 * s, (244, 238, 224), False, False); p = e.f(f([(-30, -10), (10, -60), (80, -50), (116, 10), (70, 76), (4, 60)]), HAUTB); e.in_(p, f([(-40, 40), (120, 10), (120, 100), (-40, 100)]), HAUTB2); [finger(e, f([(50, d * 26 - 10), (0, d * 24 - 14), (-44, d * 16 + 4)]), 27 * s) for d in (0, 1, 2)]


# ── Einstellungen ──
def s01():  # Auge in Auge
    L = [wand(1.0, 5)]; L.append(E(.1, True).schein(540, 460, 620, (180, 170, 255), .5)); a = E(.9); profil(a, form(300, 470, 1.28)); L.append(a); b = E(1.0, mitte=(800, 700), weg=lambda t: (5 * math.sin(t * 5), 0, 1, .02 * math.sin(t * 2.4), 1)); bruststueck(b, form(820, 500, 1.32)); putenkopf(b, form(820, 500, 1.32), "eng", -8); L.append(b)
    blitz(L, (508, 505), (600, 520), 13, 3, 1.2, 1, .14, schein=.5); return L


def s02():  # es trifft ihn selbst
    L = [sturm_(1.2, 9)]; e = E(.9, mitte=(540, 560), weg=lambda t: (9 * math.sin(t * 57), 6 * math.sin(t * 71), 1, .015 * math.sin(t * 49), 1)); franklin(e, form(540, 560, 1.12), 1, "offen", "auf", 0, True); L.append(e)
    blitz(L, (60, 60), (300, 760), 20, 5, 1.1, 4); blitz(L, (1030, 40), (790, 800), 18, 8, 1.1, 4); return L


def s03():  # Philadelphia im Schnee, Titel
    L = [grund((52, 104, 112), (18, 34, 52), 11, .5)]; e = E(.1, leben=.4); e.f(kreis(790, 480, 92, n=36), (240, 226, 190)); L += [E(.1, True).schein(790, 480, 480, (190, 220, 210), .55), e]
    for j, (y, sk, c, li) in enumerate(((800, .7, (32, 62, 72), .4), (930, 1.05, (112, 58, 42), .75))):
        h = E(.35 + .35 * j); r = np.random.default_rng(12 + j); x = -60
        while x < 1140:
            b = r.uniform(150, 215) * sk; hh = r.uniform(170, 300) * sk; d = 90 * sk; h.f([(x, 1990), (x, y - hh), (x + b, y - hh), (x + b, 1990)], c, False); h.f([(x + b * .62, 1990), (x + b * .62, y - hh), (x + b, y - hh), (x + b, 1990)], mal(c, .5), False); h.f([(x + b * .68, y - hh - d * .4), (x + b * .68, y - hh - d - 60 * sk), (x + b * .84, y - hh - d - 60 * sk), (x + b * .84, y - hh)], mal(c, .7), False); h.f([(x - 14, y - hh + 4), (x + b / 2, y - hh - d), (x + b + 14, y - hh + 4)], (222, 232, 236), False); h.f([(x + b / 2, y - hh - d), (x + b * .60, y - hh + 4), (x + b + 14, y - hh + 4)], (120, 146, 160), False)
            for k in range(2):
                for m in range(3 if j else 2): an = r.random() < li; xx, yy = x + b * (.2 + .36 * k), y - hh + (34 + m * 86) * sk; h.f([(xx, yy), (xx + 34 * sk, yy), (xx + 34 * sk, yy + 50 * sk), (xx, yy + 50 * sk)], (255, 194, 96) if an else (16, 26, 36), False)
            x += b + r.uniform(4, 20)
        L.append(h)
    b = E(1.0); b.f([(-80, 1010), (300, 985), (700, 1012), (1160, 990), (1160, 1990), (-80, 1990)], (150, 176, 188)); L.append(b); return L


def s04():  # Drucker, Erfinder
    L = [wand(1.0, 13)]; panel(L); fenster(L, 880, 180, 230, 360); e = E(.9); franklin(e, form(470, 430, 1.05), 1, "offen", "schmal", 6); L.append(e)
    b = E(1.15, mitte=(540, 900), weg=lambda t: (0, 60 * (1 - weich(t * 2.2)), 1, .02 * math.sin(t * 1.4), 1)); g = form(610, 880, .86, dreh=.05); blatt(b, g, 300, 250, 5, "GAZETTE", 1, 3, gr=74, tcol=TINTE); L.append(b); h = E(1.2); faust(h, form(900, 960, .85, dreh=-.25)); L.append(h); return L


def s05():  # verrückt nach Elektrizität: die Reibkugel
    L = [sturm_(.9, 17)]; L.append(E(.2, True, flacker=.2).schein(540, 640, 800, (150, 130, 255), .6)); e = E(.85); franklin(e, form(540, 400, .98), -1, "offen", "lach", 0); L.append(e)
    k = E(1.1); k.f(kreis(540, 890, 176, n=40), (62, 84, 130)); k.f(kreis(540, 890, 158, n=40), (112, 146, 190)); k.in_(np.array(kreis(540, 890, 158, n=40)), kreis(610, 940, 150, n=30), (56, 66, 120)); k.s([(430, 860), (450, 790), (510, 752)], 18, (236, 248, 255)); k.f([(480, 1050), (600, 1050), (650, 1130), (430, 1130)], MESS2, False); L.append(k)
    for i, (x, y) in enumerate(((290, 740), (800, 730), (400, 660), (690, 655))): blitz(L, (540 + (x - 540) * .3, 880), (x, y), 9, 20 + i, 1.2, 1, .2, schein=0)
    for v in (-1, 1): h = E(1.25); offen(h, form(540 + v * 330, 850, .72, v > 0, 0) if 0 else form(540 + v * 330, 850, .74, v > 0, v * .10)); L.append(h)
    return L


def s06():  # er träumt vom Festessen
    L = [warm(.75, 19)]; w = E(.6); [w.f(kreis(x, y, r, r * .8, 30), (246, 226, 184)) for x, y, r in ((540, 330, 290), (310, 380, 170), (780, 380, 180), (450, 230, 180), (660, 220, 170), (690, 640, 40), (650, 700, 24))]; L.append(w)
    t = E(.7, mitte=(540, 400), weg=lambda t: (0, 8 * math.sin(t * 2), 1, 0, 1)); braten(t, form(540, 410, .86)); L.append(t); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 0, 1 + .012 * math.sin(t * 2.4), 0, 1)); franklin(e, form(500, 930, .92, dreh=-.12), 1, "zu", "lach"); L.append(e); return L


def braten(e, f, gabel=False):
    """Gebratener Truthahn auf der Platte"""
    s = f.s; e.f(f(kreis(0, 130, 330, 62, 30)), STAHL2); e.f(f(kreis(0, 118, 320, 54, 30)), STAHL); e.f(f(kreis(0, 116, 250, 36, 30)), STAHL2); [e.f(f(kreis(x, 122 + abs(x) * -.03, 40, 24)), (70, 130, 74)) for x in (-240, -190, 200, 250)]
    p = e.f(f([(-220, 40), (-190, -70), (-80, -140), (50, -146), (170, -90), (226, 20), (190, 110), (0, 134), (-180, 110)]), (196, 106, 42)); e.in_(p, f([(60, -180), (90, 0), (40, 160), (300, 160), (300, -180)]), (112, 50, 26)); e.rillen(p, .25, 26 * s, 8 * s, (90, 36, 22), 1, .5, 4); e.s(f([(-170, -40), (-90, -108), (10, -122)]), 20 * s, (255, 200, 120))
    for v in (-1, 1): e.s(f([(v * 120, 70), (v * 190, -10), (v * 262, -110)]), 74 * s, SCHWARZ); q = e.s(f([(v * 120, 70), (v * 190, -10), (v * 258, -104)]), 58 * s, (196, 106, 42) if v < 0 else (130, 62, 30)); e.s(f([(v * 246, -88), (v * 282, -146)]), 22 * s, KNOCHEN, False, False); [e.f(f(kreis(v * 284 + d, -152, 16)), KNOCHEN) for d in (-10, 12)]


def s07():  # die Weingläser schlagen zurück
    L = [warm(.9, 23)]; e = E(.85, mitte=(400, 700), weg=lambda t: (4 * math.sin(t * 43), 0, 1, -.05 * weich(t * 3), 1)); gast(e, form(370, 470, 1.08), "peruecke", (64, 84, 120), -1, "offen", "auf", 12); L.append(e); g = E(1.1); f = form(800, 640, 1.15)
    g.f(f([(-105, -170), (105, -170), (96, -40), (50, 40), (12, 64), (12, 200), (90, 226), (90, 240), (-90, 240), (-90, 226), (-12, 200), (-12, 64), (-50, 40), (-96, -40)]), (214, 232, 226, 150), False); q = g.f(f([(-100, -110), (100, -110), (92, -36), (46, 32), (0, 50), (-46, 32), (-92, -36)]), (164, 24, 44), False); g.in_(q, f([(20, -140), (30, 80), (140, 80), (140, -140)]), (92, 10, 30), False); g.s(f([(-82, -150), (-76, -50), (-46, 4)]), 12, (255, 255, 250)); L.append(g); h = E(1.2); faust(h, form(812, 880, .84), aermel=(64, 84, 120)); L.append(h)
    blitz(L, (715, 450), (440, 590), 13, 31, 1.3, 3, .16); blitz(L, (800, 470), (900, 250), 10, 33, 1.3, 2, .2, schein=0); return L


def s08():  # er schwört
    L = [wand(1.05, 27)]; panel(L); e = E(.9); franklin(e, form(610, 450, 1.10), 1, "offen", "auf", -6); L.append(e); h = E(1.2, mitte=(240, 1000), weg=lambda t: (0, 120 * (1 - weich(t * 3)), 1, .03 * math.sin(t * 3), 1)); offen(h, form(220, 640, 1.05, dreh=-.06)); L.append(h); return L


def s09():  # mit Strom getötet: der Truthahn unter dem Blitz
    L = [sturm_(1.1, 29)]; b = E(.8); b.f(kreis(560, 1010, 420, 46, 30), (24, 20, 44)); L.append(b); e = E(1.0, mitte=(540, 600), weg=lambda t: (4 * math.sin(t * 40), 0, 1, 0, 1)); truthahn(e, form(560, 660, 1.0), "offen", 0, 1.0); L.append(e); blitz(L, (300, 20), (350, 250), 16, 41, 1.2, 3); return L


def s09b():  # besonders zart
    L = [warm(1.1, 31)]; t = E(.8); tisch(t, 900, (150, 86, 48)); L.append(t); L.append(E(.8, True).schein(540, 620, 700, (255, 190, 100), .45)); e = E(1.0); braten(e, form(540, 730, 1.35)); L.append(e)
    g = E(1.2, mitte=(700, 300), weg=lambda t: (0, -190 * (1 - weich((t - .5) * 1.6)), 1, 0, 1)); f = form(600, 560, 1.25, dreh=.35); g.f(f([(-11, -150), (11, -150), (17, -520), (-17, -520)]), STAHL, False); g.f(f([(-54, -150), (54, -150), (44, -110), (-44, -110)]), STAHL, False); [g.f(f([(x - 8, -130), (x + 8, -130), (x + 3, 30), (x - 3, 30)]), STAHL if x < 20 else STAHL2, False) for x in (-46, -16, 16, 46)]; L.append(g)
    for i in range(4): d = E(1.1, mitte=(400 + i * 90, 560), weg=lambda t, i=i: (24 * math.sin(t * 2 + i), -130 * ((t * .5 + i / 4) % 1), .7 + .6 * ((t * .5 + i / 4) % 1), 0, .5 * math.sin(math.pi * ((t * .5 + i / 4) % 1))), unschaerfe=9); d.s([(400 + i * 90, 560), (380 + i * 90, 480), (420 + i * 90, 400), (396 + i * 90, 320)], 34, (250, 232, 206)); L.append(d)
    return L


def s10():  # der 23. Dezember
    L = [wand(.9, 33)]; fenster(L, 830, 200, 260, 440); fenster(L, 250, 200, 260, 440); e = E(1.0, mitte=(540, 260), weg=lambda t: (0, 0, 1, .035 * math.sin(t * 2.2), 1)); f = form(540, 650, 1.0); e.f(f([(-250, -340), (250, -340), (250, 330), (-250, 330)]), PAPIER, False); e.f(f([(150, -340), (250, -340), (250, 330), (180, 330)]), PAPIER2, False); e.f(f([(-250, -340), (250, -340), (250, -200), (-250, -200)]), ROT, False); X, Y = f([(0, -268)])[0]; e.text((X, Y), "DEZEMBER", schrift("GARABD.TTF", 78), PAPIER); e.text((540, 690), "23", schrift("GARABD.TTF", 400), TINTE); e.text((540, 925), "1750", schrift("GARABD.TTF", 70), ROT2); e.f(kreis(540, 316, 20), MESS); L.append(e); return L


def tafelrunde(L, seed, hell=1.0): L.append(wand(hell, seed)); panel(L, 900, hell)


def s11():  # zwei große Glasgefäße
    L = []; tafelrunde(L, 37, .8); e = E(.7); franklin(e, form(540, 610, .80), 1, "offen", "lach", 0); L.append(e); t = E(.95); tisch(t, 960); L.append(t); L.append(E(1.0, True, flacker=.25).schein(540, 640, 680, (170, 150, 255), .5)); g = E(1.05); [flasche(g, form(x, 984, 1.18)) for x in (270, 810)]; L.append(g)
    blitz(L, (312, 322), (768, 322), 13, 51, 1.15, 3, .10, .5) ; return L


def s12():  # daneben wartet der Truthahn
    L = []; tafelrunde(L, 41, 1.0); t = E(.9); tisch(t, 1000); L.append(t); g = E(.95); flasche(g, form(130, 1010, 1.2)); L.append(g); e = E(1.0, mitte=(620, 900), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 2.6), 1)); truthahn(e, form(660, 660, 1.06), "eng", 2); L.append(e); return L


def blase(L, x, y, b, h, dx, t0=0.0, tiefe=1.1):
    e = E(tiefe, mitte=(x + dx, y + h), weg=lambda t: (0, 0, .2 + .8 * weich((t - t0) * 5), .02 * math.sin(t * 3 + x), 1 if t > t0 else 0)); e.f([(x + dx * .3, y + h * .6), (x + dx * .3 + 60, y + h * .6), (x + dx, y + h * 1.7)], PAPIER, False); e.f(kreis(x, y, b, h, 30), PAPIER); [e.s([(x - b * .6 + q * b * 1.2 * l, y + d * h * .36 + 9 * math.sin(q * 26)) for q in np.linspace(0, 1, 50)], 9, TINTE, False, False) for d, l in ((-1, 1), (0, .9), (1, .6))]; L.append(e)


def s13():  # die Gäste plaudern
    L = [warm(.85, 43)]
    for x, y, s, a, c, se, bl, m in ((540, 560, .86, "peruecke", (72, 58, 96), 1, -12, "auf"), (230, 700, .98, "haube", (150, 60, 60), -1, 12, "lach"), (850, 700, .98, "dreispitz", GRUEN, 1, -12, "auf")): e = E(.8 + .1 * (y > 600), mitte=(x, 1000), weg=lambda t, x=x: (0, 5 * math.sin(t * 7 + x), 1, .03 * math.sin(t * 3 + x), 1)); gast(e, form(x, y, s), a, c, se, "offen", m, bl); L.append(e)
    blase(L, 250, 260, 170, 100, 0, .1); blase(L, 800, 240, 180, 104, 30, .6); return L


def s14():  # Franklin passt nicht auf
    L = []; tafelrunde(L, 47, 1.0); g = E(1.0); flasche(g, form(180, 1020, 1.3)); L.append(g); e = E(.9, mitte=(560, 900), weg=lambda t: (0, 0, 1, .07 * weich((t - .3) * 2), 1)); franklin(e, form(540, 500, 1.12), -1, "offen", "lach", 17); L.append(e); blase(L, 860, 230, 170, 96, 60, .1); blitz(L, (190, 240), (330, 420), 10, 57, 1.2, 2, .2, schein=.3); t = E(1.1); tisch(t, 1030); L.append(t); return L


def s15():  # eine Hand am Draht, die andere an der Kette
    L = [sturm_(.85, 53)]; T_ = seit("Eine Hand", "die andere"); t = E(.8); tisch(t, 1000); L.append(t); L.append(E(.9, True, flacker=.3).schein(540, 640, 760, (160, 140, 255), .5)); g = E(1.0); flasche(g, form(540, 1010, 1.35)); kette(g, [(400, 940), (330, 1000), (290, 960), (262, 850)], 24); L.append(g)
    a = E(1.15, mitte=(900, 300), weg=lambda t: (260 * (1 - weich(t * 2.6)), 0, 1, 0, 1)); arm = a.f([(760, 200), (1200, 120), (1200, 380), (780, 330)], KUPFER, False); a.in_(arm, [(700, 290), (1200, 250), (1200, 400), (700, 400)], KUPFER2, False); a.s([(770, 190), (786, 340)], 44, (244, 238, 224), False, False); p = a.f([(770, 200), (680, 190), (630, 230), (640, 300), (700, 330), (780, 320)], HAUTB); a.in_(p, [(620, 280), (800, 270), (800, 350), (620, 350)], HAUTB2); [finger(a, [(690, y0), (620, y0 + 4), (584 - abs(i - 1) * 8, y0 + 14)], 30) for i, y0 in enumerate((214, 246, 280))]; L.append(a)
    b = E(1.2, mitte=(180, 900), weg=lambda t: (-420 * (1 - weich((t - T_ + .15) * 3.2)), 0, 1, 0, 1)); faust(b, form(236, 790, 1.0, dreh=1.45)); L.append(b); return L


def gerippe(e, f):
    """Franklin als Leuchtbild: Schädel mit Brille, Rippen, ausgestreckte Arme"""
    s = f.s; c, d = (240, 240, 255), (170, 170, 220); [e.f(f(kreis(0, y, 22, 15)), c) for y in range(250, 760, 36)]
    for i in range(6):
        for v in (-1, 1): e.s(f([(v * 14, 330 + i * 46), (v * (130 + i * 5), 320 + i * 46), (v * (150 - i * 8), 380 + i * 46), (v * 56, 400 + i * 44)]), 21 * s, c if v < 0 else d, True, False)
    for v in (-1, 1): e.s(f([(0, 282), (v * 90, 270), (v * 196, 296)]), 24 * s, c, True, False); knochen(e, f([(v * 206, 306)])[0], f([(v * 330, 470)])[0], 40 * s, c); knochen(e, f([(v * 336, 480)])[0], f([(v * 410, 290)])[0], 34 * s, c); h = f([(v * 424, 200)])[0]; knochenhand(e, form(h[0], h[1], s * .62, v > 0, v * .15), nur=False)
    e.f(f([(-120, 760), (-60, 724), (0, 748), (60, 724), (120, 760), (90, 830), (0, 850), (-90, 830)]), c)
    schaedel(e, form(*f([(0, 0)])[0], s), 1, .9, False, licht=c); brille(e, form(*f([(0, 0)])[0], s), 1.45)


def s17():  # der Blitz: Röntgenbild
    L = [grund((150, 134, 236), (44, 32, 104), 59, .5)]; L.append(E(.1, True).schein(540, 480, 900, (220, 214, 255), .8)); h = E(.8); f = form(540, 390, 1.0); haarkranz(h, f, True); q = np.array(h.im); q[..., :3] = (20, 14, 44); h.im = Image.fromarray(q); h.d = ImageDraw.Draw(h.im); h.f(f([(-70, 160), (-210, 250), (-370, 470), (-470, 250), (-380, 220), (-320, 380), (-220, 600), (-240, 1500), (240, 1500), (220, 600), (320, 380), (380, 220), (470, 250), (370, 470), (210, 250), (70, 160)]), (20, 14, 44)); h.f(f(sp([(0, -210), (110, -190), (170, -60), (130, 130), (60, 236)])), (20, 14, 44))
    w = lambda t: (12 * math.sin(t * 61), 9 * math.sin(t * 83), 1, 0, 1); h.weg = w; L.append(h); e = E(.9, weg=w); gerippe(e, f); L.append(e); blitz(L, (40, 40), (120, 640), 24, 61, 1.2, 4, schein=.3); blitz(L, (1050, 30), (960, 640), 24, 63, 1.2, 4, schein=.3); return L


def s18():  # ein Knall wie aus einer Pistole
    L = [grund((158, 82, 40), (34, 14, 20), 67, .5)]; R_ = np.random.default_rng(5); m = E(.9, mitte=(250, 500), weg=lambda t: (0, 0, .3 + .9 * weich(t * 7), 0, max(0, 1 - max(0, t - .5) * .7))); a = np.linspace(0, 6.283, 25)[:-1]; [m.f([(250 + r * (1 if i % 2 else .5) * R_.uniform(.8, 1.2) * math.cos(q), 500 + r * (1 if i % 2 else .5) * R_.uniform(.8, 1.2) * math.sin(q)) for i, q in enumerate(a)], c, False) for r, c in ((300, (240, 110, 40)), (210, (255, 196, 90)), (110, (255, 250, 226)))]; L += [E(.8, True).schein(250, 500, 800, (255, 180, 90), .6), m]
    e = E(1.1, mitte=(900, 700), weg=lambda t: (46 * max(0, 1 - t * 3), 0, 1, .16 * max(0, 1 - t * 2.4), 1)); g = e.f([(560, 520), (860, 500), (960, 560), (1010, 760), (960, 900), (860, 880), (850, 700), (780, 610), (560, 580)], (128, 72, 40)); e.in_(g, [(560, 570), (800, 580), (900, 700), (900, 900), (1060, 900), (1060, 640), (900, 560)], (62, 32, 24)); e.f([(380, 462), (840, 456), (840, 520), (380, 516)], STAHL, False); e.f([(380, 494), (840, 494), (840, 522), (380, 518)], STAHL2, False); e.f([(370, 452), (400, 452), (400, 526), (370, 526)], MESS, False); e.s([(700, 610), (720, 690), (800, 690), (812, 620)], 17, MESS, True, False); e.s([(752, 610), (744, 660)], 15, STAHL, True, False); e.f([(790, 500), (800, 420), (850, 390), (858, 420), (836, 446), (850, 510)], STAHL2, False); e.f([(700, 470), (770, 462), (776, 500), (700, 504)], MESS, False); L.append(e)
    h = E(1.2, mitte=(900, 700), weg=e.weg); p = h.f([(830, 640), (900, 600), (1010, 640), (1060, 760), (1160, 1000), (960, 1080), (850, 900)], HAUTB); h.in_(p, [(980, 600), (960, 1100), (1200, 1100), (1200, 600)], HAUTB2); [finger(h, [(1000, y + 10), (900, y), (836, y + 16)], 48) for y in (700, 762, 822)]; L.append(h); return L


def s19():  # alle sehen es, alle hören es
    L = [sturm_(1.4, 71)]; L.append(E(.1, True, flacker=.3).schein(540, 300, 1000, (200, 190, 255), .6))
    for x, y, s, a, c, se in ((540, 470, .84, "dreispitz", GRUEN, 1), (220, 660, .98, "peruecke", (72, 58, 96), -1), (860, 660, .98, "haube", (150, 60, 60), 1)): e = E(.8 + .1 * (y > 600), mitte=(x, 1000), weg=lambda t, x=x: (5 * math.sin(t * 37 + x), 0, 1, (.10 if x > 540 else -.10 if x < 540 else 0) * weich(t * 5), 1)); gast(e, form(x, y, s), a, c, se, "offen", "auf", 0); L.append(e)
    return L


def s20():  # nur Franklin nicht
    L = [wand(.75, 73)]; panel(L, 980, .7); e = E(.95, mitte=(540, 1100), weg=lambda t: (0, 0, 1, .10 * math.sin(t * 1.5), 1)); franklin(e, form(540, 540, 1.14), 1, "spirale", "schmal", 0, True); L.append(e)
    for i in range(5):
        a = E(1.2, mitte=(540, 230), weg=lambda t, i=i: (330 * math.cos(t * 2.2 + i * 1.257), 60 * math.sin(t * 2.2 + i * 1.257), 1, t * 2, 1)); a.f([(540 + (46 if k % 2 == 0 else 19) * math.cos(k * .6283 - 1.57), 230 + (46 if k % 2 == 0 else 19) * math.sin(k * .6283 - 1.57)) for k in range(10)], MESS, False); L.append(a)
    r = E(1.1, weg=lambda t: (0, -70 * ((t * .5) % 1), 1, 0, .6 * (1 - (t * .5) % 1)), unschaerfe=6); [r.s([(x, 330), (x - 24, 270), (x + 20, 210), (x, 140)], 26, (190, 200, 200)) for x in (330, 740)]; L.append(r); return L


def s21():  # er schreibt
    L = [warm(.8, 79)]; li = E(1.0, True, flacker=.2); k = E(1.0); kerze(k, li, 180, 620, 330, 46, .7, 620); L += [li, k]; e = E(.9); franklin(e, form(580, 420, 1.0), 1, "eng", "schmal", -8); L.append(e); t = E(1.05); tisch(t, 960, (122, 70, 44)); L.append(t); b = E(1.1); blatt(b, form(500, 920, 1.0, dreh=-.05), 290, 160, 4, None, 1, 5); L.append(b); h = E(1.2, mitte=(600, 900), weg=lambda t: (40 * math.sin(t * 2.4), 6 * math.sin(t * 17), 1, 0, 1)); kiel(h, 560, 930, .95, .1); schreibhand(h, 640, 880, .85); L.append(h); return L


def koerper(L, durch):
    """Ganzer Mann von vorn, der Schlag läuft hindurch"""
    e = E(.9, weg=lambda t: (7 * math.sin(t * 53), 0, 1, 0, 1)); k = form(540, 260, .56); s = k.s
    for v in (-1, 1): c = KUPFER if v < 0 else mal(KUPFER, .4); e.s([(540 + v * 90, 420), (540 + v * 200, 520), (540 + v * 310, 430)], 72, c, True, False); offen(e, form(540 + v * 330, 380, .34, v > 0, v * .5), aermel=c); e.s([(540 + v * 50, 660), (540 + v * 66, 790)], 62, (62, 104, 96) if v < 0 else (28, 52, 52), False, False); e.s([(540 + v * 66, 780), (540 + v * 76, 960)], 48, (240, 236, 226) if v < 0 else (150, 148, 148), False, False); e.f([(540 + v * 50, 950), (540 + v * 104, 950), (540 + v * 160, 990), (540 + v * 156, 1010), (540 + v * 48, 1010)], SCHWARZ, False)
    q = e.f([(440, 390), (640, 390), (660, 520), (690, 720), (390, 720), (420, 520)], KUPFER, False); e.in_(q, [(570, 380), (590, 730), (720, 730), (720, 380)], mal(KUPFER, .4), False); e.f([(505, 390), (575, 390), (590, 700), (490, 700)], (62, 104, 96), False); franklin(e, k, 1, "offen", "auf", 0, True, koerper=False); e.f([(500, 380), (580, 380), (570, 440), (540, 460), (510, 440)], (244, 238, 224)); L.append(e)


def s22():  # Zitat 1: durch den ganzen Körper
    L = [sturm_(1.0, 83)]; L.append(E(.2, True, flacker=.3).schein(540, 420, 700, (150, 130, 255), .6)); e = E(.95, weg=lambda t: (8 * math.sin(t * 55), 0, 1, 0, 1)); franklin(e, form(540, 440, 1.0), 1, "offen", "auf", 0, True); L.append(e); blitz(L, (540, 0), (540, 160), 22, 85, 1.2, 1, .1, schein=0); blitz(L, (150, 760), (430, 640), 16, 87, 1.2, 2, schein=0); blitz(L, (930, 760), (650, 640), 16, 88, 1.2, 2, schein=0); return L


def s23():  # von Kopf bis Fuß: ganze Figur
    L = [sturm_(1.0, 91)]; L.append(E(.2, True, flacker=.3).schein(540, 460, 760, (150, 130, 255), .6)); M = []; koerper(M, True); e = M[0]; e.im = e.im.transform(e.im.size, Image.AFFINE, (1 / .74, 0, 1080 * (1 - 1 / .74), 0, 1 / .74, -20), Image.BICUBIC); e.d = ImageDraw.Draw(e.im); L.append(e); blitz(L, (560, -60), (540, 62), 16, 93, 1.2, 1, .12, schein=0); blitz(L, (540, 290), (520, 740), 14, 95, 1.2, 3, .1, schein=.4); return L


def s24():  # er zittert
    L = [wand(.8, 97)]; panel(L, 980, .8)
    for i, (dx, al) in enumerate(((-34, .35), (34, .35), (0, 1))): e = E(.95, mitte=(540, 900), weg=lambda t, dx=dx, al=al: ((dx or 12) * math.sin(t * 38 + dx), 5 * math.sin(t * 47), 1, .02 * math.sin(t * 41), al)); franklin(e, form(540, 500, 1.08), 1, "eng", "auf", 0, True); L.append(e)
    z = E(1.2, weg=lambda t: (14 * math.sin(t * 33), 0, 1, 0, 1)); [z.s([(540 + v * (400 + j * 50), 300 + 70 * i + (35 if j else 0)) if i % 2 == 0 else (540 + v * (430 + j * 50), 300 + 70 * i + (35 if j else 0)) for i in range(7)], 13, (240, 226, 190), False) for v in (-1, 1) for j in (0, 1)]; L.append(z); return L


def s25():  # die weiße Hand
    L = [grund((120, 58, 44), (28, 14, 20), 101, .45)]; L.append(E(.2, True).schein(730, 560, 560, (200, 210, 255), .55)); a = E(1.0); offen(a, form(300, 600, 1.15)); L.append(a); b = E(1.1, mitte=(760, 1100), weg=lambda t: (6 * math.sin(t * 31), 0, 1, .02 * math.sin(t * 27), 1)); offen(b, form(770, 600, 1.15, True), (244, 246, 250), (168, 178, 200)); L.append(b); return L


def s26():  # die wunde Brust
    L = [wand(.95, 103)]; panel(L); e = E(.9); franklin(e, form(540, 420, 1.05), 1, "zu", "auf", 0); L.append(e); L.append(E(1.0, True, weg=lambda t: (0, 0, 1, 0, .6 + .4 * math.sin(t * 7))).schein(540, 870, 330, (255, 60, 40), .8)); h = E(1.2, mitte=(700, 900), weg=lambda t: (0, 7 * math.sin(t * 7), 1, 0, 1)); a = h.f([(1100, 700), (760, 830), (740, 950), (1100, 1120)], KUPFER, False); h.in_(a, [(700, 930), (1100, 940), (1100, 1140), (700, 1140)], KUPFER2, False); h.s([(752, 820), (738, 960)], 46, (244, 238, 224), False, False); p = h.f([(740, 840), (620, 800), (520, 830), (500, 900), (560, 960), (740, 950)], HAUTB); h.in_(p, [(480, 910), (760, 900), (760, 980), (480, 980)], HAUTB2); [finger(h, [(600, y), (500, y + 4), (420 + abs(i - 1) * 16, y + 14)], 34) for i, y in enumerate((826, 866, 906, 942))]; L.append(h); return L


def s27():  # der verletzte Stolz: das gesprungene Bildnis
    L = [grund((112, 44, 44), (30, 12, 20), 107, .45)]; T_ = seit("und ein verletzter", "verletzter"); n = E(.9); n.f(kreis(540, 130, 16), MESS); L.append(n); w = lambda t: (0, 0, 1, .16 * weich((t - T_) * 4) + .03 * math.sin(max(0, t - T_) * 9) * max(0, 1 - (t - T_) * .6), 1); e = E(1.0, mitte=(540, 130), weg=w); e.s([(540, 130), (300, 270)], 8, MESS2, False, False); e.s([(540, 130), (780, 270)], 8, MESS2, False, False); r = [(210, 260), (870, 260), (870, 1060), (210, 1060)]; e.f(r, MESS, False); e.f([(262, 312), (818, 312), (818, 1008), (262, 1008)], (24, 58, 58), False); b = E(1.0); franklin(b, form(540, 610, .92), 1, "eng", "schmal"); a = np.array(b.im); a[:, :540] = 0; a[:, 1620:] = 0; a[:640] = 0; a[1996:] = 0; e.im.alpha_composite(Image.fromarray(a)); e.d = ImageDraw.Draw(e.im); e.s([(236, 286), (844, 286), (844, 1034), (236, 1034), (236, 286)], 12, MESS2, False, False); L.append(e)
    c = E(1.0, mitte=(540, 130), weg=lambda t: (*w(t)[:4], 1 if t > T_ else 0)); [c.s(q, k, x, False) for q in ([(620, 312), (560, 440), (630, 540), (520, 680), (580, 800), (500, 1008)], [(630, 540), (720, 600), (818, 590)], [(520, 680), (400, 700), (330, 800), (262, 810)], [(560, 440), (430, 420), (330, 312)]) for k, x in ((22, SCHWARZ), (8, (226, 240, 240)))]; L.append(c); return L


def s28():  # der Freund wird gewarnt
    L = [warm(.95, 109)]; e = E(.9); gast(e, form(540, 440, 1.08), "dreispitz", (64, 84, 120), 1, "offen", "auf", 0); L.append(e); b = E(1.15, mitte=(540, 900), weg=lambda t: (0, 40 * (1 - weich(t * 3)), 1, .015 * math.sin(t * 2), 1)); blatt(b, form(540, 920, 1.0), 300, 210, 3, "VORSICHT!", 1, 7, gr=96); [finger(b, [(540 + v * 350, y), (540 + v * 290, y - 6), (540 + v * 240, y)], 40) for v in (-1, 1) for y in (880, 936, 990)]; L.append(b); return L


def s29():  # kein Wort
    L = [wand(.8, 113)]; panel(L, 980, .7); e = E(.9); franklin(e, form(540, 500, 1.25), 1, "eng", "schmal", 10); L.append(e); h = E(1.2, mitte=(540, 1200), weg=lambda t: (0, 200 * (1 - weich(t * 3.2)), 1, 0, 1)); faust(h, form(560, 860, 1.0)); [h.s([(512, 830), (520, 720), (528, 600)], w, c, True, False) for w, c in ((62, SCHWARZ), (48, HAUTB))]; h.f(kreis(528, 600, 24), HAUTB); h.f(kreis(527, 594, 14, 17), (250, 214, 186)); L.append(h); return L


def s30():  # Zitat 2: der versiegelte Brief
    L = [grund((110, 42, 44), (24, 10, 18), 127, .5)]; L.append(E(.2, True, flacker=.12).schein(540, 460, 640, (255, 190, 110), .5)); e = E(1.0, mitte=(540, 480), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 1.6), 1)); e.f([(180, 240), (900, 230), (908, 740), (174, 746)], PAPIER, False); e.f([(180, 240), (540, 540), (174, 746)], PAPIER2, False); e.f([(900, 230), (540, 540), (908, 740)], mal(PAPIER2, .8), False); e.f([(180, 240), (900, 230), (540, 570)], mal(PAPIER, .94), False); e.s([(180, 240), (540, 570), (900, 230)], 9, mal(PAPIER2, .6), False, False); L.append(e)
    s = E(1.1, mitte=(540, 540), weg=lambda t: (0, 0, 2.2 - 1.2 * weich((t - .3) * 4), 0, weich((t - .3) * 6))); r = np.random.default_rng(4); s.f([(540 + 116 * r.uniform(.9, 1.12) * math.cos(a), 540 + 116 * r.uniform(.9, 1.12) * math.sin(a)) for a in np.linspace(0, 6.283, 17)[:-1]], ROT); s.f(kreis(548, 548, 86), ROT2); s.f(kreis(538, 538, 82), mal(ROT, .85)); s.text((540, 536), "F", schrift("GARABD.TTF", 130), (250, 150, 120)); L.append(s); return L


def s31():  # er schämt sich
    L = [wand(1.0, 131)]; e = E(.75, mitte=(860, 700), weg=lambda t: (0, 8 * math.sin(t * 9), 1, .03 * math.sin(t * 9), 1)); bruststueck(e, form(850, 370, .92)); putenkopf(e, form(850, 370, .92), "eng", -8, .8); L.append(e); f_ = E(1.0, mitte=(400, 1100), weg=lambda t: (0, 14 * weich(t * 1.5), 1, -.03 * weich(t * 1.2), 1)); franklin(f_, form(390, 500, 1.02), 1, "zu", "schmal"); L.append(f_)
    for v in (-1, 1): h = E(1.15, mitte=(390, 1000), weg=lambda t: (0, 150 * (1 - weich(t * 2.2)), 1, 0, 1)); offen(h, form(390 + v * 84, 610, .84, v > 0, v * -.10)); L.append(h)
    return L


def s32():  # jemand schreibt ihn ab
    L = [warm(.7, 137)]; t = E(.6); t.f([(-80, 120), (1160, 120), (1160, 1990), (-80, 1990)], (92, 52, 36), False); [t.s([(-80, y), (1160, y + 8)], 8, (50, 26, 22), False, False) for y in range(260, 1300, 180)]; L.append(t); li = E(.9, True, flacker=.2); li.schein(540, 160, 900, GLUT, .5); L.append(li); a = E(1.0); blatt(a, form(290, 560, 1.0, dreh=-.05), 220, 330, 8, None, 1, 11, PAPIER2); L.append(a); b = E(1.05); blatt(b, form(790, 600, 1.0, dreh=.04), 220, 330, 8, None, .62, 11); L.append(b)
    h = E(1.2, mitte=(800, 700), weg=lambda t: (60 * math.sin(t * 2.6), 7 * math.sin(t * 19), 1, 0, 1)); kiel(h, 760, 690, .9, .05); schreibhand(h, 836, 650, .85, (44, 48, 66)); L.append(h); return L


def s33():  # bis heute erhalten
    L = [grund((34, 74, 76), (10, 20, 26), 139, .4)]; e = E(.8); e.f([(250, 250), (830, 250), (830, 960), (250, 960)], (30, 22, 20), False); e.f([(274, 274), (806, 274), (806, 936), (274, 936)], MESS, False); e.f([(300, 300), (780, 300), (780, 910), (300, 910)], (70, 30, 34), False); blatt(e, form(540, 605, 1.0), 200, 270, 7, None, 1, 11, mal(PAPIER2, 1.15)); e.f([(420, 990), (660, 990), (660, 1062), (420, 1062)], MESS, False); e.text((540, 1024), "1750", schrift("GARABD.TTF", 54), TINTE); L.append(e); L.append(E(.9, True).strahl([(470, -40), (610, -40), (900, 1100), (180, 1100)], (255, 226, 170), .55)); g = E(1.0, weg=lambda t: (560 * weich(t * .7) - 200, 0, 1, 0, 1)); g.f([(330, 300), (380, 300), (300, 640), (250, 640)] if 0 else [(300, 910), (330, 910), (450, 300), (420, 300)], (255, 255, 255, 46), False); L.append(g); return L


def s34():  # der Almanach
    L = [wand(1.1, 149)]; panel(L); e = E(.85); franklin(e, form(540, 390, 1.0), 1, "offen", "lach"); L.append(e); b = E(1.15, mitte=(540, 900), weg=lambda t: (0, 90 * (1 - weich(t * 2.6)), 1, .012 * math.sin(t * 2), 1)); b.f([(262, 640), (818, 640), (826, 1120), (254, 1120)], (96, 40, 34), False); b.f([(282, 656), (798, 656), (806, 1106), (274, 1106)], PAPIER, False); b.text((540, 730), "ALMANACH", schrift("GARABD.TTF", 82), ROT2); b.s([(330, 784), (750, 784)], 7, TINTE, False, False); b.f([(420, 1090), (420, 930), (520, 850), (620, 930), (620, 1090)], TINTE, False); b.s([(610, 1090), (610, 800)], 9, KUPFER, False, False); b.f([(700, 800), (640, 850), (668, 856), (622, 906), (712, 846), (684, 842)], (214, 150, 40), False); [finger(b, [(540 + v * 330, y), (540 + v * 278, y - 6), (540 + v * 236, y)], 40) for v in (-1, 1) for y in (900, 956, 1010)]; L.append(b); return L


def s35():  # das Haus mit dem Blitzableiter
    L = [sturm_(1.2, 151)]; r = E(.3); rr = np.random.default_rng(8); [r.f(kreis(x, 150 + rr.uniform(-60, 60), 190, 100), (44, 36, 78)) for x in range(-40, 1160, 150)]; L.append(r); h = E(.9); h.f([(-80, 1040), (1160, 1020), (1160, 1990), (-80, 1990)], (26, 34, 40), False); p = h.f([(270, 1050), (270, 700), (790, 700), (790, 1050)], (150, 74, 48), False); h.in_(p, [(620, 680), (620, 1060), (820, 1060), (820, 680)], (74, 34, 34), False); [h.s([(280, y), (610, y)], 5, (106, 48, 36), False, False) for y in range(730, 1050, 34)]; h.f([(226, 712), (530, 480), (834, 712)], (62, 72, 92), False); h.f([(530, 480), (640, 712), (834, 712)], (30, 34, 50), False)
    for x in (330, 480, 670): h.f([(x, 770), (x + 84, 770), (x + 84, 880), (x, 880)], (255, 200, 100), False); h.s([(x + 42, 770), (x + 42, 880)], 9, (74, 34, 34), False, False); h.s([(x, 825), (x + 84, 825)], 9, (74, 34, 34), False, False)
    h.f([(484, 1050), (484, 920), (572, 920), (572, 1050)], (40, 90, 84), False); h.s([(530, 490), (530, 270)], 17, KUPFER, False, False); h.s([(530, 490), (834, 716), (846, 760), (846, 1060)], 13, KUPFER, False, False); L.append(h); L.append(E(.95, True, flacker=.1).schein(530, 830, 420, (255, 180, 90), .35)); blitz(L, (700, -20), (532, 262), 24, 153, 1.0, 4, .16, schein=.6)
    f_ = E(1.05, weg=lambda t: (0, 0, 1, 0, .5 + .5 * math.sin(t * 34))); [f_.s([(530, 280), (530, 490), (834, 716), (846, 760), (846, 1060)], w, c, False, False) for w, c in ((20, BLITZ2), (8, BLITZ))]; L.append(f_); return L


def s36():  # er weiß, wie sich einer anfühlt
    L = [wand(1.1, 157)]; panel(L); e = E(.8, mitte=(800, 900), weg=lambda t: (0, 5 * math.sin(t * 4), 1, .025 * math.sin(t * 2.2), 1)); bruststueck(e, form(830, 620, 1.05)); putenkopf(e, form(830, 620, 1.05), "offen", -10); L.append(e); f_ = E(1.0, mitte=(360, 1000), weg=lambda t: (0, 0, 1, .03 * math.sin(t * 1.4), 1)); g = form(360, 650, .92); franklin(f_, g, -1, "offen", "lach", 14, True); L.append(f_); blitz(L, (150, 420), (260, 330), 8, 161, 1.1, 1, .25, 1.0, 1.7, schein=0); blitz(L, (470, 330), (600, 420), 8, 163, 1.1, 1, .25, 2.2, 3.0, schein=0); return L


PLAN = [("s01", None, "funken", ""), ("s02", "Es trifft", "", "schlag"), ("s03", "Philadelphia Dezember", "schnee", "blende"), ("s04", "Benjamin Franklin ist", "staub", "tinte"), ("s05", "verrückt nach", "", "hart"), ("s06", "Er träumt", "gold", "blende"), ("s07", "bei dem sogar", "", "hart"), ("s08", "Und er schwört", "staub", "hart"), ("s09", "Mit Strom getötet", "", "schlag"), ("s09b", "ein Truthahn besonders", "gold", "hart"),
        ("s10", "Zwei Tage", "", "tinte"), ("s11", "Vor ihm", "", "hart"), ("s12", "Daneben wartet", "staub", "hart"), ("s13", "Die Gäste", "gold", "hart"), ("s14", "Franklin passt", "", "hart"), ("s15", "Eine Hand", "", "hart"), ("s17", "Ein Blitz", "", "schlag"), ("s18", "wie aus einer", "funken", "hart"), ("s19", "Alle sehen", "", "hart"), ("s20", "Nur Franklin", "staub", "tinte"),
        ("s21", "Später schreibt", "staub", "blende"), ("s22", "Ein Schlag", "", "schlag"), ("s23", "von Kopf", "", "hart"), ("s24", "Er zittert", "", "hart"), ("s25", "Seine Hand", "", "hart"), ("s26", "Zurück bleiben", "", "hart"), ("s27", "und ein verletzter", "staub", "hart"), ("s28", "Einen Freund", "gold", "tinte"), ("s29", "Aber sonst", "", "hart"), ("s30", "Mach es nicht", "staub", "hart"), ("s31", "Ich schäme", "", "hart"),
        ("s32", "Doch jemand", "gold", "tinte"), ("s33", "Die Abschrift", "staub", "hart"), ("s34", "Zwei Jahre", "staub", "blende"), ("s35", "wie man", "regen", "schlag"), ("s36", "Er weiß", "staub", "hart")]
ZITATE = [("Ein Schlag", "außen", "Benjamin Franklin", "Brief vom 25. Dezember 1750"), ("Mach es nicht", "Schnitzer", "Benjamin Franklin", "Brief vom 25. Dezember 1750")]
TITEL = ("s03", [("PHILADELPHIA", 226, "GARABD.TTF", 100, 12, False), ("DEZEMBER 1750", 318, "GARABD.TTF", 46, 9, True)]); SCHLUSS = [("Und dein größter Schnitzer?", 250, "GARAIT.TTF", 76, 0, False)]
ZEITEN = {}; STOESSE = [("Knall wie", 0, 0)]; ERSETZEN = {"siebzehnhundertfünfzig": "1750"}; STICH = (1.0, 1.0, 1.0)
