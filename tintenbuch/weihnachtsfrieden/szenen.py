"""Weihnachtsfrieden 1914: Nachtblau, Kerzengold und Morgenrot. Eigene Figuren: britische und deutsche Soldaten mit Mütze, Pickelhaube, Krätzchen; Gräben, Tannenbäume, Tauschgut."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nacht import *
weich = lambda u: min(1, max(0, u)) ** 2 * (3 - 2 * min(1, max(0, u)))
E = Ebene
KHAKI, KHAKI2 = (158, 124, 70), (92, 68, 38)
FELD, FELD2 = (104, 122, 108), (56, 68, 62)
HAUTB, HAUTB2 = (232, 186, 150), (156, 98, 76)
BRAUN, BLOND, ROTBLOND, GRAU = (52, 34, 26), (206, 158, 80), (176, 92, 40), (206, 200, 190)
PAPIER, PAPIER2, TINTE = (240, 226, 194), (176, 154, 116), (38, 30, 40)
KERZE, ROT, MESS = (255, 196, 96), (186, 44, 38), (222, 172, 76)
TANNE, TANNE2, TANNE3 = (52, 104, 70), (26, 58, 44), (12, 28, 26)
STAHL, STAHL2 = (196, 200, 210), (110, 114, 130)
FROST, ERDE, ERDE2 = (220, 206, 204), (74, 52, 46), (40, 28, 30)
mal = lambda c, k: tuple(int(min(255, v * k)) for v in c)
_n = lambda s: re.sub(r"[^a-zäöüß0-9 ]", "", s.lower())
_W = json.load(open(Path(__file__).resolve().parent / "worte.json", encoding="utf8")); _w = [_n(x[0]) for x in _W]
def wz(p, v=0): q = _n(p).split(); return _W[next(i for i in range(len(_w)) if _w[i:i + len(q)] == q) + v][1]
seit = lambda szene, p, v=0: wz(p, v) - wz(szene) + .10       # Sekunden ab Szenenbeginn bis zu einem Wort
nacht_ = lambda hell=1.0, seed=3: grund(mal((40, 58, 118), hell), mal((12, 14, 34), hell), seed, .5)
morgen = lambda hell=1.0, seed=5: grund(mal((120, 92, 128), hell), mal((255, 150, 78), hell), seed, .30)
stube = lambda seed=7: grund((104, 58, 34), (26, 15, 14), seed, .5)


# ── Bausteine ──
def sterne(L, seed=1, n=70, bis=800):
    e = E(.05); r = np.random.default_rng(seed)
    for _ in range(n): x, y, s = r.uniform(0, 1080), r.uniform(0, bis), r.uniform(1.6, 4.6); e.f([(x, y - s * 2), (x + s * .6, y - s * .6), (x + s * 2, y), (x + s * .6, y + s * .6), (x, y + s * 2), (x - s * .6, y + s * .6), (x - s * 2, y), (x - s * .6, y - s * .6)], (236, 228, 206), False)
    L.append(e)


def sonne(L, x, y, r=130): e = E(.1, leben=.4); e.f(kreis(x, y, r, n=40), (255, 206, 112)); L += [E(.1, True).schein(x, y, r * 5, (255, 170, 90), .6), e]


def boden(e, y, col=ERDE, kante=FROST, seed=2, welle=14, n=36):
    r = np.random.default_rng(seed); o = [(x, y + r.uniform(-welle, welle)) for x in range(-80, 1200, 80)]; e.f(o + [(1200, 1990), (-80, 1990)], col, False); e.s(o, 13, kante, False, False)
    for _ in range(n): x, yy = r.uniform(-20, 1080), y + 26 + r.uniform(0, 1) ** 1.4 * 480; l = r.uniform(24, 120); e.s([(x, yy), (x + l / 2, yy - 6), (x + l, yy)], 8, mal(kante, .6))


def saecke(e, y, reihen=3, x0=-60, x1=1140, col=(150, 126, 92), b=170, h=74, frost=True):
    """Brustwehr aus Sandsäcken, Oberkante y"""
    for j in range(reihen):
        x = x0 - (j % 2) * b / 2
        while x < x1:
            yy = y + j * (h - 6); c = mal(col, .95 - .16 * j + .08 * math.sin(x)); p = e.f([(x + 6, yy + 12), (x + b * .5, yy), (x + b - 6, yy + 12), (x + b, yy + h * .5), (x + b - 6, yy + h - 6), (x + b * .5, yy + h), (x + 6, yy + h - 6), (x, yy + h * .5)], c)
            e.in_(p, [(x - 9, yy + h * .58), (x + b + 9, yy + h * .5), (x + b + 9, yy + h + 9), (x - 9, yy + h + 9)], mal(c, .45), False); e.s([(x + b - 22, yy + 12), (x + b - 30, yy + h * .5), (x + b - 22, yy + h - 12)], 6, mal(c, .3))
            if frost and j == 0: e.s([(x + 14, yy + 9), (x + b * .5, yy), (x + b - 14, yy + 9)], 12, FROST)
            x += b
    e.f([(x0, y + reihen * (h - 6)), (x1, y + reihen * (h - 6)), (x1, 1990), (x0, 1990)], ERDE2, False)


def draht(e, y, n=5, h=130, col=(150, 140, 150), x0=-40, x1=1120):
    X = np.linspace(x0, x1, n)
    for x in X: e.s([(x - 46, y + 10), (x + 46, y - h)], 15, (66, 46, 40), False, False); e.s([(x + 46, y + 10), (x - 46, y - h)], 15, (92, 64, 50), False, False)
    for d, ph in ((.86, 0), (.45, 1.6)):
        q = [(x, y - h * d + 12 * math.sin(x * .021 + ph)) for x in np.arange(x0, x1, 12)]; e.s(q, 5, col, False, False)
        for i in range(2, len(q), 5): x, yy = q[i]; e.s([(x - 11, yy - 11), (x + 11, yy + 11)], 4.5, col, False, False); e.s([(x + 11, yy - 11), (x - 11, yy + 11)], 4.5, col, False, False)


def flamme(e, x, y, s=1.0):
    e.f([(x - 10 * s, y), (x - 13 * s, y - 20 * s), (x, y - 60 * s), (x + 13 * s, y - 20 * s), (x + 10 * s, y), (x, y + 6 * s)], (255, 166, 62)); e.f([(x - 5 * s, y - 3 * s), (x - 6 * s, y - 16 * s), (x, y - 38 * s), (x + 6 * s, y - 16 * s), (x + 5 * s, y - 3 * s)], (255, 242, 200))


def tanne(L, x, y, s=1.0, an=True, tiefe=.9, k=.5, voll=True):
    """Tannenbaum, Fuß bei (x, y), Höhe rund 560 s"""
    e = E(tiefe); f = form(x, y, s); e.f(f([(-20, 0), (20, 0), (18, -90), (-18, -90)]), HOLZ, False); e.f(f([(-70, -26), (70, -26), (84, 6), (-84, 6)]), (108, 74, 44), False)
    pl = []
    for j, (yy, w, h) in enumerate(((-60, 210, 210), (-190, 172, 190), (-310, 130, 170), (-420, 88, 150))):
        z = [(-w, yy), (-w * .72, yy - 18), (-w * .5, yy + 12), (-w * .22, yy - 10), (0, yy + 16), (w * .24, yy - 8), (w * .5, yy + 12), (w * .74, yy - 18), (w, yy), (w * .45, yy - h * .55), (0, yy - h), (-w * .45, yy - h * .55)]
        p = e.f(f(z), TANNE, False); e.in_(p, f([(w * .1, yy - h), (w * .3, yy - h * .4), (w * .16, yy + 30), (w * 2, yy + 30), (w * 2, yy - h)]), TANNE2, False); e.rillen(p, 1.2, 26 * s, 8 * s, TANNE3, 1, .4, j + 2); e.s(f([(-w, yy), (-w * .45, yy - h * .55), (0, yy - h)]), 7 * s, (110, 164, 104), False)
        if voll: pl += [(-w * .84, yy - 14), (w * .84, yy - 14)] + ([(0, yy - 2)] if j < 3 else [])
    pl.append((0, -572)) if voll else None
    for a, b in pl:
        X, Y = f([(a, b)])[0]; e.f([(X - 7 * s, Y), (X + 7 * s, Y), (X + 7 * s, Y - 34 * s), (X - 7 * s, Y - 34 * s)], (246, 234, 208), False)
        if an: flamme(e, X, Y - 36 * s, s * .85)
    if an: L.append(E(tiefe, True, flacker=.10).schein(x, y - 300 * s, 720 * s, KERZE, k))
    L.append(e); return pl


def note(e, x, y, s, col=KERZE): e.f(form(x, y, s, dreh=-.35)(kreis(0, 0, 24, 17)), col); e.s([(x + 21 * s, y - 6 * s), (x + 21 * s, y - 100 * s)], 7 * s, col, False, False); e.f([(x + 19 * s, y - 102 * s), (x + 60 * s, y - 66 * s), (x + 52 * s, y - 36 * s), (x + 46 * s, y - 62 * s), (x + 19 * s, y - 74 * s)], col)
def noten(L, pts, v=60, col=KERZE):
    for i, (x, y, s) in enumerate(pts): e = E(1.3, mitte=(x, y), weg=lambda t, i=i: (24 * math.sin(t * 1.6 + i), -v * t, 1, .12 * math.sin(t * 2 + i), min(1, t * 2 + .3))); note(e, x, y, s, col); L.append(e)


def rauch_(L, x, y, s=1.0, col=(214, 206, 214), n=6, tiefe=1.1, al=.62):
    for i in range(n):
        def weg(t, i=i): u = ((t * .34 + i / n) % 1); return (46 * s * math.sin(u * 7 + i) * u, -330 * s * u, .35 + 1.5 * u, u, al * math.sin(math.pi * min(1, u * 1.02)) ** 1.0)
        e = E(tiefe, mitte=(x, y), weg=weg, unschaerfe=7); e.f(kreis(x, y, 44 * s, 32 * s), col); L.append(e)


# ── Figuren ──
def kopf(e, f, seite=1, haut=HAUTB, haut2=HAUTB2, br=1.0, augen="offen", mund="ernst", braue=BRAUN, alt=False, blickx=0):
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



def haar_v(e, f, col=BRAUN, lang=0):
    """Haar hinter dem Gesicht; lang: hängt bis zu den Schultern"""
    if lang: h = e.f(f(sp([(0, -230), (90, -222), (150, -150), (164, -20), (170, 110), (184, 210 + lang), (140, 236 + lang), (116, 196 + lang), (90, 230 + lang), (60, 150)])), col); e.rillen(h, 1.57, 24 * f.s, 9 * f.s, mal(col, .45), 1, .3, 4); return
    e.f(f(sp([(0, -186), (90, -176), (128, -110), (130, -30), (118, 30), (100, 10)])), col)


def bart_(e, f, col=BRAUN, art="schnauz"):
    if art == "schnauz": p = e.f(f(sp([(0, 90), (30, 82), (62, 96), (88, 124), (52, 126), (20, 116), (0, 112)])), col); e.rillen(p, 1.4, 11 * f.s, 4 * f.s, mal(col, .4), 1, .3)
    if art == "kaiser": e.f(f(sp([(0, 92), (34, 84), (68, 96), (104, 74), (120, 36), (128, 72), (108, 112), (60, 126), (20, 116), (0, 112)])), col)
    if art == "voll": e.f(f([(-116, 20), (-96, 70), (-56, 88), (0, 82), (56, 88), (96, 70), (116, 20), (112, 110), (76, 176), (0, 234), (-76, 176), (-112, 110)]), col); e.f(f([(-38, 118), (0, 110), (38, 118), (0, 134)]), (120, 50, 46))


def muetze(e, f, seite=1, col=KHAKI):
    """Britische Schirmmütze von vorn"""
    p = e.f(f([(-126, -108), (-134, -160), (-196, -196), (-178, -246), (-80, -276), (0, -280), (80, -276), (178, -246), (196, -196), (134, -160), (126, -108), (0, -92)]), col); e.in_(p, f([(seite * 40, -300), (seite * 60, -180), (seite * 40, -70), (seite * 300, -70), (seite * 300, -300)]), mal(col, .55)); e.rillen(p, .1, 19 * f.s, 6 * f.s, mal(col, .3), 1, .5)
    e.s(f([(-134, -158), (0, -146), (134, -158)]), 8 * f.s, mal(col, .35)); b = e.f(f([(-128, -112), (0, -96), (128, -112), (124, -84), (70, -66), (0, -60), (-70, -66), (-124, -84)]), (44, 30, 24)); e.s(f([(-116, -84), (0, -66), (116, -84)]), 7 * f.s, (138, 104, 70)); e.f(f(kreis(0, -170, 26, 30)), MESS); e.f(f(kreis(4, -166, 14, 17)), mal(MESS, .55))


def pickel(e, f, seite=1, col=(46, 44, 54)):
    """Pickelhaube von vorn"""
    e.f(f([(-13, -270), (-7, -330), (0, -404), (7, -330), (13, -270)]), MESS, False); e.f(f(kreis(0, -276, 44, 16)), MESS)
    p = e.f(f([(-136, -108), (-138, -160), (-112, -232), (-56, -270), (0, -278), (56, -270), (112, -232), (138, -160), (136, -108), (0, -90)]), col); e.in_(p, f([(-108, -130), (-104, -200), (-60, -246), (-76, -190), (-78, -120)]), (128, 128, 150)); e.in_(p, f([(seite * 70, -300), (seite * 90, -80), (seite * 300, -80), (seite * 300, -300)]), SCHWARZ)
    e.f(f(sp([(0, -222), (16, -214), (24, -190), (66, -214), (84, -176), (60, -160), (30, -140), (18, -118), (0, -108)])), MESS); e.s(f([(0, -206), (0, -128)]), 9 * f.s, mal(MESS, .45)); e.f(f([(-142, -112), (0, -94), (142, -112), (140, -84), (76, -66), (0, -60), (-76, -66), (-140, -84)]), SCHWARZ); e.s(f([(-138, -88), (-70, -68), (0, -62), (70, -68), (138, -88)]), 9 * f.s, MESS)


def kraetz(e, f, seite=1):
    """Schirmlose deutsche Feldmütze mit rotem Band"""
    p = e.f(f([(-126, -92), (-140, -170), (-110, -224), (0, -240), (110, -224), (140, -170), (126, -92), (0, -78)]), FELD); e.in_(p, f([(-160, -146), (0, -134), (160, -146), (160, -60), (-160, -60)]), ROT, False); e.in_(p, f([(seite * 50, -260), (seite * 66, -60), (seite * 300, -60), (seite * 300, -260)]), mal(FELD, .4) if 0 else (40, 24, 28)); e.rillen(p, .1, 20 * f.s, 6 * f.s, (40, 30, 34), 1, .55)
    for y, c in ((-196, (230, 226, 216)), (-116, (230, 226, 216))): e.f(f(kreis(0, y, 17)), SCHWARZ); e.f(f(kreis(0, y, 11)), c); e.f(f(kreis(0, y, 5)), SCHWARZ)


HUTV = {"muetze": muetze, "pickel": pickel, "kraetz": kraetz}
def brust(e, f, farbe=KHAKI, seite=1, lang=1300, schal=None):
    p = e.f(f([(-70, 150), (-110, 210), (-270, 270), (-360, 420), (-400, lang), (400, lang), (360, 420), (270, 270), (110, 210), (70, 150)]), farbe); e.in_(p, f([(seite * 50, 100), (seite * 90, 420), (seite * 60, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .55)); e.in_(p, f([(seite * 210, 100), (seite * 220, 480), (seite * 190, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .2))
    e.rillen(p, .2, 30 * f.s, 9 * f.s, mal(farbe, .25), 1 if seite > 0 else 0, .55); e.s(f([(0, 250), (0, lang)]), 7 * f.s, mal(farbe, .3), False, False)
    for v in (-1, 1): e.f(f([(v * 6, 262), (v * 40, 176), (v * 104, 200), (v * 118, 262)]), mal(farbe, 1.15 if v != seite else .62), False); e.s(f([(v * 120, 440), (v * 190, 446), (v * 260, 440)]), 10 * f.s, mal(farbe, .3)); e.s(f([(v * 120, 440), (v * 122, 560), (v * 258, 560), (v * 260, 440)]), 6 * f.s, mal(farbe, .3), False, False)
    for y in range(330, lang, 130): e.f(f(kreis(16, y, 17)), mal(MESS, .5)); e.f(f(kreis(13, y - 3, 12)), MESS)
    if schal: e.f(f([(-108, 150), (0, 204), (108, 150), (134, 214), (0, 280), (-134, 214)]), schal); [e.s(f([(x, 180 + 34 * (1 - abs(x) / 110)), (x + 8, 250 - abs(x) * .3)]), 7 * f.s, mal(schal, .4)) for x in range(-90, 100, 30)]


def mensch(e, f, hut="muetze", farbe=None, seite=1, augen="offen", mund="ernst", bart=None, haar=BRAUN, lang=0, blickx=0, koerper=True, schal=None, haut=HAUTB, br=1.0):
    farbe = farbe or (KHAKI if hut == "muetze" else FELD)
    if lang: haar_v(e, f, haar, lang)
    if koerper: e.f(f([(-60, 120), (60, 120), (78, 240), (-78, 240)]), HAUTB2, False); brust(e, f, farbe, seite, schal=schal)
    if not lang: haar_v(e, f, haar)
    for v in (-1, 1): e.f(f(kreis(v * 122 * br, 0, 18, 34)), haut if v != seite else HAUTB2)
    kopf(e, f, seite, haut=haut, br=br, augen=augen, mund=mund, braue=mal(haar, .8), blickx=blickx)
    if bart: bart_(e, f, mal(haar, .9), bart)
    if hut: HUTV[hut](e, f, seite)
    elif not lang: h = e.f(f([(-126, 0), (-140, -90), (-110, -186), (0, -216), (110, -186), (140, -90), (126, 0), (108, -84), (40, -126), (-40, -118), (-108, -84)]), haar); e.rillen(h, 1.0, 20 * f.s, 7 * f.s, mal(haar, .4), 1, .4)


def soldat(e, f, hut="muetze", b=1, kopf_=(0, -186), hals=(0, -136), arm1=((-38, -84), (-30, -24)), arm2=((38, -84), (34, -24)), bein1=((-18, 78), (-24, 160)), bein2=((18, 78), (24, 160)), licht=None, haar=BRAUN, lang=False, farbe=None, bart=False, schal=None, mund=False):
    """Ganze Figur im Profil, Hüfte bei (0, 0); Punkte sind für Blick nach rechts, b=-1 spiegelt"""
    s = f.s; farbe = farbe or (KHAKI if hut == "muetze" else FELD); d = mal(farbe, .5); m = lambda p: f([(x * b, y) for x, y in p]); hx, hy = hals; kx, ky = kopf_
    def glied(p, w, c): e.s(m(p), w * s, c, False, False); [e.f(m(kreis(q[0], q[1], w * .5, n=12)), c) for q in p]
    glied([(hx - 6, hy + 24), *arm1], 30, d); e.f(m(kreis(*arm1[1], 15, n=12)), HAUTB2)
    for g, c in ((bein1, mal(d, .75)), (bein2, mal(farbe, .75))): glied([(0, 6), *g], 36, c); x, y = g[1]; e.f(m([(x - 21, y - 34), (x + 17, y - 34), (x + 20, y - 6), (x + 44, y + 6), (x + 44, y + 20), (x - 21, y + 20)]), (38, 26, 24) if c != mal(d, .75) else (24, 17, 18), False)
    mx = (bein1[0][0] + bein2[0][0]) * .35; p = e.f(m([(hx - 16, hy - 4), (hx - 48, hy + 16), (-44, -50), (-46, 20), (mx - 52, 58), (mx + 52, 58), (46, 20), (44, -50), (hx + 48, hy + 16), (hx + 16, hy - 4)]), farbe); e.in_(p, m([(hx - 4, hy - 40), (-4, 0), (-8, 90), (-200, 90), (-200, hy - 40)]), d, False)
    e.s(m([(-45, -10), (0, -4), (45, -10)]), 13 * s, (54, 34, 26), False, False); e.f(m([(-4, -14), (18, -14), (18, 4), (-4, 4)]), MESS, False); e.s(m([(hx - 30, hy + 14), (40, -14)]), 8 * s, (70, 46, 34), False, False)
    e.f(m([(kx - 12, ky + 14), (kx + 14, ky + 14), (hx + 16, hy + 4), (hx - 16, hy + 4)]), HAUTB2, False)
    if lang: h = e.f(m([(kx + 12, ky - 40), (kx - 18, ky - 44), (kx - 42, ky - 16), (kx - 46, ky + 26), (kx - 50, ky + 56), (kx - 18, ky + 50), (kx - 6, ky + 10)]), haar)
    k = e.f(m(kreis(kx, ky, 29, 35)), HAUTB); e.in_(k, m(kreis(kx - 24, ky + 6, 26, 44)), HAUTB2); e.f(m([(kx + 24, ky - 8), (kx + 43, ky + 9), (kx + 24, ky + 12)]), HAUTB, False); e.f(m(kreis(kx + 15, ky - 6, 4.4, n=8)), SCHWARZ); e.f(m([(kx - 30, ky - 24), (kx - 4, ky - 26), (kx - 8, ky + 4), (kx - 22, ky + 18), (kx - 32, ky + 2)]), haar); e.f(m(kreis(kx - 4, ky + 4, 6, 9, 10)), HAUTB)
    if mund: e.f(m(kreis(kx + 21, ky + 20, 7, 8, 10)), (50, 10, 14))
    else: e.s(m([(kx + 10, ky + 19), (kx + 26, ky + 17)]), 5 * s, (110, 40, 36), False)
    if bart: e.f(m([(kx + 14, ky + 9), (kx + 34, ky + 12), (kx + 30, ky + 19), (kx + 12, ky + 17)]), haar)
    if hut == "muetze": e.f(m([(kx - 31, ky - 18), (kx - 44, ky - 46), (kx - 14, ky - 60), (kx + 38, ky - 56), (kx + 32, ky - 24)]), mal(KHAKI, 1.1)); e.f(m([(kx + 18, ky - 28), (kx + 54, ky - 16), (kx + 52, ky - 9), (kx + 18, ky - 16)]), (44, 30, 24), False); e.s(m([(kx - 32, ky - 22), (kx + 34, ky - 26)]), 8 * s, KHAKI2, False, False)
    elif hut == "pickel": e.f(m([(kx - 6, ky - 58), (kx, ky - 106), (kx + 6, ky - 58)]), MESS, False); e.f(m([(kx - 34, ky - 14), (kx - 34, ky - 42), (kx - 8, ky - 64), (kx + 22, ky - 56), (kx + 36, ky - 26)]), (42, 40, 50)); e.f(m([(kx - 46, ky - 6), (kx - 34, ky - 24), (kx + 34, ky - 32), (kx + 56, ky - 18), (kx + 54, ky - 12), (kx + 20, ky - 20), (kx - 26, ky - 12)]), SCHWARZ, False); e.f(m(kreis(kx + 22, ky - 42, 8, 11, 8)), MESS)
    elif hut == "kraetz": e.f(m([(kx - 33, ky - 20), (kx - 38, ky - 48), (kx, ky - 60), (kx + 34, ky - 52), (kx + 32, ky - 24)]), FELD); e.s(m([(kx - 34, ky - 25), (kx + 33, ky - 29)]), 13 * s, ROT, False, False)
    elif not lang: e.f(m([(kx + 22, ky - 22), (kx + 10, ky - 42), (kx - 18, ky - 42), (kx - 34, ky - 16), (kx - 20, ky - 10), (kx, ky - 22)]), haar)
    if schal: e.s(m([(hx - 24, hy + 2), (hx + 24, hy + 2)]), 20 * s, schal, False)
    glied([(hx + 4, hy + 26), *arm2], 30, mal(farbe, 1.12)); e.f(m(kreis(*arm2[1], 16, n=12)), HAUTB)
    if licht: e.s(m([(hx + 22, hy + 4), (hx + 46, hy + 18), (44, -50), (46, 20)]), 6 * s, licht)


def finger(e, pts, w, haut=HAUTB): e.s(pts, w + 10, SCHWARZ); e.s(pts, w, haut)
def faust(e, f, haut=HAUTB, aermel=KHAKI, v=1):
    """Greifende Hand, Handmitte (0, 0), Ärmel nach unten"""
    s = f.s; m = lambda p: f([(x * v, y) for x, y in p]); q = e.f(m([(-70, 90), (70, 90), (110, 420), (-110, 420)]), aermel, False); e.in_(q, m([(20, 60), (150, 60), (150, 440), (20, 440)]), mal(aermel, .5), False); e.s(m([(-74, 104), (74, 104)]), 22 * s, mal(aermel, .7), False, False)
    p = e.f(m([(-64, 92), (-78, 10), (-66, -60), (0, -78), (66, -56), (78, 14), (60, 92)]), haut); e.in_(p, m([(24, -100), (30, 100), (140, 100), (140, -100)]), HAUTB2)
    for i, y in enumerate((-46, -10, 26, 58)): e.f(m([(-82, y - 16), (8, y - 20), (22, y), (8, y + 18), (-82, y + 16), (-94, y)]), haut); e.s(m([(-80, y + 18), (-20, y + 21), (14, y + 16)]), 6 * s, SCHWARZ)
    e.s(m([(66, 40), (50, -20), (6, -70)]), 40 * s, SCHWARZ); e.s(m([(66, 40), (50, -20), (6, -70)]), 30 * s, haut)


def schere(L, x, y, s=1.0, dreh=0.0, tiefe=1.2, takt=9.0, hand=KHAKI, stop=99):
    """Schere, Gelenk bei (x, y), Klingen nach oben, darunter die Hand"""
    for v in (-1, 1):
        e = E(tiefe, mitte=(x, y), weg=lambda t, v=v: (0, 0, 1, v * (.10 + .12 * math.sin(min(t, stop) * takt)), 1)); f = form(x, y, s, dreh=dreh); e.f(f([(-10, 20), (12, 20), (16, -120), (4 * v, -270), (-8, -120)]), STAHL if v < 0 else STAHL2, False); e.s(f([(0, 10), (-v * 40, 110), (-v * 56, 150)]), 22 * s, STAHL2, True, False)
        e.s(f(kreis(-v * 62, 196, 44, 54) + [(-v * 62 + 44, 196)]), 20 * s, STAHL if v < 0 else STAHL2, True, False); L.append(e)
    e = E(tiefe); f = form(x, y, s, dreh=dreh); e.f(f(kreis(0, 0, 13)), SCHWARZ); e.f(f(kreis(0, 0, 8)), MESS)
    if hand: q = e.f(f([(-40, 330), (60, 330), (130, 700), (-90, 700)]), hand, False); e.in_(q, f([(30, 320), (90, 720), (160, 720), (120, 320)]), mal(hand, .5), False); p = e.f(f([(-60, 340), (-84, 260), (-40, 220), (40, 220), (86, 260), (70, 344)]), HAUTB); e.in_(p, f([(20, 200), (30, 360), (120, 360), (120, 200)]), HAUTB2); [finger(e, f([(vx * 60, 290), (vx * 84, 230), (vx * 62, 176)]), 26 * s) for vx in (-1, 1)]
    L.append(e)


def pfeife(e, f, rauch=True):
    """Tabakspfeife, Mundstück links oben (0, 0), Kopf rechts"""
    s = f.s; e.s(f([(0, 0), (150, 60), (260, 150)]), 26 * s, SCHWARZ, True, False); e.s(f([(0, 0), (150, 60), (260, 150)]), 16 * s, (70, 44, 34), True, False); p = e.f(f([(240, 30), (400, 30), (396, 160), (350, 226), (280, 220), (240, 160)]), (134, 72, 36)); e.in_(p, f([(330, 0), (330, 260), (460, 260), (460, 0)]), (66, 32, 20)); e.s(f([(256, 60), (258, 150), (290, 200)]), 10 * s, (206, 132, 76)); e.f(f(kreis(320, 34, 80, 22)), SCHWARZ); e.f(f(kreis(320, 34, 62, 14)), (226, 92, 34)); e.s(f([(212, 92), (236, 128)]), 34 * s, MESS, False, False)


def graeben(L, y, hell=1.0): e = E(.6); boden(e, y, mal(ERDE, hell), mal(FROST, hell)); L.append(e)
def baumstumpf(e, x, y, s=1.0, col=(30, 24, 36)): f = form(x, y, s); e.s(f([(0, 20), (-6, -200), (10, -420)]), 40 * s, col, True, False); e.s(f([(-2, -230), (-70, -330), (-90, -400)]), 18 * s, col); e.s(f([(4, -300), (70, -380), (76, -440)]), 15 * s, col); e.f(f([(-10, -400), (30, -410), (16, -470), (4, -430)]), col, False)
def revolver(e, x, y, s=1.0, v=1):
    """Revolver senkrecht, Mündung oben; (x, y) = Trommel, darunter die Faust"""
    f = form(x, y, s, v < 0); A, B = (74, 76, 92), (34, 34, 44); e.f(f([(-22, 30), (-20, -270), (20, -270), (24, 30)]), A, False); e.f(f([(4, 30), (4, -270), (20, -270), (24, 30)]), B, False); e.s(f([(-13, 0), (-12, -262)]), 6 * s, STAHL, False, False); e.f(f([(-32, -240), (-20, -262), (-20, -226)]), A, False); e.f(f(kreis(0, -270, 20, 7)), SCHWARZ)
    p = e.f(f([(-46, 0), (46, 0), (50, 20), (50, 100), (46, 120), (-46, 120), (-50, 100), (-50, 20)]), A, False); e.in_(p, f([(14, -10), (14, 130), (60, 130), (60, -10)]), B, False); [e.s(f([(q, 16), (q, 78)]), 11 * s, SCHWARZ) for q in (-28, 0, 28)]; e.f(f([(-34, 118), (40, 118), (46, 190), (-40, 190)]), B, False); e.s(f([(40, 110), (104, 124), (100, 196), (44, 200)]), 13 * s, B, True, False)


def einschlag(L, x, y, r, t0, tiefe=.5, col=(255, 176, 80)):
    e = E(tiefe, mitte=(x, y), weg=lambda t: (0, 0, .5 + .7 * weich((t - t0) * 5), 0, 0 if t < t0 else max(0, 1 - (t - t0) * 1.7))); q = np.linspace(0, 6.283, 19)[:-1]; R_ = np.random.default_rng(int(x)); e.f([(x + r * (1 if i % 2 else .45) * R_.uniform(.8, 1.15) * math.cos(a), y + r * (1 if i % 2 else .45) * R_.uniform(.8, 1.15) * math.sin(a)) for i, a in enumerate(q)], col, False); e.f(kreis(x, y, r * .34), (255, 244, 210)); g = E(tiefe, True, mitte=(x, y), weg=lambda t: (0, 0, 1, 0, 0 if t < t0 else max(0, 1 - (t - t0) * 1.5))).schein(x, y, r * 4, col, .7); L += [g, e]


# ── Einstellungen ──
def s01():  # der Friseur im Niemandsland
    L = [morgen(1.0, 5)]; sonne(L, 210, 330, 120); d = E(.4); boden(d, 900); draht(d, 910, 5, 120); L.append(d)
    h = E(.8); mensch(h, form(660, 420, .92), "muetze", seite=1, augen="eng", mund="ernst", bart="schnauz", blickx=-10); L.append(h)
    v = E(1.05); f = form(430, 830, 1.12); mensch(v, f, None, FELD, seite=1, augen="offen", mund="schmal", bart="schnauz", haar=BLOND, lang=14, blickx=9); p = v.f(f([(-134, 20), (-150, -90), (-116, -196), (0, -232), (116, -196), (150, -90), (134, 20), (112, -70), (50, -118), (-30, -104), (-108, -70)]), BLOND); v.rillen(p, 1.2, 22, 8, mal(BLOND, .45), 1, .35); L.append(v)
    schere(L, 716, 770, .95, -.62, 1.25)
    for i in range(6): e = E(1.3, mitte=(620, 760), weg=lambda t, i=i: (-20 + 26 * i + 10 * math.sin(3 * t + i), 420 * ((t * .55 + i / 6) % 1), 1, 2 * t + i, 1)); e.s([(600, 750), (622, 768), (650, 758)], 13, BLOND); L.append(e)
    return L


def s02():  # Titel: die Gräben in der Heiligen Nacht
    L = [nacht_(1.25, 8)]; sterne(L, 4, 90, 760); m = E(.1); m.f(kreis(800, 540, 92, n=40), (236, 228, 200)); L += [E(.1, True).schein(800, 540, 430, (150, 160, 220), .5), m]
    h = E(.4); boden(h, 860, (34, 34, 60), (120, 124, 160), 5, 26, 0); baumstumpf(h, 240, 880, .8); baumstumpf(h, 900, 880, .55); L.append(h); e = E(.8); boden(e, 990, (30, 26, 44), (150, 150, 184), 7); draht(e, 1010, 6, 140, (140, 142, 170)); L.append(e); return L


def s03():  # Feinde gegenüber, Mündungsfeuer
    L = [nacht_(1.1, 12)]; e = E(.9)
    for hut, x, b in (("pickel", 150, 1), ("muetze", 930, -1)):
        k = E(.9, mitte=(x, 700), weg=lambda t, b=b: (-b * 12 * max(0, math.sin(t * 7 + b)) ** 6, 0, 1, 0, 1)); soldat(k, form(x, 900, 1.7), hut, b, hals=(20, -126), kopf_=(36, -176), arm1=((64, -96), (120, -120)), arm2=((40, -76), (84, -112)), licht=(255, 180, 90)); k.s([(x + b * 60, 716), (x + b * 330, 690)], 20, SCHWARZ, False, False); k.s([(x + b * 40, 722), (x + b * 180, 704)], 30, (90, 56, 36), False, False); L.append(k)
    for i in range(5): einschlag(L, 494 if i % 2 == 0 else 586, 690, 62, .1 + i * .62, .95)
    einschlag(L, 300, 420, 150, .5, .3, (240, 120, 60)); einschlag(L, 800, 340, 180, 1.5, .3, (240, 120, 60)); einschlag(L, 420, 300, 130, 2.5, .3, (240, 120, 60))
    for x0, x1 in ((-60, 420), (660, 1140)): saecke(e, 900, 3, x0, x1)
    e.f([(410, 1100), (670, 1100), (670, 1990), (410, 1990)], ERDE2, False); L.append(e); return L


def s04():  # Niemandsland
    L = [nacht_(1.5, 15), E(.1, True).schein(540, 760, 700, (120, 130, 210), .5)]; h = E(.3); boden(h, 760, (48, 46, 76), (150, 154, 190), 9, 20, 10); baumstumpf(h, 270, 790, 1.0, (18, 16, 30)); baumstumpf(h, 820, 780, .7, (18, 16, 30)); L.append(h)
    e = E(.7); boden(e, 870, (38, 34, 56), (150, 154, 190), 4, 12, 30)
    for x, y, r in ((300, 1000, 150), (760, 960, 130), (590, 1110, 170)): e.f(kreis(x, y, r, r * .34), (150, 154, 190)); e.f(kreis(x, y + 6, r * .93, r * .29), (10, 10, 20)); e.f(kreis(x + 8, y + 22, r * .62, r * .13), (62, 76, 130))
    L.append(e); v = E(1.3); draht(v, 1180, 4, 220, (160, 160, 186)); L.append(v); return L


def s05():  # britischer Posten staunt über die Lichter
    L = [nacht_(1.0, 18), E(.4, True, flacker=.12).schein(420, 640, 700, KERZE, .5)]; sterne(L, 7, 40, 500); e = E(1.0, weg=lambda t: (0, 60 * (1 - weich(t / .7)), 1, 0, 1)); mensch(e, form(560, 640, 1.5), "muetze", seite=1, augen="offen", mund="auf", haar=ROTBLOND, blickx=-9, schal=(120, 50, 44)); L.append(e)
    s = E(1.2); saecke(s, 900, 3, col=(170, 138, 92)); L.append(s)
    for i, (x, y) in enumerate(((110, 520), (210, 470), (930, 500), (980, 560), (150, 610))): k = E(.5); flamme(k, x, y, .8); L += [E(.5, True, flacker=.2).schein(x, y - 20, 120, KERZE, .7), k]
    return L


def s06():  # der Baum auf dem Graben
    L = [nacht_(1.0, 21)]; sterne(L, 9, 60, 700); d = E(.9); mensch(d, form(810, 660, .98), "pickel", seite=1, augen="offen", mund="ernst", bart="schnauz", blickx=-12); L.append(d); tanne(L, 400, 940, 1.18, True, 1.0, .6)
    s = E(1.15); saecke(s, 930, 3, col=(170, 138, 92))
    for x, w in ((120, 26), (690, 22), (960, 24)): kerze(s, None, x, 850, 86, w)
    L.append(s); L.append(E(1.15, True, flacker=.14).schein(690, 830, 260, KERZE, .4)); L.append(E(1.15, True, flacker=.14).schein(120, 830, 240, KERZE, .4)); return L


def s07():  # drei deutsche Sänger
    L = [nacht_(.9, 24), E(.3, True, flacker=.08).schein(540, 900, 900, KERZE, .55)]; sterne(L, 12, 40, 400)
    for i, (x, y, s, hut, haar, bart) in enumerate(((220, 610, .92, "kraetz", ROTBLOND, "voll"), (860, 620, .92, "kraetz", BRAUN, "schnauz"), (540, 700, 1.12, "pickel", BLOND, None))):
        e = E(.8 + .1 * i, mitte=(x, 900), weg=lambda t, i=i: (0, 5 * math.sin(t * 3 + i), 1, .03 * math.sin(t * 1.7 + i), 1)); f = form(x, y, s); mensch(e, f, hut, seite=1 if i else -1, augen="zu" if i == 2 else "offen", mund="auf", haar=haar, bart=bart)
        e.f(f(kreis(0, 128, 24, 28)), (50, 8, 14)); e.s(f(kreis(0, 128, 26, 30) + [(26, 128)]), 8 * s, (150, 50, 50), True, False); L.append(e)
    noten(L, ((130, 330, 1.0), (380, 300, .8), (700, 280, 1.0), (950, 330, .8))); return L


def s08():  # die Briten singen zurück
    L = [nacht_(1.35, 27)]; sterne(L, 15, 110, 760); st = E(.1); st.f([(540 + (90 if i % 2 == 0 else 26) * math.cos(i * math.pi / 4 - math.pi / 2), 300 + (120 if i % 2 == 0 else 28) * math.sin(i * math.pi / 4 - math.pi / 2)) for i in range(8)], (255, 236, 180), False); L += [E(.1, True, flacker=.1).schein(540, 300, 420, (255, 214, 140), .6), st]
    for i, x in enumerate((130, 390, 660, 930)): e = E(.8, mitte=(x, 950), weg=lambda t, i=i: (0, 6 * math.sin(t * 3 + i * 1.3), 1, .035 * math.sin(t * 1.8 + i), 1)); soldat(e, form(x, 950, 1.75), "muetze", 1 if i < 2 else -1, kopf_=(4, -190), arm1=((-44, -80), (-20, -20)), arm2=((46, -80), (70, -120)), licht=KERZE, haar=(BRAUN, BLOND, ROTBLOND, BRAUN)[i], mund=True, schal=(None, ROT, None, (70, 90, 120))[i]); L.append(e)
    s = E(1.1); saecke(s, 930, 3, col=(160, 130, 90)); L.append(s); noten(L, ((180, 560, .8), (480, 520, 1.0), (800, 540, .9)), 70, (236, 230, 214)); return L


def s09():  # der Erste klettert hinaus
    L = [morgen(1.0, 31)]; sonne(L, 760, 620, 150); h = E(.3); boden(h, 850, (122, 82, 82), (240, 206, 196), 5, 10, 8); draht(h, 860, 6, 80, (96, 70, 76)); L.append(h)
    e = E(.9, mitte=(520, 900), weg=lambda t: (70 * weich(t / 2.2), 190 * (1 - weich(t / 1.8)), 1, .03 * math.sin(t * 4) * (t < 2), 1)); soldat(e, form(500, 780, 1.75), "kraetz", 1, arm1=((-70, -150), (-92, -232)), arm2=((70, -150), (96, -232)), bein1=((-30, 76), (-60, 150)), bein2=((40, 60), (44, 144)), haar=ROTBLOND, licht=(255, 206, 150)); L.append(e)
    s = E(1.1); saecke(s, 1010, 3)
    for x, n in ((140, 0), (230, 1)): s.s([(x, 1060), (x + 30, 620)], 24, (92, 56, 36), False, False); s.s([(x + 24, 700), (x + 34, 540)], 13, STAHL2, False, False)
    L.append(s); return L


def s10():  # der Händedruck
    L = [morgen(1.05, 34)]; sonne(L, 540, 520, 210); d = E(.4); boden(d, 960, (110, 74, 76), (240, 206, 196), 5); L.append(d); w = lambda t: (0, 22 * math.sin(t * 6.5) * max(0, 1 - t / 2.6), 1, 0, 1); e = E(1.1, mitte=(540, 700), weg=w)
    for v, c in ((-1, FELD), (1, KHAKI)):
        m = lambda p: [(540 + v * x, y) for x, y in p]; q = e.f(m([(230, 580), (330, 540), (700, 640), (700, 960), (310, 850), (220, 800)]), c); e.in_(q, m([(200, 740), (700, 830), (700, 990), (200, 900)]), mal(c, .45), False); e.rillen(q, .2 * v, 34, 10, mal(c, .3), 1, .5); e.s(m([(250, 572), (268, 700), (246, 816)]), 34, mal(c, .7), True, False); [e.f(m(kreis(330, y, 15)), MESS) for y in (640, 730)]
    p = e.f([(330, 600), (470, 590), (600, 640), (660, 720), (620, 800), (480, 800), (330, 790)], HAUTB); e.in_(p, [(320, 740), (660, 760), (660, 830), (320, 830)], HAUTB2, False)
    q = e.f([(770, 600), (640, 580), (540, 600), (450, 650), (440, 700), (520, 700), (560, 780), (660, 810), (770, 800)], mal(HAUTB, .86)); e.in_(q, [(600, 760), (790, 730), (790, 830), (600, 830)], HAUTB2, False)
    for i, y in enumerate((690, 728, 764, 796)): x = 470 + i * 26; e.s([(x + 130, y - 6), (x + 40, y + 2), (x - 20, y + 12)], 46, SCHWARZ, True); e.s([(x + 130, y - 6), (x + 40, y + 2), (x - 18, y + 11)], 35, mal(HAUTB, .92), True)
    finger(e, [(380, 640), (480, 590), (580, 600)], 48); e.s([(548, 588), (572, 594)], 14, (250, 220, 200)); L.append(e); return L


def s11():  # Knöpfe, Mützen, Tabak
    L = [stube(9)]; e = E(.4); [e.f([(-20, 240 + i * 190), (1100, 236 + i * 190), (1100, 424 + i * 190), (-20, 424 + i * 190)], mal((112, 72, 44), .85 + .1 * (i % 2)), False) for i in range(6)]; [e.s([(-20, 238 + i * 190), (1100, 236 + i * 190)], 9, SCHWARZ, False, False) for i in range(6)]; L += [e, E(.4, True, flacker=.06).schein(540, 600, 800, KERZE, .4)]
    def auf(t0, x, y): return E(1.0, mitte=(x, y), weg=lambda t: (0, 0, 1 + .5 * (1 - weich((t - t0) * 5)), 0, weich((t - t0 + .06) * 9)))
    a = auf(-1, 540, 330)
    for x, y, r in ((330, 330, 88), (540, 300, 100), (750, 335, 88)): a.f(kreis(x + 8, y + 12, r), SCHWARZ); a.f(kreis(x, y, r), mal(MESS, .5)); a.f(kreis(x - 4, y - 5, r * .9), MESS); a.f(kreis(x, y, r * .66), mal(MESS, .7)); a.f(kreis(x - 3, y - 3, r * .6), mal(MESS, 1.12)); a.text((x, y), "K" if x != 540 else "W", schrift("GARABD.TTF", r), mal(MESS, .35))
    b = auf(seit("Sie tauschen", "Mützen") - .45, 540, 660); muetze(b, form(320, 860, 1.05)); f = form(775, 850, 1.05); kraetz(b, f)
    c = auf(seit("Sie tauschen", "Tabak") - .85, 540, 960); c.f([(330, 880), (750, 880), (764, 1080), (316, 1080)], mal(MESS, .5), False); c.f([(342, 892), (738, 892), (750, 1066), (330, 1066)], MESS, False); c.text((540, 980), "TABAK", schrift("GARABD.TTF", 92), (92, 30, 22)); r = np.random.default_rng(3); [c.s([(x, y), (x + 18, y - 24), (x + 40, y - 8)], 11, (134, 76, 32) if i % 2 else (180, 112, 48)) for i, (x, y) in enumerate(zip(r.uniform(350, 700, 50), r.uniform(852, 890, 50)))]
    return L + [a, b, c]


def s12():  # Williamson schreibt
    L = [stube(11), E(.4, True, flacker=.12).schein(860, 720, 620, KERZE, .55)]; w = E(.3); [w.s([(x, 0), (x + 10, 1200)], 12, (30, 18, 16), False, False) for x in (90, 300, 780, 990)]; L.append(w); e = E(.9); f = form(500, 460, 1.18); mensch(e, f, "muetze", seite=-1, augen="offen", mund="ernst", haar=BRAUN, blickx=6); pfeife(e, form(*f([(30, 126)])[0], .62)); L.append(e); rauch_(L, 760, 610, .6)
    t = E(1.1); t.f([(-40, 1010), (1120, 1010), (1120, 1990), (-40, 1990)], (70, 42, 30), False); t.f(form(480, 1000, 1.0, dreh=-.05)([(-260, -120), (250, -120), (290, 170), (-300, 170)]), PAPIER, False); r = np.random.default_rng(5)
    for i in range(5):
        x = 230
        while x < 640 - (i == 4) * 260: l = r.uniform(30, 64); t.s([(x + q * l, 925 + i * 44 - .05 * (x - 480) + 9 * math.sin(q * l * .5 + x)) for q in np.linspace(0, 1, 9)], 7, TINTE, True, False); x += l + 16
    kerze(t, None, 910, 850, 170, 34); L.append(t); h = E(1.2, weg=lambda t: (26 * math.sin(t * 2.2), 5 * math.sin(t * 17), 1, 0, 1)); h.s([(520, 1080), (640, 900)], 17, MESS, False, False); h.f([(520, 1080), (522, 1056), (536, 1064)], SCHWARZ, False); faust(h, form(620, 1010, .85, dreh=-1.0)); L.append(h); return L


def s13():  # Zitat 1: die Pfeife
    L = [stube(13), E(.3, True, flacker=.14).schein(720, 480, 640, (255, 140, 60), .6)]; rauch_(L, 700, 380, 1.5, n=9); e = E(1.0, mitte=(500, 500), weg=lambda t: (0, 6 * math.sin(t * 1.4), 1, .015 * math.sin(t * 1.4), 1)); pfeife(e, form(120, 330, 1.85)); L.append(e); L.append(E(1.0, True, flacker=.35).schein(712, 390, 230, (255, 120, 40), .7)); return L


def s14():  # der lebendige Deutsche reicht Tabak
    L = [morgen(1.0, 38)]; sonne(L, 880, 300, 120); e = E(.9); f = form(500, 470, 1.18)
    mensch(e, f, "pickel", seite=1, augen="offen", mund="lach", haar=BLOND, bart=None); L.append(e); h = E(1.2, mitte=(760, 900), weg=lambda t: (0, 50 * (1 - weich(t / .8)), 1, .02 * math.sin(t * 2), 1)); q = h.f([(690, 560), (880, 550), (930, 640), (900, 760), (780, 790), (670, 750), (640, 640)], (134, 82, 42)); h.in_(q, [(800, 540), (820, 800), (960, 800), (960, 540)], (72, 40, 24)); h.s([(690, 580), (785, 604), (884, 572)], 14, MESS); r = np.random.default_rng(4); [h.s([(x, y), (x + 16, y - 26), (x + 36, y - 6)], 11, (196, 130, 60) if i % 2 else (150, 90, 40)) for i, (x, y) in enumerate(zip(r.uniform(700, 850, 26), r.uniform(545, 575, 26)))]
    faust(h, form(800, 800, 1.0, dreh=.1), aermel=FELD); L.append(h); return L


def s15():  # der Hobbyfriseur
    L = [morgen(.95, 41)]; sonne(L, 200, 300, 110); d = E(.4); boden(d, 940, (110, 74, 76), (240, 206, 196), 5); L.append(d); e = E(.9); mensch(e, form(540, 480, 1.22), "muetze", seite=1, augen="offen", mund="lach", haar=BRAUN); bart_(e, form(540, 474, 1.22), BRAUN); L.append(e)
    schere(L, 850, 700, .95, .14, 1.2, 11); k = E(1.2, mitte=(220, 800), weg=lambda t: (0, 6 * math.sin(t * 5), 1, 0, 1)); f = form(200, 760, 1.0, dreh=-.12); k.f(f([(-40, -230), (20, -230), (20, 60), (-40, 60)]), (120, 70, 40), False); [k.f(f([(18, y), (92, y + 2), (92, y + 8), (18, y + 11)]), (150, 92, 54), False) for y in range(-226, 50, 19)]; faust(k, f, v=-1); L.append(k); return L


def s16():  # ganze Szene: der Deutsche kniet
    L = [morgen(1.05, 44)]; sonne(L, 560, 420, 170); h = E(.3); boden(h, 860, (122, 82, 82), (240, 206, 196), 5, 10, 8); draht(h, 870, 7, 80, (96, 70, 76)); L.append(h); g = E(.6)
    for x, hut, b in ((90, "pickel", 1), (200, "muetze", 1), (930, "kraetz", -1), (1030, "muetze", -1)): soldat(g, form(x, 850, 1.05), hut, b, arm2=((40, -84), (12, -56)), arm1=((-34, -80), (0, -50)))
    L.append(g); e = E(1.0); boden(e, 1080, seed=8); soldat(e, form(440, 960, 1.65), None, -1, kopf_=(6, -178), bein1=((-30, 66), (-110, 80)), bein2=((60, 40), (56, 84)), arm1=((30, -76), (50, -10)), arm2=((40, -74), (62, -6)), haar=BLOND, lang=True); L.append(e)
    b = E(1.05, mitte=(700, 800), weg=lambda t: (5 * math.sin(t * 9), 0, 1, 0, 1)); soldat(b, form(715, 850, 1.65), "muetze", -1, hals=(14, -132), kopf_=(26, -182), arm1=((70, -120), (118, -70)), arm2=((66, -92), (122, -44)), bart=True, licht=(255, 206, 150))
    x, y = 514, 770; b.s([(x + 10, y), (x - 60, y - 34)], 10, STAHL, False, False); b.s([(x + 10, y - 26), (x - 62, y - 6)], 10, STAHL, False, False); L.append(b); return L


def s17():  # Hinterkopf, die Locken fallen
    L = [morgen(.9, 47)]; d = E(.4); boden(d, 960, (110, 74, 76), (240, 206, 196), 5); L.append(d); e = E(.9); f = form(470, 560, 1.35); brust(e, f, FELD, 1); e.f(f([(-80, 120), (80, 120), (90, 230), (-90, 230)]), HAUTB2, False)
    for v in (-1, 1): e.f(f(kreis(v * 146, 10, 24, 42)), HAUTB if v < 0 else HAUTB2)
    p = e.f(f([(0, -220), (100, -200), (150, -110), (152, 10), (140, 90), (60, 108), (30, 160), (10, 250), (-20, 236), (-50, 262), (-80, 236), (-112, 256), (-140, 200), (-156, 60), (-150, -110), (-100, -200)]), BLOND); e.in_(p, f([(60, -260), (90, 0), (60, 300), (300, 300), (300, -260)]), mal(BLOND, .6)); e.rillen(p, 1.57, 24, 9, mal(BLOND, .4), 1, .1, 3); q = e.f(f([(20, 92), (60, 70), (146, 60), (140, 100), (120, 140), (40, 150)]), mal(HAUTB, .8)); L.append(e)
    schere(L, 700, 860, .95, -.85, 1.2, 10)
    for i in range(9): k = E(1.25, mitte=(560, 760), weg=lambda t, i=i: (-60 + 34 * i + 14 * math.sin(3 * t + i), 460 * ((t * .6 + i / 9) % 1), 1, 2 * t + i, 1)); k.s([(520, 740), (560, 770), (606, 752)], 20, BLOND if i % 2 else mal(BLOND, .75)); L.append(k)
    return L


def s18():  # Bairnsfather zeichnet und staunt
    L = [morgen(1.0, 50)]; sonne(L, 220, 330, 120); e = E(.9); f = form(540, 470, 1.22); mensch(e, f, "muetze", seite=1, augen="offen", mund="lach", haar=BRAUN, blickx=-10, schal=(84, 96, 130)); bart_(e, form(540, 474, 1.22), BRAUN); L.append(e); k = E(1.15); g = form(390, 960, 1.0, dreh=-.08); k.f(g([(-250, -170), (230, -170), (230, 260), (-250, 260)]), (60, 38, 30), False); k.f(g([(-232, -154), (212, -154), (212, 250), (-232, 250)]), PAPIER, False)
    q = g([(-10, 30)])[0]; F_ = form(q[0], q[1], .62)      # die Skizze: Kniender und Friseur
    k.s(F_(kreis(-130, -130, 48) + [(-82, -130)]), 9, TINTE, True, False); k.s(F_([(-130, -80), (-140, 60), (-40, 70), (-40, 150)]), 9, TINTE, False, False); k.s(F_(kreis(90, -190, 46) + [(136, -190)]), 9, TINTE, True, False); k.s(F_([(30, -220), (90, -262), (150, -230)]), 14, TINTE); k.s(F_([(90, -142), (100, 40), (70, 150)]), 9, TINTE, False, False); k.s(F_([(100, 40), (140, 150)]), 9, TINTE, False, False); k.s(F_([(92, -90), (-30, -110), (-80, -130)]), 9, TINTE, False, False)
    L.append(k); h = E(1.2, weg=lambda t: (16 * math.sin(t * 5), 12 * math.sin(t * 3.7), 1, 0, 1)); h.s([(520, 1010), (650, 860)], 16, ROT, False, False); h.f([(520, 1010), (524, 990), (538, 998)], SCHWARZ, False); faust(h, form(640, 960, .85, dreh=-.9)); L.append(h); return L


def s19():  # Zitat 2: alle im Niemandsland, Mützen fliegen
    L = [morgen(1.15, 53)]; sonne(L, 540, 560, 230); h = E(.5); boden(h, 830, (110, 74, 76), (240, 206, 196), 5); L.append(h)
    for i, (x, hut, b) in enumerate(((90, "pickel", 1), (270, None, 1), (450, None, 1), (630, None, -1), (810, "muetze", -1), (980, None, -1))): e = E(.9, mitte=(x, 900), weg=lambda t, i=i: (0, -16 * abs(math.sin(t * 3.4 + i)), 1, 0, 1)); soldat(e, form(x, 760, 1.35), hut, b, farbe=FELD if i in (0, 2, 3) else KHAKI, arm1=((-50, -170), (-60, -240)) if hut is None else ((-40, -84), (-40, -30)), arm2=((56, -170), (70, -244)) if i % 2 or hut is None else ((70, -110), (120, -100)), haar=(BRAUN, BLOND, ROTBLOND, BRAUN, BRAUN, BLOND)[i], mund=True); L.append(e)
    for i, (x, hut) in enumerate(((300, "muetze"), (480, "kraetz"), (660, "pickel"), (900, "muetze"))): e = E(1.0, mitte=(x, 300), weg=lambda t, i=i: (20 * math.sin(t + i), 60 - 130 * abs(math.sin(t * 1.5 + i * .8)), 1, .5 * math.sin(t * 1.5 + i), 1)); HUTV[hut](e, form(x, 390, .5)); L.append(e)
    return L


def s20():  # der Baum im Morgenlicht, zwei Mützen daran
    L = [morgen(1.0, 56)]; sonne(L, 800, 420, 130); d = E(.4); boden(d, 830, (110, 74, 76), (240, 206, 196), 5); L.append(d); tanne(L, 540, 870, 1.2, True, .9, .35); e = E(1.0, mitte=(540, 500), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 2), 1)); muetze(e, form(300, 780, .62, dreh=-.16)); pickel(e, form(790, 790, .62, dreh=.16)); L.append(e); return L


def s21():  # hunderttausend
    L = [morgen(1.1, 59)]; sonne(L, 540, 330, 150)
    for j in range(7):
        e = E(.2 + .15 * j); k = .34 + .13 * j; y = 470 + j * 96 + j * j * 5; r = np.random.default_rng(j); n = int(17 - j * 1.6); boden(e, y + 60 * k, mal((130, 86, 84), 1 - .08 * j), (240, 206, 196), j + 2, 5, 4)
        for i in range(n): x = (i + .5 + r.uniform(-.2, .2)) * 1080 / n; soldat(e, form(x, y, k), ("muetze", "pickel", "kraetz")[int(r.integers(0, 3))], 1 if i % 2 else -1, arm2=((60, -110), (92, -110)) if r.random() < .5 else ((38, -84), (34, -24)), haar=(BRAUN, BLOND, ROTBLOND)[int(r.integers(0, 3))])
        L.append(e)
    return L


def s22():  # der leere Befehl
    L = [stube(17), E(.4, True).schein(540, 560, 800, KERZE, .4)]; e = E(1.0, mitte=(540, 620), weg=lambda t: (0, 0, 1, -.03 + .01 * math.sin(t * 2), 1)); p = e.f([(230, 190), (850, 200), (846, 1130), (224, 1120)], PAPIER, False); e.in_(p, [(700, 100), (730, 1200), (900, 1200), (900, 100)], PAPIER2, False); e.text((530, 320), "BEFEHL", schrift("GARABD.TTF", 124), ROT); e.s([(300, 400), (770, 402)], 9, TINTE, False, False); [e.s([(300, y), (770, y + 3)], 5, PAPIER2, False, False) for y in range(520, 1000, 90)]; e.s([(300, 1050), (560, 1052)], 6, TINTE, False, False); e.text((535, 700), "?", schrift("GARABD.TTF", 420), (120, 84, 58)); e.f(kreis(540, 210, 26), ROT); e.f(kreis(533, 203, 10), (240, 150, 140)); L.append(e); return L


def s23():  # der General verbietet
    L = [grund((120, 30, 30), (26, 8, 14), 19, .5)]; w = E(.3); w.f([(120, 160), (960, 160), (960, 900), (120, 900)], (150, 122, 82), False); w.s([(200, 700), (420, 480), (560, 560), (900, 260)], 14, ROT); w.s([(180, 520), (400, 330), (620, 420), (880, 200)], 14, (50, 60, 110)); w.s([(120, 160), (960, 160), (960, 900), (120, 900), (120, 160)], 24, HOLZ, False, False); L.append(w)
    e = E(.9); f = form(500, 500, 1.25); mensch(e, f, "muetze", seite=1, augen="eng", mund="auf", haar=GRAU, br=1.1, haut=(236, 164, 134)); bart_(e, form(500, 494, 1.4), GRAU, "schnauz"); e.f(f([(-128, -112), (0, -96), (128, -112), (134, -156), (0, -142), (-134, -156)]), ROT); e.f(f(kreis(0, -170, 26, 30)), MESS); [e.f(f([(v * 60, 200), (v * 108, 206), (v * 116, 262), (v * 76, 262)]), ROT, False) for v in (-1, 1)]; [e.f(f([(150 + i * 46, 400), (186 + i * 46, 400), (186 + i * 46, 430), (150 + i * 46, 430)]), (ROT, MESS, (60, 80, 140))[i], False) for i in range(3)]; L.append(e)
    h = E(1.25, mitte=(540, 960), weg=lambda t: (7 * math.sin(t * 13) * max(0, 1 - t), 40 * (1 - weich(t / .35)), 1, .015 * math.sin(t * 9), 1)); g = form(540, 960, 1.0, dreh=-.06); q = h.f(g([(-370, -110), (370, -110), (370, 110), (-370, 110)]), PAPIER, False); h.in_(q, g([(250, -130), (270, 130), (400, 130), (400, -130)]), PAPIER2, False); h.text((540, 960), "VERBOTEN", schrift("GARABD.TTF", 128), ROT, dreh=3.4)
    for v in (-1, 1):
        for k in range(4): x = v * 372; finger(h, g([(x + v * 34, -56 + k * 38), (x - v * 34, -58 + k * 38)]), 32, HAUTB if v < 0 else HAUTB2)
    L.append(h); return L


def s24(t0=1.0):  # die Kerze verlischt
    L = [nacht_(.75, 61)]; e = E(1.0); tanne(L, 540, 1330, 2.0, False, .9, 0, False); e.f([(480, 700), (600, 700), (606, 990), (474, 990)], (246, 234, 208), False); e.f([(556, 700), (600, 700), (606, 990), (562, 990)], (150, 130, 120), False); e.f([(480, 696), (470, 800), (496, 860), (506, 720)], (255, 246, 226)); e.s([(540, 700), (544, 640)], 9, SCHWARZ, False, False); e.f(kreis(540, 990, 110, 26), MESS); L.append(e)
    aus = lambda t: max(0, 1 - max(0, t - t0) * 5); g = E(1.0, True, mitte=(540, 560), weg=lambda t: (0, 0, 1, 0, aus(t))).schein(540, 560, 640, KERZE, .8); f = E(1.0, mitte=(540, 660), weg=lambda t: (0, 0, aus(t) * .98 + .02, .06 * math.sin(t * 13), aus(t))); flamme(f, 540, 660, 3.4); L += [g, f]
    for i in range(6): r = E(1.1, mitte=(540, 620), weg=lambda t, i=i: (30 * math.sin(3 * t + i), -190 * max(0, t - t0 - i * .16), .4 + max(0, t - t0 - i * .16) * 1.0, 0, 0 if t < t0 + i * .16 else max(0, .75 - .3 * (t - t0 - i * .16))), unschaerfe=6); r.f(kreis(540, 620, 40, 30), (190, 186, 206)); L.append(r)
    return L


def s25():  # drei Schüsse in die Luft
    L = [morgen(.85, 64)]; sonne(L, 170, 700, 110); T_ = seit("Am nächsten Morgen", "dreimal"); e = E(.95); f = form(440, 640, 1.16); mensch(e, f, "muetze", seite=-1, augen="offen", mund="ernst", haar=BRAUN, blickx=8); bart_(e, form(440, 636, 1.16), BRAUN); L.append(e)
    a = E(1.15, mitte=(840, 1000), weg=lambda t: (0, sum(26 * max(0, 1 - (t - T_ - i * .5) * 5) for i in range(3) if t >= T_ + i * .5), 1, 0, 1)); revolver(a, 806, 570, 1.0, -1); faust(a, form(826, 690, 1.0)); L.append(a)
    for i in range(3): einschlag(L, 806, 262, 130, T_ + i * .5, 1.15)
    s = E(1.3); saecke(s, 1090, 2); L.append(s); return L


def tuch(e, x0, y0, b, h, zeilen, col, dunkel, groesse, ph=0, tinte=TINTE):
    o = lambda y: [(x0 + b * i / 12, y + 16 * math.sin(i * .9 + ph)) for i in range(13)]; p = e.f(np.vstack([o(y0), o(y0 + h)[::-1]]), col, False)
    for i in (2, 5, 9): x = x0 + b * i / 12; e.in_(p, [(x, y0 - 30), (x + 50, y0 - 30), (x + 34, y0 + h + 30), (x - 6, y0 + h + 30)], dunkel, False)
    for i, z in enumerate(zeilen): e.text((x0 + b / 2, y0 + h * (i + .62) / (len(zeilen) + .2)), z, schrift("GARABD.TTF", groesse), tinte)


def s26():  # Merry Christmas
    L = [morgen(1.0, 67)]; sonne(L, 850, 800, 130); d = E(.4); boden(d, 930, (110, 74, 76), (240, 206, 196), 5); L.append(d); m = E(.9); m.s([(200, 1100), (200, 150)], 26, (110, 72, 44), False, False); m.f(kreis(200, 146, 24), MESS); L.append(m)
    w = E(.95, mitte=(200, 500), weg=lambda t: (0, 330 * (1 - weich(t / 1.0)), 1, .02 * math.sin(t * 3), 1)); tuch(w, 214, 220, 690, 420, ("MERRY", "CHRISTMAS"), PAPIER, PAPIER2, 124, tinte=ROT); L.append(w); e = E(1.05); soldat(e, form(420, 1010, 1.25), "muetze", -1, kopf_=(0, -190), arm1=((50, -150), (150, -190)), arm2=((60, -120), (160, -130)), bart=True, licht=(255, 206, 150)); L.append(e); s = E(1.2); saecke(s, 1090, 2); L.append(s); return L


def s27():  # Thank you
    L = [morgen(1.0, 70)]; sonne(L, 200, 330, 100); d = E(.4); boden(d, 900, (110, 74, 76), (240, 206, 196), 5); draht(d, 910, 5, 90, (96, 70, 76)); L.append(d); e = E(.9); [e.s([(x, 1080), (x, 560)], 22, (110, 72, 44), False, False) for x in (180, 900)]; L.append(e)
    k = E(.8); mensch(k, form(540, 420, .95), "pickel", seite=1, augen="offen", mund="ernst", bart="kaiser", haar=BLOND); L.append(k); w = E(1.0, mitte=(540, 620), weg=lambda t: (0, 0, .7 + .3 * weich(t / .5), .012 * math.sin(t * 3), 1)); tuch(w, 176, 640, 730, 400, ("THANK", "YOU"), (236, 232, 226), (170, 164, 172), 160); L.append(w)
    s = E(1.2); saecke(s, 1090, 2); L.append(s); return L


def s28():  # die Verbeugung
    L = [morgen(1.15, 73)]; sonne(L, 540, 520, 190); d = E(.4); boden(d, 930, (122, 82, 82), (240, 206, 196), 5); draht(d, 940, 7, 70, (96, 70, 76)); L.append(d)
    for hut, x, b in (("muetze", 200, 1), ("pickel", 880, -1)):
        u = lambda t: weich((t - .25) / .6) * (1 - weich((t - 1.7) / .6)); y = 890
        beine = E(1.0); soldat(beine, form(x, y - 120, 1.75), hut, b); q = beine.im.crop((0, int((y - 130) * 2), W * 2, H * 2)); beine.im.paste((0, 0, 0, 0), (0, 0, W * 2, int((y - 130) * 2))); L.append(beine)
        o = E(1.0, mitte=(x, y - 120), weg=lambda t, b=b: (0, 0, 1, b * .75 * u(t), 1)); soldat(o, form(x, y - 120, 1.75), hut, b, arm1=((-30, -70), (-10, -10)), arm2=((56, -70), (20, -36)), licht=(255, 206, 150), bart=True, haar=BRAUN if b > 0 else BLOND); o.im.paste((0, 0, 0, 0), (0, int((y - 100) * 2), W * 2, H * 2)); L.append(o)
    s = E(1.1); saecke(s, 1060, 2, -60, 440); saecke(s, 1060, 2, 660, 1140); s.f([(430, 1200), (670, 1200), (670, 1990), (430, 1990)], ERDE2, False); L.append(s); return L


def s28b():  # Stockwell schreibt es auf
    L = [morgen(.8, 91)]; sonne(L, 880, 300, 110); e = E(.9); f = form(500, 420, 1.12); mensch(e, f, "muetze", seite=1, augen="zu", mund="ernst", haar=BRAUN); bart_(e, form(500, 416, 1.12), BRAUN); L.append(e); k = E(1.15); g = form(470, 930, 1.0, dreh=-.05); k.f(g([(-270, -150), (270, -150), (280, 190), (-280, 190)]), (70, 36, 30), False); r = np.random.default_rng(8)
    for v in (-1, 1):
        k.f(g([(v * 4, -132), (v * 254, -138), (v * 262, 172), (v * 4, 178)]), PAPIER if v < 0 else mal(PAPIER, .86), False)
        for i in range(6 if v < 0 else 3): x0 = -236 if v < 0 else 24; k.s(g([(x0 + q * 200, -96 + i * 42 + 8 * math.sin(q * 60)) for q in np.linspace(0, 1, 46)]), 7, TINTE, True, False)
    L.append(k); h = E(1.2, weg=lambda t: (30 * math.sin(t * 2.4), 5 * math.sin(t * 17), 1, 0, 1)); h.s([(560, 950), (690, 800)], 16, MESS, False, False); h.f([(560, 950), (563, 930), (577, 940)], SCHWARZ, False); faust(h, form(680, 900, .85, dreh=-.95)); L.append(h); return L


def s29():  # Zitat 3: der deutsche Hauptmann schießt
    L = [grund((112, 70, 92), (150, 74, 58), 75, .45)]; T_ = seit("Er feuerte", "Schüsse"); e = E(.95); f = form(600, 560, 1.05); mensch(e, f, "pickel", seite=1, augen="eng", mund="ernst", bart="kaiser", haar=BLOND, blickx=-7); L.append(e)
    a = E(1.15, mitte=(240, 1000), weg=lambda t: (0, sum(26 * max(0, 1 - (t - T_ - i * .6) * 5) for i in range(2) if t >= T_ + i * .6), 1, 0, 1)); revolver(a, 262, 540, .95, -1); faust(a, form(260, 650, .95), aermel=FELD, v=-1); L.append(a)
    for i in range(2): einschlag(L, 262, 250, 130, T_ + i * .6, 1.15)
    return L


def s30():  # der Krieg geht weiter
    L = [grund((150, 44, 26), (24, 10, 16), 78, .6)]; h = E(.5); boden(h, 860, (40, 20, 24), (190, 80, 44), 5); baumstumpf(h, 200, 880, .9, SCHWARZ); draht(h, 880, 6, 100, (150, 70, 50)); L.append(h)
    for x, y, r, t in ((540, 560, 330, .0), (230, 420, 220, .55), (850, 480, 260, 1.0), (420, 330, 240, 1.6), (720, 640, 260, 2.1)): einschlag(L, x, y, r, t, .5, (250, 120, 44))
    e = E(1.1, mitte=(540, 1000), weg=lambda t: (0, 90 * weich((t - .15) * 3), 1, 0, 1)); [soldat(e, form(x, 1000, 1.3), hut, b, licht=(255, 130, 60)) for x, hut, b in ((250, "pickel", 1), (820, "muetze", -1))]; L.append(e); s = E(1.2); saecke(s, 960, 4, col=(120, 70, 50), frost=False); L.append(s); return L


def s31():  # Kreuze und Mohn
    L = [grund((96, 92, 120), (190, 150, 130), 81, .4)]
    for j in range(5):
        e = E(.25 + .2 * j); y = 560 + j * 105 + j * j * 8; k = .42 + .2 * j; boden(e, y, mal((86, 88, 66), 1 - .12 * j), mal((150, 146, 110), 1 - .1 * j), j, 6, 6)
        for x in np.arange(-60 + 50 * (j % 2), 1160, 250 * k + 40): f = form(x, y + 8, k); e.f(f([(-13, 10), (-13, -200), (13, -200), (13, 10)]), (226, 214, 200), False); e.f(f([(-66, -150), (66, -150), (66, -124), (-66, -124)]), (226, 214, 200), False); e.f(f([(3, 10), (3, -200), (13, -200), (13, 10)]), (120, 104, 110), False)
        L.append(e)
    m = E(1.4, mitte=(540, 1300), weg=lambda t: (0, 0, 1, .012 * math.sin(t * 1.6), 1)); r = np.random.default_rng(6)
    for i, x in enumerate(np.linspace(30, 1050, 9)): y = 930 + r.uniform(-60, 120); m.s([(x + 20, 1500), (x + 10, y + 100), (x, y)], 10, (56, 84, 48), True, False); m.f([(x - 62, y - 24), (x - 30, y - 62), (x, y - 44), (x + 34, y - 64), (x + 62, y - 20), (x + 40, y + 28), (x, y + 38), (x - 42, y + 26)], ROT); m.f([(x - 56, y + 2), (x, y - 14), (x + 56, y + 2), (x + 34, y + 30), (x, y + 38), (x - 36, y + 28)], mal(ROT, .7)); m.f(kreis(x, y - 6, 16), SCHWARZ)
    L.append(m); return L


def s32():  # das gemeinsame Bild
    L = [stube(23)]; e = E(.6); e.f([(90, 180), (990, 180), (990, 1100), (90, 1100)], PAPIER, False); p = e.f([(130, 220), (950, 220), (950, 1060), (130, 1060)], (150, 112, 76), False); L.append(e); L.append(E(.6, True).schein(540, 480, 620, (255, 214, 150), .4)); g = E(.7)
    for i, (x, y, s, hut, haar, bart, m) in enumerate(((270, 480, .68, "kraetz", ROTBLOND, "voll", None), (540, 440, .68, "muetze", BRAUN, "schnauz", "lach"), (810, 480, .68, "pickel", BLOND, "kaiser", None), (400, 720, .74, "muetze", BLOND, None, "lach"), (690, 720, .74, "kraetz", BRAUN, None, "lach"))):
        mensch(g, form(x, y, s), hut, seite=1 if i % 2 else -1, augen="offen", mund=m or "schmal", haar=haar, bart=bart)
    a = np.array(g.im); a[:, :260] = 0; a[:, 1900:] = 0; a[2120:] = 0; g.im = Image.fromarray(a); g.d = ImageDraw.Draw(g.im); L.append(g); r = E(.72); [r.s(q, 40, PAPIER, False, False) for q in ([(110, 180), (110, 1100)], [(970, 180), (970, 1100)], [(90, 200), (990, 200)], [(90, 1080), (990, 1080)])]; L.append(r); return L


def s33():  # Gewehre zusammengestellt, beide Mützen, der Baum
    L = [nacht_(1.2, 84)]; sterne(L, 22, 120, 800); d = E(.4); boden(d, 900, (44, 42, 72), (160, 164, 200), 5); L.append(d); tanne(L, 800, 1010, .82, True, .8, .55); e = E(1.0)
    for x0, x1 in ((180, 460), (380, 390), (560, 330)): e.s([(x0, 1060), (x1, 560)], 30, SCHWARZ, False, False); e.s([(x0, 1060), (x0 + (x1 - x0) * .62, 750)], 24, (134, 84, 48), False, False); e.s([(x0 + (x1 - x0) * .5, 810), (x1, 560)], 13, STAHL, False, False)
    pickel(e, form(330, 700, .62, dreh=-.2)); muetze(e, form(470, 700, .62, dreh=.2)); L.append(e); b = E(1.1); boden(b, 1070, (30, 28, 50), (170, 172, 206), 8); L.append(b); return L


PLAN = [("s01", None, "", ""), ("s02", "Flandern Heiligabend", "schnee", "blende"), ("s03", "Seit Monaten", "funken", "schlag"), ("s04", "Dazwischen liegt", "nebel", "tinte"), ("s05", "Da flackern", "gold", "blende"), ("s06", "Die Deutschen stellen", "gold", "hart"), ("s07", "Dann singen", "gold", "hart"), ("s08", "Und die Briten", "schnee", "blende"),
        ("s09", "Am Morgen", "", "tinte"), ("s10", "Feinde geben", "gold", "hart"), ("s11", "Sie tauschen", "staub", "hart"), ("s12", "Henry Williamson", "staub", "tinte"), ("s13", "In der Pfeife", "glut", "hart"), ("s14", "Ja von", "gold", "hart"), ("s15", "Ein britischer", "", "tinte"), ("s16", "Also kniet", "", "hart"), ("s17", "und lässt sich", "", "hart"), ("s18", "Der Offizier", "", "hart"),
        ("s19", "Um nichts", "gold", "blende"), ("s20", "einzigartigen und", "gold", "hart"), ("s21", "Rund hunderttausend", "", "tinte"), ("s22", "Befohlen hat", "staub", "hart"), ("s23", "Ein General", "", "schlag"), ("s24", "Doch der Frieden", "nebel", "tinte"), ("s25", "Am nächsten Morgen", "", "hart"), ("s26", "Er hisst", "", "hart"), ("s27", "Der deutsche Hauptmann", "", "hart"), ("s28", "Beide verbeugen", "", "hart"),
        ("s28b", "Stockwell notiert", "", "hart"), ("s29", "Er feuerte", "", "hart"), ("s30", "und der Krieg", "funken", "schlag"), ("s31", "Fast vier", "nebel", "tinte"), ("s32", "Aber einen", "staub", "blende"), ("s33", "einfach nicht", "schnee", "blende")]
ZITATE = [("In der Pfeife", "Graben", "Henry Williamson an seine Mutter", "Brief vom 26. Dezember 1914"), ("Um nichts", "wollen", "Bruce Bairnsfather", "Bullets & Billets, 1916"), ("Er feuerte", "los", "Hauptmann Stockwell", "über den 26. Dezember 1914")]
TITEL = ("s02", [("FLANDERN", 226, "GARABD.TTF", 116, 20, False), ("HEILIGABEND 1914", 318, "GARABD.TTF", 46, 9, True)]); SCHLUSS = [("Hättest du mitgesungen?", 330, "GARAIT.TTF", 78, 0, False)]
ZEITEN = {"s24": ("Frieden hält", 1, 0)}; STOESSE = [("dreimal", 0, 0)]; ERSETZEN = {"neunzehnhundertvierzehn": "1914", "hunderttausend": "100.000"}; STICH = (1.03, 1.0, 1.0)
