"""Anne Boleyn, London 1536: Violett, Mondsilber und Gold. Eigene Figuren: Anne, Heinrich, Norfolk, Henker, Elisabeth; Tower, Schafott, Schwert."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nacht import *
weich = lambda u: min(1, max(0, u)) ** 2 * (3 - 2 * min(1, max(0, u)))
E = Ebene
VIO, VIO2, VIO3 = (104, 58, 142), (54, 30, 80), (28, 17, 44)
SILBER, SILBER2, SILBER3 = (206, 208, 222), (124, 124, 148), (62, 60, 82)
BLASS, BLASS2 = (236, 204, 182), (158, 110, 104)
ROSIG, ROSIG2 = (222, 164, 134), (140, 84, 70)
RABE, ROTHAAR = (26, 19, 28), (176, 78, 30)
PERLE, HERMELIN = (240, 234, 224), (232, 226, 214)
mal = lambda c, k: tuple(int(min(255, v * k)) for v in c)
_n = lambda s: re.sub(r"[^a-zäöüß0-9 ]", "", s.lower())
_W = json.load(open(Path(__file__).resolve().parent / "worte.json", encoding="utf8")); _w = [_n(x[0]) for x in _W]
def wz(p, v=0): q = _n(p).split(); return _W[next(i for i in range(len(_w)) if _w[i:i + len(q)] == q) + v][1]
seit = lambda szene, p, v=0: wz(p, v) - wz(szene) + .10       # Sekunden ab Szenenbeginn bis zu einem Wort


# ── Bausteine ──
def himmel(hell=1.0, seed=3, oben=(72, 52, 104), unten=(12, 9, 20)): return grund(mal(oben, hell), mal(unten, hell), seed, .6)


def kopf(e, f, seite=1, haut=BLASS, haut2=BLASS2, br=1.0, augen="offen", mund="ernst", braue=RABE, alt=False, blickx=0):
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


def perlen(e, pts, r, col=PERLE, n=17):
    q = kurve(pts, False); c = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    for u in np.linspace(0, c[-1], n): x, y = np.interp(u, c, q[:, 0]), np.interp(u, c, q[:, 1]); e.f(kreis(x, y, r * 1.25, n=10), SCHWARZ); e.f(kreis(x, y, r, n=10), col); e.f(kreis(x + r * .3, y + r * .3, r * .5, n=8), mal(col, .62))


def hals(e, f, seite=1, haut=BLASS, haut2=BLASS2, tief=440):
    n = e.f(f([(-50, 130), (50, 130), (52, 250), (90, 292), (190, 330), (170, tief + 40), (-170, tief + 40), (-190, 330), (-90, 292), (-52, 250)]), haut); e.in_(n, f([(-70, 120), (70, 120), (70, 214), (0, 240), (-60, 208)]), haut2); e.in_(n, f([(seite * 16, 120), (seite * 22, 280), (seite * 70, 340), (seite * 60, tief + 60), (seite * 260, tief + 60), (seite * 260, 120)]), haut2); e.in_(n, f([(seite * 40, 120), (seite * 42, 270), (seite * 130, 340), (seite * 130, tief + 60), (seite * 260, tief + 60), (seite * 260, 120)]), SCHWARZ)
    for v in (-1, 1): e.s(f([(v * 20, 302), (v * 80, 318), (v * 140, 322)]), 7 * f.s, haut2)


def kleid(e, f, farbe=VIO2, seite=1, saum=GOLD, lang=1300, pelz=False):
    p = e.f(f([(-152, 322), (-250, 346), (-318, 430), (-360, 640), (-400, lang), (400, lang), (360, 640), (318, 430), (250, 346), (152, 322), (138, 430), (-138, 430)]), farbe, False)
    e.in_(p, f([(seite * 60, 300), (seite * 90, 640), (seite * 60, lang), (seite * 600, lang), (seite * 600, 300)]), mal(farbe, .55), False); e.in_(p, f([(seite * 230, 300), (seite * 220, 640), (seite * 180, lang), (seite * 600, lang), (seite * 600, 300)]), SCHWARZ, False)
    for x in (-250, -170, -90, 80, 160): e.f(f([(x * .8, 470 + abs(x) * .1), (x + 12, 700), (x + 4, lang), (x - 20, lang), (x - 8, 700)]), mal(farbe, .35))
    e.rillen(p, .2, 26 * f.s, 7 * f.s, SCHWARZ, 1.0 if seite > 0 else 0, .6, 3); e.s(f([(-152, 322), (-138, 430), (138, 430), (152, 322)]), 15 * f.s, saum, False, False); perlen(e, f([(-138, 430), (0, 432), (138, 430)]), 6.5 * f.s, n=15)
    if pelz:
        for v in (-1, 1): q = e.f(f([(v * 160, 312), (v * 262, 336), (v * 250, 560), (v * 240, lang), (v * 130, lang), (v * 160, 560)]), HERMELIN if v != seite else SILBER2); [e.f(f([(v * x, y), (v * x + 9, y + 34), (v * x - 9, y + 34)]), SCHWARZ, False) for x, y in ((205, 370), (190, 450), (225, 530), (180, 620), (210, 710), (175, 800))]


def haube(e, f, seite=1, farbe=VIO2, vorn=True):
    """Französische Haube: hinten der schwarze Schleier, vorn der Halbmond mit Goldrand und Perlen"""
    if not vorn: e.f(f(sp([(0, -236), (110, -210), (168, -110), (174, 40), (190, 200), (206, 420), (120, 430), (60, 100)])), (18, 14, 26)); return
    e.f(f([(-112, 44), (-128, -50), (-108, -140), (-60, -180), (0, -190), (60, -180), (108, -140), (128, -50), (112, 44), (104, -40), (78, -110), (30, -140), (0, -150), (-30, -140), (-78, -110), (-104, -40)]), RABE); [e.s(f([(v * 6, -178), (v * 60, -150), (v * 106, -70)]), 5 * f.s, (74, 56, 74)) for v in (-1, 1)]
    q = e.f(f([(-122, 30), (-150, 20), (-164, -80), (-136, -180), (-74, -236), (0, -254), (74, -236), (136, -180), (164, -80), (150, 20), (122, 30), (130, -60), (106, -146), (56, -188), (0, -200), (-56, -188), (-106, -146), (-130, -60)]), farbe); e.in_(q, f([(seite * 40, -300), (seite * 60, 60), (seite * 300, 60), (seite * 300, -300)]), mal(farbe, .5), False)
    bog = [(-124, 26), (-132, -60), (-108, -146), (-56, -190), (0, -202), (56, -190), (108, -146), (132, -60), (124, 26)]; e.s(f(bog), 15 * f.s, GOLD, True, False); e.s(f([(x * 1.23, y * 1.23 - 4) for x, y in bog]), 9 * f.s, GOLD2, True, False); perlen(e, f([(x * 1.11, y * 1.11) for x, y in bog]), 8 * f.s, n=21)


def anne(e, f, seite=1, augen="offen", mund="ernst", kette=True, farbe=VIO2, pelz=False, binde=False, blickx=0):
    haube(e, f, seite, farbe, False); hals(e, f, seite); kleid(e, f, farbe, seite, pelz=pelz)
    if kette:
        perlen(e, f([(-54, 236), (-30, 262), (0, 270), (30, 262), (54, 236)]), 8 * f.s, n=11); e.text(tuple(f([(0, 306)])[0]), "B", schrift("GARABD.TTF", 62 * f.s), GOLD); [e.f(f(kreis(x, 344 + abs(x) * -.2, 6, 9)), PERLE) for x in (-16, 0, 16)]
    kopf(e, f, seite, augen=augen, mund=mund, blickx=blickx); haube(e, f, seite, farbe)
    if binde: q = e.f(f([(-128, -52), (-60, -58), (0, -56), (60, -58), (128, -52), (124, 26), (60, 34), (0, 40), (-60, 34), (-124, 26)]), PERLE); e.in_(q, f([(seite * 30, -80), (seite * 40, 60), (seite * 200, 60), (seite * 200, -80)]), SILBER2, False); [e.s(f([(-118, y), (0, y + 9), (118, y - 2)]), 5 * f.s, SILBER2) for y in (-30, -8, 14)]


def heinrich(e, f, seite=1, augen="eng", mund="schmal", blickx=0, farbe=(116, 30, 44)):
    p = e.f(f([(-110, 170), (-300, 230), (-440, 330), (-500, 560), (-520, 1300), (520, 1300), (500, 560), (440, 330), (300, 230), (110, 170)]), farbe); e.in_(p, f([(seite * 90, 100), (seite * 60, 1400), (seite * 700, 1400), (seite * 700, 100)]), mal(farbe, .5), False); e.in_(p, f([(seite * 330, 100), (seite * 300, 1400), (seite * 700, 1400), (seite * 700, 100)]), SCHWARZ, False)
    for x in (-210, -130, 130, 210): [e.f(f(kreis(x * .8, y, 9, 30)), GOLD2 if x * seite > 0 else GOLD) for y in (460, 560, 660)]
    for v in (-1, 1): q = e.f(f([(v * 100, 190), (v * 300, 226), (v * 390, 330), (v * 330, 700), (v * 300, 1300), (v * 170, 1300), (v * 210, 700), (v * 180, 400)]), (92, 64, 44) if v != seite else (46, 32, 26)); [e.s(f([(v * (190 + 30 * (i % 4)), 260 + i * 34), (v * (176 + 30 * (i % 4)), 300 + i * 34)]), 9 * f.s, (40, 26, 20)) for i in range(15)]
    e.f(f([(-150, 160), (150, 160), (170, 250), (0, 300), (-170, 250)]), HERMELIN); [e.s(f([(x, 214), (x * 1.1, 262)]), 6 * f.s, SILBER2) for x in range(-130, 131, 26)]
    e.s(f([(-250, 330), (-120, 440), (0, 474), (120, 440), (250, 330)]), 20 * f.s, GOLD, True, False); [e.f(f(kreis(x, 474 - abs(x) ** 1.5 * .037, 20)), BLUT if i % 2 else GOLD) for i, x in enumerate((-190, -96, 0, 96, 190))]
    [e.f(f([(v * 132, -30), (v * 170, -44), (v * 174, 12), (v * 150, 52), (v * 130, 40)]), ROSIG if v != seite else ROSIG2) for v in (-1, 1)]
    kopf(e, f, seite, ROSIG, ROSIG2, 1.27, augen, "keiner", ROTHAAR, False, blickx)
    b = e.f(f([(-146, 0), (-134, 70), (-60, 98), (-30, 84), (0, 90), (30, 84), (60, 98), (134, 70), (146, 0), (138, 120), (96, 206), (40, 244), (0, 250), (-40, 244), (-96, 206), (-138, 120)]), ROTHAAR); e.in_(b, f([(seite * 30, 0), (seite * 20, 260), (seite * 200, 260), (seite * 200, 0)]), mal(ROTHAAR, .45), False); [e.s(f([(x, 128 + abs(x) * -.2), (x * .9, 176), (x * .7, 226)]), 5 * f.s, mal(ROTHAAR, .35)) for x in range(-110, 111, 22)]
    e.f(f([(-38, 122), (0, 115), (38, 122), (0, 138)]), (130, 40, 40)); e.s(f([(-46, 122), (0, 125), (46, 122)]), 6 * f.s, SCHWARZ)
    k = e.f(f([(-150, -86), (-250, -120), (-262, -180), (-150, -246), (0, -262), (150, -246), (262, -180), (250, -120), (150, -86), (0, -104)]), (24, 18, 30)); e.s(f([(-240, -176), (-100, -226), (60, -232)]), 9 * f.s, SILBER3); e.s(f([(-150, -94), (0, -112), (150, -94)]), 24 * f.s, (54, 34, 60), True, False); [e.f(f(kreis(x, -110 + abs(x) * .1, 11)), GOLD) for x in range(-120, 121, 40)]
    q = e.f(f([(120, -150), (180, -262), (90, -340), (-60, -346), (-190, -290), (-60, -290), (40, -262), (90, -200)]), PERLE); e.in_(q, f([(150, -170), (150, -260), (70, -300), (-100, -300), (60, -240), (90, -180)]), SILBER2); [e.s(f([(130 - i * 34, -262 - i * 9), (120 - i * 38, -320 - i * 3)]), 4 * f.s, SILBER2) for i in range(7)]


def jane(e, f, seite=-1):
    """Jane Seymour: spitze Giebelhaube, blond, helles Kleid"""
    e.f(f(sp([(0, -260), (120, -190), (150, -60), (150, 330), (70, 330), (60, 0)])), (30, 24, 34), False); hals(e, f, seite); kleid(e, f, (150, 138, 160), seite); kopf(e, f, seite, augen="eng", mund="ernst", braue=(150, 110, 60))
    e.f(f([(-104, -30), (-100, -120), (0, -176), (100, -120), (104, -30), (80, -100), (0, -138), (-80, -100)]), (196, 150, 80), False)
    e.s(f([(-128, 120), (-128, -112), (0, -236), (128, -112), (128, 120)]), 32 * f.s, PERLE, False, False); e.s(f([(-128, 120), (-128, -112), (0, -236), (128, -112), (128, 120)]), 11 * f.s, GOLD, False, False)


def schwert(e, f, laenge=760, col=SILBER):
    """Richtschwert, Griff unten bei (0,0), Klinge nach oben, stumpfe Spitze"""
    p = e.f(f([(-34, -40), (-31, -laenge + 24), (-16, -laenge), (16, -laenge), (31, -laenge + 24), (34, -40)]), col, False); e.in_(p, f([(4, 0), (4, -laenge - 20), (60, -laenge - 20), (60, 0)]), SILBER2, False); e.f(f([(-6, -50), (-5, -laenge * .62), (5, -laenge * .62), (6, -50)]), SILBER3, False); e.s(f([(-28, -60), (-26, -laenge + 40)]), 5 * f.s, (255, 255, 255), False)
    e.f(f([(-132, -44), (132, -44), (138, -14), (-138, -14)]), GOLD, False); e.f(f([(0, -44), (132, -44), (138, -14), (0, -14)]), GOLD2, False); e.f(f([(-17, -14), (17, -14), (14, 176), (-14, 176)]), (60, 34, 40), False); [e.s(f([(-16, y), (16, y - 13)]), 6 * f.s, GOLD2, False, False) for y in range(10, 176, 24)]; e.f(f(kreis(0, 196, 31)), GOLD); e.f(f(kreis(7, 202, 19)), GOLD2)


def tower(e, x, y, s=1.0, col=(34, 27, 50), licht=(104, 84, 140), fenster=None):
    """Der White Tower mit vier Ecktürmen"""
    f = form(x, y, s); p = e.f(f([(-300, 0), (-300, -330), (300, -330), (300, 0)]), col, False); e.in_(p, f([(-300, 0), (-300, -330), (-180, -330), (-200, 0)]), mal(licht, .6), False); [e.f(f([(a, -326), (a, -362), (a + 30, -362), (a + 30, -326)]), col, False) for a in range(-240, 230, 52)]
    for a, h in ((-300, 470), (-104, 420), (104, 420), (300, 470)):
        b = 46 if abs(a) > 200 else 30; t = e.f(f([(a - b, 0 if abs(a) > 200 else -330), (a - b, -h), (a + b, -h), (a + b, 0 if abs(a) > 200 else -330)]), col, False); e.in_(t, f([(a - b, 0), (a - b, -h), (a - b * .3, -h), (a - b * .3, 0)]), licht, False); e.f(f([(a - b - 6, -h), (a - b * .8, -h - 46), (a, -h - 84), (a + b * .8, -h - 46), (a + b + 6, -h)]), mal(col, .8)); e.s(f([(a, -h - 80), (a, -h - 136)]), 5 * s, licht, False, False); e.f(f([(a, -h - 136), (a + 36, -h - 126), (a, -h - 114)]), GOLD, False)
    for i, a in enumerate((-210, -126, -42, 42, 126, 210)):
        for j, h in enumerate((-250, -150)): e.f(f([(a - 14, h + 50), (a - 14, h + 8), (a, h - 10), (a + 14, h + 8), (a + 14, h + 50)]), (255, 190, 90) if fenster is not None and (i, j) in fenster else (10, 8, 16), False)


def rabe(e, x, y, s=1.0, auf=True):
    f = form(x, y, s); e.f(f([(-76, -34), (-40, -44), (-14, -10), (0, -14), (14, -8), (44, -50), (84, -30), (44, -18), (20, 10), (0, 24), (-18, 10), (-44, -14)] if auf else [(-60, 10), (-20, -30), (10, -46), (26, -58), (44, -50), (62, -42), (42, -36), (36, -6), (10, 18), (-30, 20)]), SCHWARZ)


def dame(e, f, farbe=VIO, blick=1, kniend=False, arme=((40, -110), (76, -90)), haar=RABE, haube_=True, licht=None, pelz=False, binde=False):
    """Ganze Frauengestalt im Profil, Hüfte bei (0,0)"""
    s = f.s; b = blick
    p = e.f(f([(-24, -150), (-34, -60), (-28, -4), (-70, 90), (-110, 200), (110, 200), (76, 90), (28, -4), (34, -60), (24, -150)] if not kniend else [(-24, -150), (-34, -60), (-32, 0), (-b * 60, 50), (-b * 170, 96), (-b * 176, 112), (b * 90, 112), (b * 80, 50), (30, -4), (34, -60), (24, -150)]), farbe)
    e.in_(p, f([(-b * 4, -170), (-b * 8, 0), (-b * 20, 220), (-b * 260, 220), (-b * 260, -170)]), mal(farbe, .45), False); [e.s(f([(x * .3, 0), (x * .8, 90), (x * 1.3, 196 if not kniend else 108)]), 7 * s, mal(farbe, .3)) for x in (-50, -20, 16, 46)]
    if pelz: e.s(f([(-b * 26, -146), (-b * 44, -40), (-b * 60, 90 if kniend else 190)]), 30 * s, HERMELIN, True, False)
    e.f(f([(-11, -196), (11, -196), (13, -148), (-13, -148)]), BLASS2, False); k = e.f(f(kreis(b * 3, -222, 25, 31)), BLASS); e.in_(k, f(kreis(-b * 20, -218, 24, 40)), BLASS2); e.f(f([(b * 25, -228), (b * 37, -215), (b * 24, -211)]), BLASS, False)
    if binde: e.s(f([(b * 28, -230), (0, -228), (-b * 24, -226)]), 14 * s, PERLE, True, False); e.s(f([(-b * 24, -226), (-b * 48, -206), (-b * 54, -186)]), 7 * s, PERLE)
    else: e.f(f(kreis(b * 14, -227, 3.6, n=8)), SCHWARZ)
    if haube_: e.f(f([(b * 14, -252), (-b * 2, -262), (-b * 26, -250), (-b * 36, -220), (-b * 50, -120), (-b * 20, -130), (-b * 14, -205), (-b * 2, -234)]), (20, 15, 28)); e.s(f([(b * 15, -252), (-b * 2, -236), (-b * 12, -206)]), 7 * s, GOLD, True, False)
    else: e.f(f([(b * 18, -250), (-b * 2, -260), (-b * 28, -246), (-b * 34, -210), (-b * 30, -160), (-b * 12, -170), (-b * 8, -214), (b * 4, -238)]), haar)
    if arme:
        a, c = arme; e.s(f([(b * 4, -136), (b * a[0], a[1]), (b * c[0], c[1])]), 25 * s, mal(farbe, .8), True, False); e.f(f(kreis(b * c[0], c[1], 12)), BLASS)
    if licht: e.s(f([(b * 27, -146), (b * 34, -60), (b * 30, 0)]), 6 * s, licht)


def henker(e, f, blick=1, arme=((60, -120), (70, -40)), schw=0.0, rand=SILBER2, laenge=330, maske=True):
    """Der Schwertkämpfer: schwarzer Umhang, Kapuze, Schwert in beiden Händen (schw = Drehung der Klinge)"""
    s = f.s; b = blick; e.f(f([(-34, -180), (-76, -140), (-92, 20), (-104, 210), (104, 210), (92, 20), (76, -140), (34, -180)]), (15, 12, 22)); e.s(f([(b * 34, -178), (b * 76, -140), (b * 90, 20), (b * 102, 208)]), 8 * s, rand); [e.s(f([(x, -90), (x * 1.3, 206)]), 6 * s, (36, 29, 52)) for x in (-40, 0, 40)]
    e.f(f([(-44, -170), (-46, -226), (-24, -272), (6, -286), (34, -262), (46, -222), (42, -170)]), (15, 12, 22)); e.s(f([(b * 6, -286), (b * 34, -262), (b * 46, -222), (b * 42, -172)]), 7 * s, rand)
    if maske: [e.f(f(kreis(b * (12 + v * 13), -228, 6, 4.5, 8)), (236, 230, 220)) for v in (-1, 1)]
    a, c = arme; q = f([(b * c[0], c[1])])[0]; schwert(e, form(q[0], q[1], s * .46, False, b * schw), laenge / .46); [e.s(f([(v * 50, -140), (b * a[0], a[1]), (b * c[0], c[1] + 10)]), 34 * s, (24, 19, 34), True, False) for v in (-1, 1)]; e.f(f(kreis(b * c[0], c[1] + 16, 19, 22)), BLASS2)


def schafott(e, y, x0=120, x1=960, h=230):
    e.f([(x0 - 20, y), (x1 + 20, y), (x1 + 20, y + 34), (x0 - 20, y + 34)], (92, 70, 74), False); e.f([(x0, y + 34), (x1, y + 34), (x1, y + h), (x0, y + h)], (24, 18, 30), False); [e.s([(x, y + 34), (x, y + h)], 7, (52, 40, 54), False, False) for x in range(x0 + 20, x1, 62)]; e.s([(x0 - 20, y), (x1 + 20, y)], 8, SILBER2, False, False)


def zelle(L, seed, fx=650, licht=.5):
    L.append(grund((50, 42, 70), (10, 8, 16), seed, .5)); w = E(.35); r = np.random.default_rng(seed)
    for j in range(13):
        for i in range(-1, 7): x = i * 190 + (j % 2) * 95; w.s([(x, j * 88), (x + 186, j * 88 + r.uniform(-3, 3))], 5, (26, 21, 38), False); w.s([(x, j * 88), (x, j * 88 + 86)], 5, (26, 21, 38), False)
    w.f([(fx - 100, 560), (fx - 100, 250), (fx, 150), (fx + 100, 250), (fx + 100, 560)], (176, 172, 206), False); [w.f([(x - 8, 560), (x - 8, 150), (x + 8, 150), (x + 8, 560)], SCHWARZ, False) for x in (fx - 50, fx, fx + 50)]; w.f([(fx - 100, 380), (fx + 100, 380), (fx + 100, 396), (fx - 100, 396)], SCHWARZ, False); w.s([(fx - 104, 566), (fx - 104, 246), (fx, 142), (fx + 104, 246), (fx + 104, 566)], 16, (72, 60, 96), False, False); L.append(w)
    L.append(E(.4, True).schein(fx, 360, 420, (150, 140, 200), .5))


# ── Einstellungen ──
def a01():  # die Königin lacht, hinter ihr der Henker
    L = [himmel(1.5, 3), E(.2, True, flacker=.08).schein(560, 460, 820, (150, 100, 210), .65)]
    h = E(.5, weg=lambda t: (-10 * t, 0, 1 + .02 * t, 0, 1), mitte=(860, 700)); henker(h, form(890, 760, 1.75), -1, ((50, -90), (54, -20)), 0, SILBER2, 300); L.append(h)
    e = E(1.05, weg=lambda t: (0, 5 * math.sin(13 * t), 1, .012 * math.sin(6.5 * t), 1), mitte=(440, 1000)); anne(e, form(430, 610, 1.42, dreh=-.06), 1, "offen", "lach"); L.append(e); return L


def a02():  # London, der Tower
    L = [himmel(1.6, 7), E(.1, True).schein(540, 640, 720, (170, 130, 230), .6)]; b = E(.3); tower(b, 540, 1000, .98, fenster={(4, 0)}); L.append(b)
    m = E(.5); m.f([(-60, 1000), (-60, 900), (120, 900), (120, 870), (150, 870), (150, 900), (930, 900), (930, 870), (960, 870), (960, 900), (1140, 900), (1140, 1000)], (20, 16, 30), False); m.f([(-60, 985), (1140, 985), (1140, 1990), (-60, 1990)], (18, 16, 30), False); r = np.random.default_rng(2); [m.s([(x, y), (x + l / 2, y - 6), (x + l, y)], 6, (104, 92, 140)) for x, y, l in zip(r.uniform(-40, 1000, 40), r.uniform(1000, 1500, 40), r.uniform(50, 170, 40))]; L.append(m)
    v = E(1.1, weg=lambda t: (46 * t, -14 * t + 8 * math.sin(5 * t), 1, 0, 1)); [rabe(v, x, y, s) for x, y, s in ((130, 640, .9), (290, 560, .6), (900, 600, .8))]; L.append(v); return L


def a03():  # gefangen in der Zelle
    L = []; zelle(L, 9, 740); b = E(.6); b.f([(-60, 1070), (1140, 1070), (1140, 1990), (-60, 1990)], (24, 19, 34), False); b.f([(150, 1070), (150, 930), (640, 930), (640, 1070)], (58, 42, 50), False); b.s([(140, 930), (650, 930)], 16, (110, 86, 96), False, False); L.append(b); L.append(E(.8, True).strahl([(640, 250), (840, 250), (620, 1120), (120, 1120)], (170, 160, 220), .55))
    e = E(1.0); f = form(390, 850, 1.75); dame(e, f, VIO, 1, True, ((44, -76), (62, -20)), licht=SILBER); L.append(e); g = E(1.4, unschaerfe=1); [(g.f([(x - 17, -60), (x + 17, -60), (x + 17, 1990), (x - 17, 1990)], (8, 6, 12), False), g.s([(x - 13, -60), (x - 13, 1900)], 5, SILBER3, False, False)) for x in (60, 300, 540, 780, 1020)]; L.append(g); return L


def a04():  # Heinrich zerreißt das Band mit Rom
    L = [himmel(1.2, 11, (96, 40, 56)), E(.2, True, flacker=.1).schein(540, 420, 700, (220, 130, 90), .5)]; e = E(.9); heinrich(e, form(540, 440, 1.02)); L.append(e); t0 = seit("Für sie hat", "gebrochen") - .1
    for v in (-1, 1):
        p = E(1.2, weg=lambda t, v=v: (v * (190 * weich((t - t0) / .35) + 26 * max(0, t - t0)), 40 * weich((t - t0) / .8), 1, v * .16 * weich((t - t0) / .4), 1), mitte=(540, 960)); zack = [(0, 760), (-22, 800), (20, 850), (-16, 905), (24, 960), (-20, 1010), (14, 1060), (0, 1110)]
        q = p.f([(540 + v * 250, 760), *[(540 + x, y) for x, y in zack], (540 + v * 250, 1110)], (226, 208, 168), False); p.in_(q, [(540 + v * 190, 700), (540 + v * 190, 1200), (540 + v * 300, 1200), (540 + v * 300, 700)], (150, 128, 96), False)
        m = Image.new("L", p.im.size); ImageDraw.Draw(m).polygon(p._x(q), fill=255); z = E(1.2); z.text((540, 880), "ROM", schrift("GARABD.TTF", 150), (90, 18, 24)); [z.s([(330, y), (750, y)], 5, (120, 96, 70), False, False) for y in (800, 966)]; z.f(kreis(540, 1030, 48), BLUT); z.f(kreis(540, 1030, 32), BLUT2); p.im.paste(z.im, (0, 0), ImageChops.multiply(z.im.getchannel("A"), m)); L.append(p)
    return L


def a05():  # die leere Wiege
    L = [himmel(.9, 13), E(.2, True).schein(760, 300, 700, (150, 130, 210), .5)]; w = E(.4); w.f([(660, 640), (660, 180), (900, 180), (900, 640)], (150, 144, 186), False); [w.f([(x, 640), (x, 180), (x + 12, 180), (x + 12, 640)], (22, 17, 32), False) for x in (654, 774, 894)]; w.f([(654, 400), (906, 400), (906, 412), (654, 412)], (22, 17, 32), False); L.append(w); L.append(E(.6, True).strahl([(660, 180), (900, 180), (780, 1180), (160, 1180)], (170, 160, 220), .5)); b = E(.7); b.f([(-60, 1080), (1140, 1080), (1140, 1990), (-60, 1990)], (26, 20, 38), False); b.f(kreis(500, 1100, 350, 24), (10, 8, 16)); L.append(b)
    e = E(1.05, weg=lambda t: (0, 0, 1, .085 * math.sin(2.6 * t), 1), mitte=(500, 560)); f = form(500, 830, 1.35)
    e.f(f([(-214, 178), (-120, 214), (0, 226), (120, 214), (214, 178), (206, 160), (0, 200), (-206, 160)]), (70, 42, 36)); q = e.f(f([(-226, -60), (-180, 170), (180, 170), (226, -60)]), (128, 78, 52), False); e.in_(q, f([(40, -80), (60, 200), (260, 200), (260, -80)]), (70, 42, 36), False); [e.s(f([(-216 + i * 6, y), (216 - i * 6, y)]), 6 * f.s, (54, 32, 28), False, False) for i, y in enumerate((-10, 44, 98))]; e.f(f([(-90, 40), (-90, 0), (0, -26), (90, 0), (90, 40), (0, 120)]), GOLD); e.f(f(kreis(0, 40, 26)), BLUT)
    h = e.f(f([(-232, -56), (-262, -170), (-226, -280), (-120, -318), (-60, -280), (-60, -56)]), (104, 62, 44)); e.in_(h, f([(-216, -60), (-222, -170), (-190, -250), (-116, -276), (-84, -250), (-84, -60)]), (22, 15, 24)); k = e.f(f([(-226, -56), (-120, -104), (0, -72), (110, -92), (226, -56), (120, -30), (0, -40), (-120, -30)]), PERLE); e.in_(k, f([(0, -120), (240, -120), (240, 0), (0, 0)]), SILBER2, False); L.append(e); return L


def a06():  # er will eine andere
    L = [himmel(1.0, 15, (84, 44, 76)), E(.2, True, flacker=.12).schein(850, 460, 560, (240, 180, 110), .75)]; a = E(.6, weg=lambda t: (-22 * t, 0, 1, 0, 1 - .45 * weich(t / 2))); anne(a, form(190, 560, .82), 1, "offen", "ernst", farbe=mal(VIO2, .7), blickx=6); L.append(a)
    j = E(.8, weg=lambda t: (-12 * t, 0, 1, 0, 1)); jane(j, form(890, 540, .90), 1); L.append(j); e = E(1.1); heinrich(e, form(520, 700, 1.0), -1, blickx=13); L.append(e); return L


def a07():  # die Anklage
    L = [himmel(.8, 17, (84, 40, 66)), E(.2, True, flacker=.15).schein(540, 600, 760, (230, 150, 100), .4)]; e = E(1.0); q = e.f([(170, 240), (300, 226), (540, 240), (780, 228), (912, 244), (900, 600), (916, 900), (900, 1130), (560, 1120), (300, 1134), (176, 1118), (188, 760)], (222, 202, 160)); e.in_(q, [(760, 200), (780, 700), (760, 1200), (1000, 1200), (1000, 200)], (166, 142, 104)); e.rillen(q, 0, 40, 5, (150, 126, 92), 1, .75, 2)
    e.text((540, 318), "ANNA REGINA", schrift("GARABD.TTF", 62), (70, 40, 44)); e.s([(300, 372), (780, 372)], 6, (110, 70, 60), False, False); L.append(e)
    for w, y in (("EHEBRUCH", 500), ("INZEST", 680), ("VERRAT", 860)):
        t0 = seit("Die Anklage", w); z = E(1.05, mitte=(540, y), weg=lambda t, t0=t0: (0, 0, 1 + .7 * (1 - weich((t - t0) / .13)), 0, 1 if t >= t0 - .02 else 0)); z.text((540, y), w, schrift("GARABD.TTF", 122), (128, 12, 20)); L.append(z)
    s = E(1.1); s.f([(500, 1000), (470, 1130), (520, 1100), (540, 1010)], BLUT2, False); s.f([(560, 1000), (610, 1130), (560, 1100), (540, 1010)], BLUT2, False); s.f(kreis(540, 1000, 62, n=14), BLUT); s.f(kreis(540, 1000, 42), BLUT2); s.f([(510, 1016), (506, 980), (524, 996), (540, 974), (556, 996), (574, 980), (570, 1016)], BLUT, False); L.append(s); return L


def hut_(e, x, y, s, col): e.f(form(x, y, s)([(-46, 4), (-50, -10), (-26, -18), (-22, -40), (0, -46), (26, -38), (28, -18), (50, -8), (46, 4)]), col)
def a08():  # fünf Männer, einer nach dem anderen verlischt; zuletzt der Bruder
    L = [himmel(1.5, 19), E(.2, True).schein(540, 560, 800, (170, 130, 230), .7)]; b = E(.6); schafott(b, 1010, -40, 1120, 1000); L.append(b); br = seit("Fünf Männer", "Bruder")
    for i, (x, s) in enumerate(((150, 1.42), (345, 1.5), (540, 1.56), (735, 1.5), (930, 1.42))):
        t0 = (.7, 1.15, br + .35, 1.95, 1.55)[i]; e = E(1.0, mitte=(x, 1010), weg=lambda t, t0=t0: (0, 520 * weich((t - t0) / .32), 1, 0, 1 - weich((t - t0 - .1) / .2))); f = form(x, 700, s); c = ((58, 44, 84), (84, 38, 58), (44, 52, 86), (92, 66, 44), (54, 70, 72))[i]
        p = e.f(f([(-22, -96), (-58, -80), (-66, 20), (-48, 90), (48, 90), (66, 20), (58, -80), (22, -96)]), c); e.in_(p, f([(6, -110), (10, 100), (90, 100), (90, -110)]), mal(c, .4), False); [e.f(f([(v * 6, 80), (v * 42, 80), (v * 34, 208), (v * 12, 208)]), (22, 17, 30), False) for v in (-1, 1)]; e.f(f([(-20, -100), (0, -112), (20, -100), (26, -84), (-26, -84)]), PERLE); k = e.f(f(kreis(0, -136, 27, 34)), BLASS); e.in_(k, f([(4, -180), (8, -90), (60, -90), (60, -180)]), BLASS2, False); [e.f(f(kreis(v * 10, -140, 3.6, n=8)), SCHWARZ) for v in (-1, 1)]; e.s(f([(-8, -118), (8, -118)]), 4 * s, SCHWARZ); e.f(f([(-30, -134), (-32, -164), (0, -178), (32, -164), (30, -134), (22, -154), (-22, -154)]), (48, 32, 28)); e.s(f([(-50, -60), (-30, 14), (0, 26), (30, 14), (50, -60)]), 18 * s, mal(c, .75), True, False); e.s(f([(-16, 24), (16, 24)]), 13 * s, (170, 140, 90), False, False); L.append(e)
    return L


def a10():  # Norfolk, der Onkel
    L = [himmel(.9, 23, (76, 52, 60)), E(.2, True, flacker=.15).schein(300, 460, 700, (230, 160, 90), .5)]; e = E(1.0); f = form(540, 520, 1.22); p = e.f(f([(-90, 190), (-280, 260), (-390, 420), (-430, 1300), (430, 1300), (390, 420), (280, 260), (90, 190)]), (34, 28, 40)); e.in_(p, f([(60, 100), (60, 1300), (600, 1300), (600, 100)]), SCHWARZ, False); [e.f(f([(v * 70, 200), (v * 230, 250), (v * 200, 440), (v * 110, 440)]), HERMELIN if v < 0 else SILBER2) for v in (-1, 1)]; [e.f(f([(-x, y), (-x + 8, y + 34), (-x - 8, y + 34)]), SCHWARZ, False) for x, y in ((130, 290), (170, 370), (120, 430))]
    e.s(f([(-190, 260), (-90, 360), (0, 390), (90, 360), (190, 260)]), 18 * f.s, GOLD, True, False); e.f(f([(-54, 140), (54, 140), (60, 250), (-60, 250)]), ROSIG2, False); kopf(e, f, 1, (214, 172, 146), (128, 86, 74), .92, "eng", "schmal", (120, 112, 110), True); k = e.f(f([(-108, 40), (-134, -20), (-140, -110), (-120, -200), (0, -236), (120, -200), (140, -110), (134, -20), (108, 40), (104, -70), (0, -106), (-104, -70)]), (18, 14, 22)); e.s(f([(-128, -110), (-108, -190), (-20, -222)]), 8 * f.s, SILBER3); L.append(e)
    s = E(1.15, weg=lambda t: (0, 60 - 60 * weich(t / .7), 1, .01 * math.sin(4 * t), 1), mitte=(540, 1000)); q = s.f([(210, 850), (870, 850), (850, 1300), (230, 1300)], (222, 202, 160), False); s.in_(q, [(640, 800), (640, 1300), (900, 1300), (900, 800)], (160, 136, 98), False); [s.s([(280, y), (800 - (i % 3) * 60, y)], 6, (96, 70, 56), False, False) for i, y in enumerate(range(930, 1200, 36))]; [s.f([(190, y - 26), (890, y - 26), (890, y + 26), (190, y + 26)], (180, 156, 112), False) for y in (850,)]; [s.f(kreis(x, 850, 22, 32), GOLD2) for x in (184, 896)]
    for v, x in ((-1, 260), (1, 820)): [s.f(kreis(x + q * 30 * -v, 868 + abs(q - 1) * 6, 18, 44), (214, 172, 146) if v < 0 else (128, 86, 74)) for q in range(4)]
    L.append(s); return L


def a11():  # verbrennen oder enthaupten
    t0 = seit("verbrennen oder", "enthaupten"); L = [grund((62, 30, 26), (10, 7, 12), 25, .6), E(.2, True, flacker=.3).schein(270, 760, 620, (255, 130, 40), .8)]; a = E(.9); a.f([(246, 1090), (246, 330), (294, 330), (294, 1090)], (58, 36, 28), False); a.s([(252, 336), (252, 1080)], 8, (150, 84, 42), False, False); [a.s([(238, y), (302, y + 16)], 9, SILBER2, False, False) for y in (520, 545, 700, 725)]; [a.s([(270 + math.cos(q) * 210, 1100 - abs(math.sin(q)) * 60), (270 - math.cos(q) * 120, 960)], 26, (74, 44, 30), False, False) for q in np.linspace(.1, 3.0, 9)]; L.append(a)
    for j in range(3):
        fl = E(1.0 + .05 * j, weg=lambda t, j=j: (6 * math.sin(9 * t + j * 2), 0, 1 + .06 * math.sin(11 * t + j * 2.1), .02 * math.sin(7 * t + j), 1), mitte=(270, 1090)); r = np.random.default_rng(j + 4)
        for i in range(6): q = form(110 + i * 64 + r.uniform(-20, 20), 1090, r.uniform(1.5, 2.6) * (1.25 - .3 * j)); fl.f(q([(-30, 6), (-34, -40), (-14, -84), (-10, -130), (12, -96), (22, -140), (36, -60), (28, 6)]), ((196, 60, 20), (238, 120, 34), (255, 214, 120))[j])
        L.append(fl)
    d = E(1.2); d.f([(540, -60), (1140, -60), (1140, 1990), (540, 1990)], (24, 18, 38), False); L.append(d); L.append(E(1.2, True).schein(820, 520, 460, (150, 130, 220), .6))
    s = E(1.25, mitte=(820, 620), weg=lambda t: (0, -900 * (1 - weich((t - t0 + .12) / .22)), 1, 0, 1)); schwert(s, form(820, 280, 1.0, dreh=math.pi), 660); L.append(s); k = E(1.22); q = k.f([(660, 1120), (690, 950), (960, 950), (990, 1120)], (92, 64, 58), False); k.f(kreis(825, 950, 136, 30), (150, 110, 92)); k.s([(690, 950), (825, 976), (960, 950)], 5, (92, 64, 58)); L.append(k); m = E(1.3); m.s([(540, -60), (540, 1900)], 14, GOLD2, False, False); L.append(m); return L


def a13():  # das Schwert
    L = [himmel(1.2, 29), E(.2, True).schein(540, 560, 720, (170, 150, 240), .75)]; r = E(.4); [r.s([(540 + 170 * math.sin(a), 560 - 170 * math.cos(a)), (540 + 900 * math.sin(a), 560 - 900 * math.cos(a))], 10, (92, 72, 130)) for a in np.linspace(0, 6.28, 25)[:-1]]; L.append(r)
    s = E(1.1, mitte=(540, 700), weg=lambda t: (0, 30 - 30 * weich(t / .5), 1 + .02 * t, 0, 1)); schwert(s, form(540, 920, 1.2), 690); L.append(s); g = E(1.2, True, weg=lambda t: (0, 640 - 900 * weich(t / 1.6), 1, 0, 1)); g.schein(524, 480, 170, (255, 250, 255), 1.0); L.append(g); return L


def a14():  # der Henker kommt durch den Nebel
    L = [himmel(1.7, 31, (92, 84, 124), (20, 16, 32)), E(.2, True).schein(540, 640, 700, (190, 180, 240), .75)]; b = E(.4); b.f([(-60, 990), (200, 900), (420, 960), (700, 890), (1140, 980), (1140, 1990), (-60, 1990)], (52, 44, 76)); [(b.s([(x, y), (x + 6, y - h)], 11, (40, 33, 60)), [b.s([(x + 4, y - h * q), (x + v * h * .3, y - h * (q + .24))], 6, (40, 33, 60)) for v in (-1, 1) for q in (.5, .7)]) for x, y, h in ((110, 930, 340), (970, 930, 400), (860, 910, 220))]; L.append(b); c = E(.7); c.f([(-60, 1090), (400, 1060), (1140, 1090), (1140, 1990), (-60, 1990)], (26, 21, 40)); L.append(c)
    e = E(1.05, mitte=(540, 1080), weg=lambda t: (0, 8 * abs(math.sin(4 * t)), .86 + .07 * t, .015 * math.sin(4 * t), 1)); henker(e, form(540, 760, 1.62), 1, ((52, -80), (56, -10)), -.62, SILBER, 330); L.append(e); return L


def a15():  # Anne und ihr Wächter
    L = []; zelle(L, 33, 540); li = E(1.1, True, flacker=.2).schein(540, 900, 520, GLUT, .3); e = E(1.0); f = form(800, 640, 1.08); p = e.f(f([(-80, 200), (-250, 260), (-330, 400), (-350, 1300), (350, 1300), (330, 400), (250, 260), (80, 200)]), (112, 30, 38)); e.in_(p, f([(70, 180), (80, 1300), (600, 1300), (600, 180)]), (52, 14, 22), False); [e.s(f([(x, 300), (x, 1200)]), 12 * f.s, GOLD2, False, False) for x in (-190, -60)]; e.f(f([(-60, 140), (60, 140), (70, 250), (-70, 250)]), ROSIG2, False); kopf(e, f, 1, ROSIG, ROSIG2, 1.08, "offen", "schmal", (130, 122, 120), True, -12); e.f(f([(-118, 40), (-96, 88), (-40, 100), (0, 92), (40, 100), (96, 88), (118, 40), (104, 150), (50, 236), (0, 256), (-50, 236), (-104, 150)]), (150, 144, 146)); e.f(f([(-34, 126), (0, 120), (34, 126), (0, 136)]), (120, 46, 46)); e.f(f([(-170, -84), (-150, -180), (0, -226), (150, -180), (170, -84), (0, -120)]), (40, 26, 44)); L.append(e)
    a = E(1.1); anne(a, form(300, 640, 1.08), -1, "offen", "ernst", blickx=12); L.append(a); L.append(li); return L


def a16():  # Zitat 1
    L = []; zelle(L, 35, 850); e = E(1.0, weg=lambda t: (0, 0, 1 + .014 * t, 0, 1), mitte=(540, 600)); anne(e, form(500, 400, 1.16), 1, "eng", "ernst", kette=False); L.append(e); t0 = seit("Ich hörte", "kleinen"); s = E(1.2, True, weg=lambda t: (-500 + 900 * weich((t - t0 + .6) / 1.1), 0, 1, 0, 1 if t > t0 - .7 else 0)); s.schein(540, 700, 130, (255, 246, 255), .9, .35); L.append(s); return L


def haende(e, f, seite=1):
    for v in (-1, 1):
        c, d = (BLASS, BLASS2) if v != seite else (mal(BLASS2, 1.05), mal(BLASS2, .6)); e.s(f([(v * 330, 560), (v * 236, 440), (v * 150, 322)]), 92 * f.s, VIO2 if v != seite else VIO3, True, False); e.s(f([(v * 190, 380), (v * 140, 310)]), 84 * f.s, SILBER if v != seite else SILBER2, True, False)
        e.f(f([(v * 176, 340), (v * 120, 372), (v * 62, 330), (v * 50, 230), (v * 96, 196), (v * 146, 250)]), c)
        for i in range(4): y = 208 + i * 32; e.s(f([(v * 110, y + 24), (v * 58, y + 2), (v * (12 - i * 1.5), y + 8)]), 36 * f.s, SCHWARZ, True, False); e.s(f([(v * 110, y + 24), (v * 58, y + 2), (v * (13 - i * 1.5), y + 8)]), 28 * f.s, c, True, False); e.f(f(kreis(v * (17 - i * 1.5), y + 7, 8, 7)), mal(c, 1.12) if v != seite else c)
        e.s(f([(v * 126, 250), (v * 92, 196), (v * 66, 152)]), 34 * f.s, SCHWARZ, True, False); e.s(f([(v * 126, 250), (v * 92, 196), (v * 68, 154)]), 26 * f.s, c, True, False)


def a18():  # die Hände um den Hals, dann das Lachen
    t0 = seit("Dann legt", "Und lacht", 1); L = [himmel(1.3, 37), E(.2, True, flacker=.1).schein(420, 420, 800, (160, 110, 220), .6)]; sch = lambda t: 5 * math.sin(14 * t) * (t > t0)
    for m, an in (("ernst", lambda t: 1 if t < t0 else 0), ("lach", lambda t: 1 if t >= t0 else 0)): e = E(1.05, weg=lambda t, an=an: (0, sch(t), 1 + .05 * (t >= t0), 0, an(t)), mitte=(540, 700)); anne(e, form(540, 540, 1.45), 1, "offen", m, kette=False); L.append(e)
    h = E(1.06, weg=lambda t: (0, 260 * (1 - weich(t / .9)) + sch(t), 1 + .05 * (t >= t0), 0, 1), mitte=(540, 700)); haende(h, form(540, 540, 1.45)); L.append(h); return L


def a19():  # die Stufen zum Schafott
    L = [himmel(1.7, 39, (104, 84, 130), (22, 16, 32)), E(.2, True).schein(700, 420, 700, (200, 180, 240), .6)]; b = E(.3); tower(b, 330, 830, .8, (60, 48, 86), (124, 106, 160)); L.append(b); s = E(.8); schafott(s, 800, 620, 1140, 1200)
    for i in range(6): x = 620 - (i + 1) * 78; y = 800 + (i + 1) * 50; s.f([(x, y), (640, y), (640, 1990), (x, 1990)], mal((74, 56, 62), 1 - .06 * i), False); s.s([(x, y), (x + 80, y)], 9, SILBER2, False, False)
    L.append(s); h = E(.95); henker(h, form(930, 556, 1.15), -1, ((46, -80), (50, 0)), 0, SILBER2, 250); L.append(h)
    e = E(1.05, weg=lambda t: (-64 + 78 * t * .62, 46 - 50 * t * .62 - 8 * abs(math.sin(4.2 * t)), 1, 0, 1)); dame(e, form(400, 742, 1.12), VIO, 1, licht=SILBER, pelz=True); L.append(e); m = E(1.3, unschaerfe=1); menge(m, 1070, 9, 78, (9, 7, 14), 5, 0, licht=(80, 66, 110)); L.append(m); return L


def a20():  # die Menge wartet, sie steht oben
    L = [himmel(1.7, 41, (104, 84, 130), (22, 16, 32)), E(.2, True).schein(540, 460, 640, (210, 190, 250), .8)]; b = E(.3); tower(b, 540, 800, .92, (56, 45, 82), (118, 100, 154)); L.append(b); s = E(.8); schafott(s, 800, 200, 880, 1000); L.append(s); e = E(.9); dame(e, form(480, 562, 1.18), VIO, 1, licht=SILBER, pelz=True); henker(e, form(740, 556, 1.15), -1, ((46, -80), (50, 0)), 0, SILBER2, 250); L.append(e)
    m = E(1.15); menge(m, 960, 8, 86, (17, 13, 25), 7, .1, licht=(96, 80, 130)); L.append(m); m = E(1.4, unschaerfe=1); menge(m, 1090, 5, 130, (7, 5, 11), 9, 0, licht=(64, 52, 90)); [(m.s([(x, 1200), (x + 10, 640)], 12, (30, 22, 32), False, False), m.f([(x - 16, 660), (x + 10, 540), (x + 60, 610), (x + 24, 680)], SILBER2, False)) for x in (120, 960)]; L.append(m); return L


def a21():  # Zitat 2, die Rede
    L = [himmel(1.5, 43, (96, 74, 128)), E(.2, True).schein(540, 380, 760, (200, 170, 250), .7)]; b = E(.3); tower(b, 170, 800, .62, (56, 45, 82), (118, 100, 154)); tower(b, 930, 800, .62, (56, 45, 82), (118, 100, 154)); L.append(b); v = E(.5, weg=lambda t: (30 * t, 6 * math.sin(5 * t), 1, 0, 1)); [rabe(v, *q) for q in ((130, 220, .8), (880, 260, .9))]; L.append(v)
    e = E(1.0, weg=lambda t: (0, 0, 1 + .012 * t, 0, 1), mitte=(540, 500)); anne(e, form(540, 420, 1.14), 1, "offen", "auf", kette=False, pelz=True, farbe=(70, 66, 84)); L.append(e); return L


def a22():  # die Zuhörenden
    L = [himmel(1.0, 45), E(.2, True, flacker=.08).schein(300, 300, 800, (180, 150, 230), .6)]; tl = ((150, 300, .74, 1), (900, 290, .76, 0), (530, 250, .70, 1), (300, 560, .98, 0), (790, 570, 1.0, 1))
    for i, (x, y, s, mann) in enumerate(tl):
        e = E(.6 + .1 * i, weg=lambda t, i=i: (0, 5 * math.sin(1.4 * t + i), 1, .01 * math.sin(t + i), 1), mitte=(x, y + 200)); f = form(x, y, s); k = .55 + .1 * i; c = mal(((96, 60, 60), (70, 60, 96), (80, 80, 70), (120, 100, 130), (96, 62, 48))[i], k)
        p = e.f(f([(-70, 190), (-240, 270), (-320, 460), (-340, 1300), (340, 1300), (320, 460), (240, 270), (70, 190)]), c); e.in_(p, f([(60, 100), (70, 1300), (500, 1300), (500, 100)]), mal(c, .4), False); e.f(f([(-54, 140), (54, 140), (60, 260), (-60, 260)]), mal(BLASS2, k), False)
        if not mann: e.f(f(sp([(0, -214), (120, -180), (160, -60), (156, 120), (110, 270), (40, 270)])), mal(PERLE, k * .95))
        kopf(e, f, 1, mal(ROSIG, k), mal(ROSIG2, k), 1.0 + .1 * mann, "offen", "schmal", mal((90, 60, 40), k), i in (0, 4), (6, -6, 0, 6, -6)[i])
        if mann: e.f(f([(-160, -90), (-150, -190), (0, -236), (150, -190), (160, -90), (0, -128)]), mal((60, 40, 56), k)); e.f(f([(-112, 60), (-50, 100), (0, 94), (50, 100), (112, 60), (90, 170), (0, 240), (-90, 170)]), mal((96, 62, 40), k)); e.s(f([(-34, 128), (0, 124), (34, 128)]), 8 * f.s, SCHWARZ)
        else: e.f(f([(-120, 20), (-124, -100), (0, -176), (124, -100), (120, 20), (92, -80), (0, -126), (-92, -80)]), mal(PERLE, k * .8)); e.f(f([(-46, 34), (-40, 66), (-50, 74), (-54, 60)]), (190, 200, 230))
        L.append(e)
    return L


def a23():  # sie kniet
    L = [himmel(1.8, 47, (112, 88, 146), (20, 15, 30)), E(.2, True).schein(480, 560, 700, (210, 180, 250), .85)]; s = E(.7); schafott(s, 1050, -80, 1160, 900); L.append(s); h = E(.95); henker(h, form(800, 740, 1.72), -1, ((56, -90), (70, -10)), -.18, SILBER, 330); L.append(h)
    e = E(1.05, weg=lambda t: (0, -96 * (1 - weich(t / .8)), 1, 0, 1)); dame(e, form(330, 870, 1.62), VIO, -1, True, ((42, -90), (58, -116)), licht=SILBER); L.append(e); return L


def a24():  # die Augenbinde
    L = [himmel(1.1, 49), E(.2, True).schein(420, 460, 720, (180, 140, 230), .6)]; e = E(1.05); f = form(540, 560, 1.42); anne(e, f, 1, "keine", "ernst", kette=False, binde=True); L.append(e)
    for v in (-1, 1):
        h = E(1.1, weg=lambda t, v=v: (v * (18 + 26 * math.sin(2.6 * t)), 0, 1, 0, 1)); c, d = (BLASS, BLASS2) if v < 0 else (BLASS2, mal(BLASS2, .55)); h.s([(540 + v * 172, 548), (540 + v * 250, 556)], 60, PERLE if v < 0 else SILBER2, False, False); h.s([(540 + v * 600, 860), (540 + v * 420, 690), (540 + v * 330, 610)], 130, (120, 110, 140) if v < 0 else (50, 44, 66), True, False); h.f(kreis(540 + v * 290, 580, 66, 60), c); [(h.s([(540 + v * 320, 556 + i * 28), (540 + v * 262, 540 + i * 24), (540 + v * 226, 556 + i * 20)], 30, d, True, False), h.s([(540 + v * 320, 552 + i * 28), (540 + v * 262, 536 + i * 24), (540 + v * 228, 552 + i * 20)], 23, c, True, False)) for i in range(4)]; L.append(h)
    return L


def a25():  # ein einziger Hieb: Lichtschnitt, die Perlen springen
    t0 = seit("Ein einziger", "Hieb"); L = [grund((120, 88, 168), (30, 20, 48), 51, .5), E(.2, True).schein(540, 600, 800, (230, 200, 255), .8)]; h = E(.8, mitte=(620, 760), weg=lambda t: (0, 0, 1, -.10 * weich((t - t0 + .5) / .4) + .16 * weich((t - t0) / .12), 1 if t < t0 + .1 else 0)); henker(h, form(620, 860, 2.1), -1, ((86, -190), (60, -260)), .9, PERLE, 330); L.append(h)
    d = E(.9, weg=lambda t: (0, 0, 1, 0, 1 if t >= t0 + .02 else 0)); d.f([(-300, -300), (1400, -300), (1400, 2200), (-300, 2200)], (16, 10, 24), False); L.append(d); L.append(E(.92, True, weg=lambda t: (0, 0, 1, 0, weich((t - t0) / .05) * (1 - .55 * weich((t - t0 - .1) / 1.2)))).schein(540, 600, 640, (170, 130, 240), .8))
    c = E(1.0, mitte=(540, 600), weg=lambda t: (0, 0, .4 + .6 * weich((t - t0) / .1), 0, 1 if t >= t0 else 0)); c.f([(-80, 760), (540, 586), (1160, 420), (560, 622)], (255, 252, 255), False); c.s([(-80, 790), (540, 616), (1160, 440)], 7, (180, 140, 240)); L.append(c); r = np.random.default_rng(6)
    for i in range(16):
        vx, vy, x0 = r.uniform(-420, 420), r.uniform(-760, -160), 540 + (i - 7.5) * 15; g = E(1.1 + .02 * i, mitte=(x0, 600), weg=lambda t, vx=vx, vy=vy: (vx * max(0, t - t0), vy * max(0, t - t0) + 620 * max(0, t - t0) ** 2, 1, 0, 1 if t >= t0 else 0)); perlen(g, [(x0 - 1, 600), (x0, 600), (x0 + 1, 600)], r.uniform(15, 26), n=1); L.append(g)
    return L


def a26():  # die Pfeilkiste
    L = [himmel(.9, 53), E(.2, True, flacker=.12).schein(540, 480, 700, (200, 160, 220), .55)]; li = E(1.2, True, flacker=.2); g = E(.8)
    for x, b, c in ((150, 1, (72, 68, 90)), (930, -1, (60, 52, 80))): dame(g, form(x, 770, 1.6), c, b, arme=((38, -100), (52, -160)))
    L.append(g); e = E(1.05); q = e.f([(180, 860), (900, 860), (960, 960), (120, 960)], (36, 24, 28), False); e.f([(210, 874), (870, 874), (916, 948), (164, 948)], (12, 9, 14), False); w = e.f([(230, 940), (290, 890), (420, 876), (640, 872), (800, 892), (850, 940)], PERLE); e.in_(w, [(200, 920), (900, 915), (900, 960), (200, 960)], SILBER2, False); [e.s([(x, 936), (x + 30, 884)], 6, SILBER2) for x in (330, 430, 540, 650, 740)]
    p = e.f([(120, 960), (960, 960), (940, 1160), (140, 1160)], (112, 72, 50), False); e.in_(p, [(560, 940), (560, 1200), (1000, 1200), (1000, 940)], (74, 46, 38), False); [e.s([(124, y), (956, y)], 6, (50, 30, 26), False, False) for y in (1024, 1090)]; [e.f([(x, 956), (x + 34, 956), (x + 34, 1164), (x, 1164)], SILBER3, False) for x in (220, 830)]; e.s([(120, 960), (960, 960)], 12, (176, 120, 80), False, False); L.append(e)
    a = E(1.15)      # herausgenommene Pfeile, an die Kiste gelehnt
    for i, x in enumerate((330, 420, 510, 600, 690)):
        f = form(x, 1130, 1.0, dreh=(i - 2) * .16); a.s(f([(0, 0), (0, -560)]), 13, (190, 146, 96), False, False); a.f(f([(-22, -550), (0, -620), (22, -550), (0, -566)]), SILBER, False); [a.f(f([(0, -20 - k * 4), (v * 26, 6), (v * 26, -84), (0, -112)]), PERLE if v < 0 else SILBER2, False) for v in (-1, 1) for k in (0,)]
    L.insert(2, a); kerze(e, li, 90, 960, 180, 24, .4, 320); kerze(e, li, 990, 960, 180, 24, .4, 320); L.append(li); return L


def a27():  # Verlobung am nächsten Tag
    L = [himmel(1.2, 55, (120, 74, 60)), E(.2, True, flacker=.1).schein(540, 560, 800, (255, 200, 110), .7)]; g = E(.7); heinrich(g, form(270, 420, .92), -1, blickx=12); jane(g, form(830, 450, .86), 1); L.append(g); e = E(1.1, weg=lambda t: (-150 + 150 * weich(t / 1.0), 0, 1, 0, 1)); h = E(1.12, weg=lambda t: (150 - 150 * weich(t / 1.0), 0, 1, 0, 1))
    h.s([(1200, 1030), (960, 990), (800, 960)], 130, (150, 138, 160), True, False); h.s([(860, 976), (720, 950)], 92, BLASS2, True, False); [(h.s([(740, 916 + i * 26), (640, 906 + i * 30), (560, 930 + i * 26)], 34, SCHWARZ, True, False), h.s([(740, 916 + i * 26), (640, 906 + i * 30), (562, 930 + i * 26)], 26, BLASS, True, False)) for i in range(4)]
    e.s([(-120, 1030), (130, 1000), (290, 970)], 170, (116, 30, 44), True, False); e.s([(240, 990), (380, 960)], 124, HERMELIN, True, False); e.s([(330, 972), (470, 960)], 112, ROSIG, True, False); [(e.s([(460, 922 + i * 28), (540, 916 + i * 28), (600, 940 + i * 22)], 38, SCHWARZ, True, False), e.s([(460, 922 + i * 28), (540, 916 + i * 28), (600, 940 + i * 22)], 30, ROSIG if i < 3 else ROSIG2, True, False)) for i in range(4)]
    L += [h, e]; r = E(1.2); r.s(kreis(622, 905, 24, 28) + [(646, 905)], 11, GOLD, True, False); r.f([(606, 876), (622, 850), (640, 876), (622, 892)], (120, 190, 255), False); L.append(r); L.append(E(1.25, True, flacker=.4).schein(622, 868, 130, (255, 240, 200), .9)); return L


def kind(e, f, seite=1, mund="ernst", augen="offen"):
    """Elisabeth als kleines Kind: rotes Haar, weiße Haube, runde Stirn"""
    p = e.f(f([(-60, 170), (-160, 220), (-200, 360), (-250, 1300), (250, 1300), (200, 360), (160, 220), (60, 170)]), (150, 96, 40)); e.in_(p, f([(50, 100), (50, 1300), (400, 1300), (400, 100)]), (76, 46, 28), False); e.rillen(p, .2, 26 * f.s, 7 * f.s, SCHWARZ, 1, .6, 3); e.f(f([(-110, 190), (0, 170), (110, 190), (90, 262), (0, 282), (-90, 262)]), PERLE)
    q = e.f(f(sp([(0, -186), (100, -160), (140, -60), (134, 40), (96, 128), (40, 172), (0, 180)])), BLASS); e.in_(q, f([(50, -220), (56, 0), (30, 220), (240, 220), (240, -220)]), BLASS2); e.in_(q, f([(104, -220), (110, 0), (76, 220), (240, 220), (240, -220)]), SCHWARZ)
    for v in (-1, 1): a = v * 54; e.f(f(kreis(a, 14, 32, 30)), SCHWARZ); e.f(f(kreis(a, 15, 26, 23)), (246, 240, 230)); e.f(f(kreis(a, 12, 15, 17)), SCHWARZ); e.f(f(kreis(a - 5, 5, 5)), (255, 255, 250)); e.s(f([(v * 24, -34), (a, -44), (v * 88, -30)]), 8 * f.s, ROTHAAR)
    e.s(f([(-10, 66), (2, 74), (14, 66)]), 8 * f.s, BLASS2); e.f(f([(-26, 112), (0, 104), (26, 112), (0, 126)]), (160, 56, 60)); e.s(f([(-28, 113), (0, 114), (28, 113)]), 5 * f.s, SCHWARZ)
    h = e.f(f([(-136, 40), (-156, -60), (-116, -160), (0, -212), (116, -160), (156, -60), (136, 40), (118, -50), (70, -110), (0, -128), (-70, -110), (-118, -50)]), ROTHAAR); [e.s(f([(x * .3, -190), (x, -140 + abs(x) * .1), (x * 1.35, -60 + abs(x) * .3)]), 6 * f.s, mal(ROTHAAR, .5)) for x in (-90, -56, 56, 90)]; e.f(f([(-146, -76), (-124, -190), (0, -250), (124, -190), (146, -76), (90, -146), (0, -172), (-90, -146)]), PERLE); e.s(f([(-142, -84), (-88, -150), (0, -176), (88, -150), (142, -84)]), 9 * f.s, GOLD, True, False)


def a28():  # das Kind bleibt zurück
    L = [himmel(1.0, 57), E(.2, True).schein(300, 380, 700, (190, 160, 230), .55)]; w = E(.35); w.f([(90, 700), (90, 220), (270, 220), (270, 700)], (150, 144, 186), False); [w.f([(x, 700), (x, 220), (x + 12, 220), (x + 12, 700)], (22, 17, 32), False) for x in (84, 174, 264)]; w.f([(84, 450), (276, 450), (276, 462), (84, 462)], (22, 17, 32), False); L.append(w); e = E(1.05); kind(e, form(560, 610, 1.4)); L.append(e)
    f = form(700, 1010, .9, dreh=.12); e.f(f([(-60, -40), (60, -40), (110, 200), (-110, 200)]), VIO); e.f(f(kreis(0, -86, 44, 50)), BLASS); e.f(f([(-52, -84), (-46, -140), (0, -160), (46, -140), (52, -84), (30, -116), (-30, -116)]), RABE); [e.f(f(kreis(v * 16, -88, 5)), SCHWARZ) for v in (-1, 1)]; e.s(f([(-42, -108), (0, -140), (42, -108)]), 8, GOLD, True, False); [e.s([(560, 1090 + i * 24), (650, 1060 + i * 22), (720, 1050 + i * 24)], 24, BLASS, True, False) for i in range(3)]; return L


def a29():  # Heinrich wendet sich ab, das Kind steht in seinem Schatten
    L = [himmel(1.4, 59, (110, 70, 84)), E(.2, True).schein(620, 560, 720, (240, 180, 150), .65)]; b = E(.6); b.f([(-60, 1070), (1140, 1070), (1140, 1990), (-60, 1990)], (34, 24, 40), False); b.f([(330, 1072), (760, 1072), (1100, 1400), (100, 1400)], (12, 9, 16), False); L.append(b)
    r = E(1.0, weg=lambda t: (16 * t, 5 * abs(math.sin(4 * t)), 1 - .012 * t, 0, 1), mitte=(400, 1070)); f = form(380, 690, 1.75); q = r.f(f([(-60, -190), (-150, -150), (-190, 0), (-180, 216), (180, 216), (190, 0), (150, -150), (60, -190)]), (92, 26, 38)); r.in_(q, f([(20, -200), (30, 230), (260, 230), (260, -200)]), (44, 13, 22), False); [r.s(f([(x * .7, -150), (x, 40), (x * 1.06, 212)]), 8, (34, 10, 18)) for x in (-130, -80, -30, 40, 90)]; r.f(f([(-120, -176), (0, -200), (120, -176), (140, -120), (0, -90), (-140, -120)]), (92, 64, 44)); [r.s(f([(x, -168), (x * 1.08, -118)]), 9, (44, 30, 24)) for x in range(-110, 111, 22)]
    r.f(f(kreis(0, -232, 48, 50)), ROTHAAR); r.f(f([(-104, -240), (-86, -284), (0, -300), (86, -284), (104, -240), (0, -256)]), (22, 16, 28)); r.f(f([(60, -270), (110, -330), (20, -350), (-60, -330), (20, -310), (50, -286)]), PERLE); L.append(r)
    k = E(1.1); f = form(850, 900, .98); q = k.f(f([(-28, -76), (-46, -20), (-84, 172), (84, 172), (46, -20), (28, -76)]), (170, 108, 44)); k.in_(q, f([(10, -90), (14, 190), (120, 190), (120, -90)]), (86, 52, 28), False); k.f(f(kreis(0, -116, 42, 44)), BLASS); k.f(f([(-46, -100), (-50, -150), (0, -174), (50, -150), (46, -100), (30, -138), (-30, -138)]), ROTHAAR); [k.f(f(kreis(v * 13 - 6, -114, 5, 6, 8)), SCHWARZ) for v in (-1, 1)]; k.s(f([(-14, -89), (-5, -93), (4, -89)]), 6, (120, 50, 50)); [(k.s(f([(v * 34, -50), (v * 56, 10), (v * 44, 50)]), 21, (190, 124, 54), True, False), k.f(f(kreis(v * 43, 56, 11)), BLASS)) for v in (-1, 1)]; k.f(f([(-34, -72), (0, -60), (34, -72), (24, -48), (-24, -48)]), PERLE); L.append(k); return L


def krone(e, f):
    e.f(f([(-120, 0), (-146, -120), (-84, -64), (-56, -160), (-18, -74), (0, -184), (18, -74), (56, -160), (84, -64), (146, -120), (120, 0)]), GOLD, False); e.f(f([(20, 0), (18, -74), (56, -160), (84, -64), (146, -120), (120, 0)]), GOLD2, False); e.f(f([(-124, -6), (124, -6), (120, 34), (-120, 34)]), GOLD, False); [e.f(f(kreis(x, 14, 12)), BLUT if i % 2 else (70, 110, 200)) for i, x in enumerate((-92, -46, 0, 46, 92))]; [e.f(f(kreis(x, y, 13)), PERLE) for x, y in ((-146, -124), (-56, -166), (0, -192), (56, -166), (146, -124))]


def a30():  # ihr Schatten trägt schon die Krone
    L = [grund((150, 104, 60), (30, 18, 30), 61, .45), E(.2, True, flacker=.1).schein(620, 480, 820, (255, 210, 130), .7)]; s = E(.4, unschaerfe=4, mitte=(640, 1080), weg=lambda t: (0, 0, .55 + .45 * weich(t / 2.0), 0, .92)); c = (30, 16, 40); f = form(640, 560, 1.5); s.f(f([(-60, 120), (-220, 190), (-190, 330), (-330, 420), (-420, 700), (420, 700), (330, 420), (190, 330), (220, 190), (60, 120)]), c); s.f(f(kreis(0, 130, 190, 62)), c); s.f(f(kreis(0, 0, 92, 124)), c); s.f(f(kreis(0, -60, 112, 92)), c); g = f([(0, -118)])[0]; q = form(g[0], g[1], 1.2); s.f(q([(-120, 34), (-146, -120), (-84, -64), (-56, -160), (-18, -74), (0, -184), (18, -74), (56, -160), (84, -64), (146, -120), (120, 34)]), c, False); L.append(s)
    b = E(.7); b.f([(-60, 1080), (1140, 1080), (1140, 1990), (-60, 1990)], (40, 25, 38), False); b.s([(-60, 1080), (1140, 1080)], 9, GOLD2, False, False); L.append(b); k = E(1.1); f = form(330, 890, 1.15); q = k.f(f([(-28, -76), (-46, -20), (-84, 172), (84, 172), (46, -20), (28, -76)]), (196, 126, 50)); k.in_(q, f([(10, -90), (14, 190), (120, 190), (120, -90)]), (104, 62, 34), False); k.f(f(kreis(0, -116, 42, 44)), BLASS); k.f(f([(-46, -100), (-50, -150), (0, -174), (50, -150), (46, -100), (30, -138), (-30, -138)]), ROTHAAR); [k.f(f(kreis(v * 13 + 2, -114, 5, 6, 8)), SCHWARZ) for v in (-1, 1)]; k.s(f([(-8, -89), (1, -93), (10, -89)]), 6, (120, 50, 50)); [(k.s(f([(v * 34, -50), (v * 56, 10), (v * 44, 50)]), 24, (214, 142, 62), True, False), k.f(f(kreis(v * 43, 56, 11)), BLASS)) for v in (-1, 1)]; k.f(f([(-34, -72), (0, -60), (34, -72), (24, -48), (-24, -48)]), PERLE); L.append(k); return L


def a31():  # Elisabeth die Erste
    L = [himmel(1.5, 63, (112, 74, 120)), E(.2, True).schein(540, 520, 820, (255, 210, 130), .8)]; r = E(.4); [r.s([(540 + 300 * math.sin(a), 560 - 300 * math.cos(a)), (540 + 900 * math.sin(a), 560 - 900 * math.cos(a))], 13, GOLD2) for a in np.linspace(0, 6.28, 33)[:-1]]; L.append(r); e = E(1.05, weg=lambda t: (0, 0, 1 + .012 * t, 0, 1), mitte=(540, 600)); f = form(540, 590, 1.24)
    p = e.f(f([(-120, 240), (-330, 290), (-430, 460), (-400, 700), (-300, 760), (-420, 1300), (420, 1300), (300, 760), (400, 700), (430, 460), (330, 290), (120, 240)]), (34, 24, 42)); e.in_(p, f([(90, 200), (60, 1300), (600, 1300), (600, 200)]), SCHWARZ, False); [e.f(f([(x, y - 22), (x + 16, y), (x, y + 22), (x - 16, y)]), GOLD if x < 60 else GOLD2, False) for x in (-300, -200, -100, 100, 200, 300) for y in (420, 520, 620)]
    n = 30        # Halskrause aus Falten
    for i in range(n): a = 6.283 * i / n; e.f(f([(80 * math.cos(a - .05), 120 + 40 * math.sin(a - .05)), (262 * math.cos(a - .10), 130 + 196 * math.sin(a - .10)), (274 * math.cos(a), 130 + 206 * math.sin(a)), (262 * math.cos(a + .10), 130 + 196 * math.sin(a + .10)), (80 * math.cos(a + .05), 120 + 40 * math.sin(a + .05))]), PERLE if math.cos(a) < .25 else SILBER2, False); e.s(f([(84 * math.cos(a + .1), 120 + 44 * math.sin(a + .1)), (258 * math.cos(a + .1), 130 + 192 * math.sin(a + .1))]), 5 * f.s, SILBER3, False)
    h = e.f(f(sp([(0, -262), (90, -240), (146, -160), (150, -60), (120, 20), (60, 0)])), ROTHAAR); kopf(e, f, 1, (244, 226, 212), (170, 128, 120), .94, "eng", "ernst", ROTHAAR); h = e.f(f([(-108, 20), (-150, -40), (-152, -160), (-90, -240), (0, -262), (90, -240), (152, -160), (150, -40), (108, 20), (104, -60), (70, -122), (0, -138), (-70, -122), (-104, -60)]), ROTHAAR); e.in_(h, f([(40, -300), (50, 40), (240, 40), (240, -300)]), mal(ROTHAAR, .5), False); [e.s(f(kreis(x, y, 17) + [(x + 17, y)]), 5 * f.s, mal(ROTHAAR, .45), True, False) for x, y in ((-124, -40), (-130, -90), (-118, -140), (-84, -182), (-36, -206), (16, -206), (66, -190), (110, -150), (128, -96), (124, -44))]
    c = f([(0, -226)])[0]; krone(e, form(c[0], c[1], 1.0)); perlen(e, f([(-170, 326), (-90, 372), (0, 388), (90, 372), (170, 326)]), 11 * f.s, n=17); L.append(e); return L


PLAN = [("a01", None, "staub", ""), ("a02", "London im Jahr", "nebel", "blende"), ("a03", "Anne Boleyn sitzt", "staub", "tinte"), ("a04", "Für sie hat", "staub", "hart"), ("a05", "Doch sie bringt", "staub", "blende"), ("a06", "Jetzt will er", "gold", "hart"),
        ("a07", "Die Anklage", "staub", "hart"), ("a08", "Fünf Männer", "nebel", "tinte"), ("a10", "Ihr eigener", "staub", "hart"), ("a11", "verbrennen oder", "funken", "schlag"), 
        ("a13", "Der König wählt", "gold", "schlag"), ("a14", "Den Henker lässt", "nebel", "blende"), ("a15", "Und Anne sagt", "staub", "tinte"), ("a16", "Ich hörte", "staub", "hart"), ("a18", "Dann legt", "staub", "tinte"),
        ("a19", "Am neunzehnten", "nebel", "blende"), ("a20", "Die Menge wartet", "nebel", "hart"), ("a21", "Ich bin nicht", "staub", "hart"), ("a22", "Und wer über", "staub", "tinte"), ("a23", "Sie kniet", "nebel", "hart"), ("a24", "Man verbindet", "staub", "hart"), ("a25", "Ein einziger", "", "hart"),
        ("a26", "Man legt sie", "staub", "tinte"), ("a27", "Schon am nächsten", "gold", "hart"), ("a28", "Zurück bleibt", "staub", "blende"), ("a29", "Heinrich wollte", "staub", "hart"), ("a30", "Doch dieses", "gold", "tinte"), ("a31", "Elisabeth die", "gold", "schlag")]
ZITATE = [("Ich hörte", "Hals", "Anne Boleyn im Tower", "Brief von William Kingston, Mai 1536"), ("Ich bin nicht", "Beste", "Anne Boleyn auf dem Schafott", "überliefert von John Foxe")]
TITEL = ("a02", [("LONDON", 226, "GARABD.TTF", 116, 24, False), ("ANNO DOMINI 1536", 316, "GARABD.TTF", 44, 9, True)]); SCHLUSS = [("Wer hat hier gewonnen?", 1230, "GARAIT.TTF", 76, 0, False)]
STOESSE = [("Rom gebrochen", 1, 0), ("Ehebruch", 0, 0), ("Inzest", 0, 0), ("Verrat", 0, 0), ("Und lacht", 1, 0), ("einziger Hieb", 1, 0)]; STUMM = {"a07"}; ERSETZEN = {"fünfzehnhundertsechsunddreißig": "1536", "neunzehnten": "19.", "vierundvierzig": "44"}; STICH = (1.0, .97, 1.04)
