"""Michelangelo und die Sixtinische Decke: Lapisblau, Terrakotta und Putzweiß. Eigene Figuren: Michelangelo (von vorn, im Profil, als krummer Maler), Papst Julius, Raffael, Fachmann, Freund, Schüler, Katze mit Kropf, David, Besucher; Gewölbe in Fluchtperspektive, Gerüst, Freskenhände, Prophet."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nacht import *
weich = lambda u: min(1, max(0, u)) ** 2 * (3 - 2 * min(1, max(0, u)))
E = Ebene
mal = lambda c, k: tuple(int(min(255, v * k)) for v in c)
HE = dict(h=(232, 176, 132), s=(160, 94, 70), t=(48, 28, 36), l=(168, 78, 66), b=(44, 30, 32))      # Michelangelo
HP = dict(h=(238, 194, 160), s=(172, 112, 92), t=(56, 28, 38), l=(176, 84, 78), b=(214, 208, 196))      # Papst
HR = dict(h=(246, 206, 166), s=(184, 122, 92), t=(60, 34, 40), l=(196, 92, 84), b=(84, 52, 36))      # Raffael und andere
MA = dict(h=(236, 232, 220), s=(170, 172, 176), t=(74, 82, 100), l=(206, 200, 190), b=(150, 150, 154))      # Marmor
FR = dict(h=(238, 190, 140), s=(196, 128, 92), t=(118, 66, 60), l=(180, 92, 74), b=(110, 62, 50))      # Freskenhaut
LAPIS, LAPIS2 = (40, 86, 168), (16, 32, 84)
TERRA, TERRA2 = (204, 104, 62), (104, 44, 38)
PUTZ, PUTZ2 = (234, 218, 188), (176, 150, 118)
GRUEN, ROSA, OCKER, KUTTE = (92, 138, 96), (222, 146, 128), (222, 164, 78), (116, 92, 84)
ROT, TINTE, PAPIER, PAPIER2 = (192, 44, 40), (34, 28, 36), (242, 230, 198), (184, 162, 126)
BRETT, BRETT2 = (150, 100, 60), (82, 50, 34)
SCHIMMEL = (70, 104, 84)
FB = lambda g: schrift("GARABD.TTF", g)
FK = lambda g: schrift("GARAIT.TTF", g)
_n = lambda s: re.sub(r"[^a-zäöüß0-9 ]", "", s.lower())
_W = json.load(open(Path(__file__).resolve().parent / "worte.json", encoding="utf8")); _w = [_n(x[0]) for x in _W]
def wz(p, v=0): q = _n(p).split(); return _W[next(i for i in range(len(_w)) if _w[i:i + len(q)] == q) + v][1]
seit = lambda szene, p, v=0: wz(p, v) - wz(szene) + .10
lapis = lambda hell=1.0, seed=3: grund(mal((30, 62, 132), hell), mal((92, 84, 120), hell), seed, .42)
terra = lambda hell=1.0, seed=5: grund(mal((198, 104, 66), hell), mal((82, 36, 40), hell), seed, .42)
putz = lambda hell=1.0, seed=7: grund(mal((214, 186, 144), hell), mal((120, 82, 66), hell), seed, .36)
gruen = lambda hell=1.0, seed=9: grund(mal((72, 116, 92), hell), mal((36, 48, 62), hell), seed, .42)
def ft(e, f, x, y, t, g, col=TINTE, extra=0, fo=FB): a = f([(0, 0), (1, 0)]); w = math.degrees(math.atan2(a[1][1] - a[0][1], a[1][0] - a[0][0])); X, Y = f([(x, y)])[0]; e.text((X, Y), t, fo(int(g * f.s)), col, dreh=-w + extra)


def kopf(e, f, C=HE, seite=1, augen="offen", mund="ernst", blickx=0, br=1.0, alt=False, adern=False):
    """Gesicht von vorn, Mitte (0, 0)"""
    s = f.s; b = lambda q: [(x * br, y) for x, y in q]
    for v in (-1, 1): e.f(f([(v * 108 * br, -30), (v * 134 * br, -36), (v * 138 * br, 10), (v * 122 * br, 50), (v * 104 * br, 40)]), C["h"] if v != seite else C["t"])
    p = e.f(f(b(sp([(0, -165), (78, -152), (112, -90), (118, -10), (106, 74), (76, 148), (34, 194), (0, 202)]))), C["h"])
    e.in_(p, f(b([(seite * 40, -220), (seite * 46, -60), (seite * 28, 24), (seite * 48, 90), (seite * 20, 240), (seite * 280, 240), (seite * 280, -220)])), C["s"])
    e.in_(p, f(b([(seite * 92, -220), (seite * 98, -20), (seite * 80, 80), (seite * 52, 240), (seite * 280, 240), (seite * 280, -220)])), C["t"])
    e.rillen(p, .15, 16 * s, 4 * s, C["t"], 1.0 if seite > 0 else 0, .72, 8)
    for v in (-1, 1):
        a = v * 50 * br
        if augen == "zu": e.s(f([(a - 32, -16), (a, 2), (a + 32, -16)]), 10 * s, SCHWARZ); e.s(f([(a - 32, -64), (a, -80), (a + 34, -62)]), 10 * s, C["b"]); continue
        g = {"offen": 1.0, "eng": .52, "gross": 1.5}[augen]; w = 1.18 if augen == "gross" else 1
        el = lambda r1, r2: f([(a + r1 * w * math.cos(q), -14 + r2 * g * math.sin(q)) for q in np.linspace(0, 6.28, 19)[:-1]])
        e.f(el(36, 25), SCHWARZ); e.f(el(30, 19), (246, 240, 228))
        if augen == "gross": [e.s(f([(a + math.cos(q) * 34, -14 + math.sin(q) * 26), (a + math.cos(q + .2) * 24, -14 + math.sin(q + .2) * 18), (a + math.cos(q) * 16, -14 + math.sin(q) * 12)]), 3.5 * s, (200, 40, 36)) for q in (.3, 1.2, 2.2, 3.0, 4.1, 5.3)]
        e.f(f(kreis(a + blickx, -14, 12, 13 * min(1, g * 1.25))), SCHWARZ); e.f(f(kreis(a + blickx - 4, -18, 3.4)), (255, 255, 250))
        h = 14 if augen == "eng" else (-16 if augen == "gross" else 0); e.s(f([(v * 16 * br, -56 + h), (a, -76 + h * .5), (v * 100 * br, -56 - h * .2)]), 13 * s, C["b"]); e.s(f([(a - 26, 24), (a, 30), (a + 26, 22)]), 5 * s, C["s"])
    e.s(f([(seite * 4, -20), (seite * 12, 26), (seite * 20, 50)]), 9 * s, C["t"]); e.f(f([(-30, 58), (-14, 46), (0, 52), (14, 46), (30, 58), (16, 70), (0, 66), (-16, 70)]), C["t"])
    if mund == "lach":
        q = e.f(f(b([(-58, 96), (-30, 104), (0, 106), (30, 104), (58, 96), (44, 134), (0, 152), (-44, 134)])), (40, 10, 16)); e.in_(q, f(b([(-56, 90), (56, 90), (48, 118), (0, 126), (-48, 118)])), (246, 240, 226)); e.s(f(b([(-64, 92), (-30, 100), (0, 102), (30, 100), (64, 92)])), 10 * s, C["l"]); e.s(f(b([(-46, 138), (0, 160), (46, 138)])), 12 * s, C["l"])
        for v in (-1, 1): e.s(f(b([(v * 42, 58), (v * 74, 82), (v * 74, 118)])), 7 * s, C["s"] if v != seite else C["t"])
    elif mund == "auf": e.f(f(b(kreis(0, 126, 34, 28))), C["l"]); e.f(f(b(kreis(0, 126, 22, 18))), (36, 8, 14))
    elif mund == "froh": e.s(f(b([(-52, 104), (-26, 122), (0, 127), (26, 122), (52, 104)])), 15 * s, C["l"]); e.s(f(b([(-58, 101), (-26, 120), (0, 124), (26, 120), (58, 101)])), 6 * s, SCHWARZ)
    elif mund == "schmerz": e.f(f(b([(-46, 128), (0, 104), (46, 128), (40, 142), (0, 134), (-40, 142)])), (246, 240, 226)); e.s(f(b([(-50, 134), (0, 102), (50, 134)])), 9 * s, C["l"]); e.s(f(b([(-46, 144), (0, 138), (46, 144)])), 9 * s, C["l"]); [e.s(f([(x, 110), (x, 138)]), 3 * s, SCHWARZ, False, False) for x in (-24, -8, 8, 24)]
    else: e.f(f(b([(-42, 122), (-14, 108), (0, 113), (14, 108), (42, 122), (16, 142), (-16, 142)])), C["l"]); e.s(f(b([(-46, 123), (0, 123), (46, 123)])), 6 * s, SCHWARZ)
    if alt: [e.s(f([(-46, y), (0, y - 6), (46, y)]), 5 * s, C["s"]) for y in (-112, -96)]
    if adern:
        for v in (-1, 1): e.s(f([(v * 74, -150), (v * 92, -118), (v * 80, -96), (v * 104, -70)]), 10 * s, C["t"]); e.s(f([(v * 90, -118), (v * 108, -122)]), 7 * s, C["t"])
        e.s(f([(8, -150), (-6, -126), (8, -104), (0, -82)]), 9 * s, C["t"])


def arm(e, pts, w, col, seite=1): e.s(pts, w + 10, SCHWARZ, True, False); e.s(pts, w, col, True, False); e.s([(x, y + w * .28) for x, y in pts], w * .34, mal(col, .45), True, False)
def finger(e, pts, w, h): e.s(pts, w + 9, SCHWARZ, True, False); e.s(pts, w, h, True, False); p = pts[-1]; e.f(kreis(p[0], p[1], w * .5), h)
def faust(e, f, C=HE, aermel=KUTTE, v=1, lang=700):
    """Geballte Hand, Handmitte (0, 0), Ärmel nach unten"""
    s = f.s; m = lambda p: f([(x * v, y) for x, y in p]); q = e.f(m([(-66, 90), (66, 90), (120, lang), (-120, lang)]), aermel, False); e.in_(q, m([(20, 60), (150, 60), (170, lang + 20), (20, lang + 20)]), mal(aermel, .5), False); e.s(m([(-70, 104), (70, 104)]), 26 * s, (236, 228, 210), False, False)
    p = e.f(m([(-64, 92), (-78, 10), (-66, -60), (0, -78), (66, -56), (78, 14), (60, 92)]), C["h"]); e.in_(p, m([(24, -100), (30, 100), (140, 100), (140, -100)]), C["s"])
    for y in (-46, -10, 26, 58): e.f(m([(-82, y - 16), (8, y - 20), (22, y), (8, y + 18), (-82, y + 16), (-94, y)]), C["h"]); e.s(m([(-80, y + 18), (-20, y + 21), (14, y + 16)]), 6 * s, C["t"])
    e.s(m([(66, 40), (50, -20), (6, -70)]), 40 * s, C["t"]); e.s(m([(66, 40), (50, -20), (6, -70)]), 30 * s, C["h"])
def blase(e, x, y, t, g, col=PAPIER, spitze=(0, 150), b=None):
    f = FB(g); b = b or f.getlength(t) / 2 + 54; h = g * .95; e.f([(x - 34, y + h * .6), (x + spitze[0], y + spitze[1]), (x + 34, y + h * .6)], SCHWARZ, False); e.f(kreis(x, y, b + 7, h + 7, 30), SCHWARZ); e.f(kreis(x, y, b, h, 30), col); e.f([(x - 25, y + h * .6), (x + spitze[0] * .94, y + spitze[1] * .92), (x + 25, y + h * .6)], col, False); e.text((x, y - 4), t, f, TINTE)

# ── Menschen von vorn ──
def gewand(e, f, farbe=KUTTE, seite=1, kragen=PAPIER, lang=1400):
    s = f.s; p = e.f(f([(-64, 176), (-150, 222), (-290, 286), (-366, 450), (-396, lang), (396, lang), (366, 450), (290, 286), (150, 222), (64, 176)]), farbe)
    e.in_(p, f([(seite * 90, 100), (seite * 124, 420), (seite * 80, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .56)); e.in_(p, f([(seite * 244, 100), (seite * 248, 480), (seite * 214, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .24)); e.rillen(p, .2, 30 * s, 9 * s, mal(farbe, .3), 1 if seite > 0 else 0, .5)
    for x in (-210, -90, 60): e.s(f([(x, 420), (x + 12, 700), (x - 8, 1000)]), 14 * s, mal(farbe, .5))
    e.f(f([(-88, 190), (0, 262), (88, 190), (112, 236), (0, 330), (-112, 236)]), kragen); e.s(f([(0, 330), (0, 470)]), 9 * s, mal(farbe, .3)); [e.s(f([(-20, y), (20, y + 16)]), 7 * s, kragen, False) for y in (350, 392, 434)]
def hals(e, f, C): e.f(f([(-58, 110), (58, 110), (72, 250), (-72, 250)]), C["s"], False)
def locken(e, f, col, seed=1, r=36, seite=1, lang=0):
    """Lockiges Haar um den Kopf; lang: Zahl der Locken unterhalb des Ohrs"""
    q = np.random.default_rng(seed)
    P = [(132 * math.cos(a), -52 + 146 * math.sin(a)) for a in np.linspace(math.pi * 1.0, math.pi * 2.0, 13)] + [(v * (134 - i * 2), 4 + i * 44) for v in (-1, 1) for i in range(lang)] + [(x, -164 + abs(x) * .16) for x in (-80, -40, 0, 40, 80)]
    for x, y in P: e.f(f(kreis(x, y, r * q.uniform(.9, 1.2))), mal(col, .55) if x * seite > 60 else col)
    for x, y in P: e.s(f([(x - r * .5, y + r * .1), (x, y - r * .45), (x + r * .5, y + r * .1)]), 6 * f.s, mal(col, 1.7) if x * seite <= 60 else mal(col, .95))
def kleckse(e, f, n=11, seed=3, y0=-120, y1=170, b=92):
    q = np.random.default_rng(seed)
    for i in range(n): x, y, r = q.uniform(-b, b), q.uniform(y0, y1), q.uniform(8, 17); c = (LAPIS, TERRA, PUTZ, OCKER, GRUEN)[i % 5]; e.f(f(kreis(x, y, r, r * 1.15)), c); (i % 3 == 0) and e.s(f([(x, y), (x + 2, y + r * 3)]), r * .8 * f.s, c)
def mich(e, f, seite=1, augen="offen", mund="ernst", blickx=0, farbig=0, koerper=True, farbe=KUTTE):
    """Michelangelo: dunkle Locken, geteilter Bart, platte Nase, Farbspritzer"""
    H_ = (54, 38, 40)
    if koerper: hals(e, f, HE); gewand(e, f, farbe, seite)
    if koerper and farbig: kleckse(e, f, 14, 8, 320, 760, 270)
    e.f(f([(-114, 40), (-120, 130), (-78, 218), (-44, 292), (-6, 236), (6, 236), (44, 292), (78, 218), (120, 130), (114, 40)]), H_)
    kopf(e, f, HE, seite, augen, mund, blickx)
    e.f(f([(-44, 40), (-20, 26), (0, 30), (20, 26), (46, 42), (40, 66), (0, 72), (-40, 66)]), HE["h"]); e.f(f([(seite * 4, 34), (seite * 44, 42), (seite * 40, 66), (seite * 4, 70)]), HE["s"]); e.s(f([(-34, 64), (-18, 72), (0, 68), (18, 72), (34, 64)]), 7 * f.s, HE["t"]); e.s(f([(-12, 8), (10, 14)]), 6 * f.s, HE["t"])      # gebrochene Nase
    e.f(f([(-60, 106), (-34, 84), (0, 92), (34, 84), (60, 106), (30, 100), (0, 104), (-30, 100)]), H_)
    q = e.f(f([(-112, 60), (-86, 96), (-66, 158), (-30, 172), (0, 166), (30, 172), (66, 158), (86, 96), (112, 60), (116, 130), (80, 210), (44, 286), (4, 232), (-4, 232), (-44, 286), (-80, 210), (-116, 130)]), H_); e.rillen(q, 1.5, 17 * f.s, 5 * f.s, mal(H_, 2.0), 0, .6, 4)
    locken(e, f, H_, 3, 38, seite, 2)
    if farbig: kleckse(e, f, farbig)
def papst(e, f, seite=1, augen="eng", mund="ernst", blickx=0, koerper=True):
    """Julius II.: dreifache Krone, kurzer grauer Bart, weinrot-goldener Chormantel mit Brustkreuz"""
    B_, M_, s = (150, 146, 146), (132, 30, 56), f.s
    if koerper:
        hals(e, f, HP); gewand(e, f, (228, 220, 200), seite)
        for v in (-1, 1):
            p = e.f(f([(v * 60, 180), (v * 170, 222), (v * 320, 296), (v * 400, 470), (v * 430, 1400), (v * 120, 1400), (v * 84, 560)]), mal(M_, 1 if v != seite else .5)); e.rillen(p, .2, 32 * s, 9 * s, mal(M_, .4), 1 if seite > 0 else 0, .5)
            e.f(f([(v * 46, 190), (v * 100, 200), (v * 150, 560), (v * 180, 1400), (v * 108, 1400), (v * 70, 560)]), OCKER if v != seite else mal(OCKER, .6), False); [e.f(f(kreis(v * (92 + (y - 280) * .07), y, 15)), M_) for y in range(290, 1000, 90)]
        for a, b in ((11, 62), (40, 11)): e.f(f([(-a, 470 - b), (a, 470 - b), (a, 470 + b), (-a, 470 + b)]), OCKER, False)
    kopf(e, f, HP, seite, augen, mund, blickx, alt=True)
    q = e.f(f([(-116, 30), (-94, 84), (-62, 150), (0, 162), (62, 150), (94, 84), (116, 30), (120, 130), (84, 226), (0, 262), (-84, 226), (-120, 130)]), B_); e.in_(q, f([(seite * 34, 20), (seite * 50, 300), (seite * 300, 300), (seite * 300, 20)]), (88, 86, 98)); e.rillen(q, 1.5, 17 * s, 6 * s, (74, 72, 84), 0, .7, 4)
    e.f(f([(-62, 102), (-34, 82), (0, 91), (34, 82), (62, 102), (34, 102), (0, 100), (-34, 102)]), B_)
    p = e.f(f([(-128, -84), (-150, -200), (-128, -320), (-70, -400), (0, -430), (70, -400), (128, -320), (150, -200), (128, -84), (0, -112)]), (236, 226, 204)); e.in_(p, f([(seite * 50, -450), (seite * 60, 0), (seite * 300, 0), (seite * 300, -450)]), (150, 134, 126), False)
    for y, b in ((-104, 134), (-212, 150), (-312, 128)):
        k = e.f(f([(-b, y + 16), (0, y - 4), (b, y + 16)] + [(b - i * b / 4, y - (62 if i % 2 else 34) - (20 if i % 2 == 0 else 0) * (1 - abs(b - i * b / 4) / b)) for i in range(9)]), OCKER, False); e.in_(k, f([(seite * 50, y - 100), (seite * 50, y + 40), (seite * 300, y + 40), (seite * 300, y - 100)]), mal(OCKER, .5), False); [e.f(f(kreis(x * b, y - 16 + abs(x) * 14, 10)), (ROT, LAPIS)[(i_ % 2)]) for i_, x in enumerate((-.7, -.35, 0, .35, .7))]
    e.f(f(kreis(0, -438, 20)), OCKER); e.f(f([(-6, -510), (6, -510), (6, -455), (-6, -455)]), OCKER, False); e.f(f([(-22, -492), (22, -492), (22, -480), (-22, -480)]), OCKER, False)
def mensch(e, f, art="raffael", seite=1, augen="offen", mund="froh", blickx=0, farbe=GRUEN, haar=(96, 58, 40), C=HR, koerper=True):
    s = f.s
    if koerper: hals(e, f, C); gewand(e, f, farbe, seite)
    if art in ("raffael", "frau"): p = e.f(f([(-120, -80), (-160, 40), (-168, 190), (-130, 262), (-60, 220), (60, 220), (130, 262), (168, 190), (160, 40), (120, -80)]), haar); e.rillen(p, 1.5, 22 * s, 7 * s, mal(haar, .45), 0, .8, 3)
    kopf(e, f, C, seite, augen, mund, blickx, br=.94 if art == "raffael" else 1, alt=art == "fachmann")
    if art == "fachmann":
        for v in (-1, 1): e.f(f([(v * 122, -84), (v * 96, -40), (v * 100, 50), (v * 138, 70), (v * 160, 0), (v * 150, -70)]), haar)
        e.f(f([(-66, 100), (-30, 80), (0, 88), (30, 80), (66, 100), (30, 102), (0, 98), (-30, 102)]), haar)
    else: p = e.f(f([(-118, -30), (-140, -110), (-90, -188), (0, -208), (90, -188), (140, -110), (118, -30), (96, -100), (30, -136), (0, -122), (-30, -136), (-96, -100)]), haar); e.in_(p, f([(seite * 40, -300), (seite * 40, 0), (seite * 200, 0), (seite * 200, -300)]), mal(haar, .55), False)
    if art == "raffael": p = e.f(f([(-140, -120), (-170, -180), (-90, -258), (40, -270), (150, -226), (166, -160), (130, -118), (0, -150)]), (40, 38, 54)); e.s(f([(-110, -190), (-40, -232), (50, -240)]), 12 * s, (92, 90, 122))
    if art == "schueler": e.s(f([(-126, -94), (0, -140), (126, -94)]), 26 * s, TERRA, True, False)


# ── Hände der Decke ──
def freskohand(e, f, C=FR, stark=False):
    """Hand mit ausgestrecktem Zeigefinger nach rechts, Arm von links; matt oder kraftvoll"""
    s = f.s; k = 0 if stark else 1
    p = e.f(f([(-900, -150), (-600, -140), (-330, -92), (-120, -66 - 20 * k), (-70, -50 - 20 * k), (-70, 62), (-130, 72), (-330, 110), (-600, 150), (-900, 170)]), C["h"]); e.in_(p, f([(-900, 40), (-500, 50), (-60, 10), (-60, 220), (-900, 260)]), C["s"]); e.rillen(p, .02, 26 * s, 7 * s, C["t"], 1, .7, 3)
    F = [([(30, 58), (96, 100), (90, 150 + 20 * k)], 38), ([(50, 40), (140, 78 + 10 * k), (150, 136 + 26 * k)], 42), ([(60, 12), (170, 34 + 20 * k), (214, 86 + 34 * k)], 44)]
    for q, w in F: finger(e, f(q), w * s, C["h"]); e.s(f([(x - 6, y + w * .28) for x, y in q]), w * .3 * s, C["s"])
    p = e.f(f([(-110, -78 - 14 * k), (-10, -88), (74, -62), (96, -10), (74, 54), (0, 92), (-110, 74)]), C["h"]); e.in_(p, f([(-120, 20), (0, 34), (110, 0), (110, 120), (-120, 120)]), C["s"])
    q = [(40, -46), (150, -62), (236, -52), (318, -44)] if stark else [(40, -50), (140, -74), (222, -40), (296, 6)]; finger(e, f(q), 46 * s, C["h"]); e.s(f([(x, y + 13) for x, y in q]), 14 * s, C["s"]); e.f(f([(q[-1][0] - 6, q[-1][1] - 18), (q[-1][0] + 18, q[-1][1] - 8), (q[-1][0] + 8, q[-1][1] + 2)]), mal(C["h"], 1.15))
    finger(e, f([(-40, 30), (30, 84), (104, 106 + 16 * k)]), 42 * s, C["h"]); [e.s(f([(x, -66), (x + 10, -52), (x + 4, -40)]), 6 * s, C["t"]) for x in (60, 146)]
def risse(e, seed=1, n=5, col=(120, 84, 70)):
    r = np.random.default_rng(seed)
    for i in range(n):
        x, y, a = r.uniform(0, W), r.uniform(0, 1000), r.uniform(0, 6.28); q = [(x, y)]
        for _ in range(7): a += r.uniform(-.8, .8); x += 46 * math.cos(a); y += 46 * math.sin(a); q.append((x, y))
        e.s(q, 5, col, False)
def wolke(e, x, y, s, col): [e.f(kreis(x + a * s, y + b * s, r * s), mal(col, k)) for a, b, r, k in ((-120, 20, 90, .9), (-30, -30, 120, 1), (90, -10, 104, .95), (170, 30, 70, .85), (30, 50, 100, .82))]


# ── Raum: Gewölbe in Fluchtperspektive ──
def ring(k, a, cx=540, cy=820):
    """Punkt auf dem Gewölbe: k 0 (nah) bis 1 (fern), a Winkel 0 (rechts) bis pi (links)"""
    r = 860 * (1 - k) ** 1.5 + 150; yy = cy + 60 * (1 - k); return (cx + r * math.cos(a), yy - r * 1.02 * math.sin(a))
def gewoelbe(L, gemalt=0.0, hell=1.0, seed=2, stern=True, ohne=()):
    """gemalt: 0 blauer Sternenhimmel, 1 ganz ausgemalt"""
    r = np.random.default_rng(seed); e = E(.12); e.f([(-80, -80), (1160, -80), (1160, 2000), (-80, 2000)], mal((150, 116, 92), hell), False)
    K = np.linspace(0, 1, 7); A = np.linspace(0, math.pi, 8); B = [LAPIS, ROSA, (150, 178, 196), GRUEN, OCKER, (206, 190, 160), TERRA]
    for v in (-1, 1):      # Seitenwände
        P = [ring(k, 0 if v > 0 else math.pi) for k in (0, 1)]; e.f([P[0], P[1], (P[1][0], 1010), (P[0][0], 2000)], mal((178, 142, 112), hell * (.95 if v < 0 else .62)), False)
        for i in range(5):
            a, b = [ring(K[i] + d, 0 if v > 0 else math.pi) for d in (.03, .10)]; h = 90 * (1 - K[i]) + 40; e.f([(a[0], a[1] + 20), ((a[0] + b[0]) / 2, a[1] - h * .1), (b[0], b[1] + 20), (b[0], b[1] + h * 1.9), (a[0], a[1] + h * 2.3)], mal((250, 226, 170), hell), False)
    r0, y0 = ring(1, 0)[0] - 540, ring(1, 0)[1]; e.f([(540 - r0, 1010)] + [ring(1, a) for a in np.linspace(math.pi, 0, 20)] + [(540 + r0, 1010)], mal((196, 160, 122), hell), False); e.f([(505, 1010), (505, 860), (540, 826), (575, 860), (575, 1010)], mal((74, 52, 58), hell), False); e.f([(-80, 2000), (540 - r0, 1010), (540 + r0, 1010), (1160, 2000)], mal((130, 90, 72), hell), False)
    for i in range(6):
        for j in range(7):
            Q = [ring(K[i], a) for a in np.linspace(A[j], A[j + 1], 6)] + [ring(K[i + 1], a) for a in np.linspace(A[j + 1], A[j], 6)]; licht = hell * (.7 + .5 * j / 6); fertig = (i * 7 + j * 3) % 42 / 42 < gemalt if gemalt < 1 else True
            if (i, j) in ohne: fertig = False
            p = e.f(Q, mal(B[(i * 3 + j * 2) % 7] if fertig else LAPIS, licht * (1 if fertig else .8)), False); c = np.mean(Q, 0); g = np.hypot(*(np.array(Q[0]) - np.array(Q[6]))) / 100
            if fertig:      # gemalte Gestalt
                d = math.pi / 2 - (A[j] + A[j + 1]) / 2; h = form(c[0], c[1], g * .62, dreh=d); C = B[(i + j * 3 + 2) % 7]; e.in_(p, h([(-60, 70), (-46, -6), (0, -26), (46, -6), (60, 70)]), mal(C, licht * .75)); e.in_(p, h([(10, -20), (46, -6), (60, 70), (20, 70)]), mal(C, licht * .45)); e.in_(p, h(kreis(0, -48, 22)), mal(FR["h"], licht)); e.in_(p, h([(-24, -50), (0, -80), (24, -50), (0, -62)]), mal((90, 60, 46), licht)); s_ = 1 if (i + j) % 2 else -1; e.s(h([(s_ * 30, 0), (s_ * 60, -20), (s_ * 74, -56)]), 14 * h.s, mal(FR["h"], licht))
            elif stern:
                for _ in range(4): u = r.dirichlet([1] * 4); x, y = u @ np.array([Q[0], Q[5], Q[6], Q[11]]); e.f(kreis(x, y, 7 * g ** .5, n=6), (246, 214, 130))
    for k in K: e.s([ring(k, a) for a in np.linspace(0, math.pi, 24)], 26 * (1 - k) ** 1.2 + 7, mal(PUTZ, hell), False, False); e.s([(x + 3, y + 7 * (1 - k) + 2) for x, y in [ring(k, a) for a in np.linspace(0, math.pi, 24)]], 9 * (1 - k) + 2, mal(PUTZ2, hell * .8), False, False)
    for a in A[1:-1]: e.s([ring(k, a) for k in np.linspace(0, 1, 9)], 13, mal(PUTZ, hell * .92), False, False)
    L.append(e)
def geruest(e, x0, x1, y, yb=2000, breit=26, col=BRETT, kreuz=True):
    for x in np.linspace(x0 + 40, x1 - 40, 3): e.f([(x - breit / 2, y), (x + breit / 2, y), (x + breit / 2, yb), (x - breit / 2, yb)], mal(col, .62), False); e.s([(x - breit * .3, y), (x - breit * .3, yb)], breit * .25, mal(col, .95), False, False)
    if kreuz: [e.s([(x0 + 40, yy), (x1 - 40, yy + 230)], breit * .7, mal(col, .5), False, False) or e.s([(x1 - 40, yy), (x0 + 40, yy + 230)], breit * .7, mal(col, .7), False, False) for yy in range(int(y) + 40, int(min(yb, 1500)), 250)]
    e.f([(x0, y - 12), (x1, y - 12), (x1, y + 26), (x0, y + 26)], col, False); e.f([(x0, y + 12), (x1, y + 12), (x1, y + 26), (x0, y + 26)], mal(col, .5), False); [e.s([(x, y - 10), (x + 6, y + 24)], 5, mal(col, .4), False, False) for x in np.arange(x0 + 90, x1, 130)]
def pinsel(e, a, b, w=16, col=LAPIS):
    """Pinsel vom Griffende a zur Spitze b"""
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.hypot(*(b - a)); n = np.array([-d[1], d[0]]); m = b - d * w * 4.2; e.s([a, m], w + 6, SCHWARZ, False, False); e.s([a, m], w, BRETT, False, False); e.f([m + n * w * .9, m - n * w * .9, m - d * w * 1.6 - n * w * .7, m - d * w * 1.6 + n * w * .7], (190, 190, 196), False); e.f([m + n * w * .8, m + n * w * 1.2 + d * w * 1.8, b, m - n * w * 1.2 + d * w * 1.8, m - n * w * .8], col)
def eimer(e, x, y, s=1.0, col=LAPIS, dreh=0.0): f = form(x, y, s, dreh=dreh); p = e.f(f([(-60, -90), (60, -90), (46, 0), (-46, 0)]), BRETT, False); e.in_(p, f([(14, -100), (70, -100), (60, 10), (14, 10)]), BRETT2, False); [e.s(f([(-56, yy), (56, yy)]), 9 * s, (70, 66, 72), False, False) for yy in (-64, -22)]; e.f(f(kreis(0, -90, 60, 17)), col); e.s(f([(-58, -92), (0, -160), (58, -92)]), 6 * s, (70, 66, 72))


# ── Profil und krummer Maler ──
def profil(e, f, augen="offen", kropf=0.0, spritzer=0, bart=True, haar=(54, 38, 40), C=HE):
    """Kopf im Profil, Blick nach rechts, Mitte (0, 0); mit dreh = -1.2 schaut er zur Decke"""
    s = f.s
    if kropf: p = e.f(f([(20, 130), (110 + 40 * kropf, 150), (150 + 70 * kropf, 230 + 30 * kropf), (90 + 40 * kropf, 320 + 50 * kropf), (-20, 310)]), C["h"]); e.in_(p, f([(20, 250), (260, 250), (260, 420), (-40, 420)]), C["s"]); e.rillen(p, .6, 18 * s, 5 * s, C["t"], 1, .6, 3)
    p = e.f(f([(-20, -186), (70, -160), (98, -96), (92, -58), (112, -14), (142, 26), (134, 48), (108, 54), (120, 78), (108, 92), (116, 112), (98, 128), (102, 164), (56, 196), (-30, 170), (-110, 110), (-150, 0), (-130, -120)]), C["h"]); e.in_(p, f([(-160, 30), (-40, 50), (20, 110), (110, 120), (110, 240), (-160, 240)]), C["s"]); e.in_(p, f([(100, 30), (150, 20), (150, 60), (100, 58)]), C["s"])
    if bart: q = e.f(f([(-66, 20), (-20, 90), (40, 118), (70, 84), (112, 84), (84, 104), (112, 124), (108, 170), (130, 250), (60, 232), (-10, 206), (-76, 130)]), haar); e.rillen(q, 1.2, 17 * s, 5 * s, mal(haar, 2.0), 0, .6, 4)
    e.f(f([(-40, 0), (-20, -26), (4, -8), (-6, 30), (-28, 40)]), C["h"]); e.s(f([(-28, -4), (-14, -14), (-8, 6), (-20, 22)]), 6 * s, C["t"])
    for x, y in ((-20, -186), (-70, -176), (-112, -140), (-142, -92), (-154, -36), (-146, 22), (-116, 66), (-84, 20), (-90, -40), (-60, -90), (-10, -132), (34, -164), (-96, -94), (-46, -136)): e.f(f(kreis(x, y, 38)), haar); e.s(f([(x - 18, y + 4), (x, y - 16), (x + 18, y + 4)]), 6 * s, mal(haar, 1.7))
    if augen == "zu": e.s(f([(48, -36), (66, -26), (90, -34)]), 9 * s, SCHWARZ)
    else: e.f(f([(44, -36), (66, -56), (94, -44), (92, -24), (66, -18)]), SCHWARZ); e.f(f([(52, -36), (68, -50), (90, -42), (88, -28), (68, -24)]), (246, 240, 228)); e.f(f(kreis(80, -37, 9)), SCHWARZ)
    e.s(f([(36, -72), (66, -90), (104, -76)]), 14 * s, C["b"]); e.s(f([(98, 90), (72, 96)]), 6 * s, SCHWARZ)
    if spritzer: q_ = np.random.default_rng(5); [e.f(f(kreis(q_.uniform(-10, 96), q_.uniform(-140, 60), q_.uniform(7, 14))), (LAPIS, TERRA, PUTZ, OCKER)[i % 4]) for i in range(spritzer)]
def maler(e, x, y, s=1.0, flip=False, kropf=0.0, bauch=0.0, farbe=KUTTE, pin=True, krumm=1.0, kopfdreh=-1.15, augen="offen", pcol=LAPIS):
    """Der krumme Maler: Füße (0, 0), Scheitel etwa -930, Pinselspitze bei (235, -1240)"""
    f = form(x, y, s, flip); g = lambda px, py, sk, d: form(*f([(px, py)])[0], s * sk, flip, -d if flip else d); k = 60 * krumm
    for a, dn in (([(-10, -430), (30, -220), (-30, -14)], .55), ([(-20, -430), (-90, -230), (-130, -14)], .8)): e.s(f(a), 92 * s, mal((150, 62, 52), dn), True, False); q = f(a[-1:])[0]; h = form(q[0], q[1], s, flip); e.f(h([(-46, -30), (30, -34), (110, 2), (108, 18), (-46, 18)]), mal((96, 62, 44), dn + .2))
    arm(e, f([(-60 - k * .4, -760), (20, -860), (120, -960)]), 74 * s, mal(farbe, .6)) if pin else None
    b = bauch * 130; p = e.f(f([(-110, -380), (-130, -520), (-120 - k * .5, -660), (-130 - k, -790), (-60 - k * .8, -850), (30 - k * .2, -790 - b * .3), (70 + b * .5, -690 - b * .8), (84 + b, -560 - b * .5), (70 + b * .3, -440), (80, -360)]), farbe); e.in_(p, f([(-240, -380), (-170, -560), (-60, -500), (-20, -330), (-240, -330)]), mal(farbe, .5)); e.in_(p, f([(-300, -900), (-130, -900), (-96, -640), (-60, -340), (-300, -340)]), mal(farbe, .55)); e.rillen(p, 1.3, 34 * s, 9 * s, mal(farbe, .35), 1, .5, 3); e.s(f([(-122, -452), (-20, -424), (78 + b * .3, -452)]), 22 * s, TERRA, True, False)
    q = f([(-60 - k * .8, -830)])[0]; e.s(f([(-56 - k * .7, -800), (-62 - k, -880)]), 84 * s, HE["s"], False, False); profil(e, g(-70 - k * 1.1, -950, .72, kopfdreh), augen, kropf)
    if pin: a = f([(-40 - k * .4, -770), (90, -800), (170, -960)]); arm(e, a, 82 * s, farbe); h = f([(176, -1000)])[0]; pinsel(e, f([(140, -930)])[0], f([(236, -1240)])[0], 17 * s, pcol); e.f(kreis(h[0], h[1], 42 * s), HE["h"]); [finger(e, f([(150 + i * 4, -1024 + i * 22), (206, -1030 + i * 22)]), 20 * s, HE["h"]) for i in range(3)]
def boegen(e, x0, y0, b, h, n=9, col=TINTE, seed=1, w=6):
    """Schreibzeilen"""
    r = np.random.default_rng(seed); [e.s([(x0 + i * 22, y0 + k * h + r.uniform(-6, 6) * (i % 2)) for i in range(int(b * r.uniform(.75, 1) / 22))], w, col, True, False) for k in range(n)]
def prophet(e, f, arm_=True, gold=False, C=FR, farbe=TERRA, unten=GRUEN):
    """Sitzende Riesengestalt der Decke zwischen gemalten Pfeilern"""
    for v in (-1, 1): p = e.f(f([(v * 260, -520), (v * 350, -520), (v * 350, 520), (v * 260, 520)]), PUTZ if v < 0 else PUTZ2, False); e.rillen(p, 1.57, 24 * f.s, 8 * f.s, mal(PUTZ2, .7), 0, 1, 2); e.f(f([(v * 240, -560), (v * 370, -560), (v * 370, -510), (v * 240, -510)]), PUTZ, False)
    e.f(f([(-370, 470), (370, 470), (370, 540), (-370, 540)]), PUTZ, False)
    p = e.f(f([(-170, -190), (-230, 0), (-210, 160), (0, 210), (210, 160), (230, 0), (170, -190), (60, -240), (-60, -240)]), farbe); e.in_(p, f([(50, -260), (80, 0), (60, 260), (300, 260), (300, -260)]), mal(farbe, .55)); e.rillen(p, .4, 30 * f.s, 9 * f.s, mal(farbe, .4), 1, .5, 3)
    p = e.f(f([(-230, 100), (-240, 260), (-170, 470), (190, 470), (240, 260), (230, 100), (0, 160)]), unten); e.in_(p, f([(30, 80), (60, 500), (300, 500), (300, 80)]), mal(unten, .55)); [e.s(f([(x, 180), (x * .8 - 10, 320), (x * .9, 460)]), 16 * f.s, mal(unten, .45)) for x in (-150, -60, 50, 140)]
    if arm_: e.s(f([(-180, -140), (-240, 20), (-90, 80)]), 74 * f.s, C["h"], True, False); e.s(f([(180, -140), (236, 20), (100, 90)]), 74 * f.s, C["s"], True, False); q = e.f(f([(-120, 20), (0, 50), (120, 20), (120, 130), (0, 158), (-120, 130)]), PAPIER); e.s(f([(0, 50), (0, 156)]), 7 * f.s, PAPIER2, False, False)


# ── Einstellungen ──
def schoepfung(L, adam=None, gott=None, k=1.0, y=520):
    """Die zwei berühmten Hände auf rissigem Putz"""
    L.append(grund((150, 176, 196), (222, 190, 150), 31, .3)); e = E(.1); risse(e, 6, 6, (128, 126, 128)); L.append(e)
    a = E(.9, mitte=(100, y), weg=adam); freskohand(a, form(300, y + 90, 1.0 * k, dreh=.10), FR); L.append(a); b = E(1.0, mitte=(980, y), weg=gott); freskohand(b, form(860, y + 30, 1.0 * k, True, dreh=-.16), dict(FR, h=(244, 200, 156)), True); L.append(b)
def s01():
    L = []; schoepfung(L, k=1.12, adam=lambda t: (-26 + 26 * weich(t / 1.6), 6 * math.sin(t * 1.3), 1, 0, 1), gott=lambda t: (40 - 40 * weich(t / 1.6), 0, 1, 0, 1)); L.insert(2, E(.1, True).schein(560, 520, 420, (255, 230, 170), .5)); return L
def s02():
    L = [terra(1.0)]; L.append(E(.1, True).schein(540, 460, 760, (255, 190, 120), .45)); e = E(1.0, mitte=(540, 900), weg=lambda t: (0, 0, 1, .018 * math.sin(t * 2.2), 1)); mich(e, form(520, 520, 1.25), 1, "eng", "schmerz", 10, 12); L.append(e)
    h = E(1.2, mitte=(860, 900), weg=lambda t: (0, 0, 1, .05 * math.sin(t * 2.6), 1)); pinsel(h, (850, 1010), (900, 480), 26); faust(h, form(860, 900, .8), HE, KUTTE, -1); L.append(h); return L
def s03():
    L = [putz(.95)]; L.append(E(.1, True).strahl([(620, -50), (980, -50), (760, 1400), (120, 1400)], (255, 226, 170), .5)); b = E(.8); p = b.f([(560, 1300), (600, 640), (760, 560), (960, 600), (1060, 700), (1100, 1300)], MA["h"], False); b.in_(p, [(860, 500), (1200, 500), (1200, 1400), (820, 1400)], MA["s"], False); b.rillen(p, .9, 60, 12, MA["t"], 1, .7, 3); L.append(b)
    e = E(1.0); mich(e, form(340, 690, .92), -1, "eng", "ernst", 14); L.append(e); m = E(1.1, mitte=(560, 830), weg=lambda t: (0, 0, 1, -.35 * max(0, math.sin(t * 5.2)) ** 3, 1)); arm(m, [(420, 1120), (520, 1000), (600, 860)], 90, KUTTE); m.s([(600, 900), (640, 640)], 26, BRETT, False, False); m.f([(560, 600), (740, 630), (728, 706), (548, 676)], (96, 98, 110), False); m.f([(560, 640), (734, 668), (728, 706), (548, 676)], (52, 52, 64), False); m.f(kreis(606, 846, 48), HE["h"]); [finger(m, [(580, 820 + i * 24), (634, 826 + i * 24)], 22, HE["h"]) for i in range(3)]; L.append(m)
    k = E(1.12); k.s([(690, 900), (820, 740)], 24, (120, 122, 134), False, False); [k.f([(780 + a, 700 + b), (800 + a, 712 + b), (788 + a, 730 + b)], MA["h"], False) for a, b in ((60, -40), (110, 10), (30, -80), (130, -70))]; L.append(k); return L
def s55():
    L = [grund((112, 120, 140), (70, 54, 60), 80, .4)]; L.append(E(.1, True).schein(600, 460, 640, (255, 230, 180), .5)); b = E(.9); p = b.f([(-80, 330), (180, 260), (420, 300), (500, 480), (440, 700), (300, 860), (-80, 940)], MA["h"], False); b.in_(p, [(-100, 620), (300, 560), (520, 520), (460, 1000), (-100, 1000)], MA["s"], False); b.rillen(p, .5, 54, 11, MA["t"], 1, .7, 3); freskohand(b, form(560, 560, 1.0, dreh=.04), MA); L.append(b)
    m = E(1.15, mitte=(1000, 600), weg=lambda t: (0, 0, 1, .30 * max(0, math.sin(t * 6)) ** 3, 1)); m.s([(980, 640), (800, 250)], 30, BRETT, False, False); m.f([(690, 230), (880, 150), (916, 240), (726, 320)], (96, 98, 110), False); m.f([(708, 276), (898, 196), (916, 240), (726, 320)], (52, 52, 64), False); arm(m, [(1160, 1000), (1090, 800), (990, 660)], 110, KUTTE); m.f(kreis(972, 632, 56), HE["h"]); [finger(m, [(930 + i * 8, 596 + i * 26), (996 + i * 8, 580 + i * 26)], 28, HE["h"]) for i in range(4)]; L.append(m); return L
def s04():
    L = [grund((120, 164, 196), (240, 190, 140), 14, .32)]; h = E(.3); [h.f([(x, 1010), (x, y), (x + 60, y - 34), (x + 120, y), (x + 120, 1010)], mal(TERRA, k), False) for x, y, k in ((-40, 860, .8), (90, 900, .7), (820, 880, .85), (950, 840, .7), (720, 910, .7))]
    q = h.f([(20, 860), (30, 740), (90, 640), (170, 600), (250, 640), (310, 740), (320, 860)], TERRA); h.rillen(q, 1.5, 46, 9, PUTZ, 0, 1, 1); h.f([(150, 606), (150, 540), (170, 500), (190, 540), (190, 606)], PUTZ, False); h.f([(10, 1010), (10, 850), (330, 850), (330, 1010)], PUTZ2, False); L.append(h)
    e = E(1.0); f = form(570, 520, 1.35); p = e.f(f([(-70, 170), (-190, 226), (-330, 280), (-380, 420), (-370, 900), (370, 900), (380, 420), (330, 280), (190, 226), (70, 170)]), MA["h"]); e.in_(p, f([(70, 100), (110, 420), (90, 900), (500, 900), (500, 100)]), MA["s"]); e.in_(p, f([(250, 100), (260, 900), (500, 900), (500, 100)]), MA["t"]); [e.s(f(q), 13, MA["t"]) for q in ([(-200, 268), (-90, 290), (-20, 262)], [(200, 268), (90, 290), (20, 262)], [(0, 280), (4, 520)], [(-200, 460), (-100, 500), (-10, 470)], [(200, 460), (100, 500), (10, 470)])]
    e.f(f([(-62, 110), (62, 110), (76, 240), (-76, 240)]), MA["s"], False); kopf(e, f, MA, 1, "eng", "ernst", -10); locken(e, f, (206, 204, 198), 6, 42, 1, 1); L.append(e); return L
def siegelbrief(e, f): p = e.f(f([(-150, -190), (150, -190), (150, 190), (-150, 190)]), PAPIER, False); e.in_(p, f([(60, -200), (200, -200), (200, 200), (90, 200)]), PAPIER2, False); boegen(e, *f([(-112, -140)])[0], 220 * f.s, 34 * f.s, 7); e.s(f([(0, 120), (-30, 250)]), 18 * f.s, ROT, False, False); e.s(f([(0, 120), (34, 240)]), 18 * f.s, ROT, False, False); e.f(f(kreis(0, 124, 46)), ROT); e.f(f(kreis(-3, 120, 30)), mal(ROT, .7))
def s05():
    L = [lapis(1.0)]; L.append(E(.1, True).schein(460, 460, 760, (255, 200, 120), .45)); e = E(1.0); papst(e, form(430, 640, 1.05), 1, "offen", "ernst", 8); L.append(e); h = E(1.15, mitte=(820, 860), weg=lambda t: (120 * (1 - weich(t / .7)), 0, 1, .03 * math.sin(t * 2), 1)); siegelbrief(h, form(830, 720, .85, dreh=.08)); faust(h, form(830, 930, .72), HP, (132, 30, 56), -1); L.append(h); return L
def s06():
    L = []; gewoelbe(L, 0, 1.05, 2); L.append(E(.1, True).schein(540, 560, 640, (150, 180, 255), .4)); e = E(1.0); f = form(540, 960, .32); papst(e, f, 1, "gross", "ernst", 0); L.append(e); return L
def s07():
    L = [terra(.9, 8)]; L.append(E(.1, True).schein(540, 480, 700, (255, 170, 110), .4)); e = E(1.0, mitte=(540, 900), weg=lambda t: (9 * math.sin(t * 9) * max(0, 1 - t / 2), 0, 1, 0, 1)); mich(e, form(540, 520, 1.2), 1, "gross", "auf", 0); L.append(e)
    for v in (-1, 1):
        h = E(1.25, mitte=(540 + v * 340, 860), weg=lambda t, v=v: (v * 12 * math.sin(t * 8), 0, 1, v * .06 * math.sin(t * 8), 1)); g = form(540 + v * 350, 860, 1.05, v < 0, v * .12); arm(h, g([(0, 420), (0, 200), (0, 60)]), 120, KUTTE); h.f(g([(-70, 80), (-84, -10), (-60, -60), (60, -64), (80, 0), (60, 86)]), HE["h"]); [finger(h, g([(x, -30), (x * 1.25, -120), (x * 1.4, -l)]), 34, HE["h"]) for x, l in ((-56, 180), (-20, 214), (18, 214), (54, 186))]; finger(h, g([(-60, 40), (-120, -10), (-140, -70)]), 36, HE["h"]); h.s(g([(-46, 0), (0, 22), (50, -6)]), 7, HE["t"]); h.s(g([(-30, 50), (20, 36)]), 6, HE["t"]); L.append(h)
    return L
def s08():
    L = [gruen(1.1)]; L.append(E(.1, True).schein(540, 460, 720, (255, 230, 160), .5)); r = E(.4); r.f([(130, 90), (950, 90), (950, 1180), (130, 1180)], OCKER, False); r.f([(166, 126), (914, 126), (914, 1180), (166, 1180)], mal(OCKER, .5), False); r.f([(186, 146), (894, 146), (894, 1180), (186, 1180)], (70, 104, 118), False); L.append(r); e = E(.45); mensch(e, form(540, 560, 1.0), "raffael", 1, "offen", "froh", 8, (52, 50, 70)); L.append(e)
    s = E(.8, weg=lambda t: (0, 0, 1, 0, .4 + .6 * abs(math.sin(t * 3)))); [s.f([(x, y - r_), (x + r_ * .2, y - r_ * .2), (x + r_, y), (x + r_ * .2, y + r_ * .2), (x, y + r_), (x - r_ * .2, y + r_ * .2), (x - r_, y), (x - r_ * .2, y - r_ * .2)], (255, 240, 190), False) for x, y, r_ in ((250, 300, 44), (830, 360, 34), (790, 720, 26))]; L.append(s); return L
def s09():
    L = [grund((110, 26, 34), (38, 16, 30), 12, .5)]; L.append(E(.1, True).schein(540, 500, 700, (255, 120, 80), .35)); e = E(1.0, mitte=(540, 620), weg=lambda t: (0, 0, 1 + .05 * weich(t / 2), 0, 1)); papst(e, form(540, 690, 1.3), 1, "eng", "ernst", 0); L.append(e); return L
def s10():
    L = []; gewoelbe(L, .12, 1.0, 4); L.append(E(.1, True).schein(560, 330, 520, (255, 210, 140), .45)); e = E(1.0); geruest(e, 250, 830, 700, 2000, 22); maler(e, 500, 690, .40); eimer(e, 740, 688, .55, ROSA); L.append(e); return L
def deckenstueck(L, y=150, voll=True):
    e = E(.9); p = e.f([(-80, -80), (1160, -80), (1160, y - 20), (700, y), (300, y + 6), (-80, y - 10)], PUTZ, False); e.in_(p, [(-80, y - 40), (1160, y - 46), (1160, y + 20), (-80, y + 20)], PUTZ2, False)
    if voll: e.in_(p, [(420, -80), (1000, -80), (960, y - 30), (700, y - 50), (460, y - 34)], LAPIS); e.in_(p, [(60, -80), (360, -80), (330, y - 40), (90, y - 56)], TERRA)
    L.append(e)
def tropfen(L, xs, y0, y1, cols, tiefe=1.05, v=900, r=13):
    for i, x in enumerate(xs): e = E(tiefe, weg=lambda t, i=i: (0, ((t + i * .37) % 1.1) ** 1.7 * v, 1, 0, 1 if ((t + i * .37) % 1.1) ** 1.7 * v < y1 - y0 else 0)); e.f([(x, y0 - r * 2.2), (x + r, y0), (x, y0 + r), (x - r, y0)], cols[i % len(cols)]); L.append(e)
def s11():
    L = [putz(1.0, 12)]; deckenstueck(L); L.append(E(.1, True).schein(700, 200, 620, (255, 230, 170), .45)); e = E(1.0); geruest(e, 60, 1020, 1090, 2000, 34); L.append(e); m = E(1.05, mitte=(420, 1080), weg=lambda t: (0, 0, 1, .012 * math.sin(t * 3), 1)); maler(m, 460, 1080, .80, bauch=.1); L.append(m); eimer(e, 860, 1078, 1.0, LAPIS); return L
def s12():
    L = [grund((96, 92, 110), (52, 44, 60), 15, .4)]; deckenstueck(L, 330); e = E(1.0); geruest(e, 40, 1040, 860, 2000, 34); f = form(330, 800, 1.0); profil(e, form(230, 770, .74, dreh=-1.45), "offen"); p = e.f([(300, 850), (310, 740), (440, 700), (620, 740), (700, 780), (700, 850)], KUTTE); e.in_(p, [(280, 800), (720, 810), (720, 900), (280, 900)], mal(KUTTE, .5)); e.s([(690, 815), (820, 760), (900, 830)], 70, (150, 62, 52), True, False); e.f([(880, 846), (880, 760), (920, 740), (940, 846)], (96, 62, 44)); arm(e, [(380, 770), (450, 640), (470, 530)], 66, KUTTE); pinsel(e, (470, 580), (490, 350), 15); e.f(kreis(472, 520, 36), HE["h"]); L.append(e)
    V = seit("Dass er im", "Legende"); g = E(1.3, mitte=(540, 640), weg=lambda t: (0, 0, 1 + 1.6 * (1 - weich((t - V) / .14)), 0, 0 if t < V else 1)); h = form(540, 640, 1.0, dreh=-.16); g.f(h([(-420, -120), (420, -120), (420, 120), (-420, 120)]), ROT, False); g.f(h([(-398, -98), (398, -98), (398, 98), (-398, 98)]), PUTZ, False); ft(g, h, 0, -6, "LEGENDE", 170, ROT); L.append(g); return L
def s13():
    L = [lapis(1.1, 17)]; L.append(E(.1, True).schein(760, 260, 620, (255, 230, 170), .5)); k = E(1.0); q = k.f([(170, 1200), (250, 900), (300, 700), (480, 780), (500, 960), (540, 1200)], HE["s"]); k.rillen(q, 1.3, 34, 8, HE["t"], 1, .6, 3); p = k.f([(-60, 1240), (150, 1040), (420, 1040), (640, 1180), (760, 2000), (-120, 2000)], KUTTE); k.in_(p, [(-100, 1260), (300, 1300), (300, 2000), (-120, 2000)], mal(KUTTE, .5)); L.append(k)
    e = E(1.02, mitte=(420, 780), weg=lambda t: (0, 0, 1, .95 * (1 - weich((t - .5) / 1.3)), 1)); profil(e, form(430, 660, 1.55, dreh=-1.0), "offen", spritzer=5); L.append(e); return L
def s14():
    L = [terra(.95, 18)]; deckenstueck(L, 190); e = E(1.0); geruest(e, -60, 1140, 1040, 2000, 34); m = form(270, 1030, .70); maler(e, 270, 1030, .68, pin=False, kopfdreh=.25, augen="offen"); arm(e, [(230, 520), (370, 560), (450, 480)], 58, KUTTE); e.f(kreis(456, 470, 32), HE["h"]); L.append(e)
    b = E(1.1, mitte=(760, 560), weg=lambda t: (0, min(480, 520 * max(0, t - .2) ** 2) - 60, 1, 1.9 * weich(t / 1.2), 1)); eimer(b, 760, 560, 1.7, LAPIS); L.append(b); p = E(1.05, mitte=(760, 1040), weg=lambda t: (0, 0, .2 + .9 * weich((t - .9) / .3), 0, 1 if t > .9 else 0)); p.f([(560, 1030), (620, 990), (690, 1006), (740, 900), (780, 1000), (880, 940), (900, 1010), (1000, 1034), (780, 1060)], LAPIS); L.append(p); return L
def freskokopf(e, x=540, y=540, s=1.5, schimmel=0, nass=0):
    f = form(x, y, s); p = e.f(f([(-330, -330), (330, -330), (330, 380), (-330, 380)]), (150, 178, 196), False); e.in_(p, f([(-300, 380), (-210, 210), (-60, 160), (60, 160), (210, 210), (300, 380)]), ROSA); e.in_(p, f([(60, 150), (210, 210), (300, 390), (60, 390)]), mal(ROSA, .6)); e.f(f([(-56, 110), (56, 110), (66, 210), (-66, 210)]), FR["s"], False); kopf(e, f, FR, 1, "offen", "ernst", 0, .95); q = e.f(f([(-118, 20), (-150, -80), (-110, -190), (0, -224), (110, -190), (150, -80), (118, 20), (100, -90), (30, -140), (-40, -136), (-100, -80)]), OCKER); e.rillen(q, 1.2, 22 * s, 7 * s, mal(OCKER, .5), 0, .7, 3)
    for x_, l in (((-250, 260), (-120, 360), (-20, 300), (90, 420), (220, 280)) if nass else ()): e.s(f([(x_, -330), (x_ + 4, -330 + l)]), 15 * s, (196, 214, 222), True, False); e.f(f(kreis(x_ + 4, -330 + l, 15, 19)), (220, 234, 240)); e.f(f(kreis(x_, -334 + l, 5)), (255, 255, 255))
def s15():
    L = [putz(.9, 20)]; e = E(1.0); freskokopf(e, 540, 560, 1.4, nass=1); L.append(e); tropfen(L, (180, 390, 700, 860), 760, 1500, [(214, 230, 238)], v=900, r=16); return L
def s16():
    L = [putz(.8, 20)]; e = E(1.0); freskokopf(e, 540, 560, 1.4); L.append(e); r = np.random.default_rng(8)
    for i, (x, y, a) in enumerate(((250, 300, 120), (700, 420, 130), (450, 800, 110), (820, 780, 120), (380, 500, 80), (640, 660, 70), (560, 230, 70))):
        g = E(1.0, mitte=(x, y), weg=lambda t, i=i: (0, 0, .03 + .97 * weich((t - .25 * i) / .9), 0, 1 if t > .25 * i else 0)); [g.f(kreis(x + r.normal(0, a * .42), y + r.normal(0, a * .42), r.uniform(.16, .38) * a), mal(SCHIMMEL, r.uniform(.55, 1.25))) for _ in range(26)]; [g.f(kreis(x + r.normal(0, a * .5), y + r.normal(0, a * .5), 5), (196, 212, 176)) for _ in range(16)]; L.append(g)
    return L
def s17():
    L = [grund((84, 78, 104), (44, 34, 50), 22, .45)]; L.append(E(.1, True).schein(540, 420, 620, (200, 180, 220), .3)); e = E(1.0, mitte=(540, 900), weg=lambda t: (0, 14 * weich(t / 1.5), 1, 0, 1)); mich(e, form(540, 520, 1.2), 1, "zu", "schmerz", 0, 9); L.append(e)
    for v in (-1, 1): h = E(1.15); g = form(540 + v * 170, 400, 1.0, v < 0, v * .3); arm(h, [(540 + v * 420, 1300), (540 + v * 400, 860), (540 + v * 230, 500)], 120, KUTTE); [finger(h, g([(20, 90), (x * .5, 0), (x, -l)]), 36, HE["h"]) for x, l in ((-76, 60), (-34, 100), (10, 108), (52, 84))]; h.f(g([(-40, 20), (50, 10), (66, 110), (-20, 130)]), HE["h"]); L.append(h)
    return L
def s18():
    L = [gruen(1.15, 24)]; L.append(E(.1, True).schein(420, 460, 700, (255, 236, 180), .5)); e = E(1.0); mensch(e, form(380, 560, 1.05), "fachmann", 1, "offen", "froh", 14, (64, 92, 130), (226, 222, 212), HP); L.append(e)
    w = E(.9); p = w.f([(720, 200), (1120, 200), (1120, 1100), (720, 1100)], (150, 178, 196), False); r = np.random.default_rng(3); [w.in_(p, kreis(r.uniform(760, 1080), r.uniform(260, 1000), r.uniform(20, 52)), mal(SCHIMMEL, r.uniform(.6, 1.2))) for _ in range(34)]; L.insert(2, w)
    c = E(1.0, weg=lambda t: (0, 0, 1, 0, weich(t / 1.6))); c.f([(730, 380), (1000, 350), (1060, 560), (980, 720), (740, 700)], (176, 204, 218)); L.append(c); h = E(1.2, mitte=(800, 600), weg=lambda t: (50 * math.sin(t * 5), 60 * math.cos(t * 5), 1, 0, 1)); arm(h, [(560, 1240), (700, 920), (830, 620)], 100, (64, 92, 130)); p = h.f([(790, 460), (960, 450), (980, 560), (940, 610), (800, 600)], OCKER); [h.f(kreis(x, y, 9), mal(OCKER, .6)) for x, y in ((830, 500), (880, 480), (920, 530), (860, 560))]; h.f(kreis(836, 600, 54), HP["h"]); [finger(h, [(800 + i * 34, 600), (812 + i * 36, 530)], 28, HP["h"]) for i in range(4)]; L.append(h); return L
def s19():
    L = [lapis(1.05, 26)]; [L.append(x) for x in (E(.1, True).schein(540, 420, 640, (255, 210, 150), .5),)]; e = E(1.0, mitte=(540, 700), weg=lambda t: (0, 40 * (1 - weich(t / .7)), 1, .02 * math.sin(t * 2), 1)); mich(e, form(540, 510, 1.12), 1, "offen", "ernst", 0, 13, True); L.append(e); b = E(1.2); b.f([(-60, 900), (1140, 880), (1140, 1010), (-60, 1030)], BRETT, False); b.f([(-60, 990), (1140, 970), (1140, 1010), (-60, 1030)], BRETT2, False); [b.s([(x, 900), (x + 12, 1010)], 7, BRETT2, False, False) for x in (120, 420, 760, 980)]
    for v in (-1, 1): [finger(b, [(540 + v * (230 + i * 44), 880), (540 + v * (232 + i * 44), 960)], 38, HE["h"]) for i in range(4)]
    L.append(b); return L
def s20():
    L = [terra(.8, 28)]; e = E(1.0); f = form(520, 640, 1.0, dreh=-.05); e.f(f([(-372, -500), (388, -500), (388, 560), (-372, 560)]), (60, 30, 32), False); p = e.f(f([(-384, -512), (376, -512), (376, 548), (-384, 548)]), PAPIER, False); ft(e, f, 0, -420, "An Giovanni", 92, fo=FK); L.append(e)
    for i in range(6): z_ = E(1.0, weg=lambda t, i=i: (0, 0, 1, 0, weich((t - i * .35) / .4))); q = f([(-300, -280 + i * 88)])[0]; boegen(z_, q[0], q[1], 560, 50, 1, seed=i + 2, w=8); L.append(z_)
    h = E(1.2, mitte=(900, 1000), weg=lambda t: (26 * math.sin(t * 7), 10 * math.sin(t * 13) + 60 * min(1, t / 2.4), 1, .02 * math.sin(t * 7), 1)); p = h.f([(640, 640), (720, 470), (860, 300), (960, 260), (930, 400), (800, 560), (670, 690)], (244, 240, 228)); h.in_(p, [(660, 690), (800, 500), (960, 260), (980, 420), (800, 640)], (190, 190, 196)); h.s([(610, 730), (760, 500), (950, 270)], 9, (150, 140, 130)); arm(h, [(1160, 1120), (940, 900), (780, 740)], 130, KUTTE); h.f([(640, 700), (720, 640), (820, 690), (830, 790), (720, 810)], HE["h"]); [finger(h, [(740, 700 + i * 34), (640, 690 + i * 30)], 32, HE["h"]) for i in range(3)]; L.append(h); return L
FREUND = dict(art="freund", farbe=(74, 110, 84), haar=(150, 92, 50))
def s21():
    L = [gruen(1.0, 30)]; L.append(E(.1, True).schein(540, 420, 700, (255, 220, 150), .45)); e = E(1.0); mensch(e, form(540, 470, 1.12), "freund", 1, "gross", "auf", 0, (150, 74, 84), (150, 92, 50)); L.append(e); b = E(1.15, mitte=(540, 900), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 9), 1)); p = b.f([(270, 760), (810, 760), (800, 1240), (290, 1240)], PAPIER, False); boegen(b, 320, 860, 460, 44, 8, seed=3); b.text((540, 806), "Beschwerde!", FK(62), ROT); [finger(b, [(540 + v * 330, 940 + i * 40), (540 + v * 240, 946 + i * 40)], 38, HR["h"]) for v in (-1, 1) for i in range(4)]; L.append(b); return L
def s22():
    L = [lapis(1.0, 32)]; L.append(E(.1, True).schein(620, 300, 640, (255, 230, 170), .5)); k = E(.95); p = k.f([(-60, 1240), (150, 1080), (420, 1060), (660, 1200), (760, 2000), (-120, 2000)], KUTTE); k.in_(p, [(-100, 1260), (300, 1300), (300, 2000), (-120, 2000)], mal(KUTTE, .5)); L.append(k); n_ = E(.96); q = n_.f([(190, 1180), (280, 900), (300, 700), (500, 760), (540, 960), (600, 1180)], HE["s"]); n_.rillen(q, 1.3, 34, 8, HE["t"], 1, .6, 3); L.insert(-1, n_)
    V = seit("Vom vielen", "ein Kropf"); g = E(.98, mitte=(470, 900), weg=lambda t: (0, 0, .45 + .65 * weich((t - V + .3) / .8) + .03 * math.sin(t * 6), 0, 1)); p = g.f(kreis(560, 960, 200, 180), HE["h"]); g.in_(p, [(300, 960), (840, 980), (840, 1200), (300, 1200)], HE["s"]); g.rillen(p, .5, 32, 9, HE["t"], 1, .7, 3); g.s([(470, 830), (540, 780), (620, 780)], 16, mal(HE["h"], 1.1)); L.append(g); e = E(1.0); profil(e, form(440, 600, 1.4, dreh=-.75), "offen", spritzer=6); L.append(e); return L
def s23():
    L = [grund((150, 178, 160), (196, 140, 92), 34, .35)]; h = E(.3); [h.f([(x, 1000), (x + 180, y), (x + 260, y - 30), (x + 460, 1000)], (110, 134, 140), False) for x, y in ((-160, 640), (180, 560), (560, 620), (820, 700))]; h.f([(-80, 930), (500, 900), (1160, 940), (1160, 2000), (-80, 2000)], (122, 132, 76)); L.append(h)
    e = E(1.0); f = form(560, 640, 1.3); C, D = (206, 124, 60), (112, 58, 40); e.s(f([(150, 330), (300, 260), (290, 90), (220, 60)]), 58, D, True, False); p = e.f(f([(-120, 60), (-170, 220), (-160, 380), (180, 380), (190, 220), (120, 60)]), C); e.in_(p, f([(60, 40), (60, 400), (260, 400), (260, 40)]), D); [e.f(f([(v * 80 - 46, 330), (v * 80 + 40, 330), (v * 80 + 46, 392), (v * 80 - 56, 392)]), mal(C, 1.12 if v < 0 else .7)) for v in (-1, 1)]; [e.s(f([(-164 + i * 6, 180 + i * 52), (-100, 196 + i * 50)]), 20, D) for i in range(3)]
    for v in (-1, 1): e.f(f([(v * 40, -150), (v * 130, -270), (v * 150, -90)]), C if v < 0 else D, False); e.f(f([(v * 76, -150), (v * 122, -226), (v * 128, -110)]), ROSA, False)
    q = e.f(f([(-150, -60), (-120, -150), (0, -176), (120, -150), (150, -60), (110, 40), (0, 80), (-110, 40)]), C); e.in_(q, f([(60, -200), (70, 100), (200, 100), (200, -200)]), D); [e.s(f([(x, -172), (x * .9, -120)]), 16, D) for x in (-40, 0, 40)]
    for v in (-1, 1): e.f(f(kreis(v * 62, -50, 38, 34)), SCHWARZ); e.f(f(kreis(v * 62, -50, 31, 27)), (214, 222, 110)); e.f(f(kreis(v * 62, -50, 8, 24)), SCHWARZ); [e.s(f([(v * 40, 14 + i * 10), (v * 190, 0 + i * 26)]), 5, PAPIER, False) for i in range(3)]
    e.f(f([(-18, -8), (18, -8), (0, 14)]), ROT, False); e.s(f([(-34, 30), (-14, 34), (0, 14), (14, 34), (34, 30)]), 8, SCHWARZ); L.append(e); k = E(1.05, mitte=(560, 740), weg=lambda t: (0, 0, .5 + .5 * weich(t / .8) + .04 * math.sin(t * 5), 0, 1)); g = k.f(f([(-60, 66), (60, 66), (120, 150), (90, 240), (0, 266), (-90, 240), (-120, 150)]), (246, 220, 190)); k.in_(g, f([(30, 60), (60, 280), (200, 280), (200, 60)]), (190, 146, 116)); k.rillen(g, .3, 34, 9, D, 1, .75, 3); L.append(k); return L
def s24():
    L = [terra(1.0, 36)]; deckenstueck(L, 130); L.append(E(.1, True).schein(560, 420, 640, (255, 210, 150), .45)); e = E(1.0); geruest(e, 60, 1020, 1100, 2000, 34, kreuz=True); maler(e, 470, 1090, .82, kropf=.5, bauch=.2); L.append(e)
    b = E(1.05, mitte=(500, 640), weg=lambda t: (0, 90 * (1 - weich(t / 1.0)), .75 + .25 * weich(t / 1.0) + .02 * math.sin(t * 5), 0, 1)); p = b.f(kreis(560, 520, 168, 158), KUTTE); b.in_(p, [(360, 560), (760, 570), (760, 720), (360, 720)], mal(KUTTE, .55)); b.rillen(p, .4, 30, 9, mal(KUTTE, .4), 1, .6, 3); b.f(kreis(600, 530, 11), mal(KUTTE, .3)); L.append(b); return L
def gesicht_oben(L, mosaik=False):
    b = E(.2); b.f([(-80, -80), (1160, -80), (1160, 2000), (-80, 2000)], BRETT, False); [b.s([(x, -80), (x + 14, 2000)], 13, BRETT2, False, False) for x in range(-40, 1160, 170)]; [b.s([(x, y), (x + 8, y + 240)], 6, mal(BRETT, .7)) for x, y in ((60, 200), (240, 700), (900, 300), (1010, 800), (750, 60))]; L.append(b)
def s25():
    L = []; gesicht_oben(L); L.append(E(.1, True).schein(540, 520, 700, (255, 220, 160), .35)); e = E(1.0); mich(e, form(540, 560, 1.45), 1, "gross", "ernst", 0, 0); L.append(e); p = E(1.5, mitte=(900, 100), weg=lambda t: (30 * math.sin(t * 3), 20 * math.sin(t * 2), 1, .04 * math.sin(t * 3), 1)); pinsel(p, (1100, -120), (690, 250), 44, LAPIS); L.append(p); return L
def s26():
    L = []; gesicht_oben(L); e = E(1.0); mich(e, form(540, 440, 1.2), 1, "eng", "schmerz", 0, 10); L.append(e); p = E(1.5, mitte=(900, 60), weg=lambda t: (40 * math.sin(t * 3), 0, 1, .05 * math.sin(t * 3), 1)); pinsel(p, (980, -240), (560, 120), 42, LAPIS); L.append(p); tropfen(L, (556, 470, 640), 150, 420, [LAPIS, TERRA, OCKER], 1.4, 340, 20)
    for i, (x, y, c) in enumerate(((556, 380, LAPIS), (470, 470, TERRA), (640, 440, OCKER), (600, 560, LAPIS))): k = E(1.02, mitte=(x, y), weg=lambda t, i=i: (0, 0, .2 + .8 * weich((t - .5 - i * .5) / .15), 0, 1 if t > .5 + i * .5 else 0)); k.f([(x + (46 if j % 2 else 24) * math.cos(a), y + (46 if j % 2 else 24) * math.sin(a)) for j, a in enumerate(np.linspace(0, 6.28, 17)[:-1])], c); L.append(k)
    return L
def s27():
    L = [putz(1.05, 40)]; b = E(.3); C = (LAPIS, TERRA, PUTZ, OCKER, GRUEN)
    for i in range(-1, 10):
        for j in range(-1, 12): x, y = i * 128 + 20, j * 128 + 10; b.f([(x, y - 62), (x + 62, y), (x, y + 62), (x - 62, y)], mal(C[(i + 2 * j) % 5], .9), False); b.f([(x + 64, y + 34), (x + 94, y + 64), (x + 64, y + 94), (x + 34, y + 64)], mal(C[(i * 2 + j) % 5], .75), False); b.f(kreis(x, y, 20), mal(C[(i + j + 3) % 5], 1.1))
    L.append(b); L.append(E(.4, True).schein(540, 460, 560, (255, 226, 170), .35)); e = E(1.0); f = form(540, 440, 1.25); mich(e, f, 1, "eng", "ernst", 0, 0); P = kurve(f(sp([(0, -140), (70, -130), (100, -80), (106, -10), (98, 60), (60, 90), (0, 88)])))
    for i in range(-3, 4):
        for j in range(-5, 4):
            x, y = i * 34 + (17 if j % 2 else 0), j * 32
            if (abs(abs(x) - 50) < 42 and abs(y + 14) < 34): continue
            e.in_(P, f([(x, y - 17), (x + 17, y), (x, y + 17), (x - 17, y)]), C[(i + 2 * j) % 5], False)
    L.append(e); return L
def skizze(e, f, w=11, col=TINTE):
    """Die Randzeichnung: Mann mit gekrümmtem Rücken, Arm zur Decke, dort eine Fratze"""
    s = f.s
    for q in ([(-60, 330), (-40, 160), (-20, 10)], [(40, 330), (30, 170), (30, 10)], [(-20, 10), (-70, -110), (-60, -220)], [(30, 10), (60, -90), (20, -210)], [(-60, -220), (-20, -240), (20, -210)], [(10, -200), (70, -290), (100, -420)], [(-60, -210), (-100, -80), (-30, -20)], [(-90, 336), (-40, 330)], [(10, 336), (70, 330)]): e.s(f(q), w * s, col, True)
    e.s(f(kreis(-50, -290, 54, 46) + [(4, -290)]), w * s, col, True, False); e.s(f([(-30, -334), (-14, -362), (-2, -330)]), w * .8 * s, col); e.s(f([(-190, -470), (230, -470)]), w * s, col, False, False); e.s(f(kreis(130, -540, 50, 56) + [(180, -540)]), w * .9 * s, col, True, False); [e.f(f(kreis(130 + v * 18, -550, 6)), col) for v in (-1, 1)]; e.s(f([(106, -514), (130, -502), (154, -514)]), w * .7 * s, col); [e.s(f([(130 + a, -590), (130 + a * 1.7, -626)]), w * .7 * s, col) for a in (-34, -12, 12, 34)]
def s28():
    L = [terra(.75, 42)]; e = E(1.0); f = form(540, 620, 1.0, dreh=.03); e.f(f([(-420, -560), (440, -560), (440, 590), (-420, 590)]), (50, 26, 30), False); e.f(f([(-434, -574), (426, -574), (426, 576), (-434, 576)]), PAPIER, False); q = f([(-390, -480)])[0]; boegen(e, q[0], q[1], 400, 62, 15, seed=6, w=8); L.append(e); z_ = E(1.02, weg=lambda t: (0, 0, 1, 0, weich(t / .9))); skizze(z_, form(*f([(190, 160)])[0], .98), 13); L.append(z_); return L
def s29():
    L = [putz(1.05, 44)]; L.append(E(.1, True).schein(540, 460, 640, (255, 240, 200), .4)); b = E(.8); b.s([(560, 90), (330, 260), (240, 580), (330, 900), (560, 1070)], 40, TERRA2, True, False); b.s([(556, 90), (322, 260), (230, 580), (322, 900), (556, 1070)], 14, TERRA); b.s([(560, 92), (560, 1068)], 7, TINTE, False, False); L.append(b); e = E(1.0, mitte=(560, 1080), weg=lambda t: (0, 0, 1, -.10 * weich(t / 1.0), 1)); maler(e, 560, 1086, .76, bauch=.25, krumm=1.7); L.append(e); return L
def s30():
    L = [gruen(1.05, 46)]; e = E(1.0); mensch(e, form(600, 470, 1.0), "freund", 1, "eng", "ernst", -8, (150, 74, 84), (150, 92, 50)); L.append(e); L.insert(1, E(.1, True).schein(560, 480, 700, (255, 226, 160), .5))
    h = E(1.2, mitte=(480, 860), weg=lambda t: (0, 90 * (1 - weich(t / .4)), 1, 0, 1)); f = form(480, 850, 1.0); p = h.f(f([(-250, -250), (0, -280), (250, -250), (240, 60), (150, 230), (0, 330), (-150, 230), (-240, 60)]), OCKER); p = h.f(f([(-218, -218), (0, -246), (218, -218), (208, 54), (130, 200), (0, 290), (-130, 200), (-208, 54)]), LAPIS); h.in_(p, f([(20, -300), (20, 400), (300, 400), (300, -300)]), LAPIS2); pinsel(h, f([(-110, 170)])[0], f([(120, -170)])[0], 26, TERRA); pinsel(h, f([(110, 170)])[0], f([(-120, -170)])[0], 26, OCKER); L.append(h); return L
def s31():
    L = []; gewoelbe(L, .5, .85, 6); L.append(E(.1, True).schein(540, 420, 460, (255, 220, 160), .55)); e = E(1.0); geruest(e, 330, 750, 640, 2000, 20); mich(e, form(540, 470, .42), 1, "offen", "schmerz", 0, 8); e.f([(330, 632), (750, 632), (750, 664), (330, 664)], BRETT, False); L.append(e); return L
def s32():
    L = [lapis(.9, 48)]; L.append(E(.1, True).schein(540, 420, 620, (255, 200, 150), .4)); e = E(1.0, mitte=(540, 700), weg=lambda t: (26 * math.sin(t * 5.5) * max(0, 1 - t / 3), 0, 1, .03 * math.sin(t * 5.5) * max(0, 1 - t / 3), 1)); mich(e, form(540, 440, 1.2), 1, "zu", "ernst", 0, 11, True); L.append(e); return L
def s33():
    L = []; gewoelbe(L, 1, 1.2, 8); L.append(E(.1, True).schein(540, 380, 760, (255, 226, 170), .45)); e = E(1.0); geruest(e, 390, 690, 820, 2000, 16); maler(e, 520, 812, .24); L.append(e); return L
def s34():
    L = [terra(.85, 50)]; L.append(E(.1, True).strahl([(420, -60), (700, -60), (980, 1400), (180, 1400)], (255, 226, 170), .5)); e = E(1.0, mitte=(540, 1000), weg=lambda t: (0, 8 * abs(math.sin(t * 6)), 1, 0, 1)); papst(e, form(540, 650, 1.05), 1, "eng", "schmerz", 0); L.append(e); h = E(1.2, mitte=(880, 900), weg=lambda t: (0, -26 * abs(math.sin(t * 6)), 1, 0, 1)); h.s([(890, 420), (890, 1900)], 34, BRETT, False, False); h.f(kreis(890, 400, 50), OCKER); h.f(kreis(896, 408, 32), mal(OCKER, .6)); faust(h, form(884, 830, .72), HP, (132, 30, 56), -1); L.append(h); return L
def s35():
    L = [lapis(1.0, 52)]; e = E(1.0); papst(e, form(400, 760, .95), 1, "gross", "auf", 0); L.append(e); b = E(1.3, mitte=(660, 330), weg=lambda t: (0, 0, .2 + .8 * weich(t / .25) + .02 * math.sin(t * 9), 0, 1)); blase(b, 760, 330, "FERTIG?", 88, PAPIER, (-150, 300)); L.append(b); return L
def s36():
    L = [putz(1.0, 54)]; deckenstueck(L, 90); e = E(1.0); mich(e, form(430, 620, .95), 1, "eng", "ernst", 16, 9); L.append(e); b = E(1.2); b.f([(-60, 960), (1140, 940), (1140, 1070), (-60, 1090)], BRETT, False); b.f([(-60, 1050), (1140, 1030), (1140, 1070), (-60, 1090)], BRETT2, False); [b.s([(x, 960), (x + 12, 1070)], 7, BRETT2, False, False) for x in (120, 420, 760, 980)]; L.append(b); s = E(1.3, mitte=(720, 300), weg=lambda t: (0, 0, .2 + .8 * weich(t / .25), 0, 1)); blase(s, 660, 270, "Wenn ich kann.", 88, PAPIER, (-110, 190)); L.append(s); return L
def s37():
    L = [gruen(.95, 56)]; w = E(.5); kerze(w, None, 900, 640, 260, 40); L.append(w); L.append(E(.6, True, flacker=.2).schein(900, 600, 520, (255, 190, 110), .7)); e = E(1.0); mensch(e, form(470, 500, 1.0), "schueler", -1, "offen", "froh", 8, (70, 84, 120), (70, 48, 40)); L.append(e); b = E(1.15); [b.f([(500 + v * 10, 900), (500 + v * 380, 850), (500 + v * 390, 1160), (500 + v * 10, 1220)], PAPIER if v < 0 else PAPIER2, False) for v in (-1, 1)]; b.s([(500, 900), (500, 1220)], 10, TINTE, False, False); boegen(b, 160, 930, 300, 40, 6, seed=9, w=6); boegen(b, 550, 930, 260, 40, 3, seed=8, w=6); L.append(b)
    h = E(1.25, mitte=(760, 1000), weg=lambda t: (18 * math.sin(t * 8), 6 * math.sin(t * 15), 1, 0, 1)); p = h.f([(720, 1030), (770, 880), (880, 740), (930, 720), (900, 840), (790, 980)], (244, 240, 228)); h.s([(712, 1046), (800, 900), (920, 726)], 7, (150, 140, 130)); arm(h, [(1160, 1240), (960, 1120), (830, 1040)], 100, (70, 84, 120)); h.f(kreis(800, 1024, 50), HR["h"]); finger(h, [(790, 1000), (736, 1010)], 28, HR["h"]); finger(h, [(800, 1040), (744, 1044)], 28, HR["h"]); L.append(h); return L
def s38():
    L = [grund((150, 34, 34), (50, 14, 26), 58, .5)]; L.append(E(.1, True).schein(540, 500, 700, (255, 110, 70), .5)); e = E(1.0, mitte=(540, 700), weg=lambda t: (7 * math.sin(t * 34), 5 * math.sin(t * 29), 1, 0, 1)); papst(e, form(450, 680, 1.12), 1, "gross", "schmerz", 0); L.append(e); h = E(1.25, mitte=(860, 1100), weg=lambda t: (0, 0, 1, .14 * math.sin(t * 13), 1)); faust(h, form(870, 760, 1.15), HP, (132, 30, 56), -1); L.append(h); return L
def s39():
    L = []; gewoelbe(L, .5, .9, 9); e = E(.9); geruest(e, 40, 470, 420, 2000, 24); L.append(e); f = E(1.1, mitte=(600, 700), weg=lambda t: (30 * t, -330 + 260 * t, 1, .5 + .55 * t, 1)); maler(f, 560, 1040, .62, pin=False, kopfdreh=.1, augen="offen", krumm=.4); arm(f, [(530, 560), (660, 480), (740, 390)], 54, KUTTE); arm(f, [(500, 560), (380, 480), (320, 400)], 54, mal(KUTTE, .7)); f.f(kreis(744, 384, 30), HE["h"]); f.f(kreis(316, 394, 30), HE["h"]); L.append(f)
    b = E(1.2, mitte=(860, 500), weg=lambda t: (20 * t, -260 + 330 * t, 1, 2.4 * t, 1)); eimer(b, 900, 560, 1.0, OCKER); L.append(b); return L
def s40():
    L = []; gewoelbe(L, 1, 1.15, 10); L.append(E(.1, True).strahl([(100, -60), (420, -60), (900, 1300), (420, 1300)], (255, 230, 170), .6)); e = E(1.0, mitte=(540, 900), weg=lambda t: (0, 900 * weich((t - .5) / 1.9), 1, .06 * weich(t / 2), 1)); geruest(e, 230, 850, 560, 2000, 24); L.append(e); return L
def s41():
    L = [putz(.95, 60)]; F = (ROSA, GRUEN, OCKER, (150, 178, 196), TERRA, LAPIS); A = (("raffael", (96, 58, 40)), ("frau", (190, 120, 60)), ("fachmann", (226, 222, 212)), ("freund", (60, 44, 44)), ("schueler", (150, 92, 50)))
    for r_ in range(4):
        e = E(.4 + r_ * .25, weg=lambda t, r_=r_: (((-1) ** r_) * (30 - 26 * t), 0, 1, 0, 1))
        for i in range(6): x = i * 216 - 10 + (108 if r_ % 2 else 0); a, h = A[(i * 2 + r_ * 3) % 5]; mensch(e, form(x, 190 + r_ * 235, .56), a, 1, ("offen", "eng", "gross")[(i + r_) % 3], ("ernst", "froh", "auf")[(i * 2 + r_) % 3], 0, F[(i + r_ * 2) % 6], h, FR)
        L.append(e)
    z_ = E(1.6, mitte=(540, 560), weg=lambda t: (0, 0, .3 + .7 * weich((t - .15) / .3), 0, 1 if t > .15 else 0)); z_.f(kreis(540, 560, 240, 150, 30), SCHWARZ); z_.f(kreis(540, 560, 228, 138, 30), PAPIER); z_.text((540, 548), "300+", FB(190), ROT); L.append(z_); return L
def s42():
    L = [lapis(1.05, 62)]; L.append(E(.1, True).schein(540, 460, 700, (255, 220, 150), .45)); e = E(1.0, mitte=(540, 900), weg=lambda t: (0, 0, 1, -.05 * weich(t / 1.4), 1)); papst(e, form(540, 660, 1.12), 1, "eng", "schmerz", -12); L.append(e); return L
def s43():
    L = [lapis(1.0, 64)]; e = E(.9); prophet(e, form(540, 640, .98), farbe=(150, 130, 116), unten=(120, 112, 104)); mich_ = form(540, 330, .74); mensch(e, mich_, "fachmann", 1, "offen", "ernst", 0, haar=(180, 172, 160), C=FR, koerper=False); L.append(e); g = E(1.2, mitte=(540, 200), weg=lambda t: (0, 0, 1, 0, .25 + .5 * abs(math.sin(t * 3.2)))); [g.s([(540 + 190 * math.cos(a), 300 + 190 * math.sin(a)), (540 + 190 * math.cos(a + .16), 300 + 190 * math.sin(a + .16))], 13, (255, 210, 100), False, False) for a in np.arange(3.0, 6.5, .3)]; g.text((800, 210), "?", FB(210), (255, 210, 100)); L.append(g); return L
def s44():
    L = []; gewoelbe(L, 1, 1.05, 12)
    for i in range(4): e = E(1.0 + i * .02, weg=lambda t, i=i: (0, -700 * (1 - weich((t - .45 * (3 - i)) / .35)), 1, 0, 1 if t > .45 * (3 - i) else 0)); y = 470 + i * 200; geruest(e, 230, 850, y, y + 200, 26); L.append(e)
    return L
def verschraenkt(e, farbe=KUTTE, C=HE, y=920):
    arm(e, [(240, y - 40), (300, y + 90), (660, y + 20)], 120, farbe); arm(e, [(840, y - 40), (790, y + 110), (420, y + 60)], 120, mal(farbe, .85)); [finger(e, [(640 + i * 6, y - 26 + i * 30), (730, y - 30 + i * 30)], 32, C["h"]) for i in range(4)]
def s45():
    L = [terra(1.0, 66)]; L.append(E(.1, True).schein(540, 440, 700, (255, 200, 130), .45)); e = E(1.0, mitte=(540, 700), weg=lambda t: (14 * math.sin(t * 7) * max(0, 1 - t / 2.2), 0, 1, 0, 1)); mich(e, form(540, 490, 1.15), 1, "eng", "ernst", 0, 10, True); verschraenkt(e); L.append(e); return L
def s46():
    L = [putz(1.05, 68)]; L.append(E(.1, True).schein(520, 440, 700, (255, 236, 180), .45)); e = E(1.0); mich(e, form(460, 540, 1.15), 1, "offen", "froh", 10, 7); L.append(e); h = E(1.2, mitte=(860, 900), weg=lambda t: (0, 60 * (1 - weich(t / .4)), 1, .03 * math.sin(t * 4), 1)); faust(h, form(870, 820, .85), HE, KUTTE, -1); finger(h, [(842, 790), (840, 690), (846, 590)], 44, HE["h"]); L.append(h); return L
def s47():
    L = [lapis(1.0, 70)]; L.append(E(.1, True).schein(540, 420, 700, (255, 220, 150), .45)); a = E(.95); papst(a, form(780, 480, .80), 1, "gross", "ernst", -14); L.append(a); b = E(1.05, mitte=(280, 700), weg=lambda t: (0, 5 * math.sin(t * 6), 1, .012 * math.sin(t * 5), 1)); mich(b, form(290, 440, .86), 1, "offen", "froh", 14, 7); L.append(b); return L
def s48():
    L = [lapis(1.05, 72)]; e = E(.95); f = form(540, 560, .84); prophet(e, f, False, farbe=(158, 138, 112), unten=(128, 112, 94)); mensch(e, form(540, 300, .64), "fachmann", 1, "offen", "ernst", 0, haar=(180, 172, 160), C=FR, koerper=False)
    for x, y, c in ((-120, -60, TERRA), (100, 20, GRUEN), (-60, 330, OCKER)): e.f(f([(x - 40, y - 36), (x + 40, y - 40), (x + 44, y + 40), (x - 38, y + 36)]), mal(c, .8), False); [e.s(f([(x + a, y - 48), (x + a, y - 28)]), 6, PAPIER, False) for a in (-28, 0, 28)]
    L.append(e)
    for v in (-1, 1): h = E(1.1, mitte=(540 + v * 150, 540), weg=lambda t, v=v: (0, 0, 1, v * .06 * math.sin(t * 3), 1)); arm(h, [(540 + v * 140, 470), (540 + v * 250, 580), (540 + v * 330, 540)], 60, (158, 138, 112)); g = form(540 + v * 360, 530, .72, v < 0); h.f(g([(-50, -40), (40, -50), (60, 10), (30, 60), (-50, 50)]), FR["h"]); [finger(h, g([(30, y), (100, y * 1.6 - 14)]), 26, FR["h"]) for y in (-34, -6, 22, 46)]; L.append(h)
    return L
def s49():
    L = []; gewoelbe(L, 1, 1.25, 14); L.append(E(.1, True).schein(540, 420, 760, (255, 230, 180), .5)); return L
def besucher(e, x, y, s, farbe, haar, flip=False, kap=None, C=HR, dreh=-1.05):
    f = form(x, y, s, flip); p = e.f(f([(-190, 1000), (-200, 420), (-120, 260), (0, 220), (110, 270), (180, 420), (180, 1000)]), farbe); e.in_(p, f([(-240, 300), (-60, 330), (-40, 1000), (-240, 1000)]), mal(farbe, .5)); e.s(f([(-40, 290), (-40, 120)]), 100 * s, C["s"], False, False); g = form(*f([(-50, 20)])[0], s * .92, flip, -dreh if flip else dreh); profil(e, g, "offen", bart=False, haar=haar, C=C)
    if kap: q = e.f(g([(-150, -60), (-120, -190), (0, -232), (90, -190), (112, -100), (0, -110)]), kap); e.f(g([(70, -128), (200, -120), (206, -92), (90, -90)]), mal(kap, .7), False)
def s50():
    L = [putz(1.0, 74)]; deckenstueck(L, 170); L.append(E(.1, True).strahl([(300, -60), (780, -60), (1000, 1400), (80, 1400)], (255, 240, 200), .5)); e = E(.7); besucher(e, 560, 520, .72, (96, 110, 150), (60, 44, 44)); besucher(e, 1010, 540, .72, GRUEN, (190, 120, 60), True); L.append(e); e = E(1.1, weg=lambda t: (0, 4 * math.sin(t * 2), 1, 0, 1)); besucher(e, 250, 640, .95, (208, 90, 70), (96, 58, 40), kap=(60, 110, 170)); besucher(e, 850, 690, .95, OCKER, (70, 48, 40), True); L.append(e)
    h = E(1.2); arm(h, [(640, 1300), (590, 1000), (560, 760)], 80, OCKER); h.f(kreis(560, 740, 44), HR["h"]); h.f([(490, 560), (600, 545), (622, 735), (512, 750)], (28, 30, 42), False); h.f([(502, 574), (592, 562), (610, 722), (522, 734)], (120, 190, 220), False); h.f(kreis(556, 650, 26), ROSA); L.append(h); return L
def s51():
    L = [terra(1.05, 76)]; L.append(E(.1, True).schein(540, 480, 640, (255, 150, 110), .5)); e = E(1.0, mitte=(540, 900), weg=lambda t: (0, 0, 1, .05 * math.sin(t * 3), 1)); mensch(e, form(540, 520, 1.15, dreh=.10), "freund", 1, "zu", "schmerz", 0, (208, 90, 70), (96, 58, 40)); L.append(e)
    h = E(1.1); arm(h, [(1010, 1200), (960, 860), (760, 760)], 110, (208, 90, 70)); [finger(h, [(750, 730 + i * 34), (650, 716 + i * 38)], 36, HR["h"]) for i in range(4)]; h.f(kreis(756, 780, 58), HR["h"]); L.append(h); b = E(1.3, mitte=(790, 560), weg=lambda t: (0, 0, 1 + .12 * math.sin(t * 8), 0, 1)); [b.s([(850 + 60 * math.cos(a), 560 + 60 * math.sin(a)), (850 + 140 * math.cos(a), 560 + 140 * math.sin(a))], 22, (255, 224, 90), False) for a in (-2.2, -1.4, -.6, .2)]; L.append(b); return L
def s52():
    L = []; e = E(.2); gewoelbe(L, 1, .9, 16); L.append(E(.1, True).schein(540, 460, 620, (255, 226, 170), .5)); e = E(1.0); mich(e, form(540, 540, 1.2), 1, "eng", "froh", 0, 13); arm(e, [(960, 1240), (900, 900), (740, 640)], 110, KUTTE); [finger(e, [(752, 610 + i * 32), (690, 604 + i * 36)], 34, HE["h"]) for i in range(4)]; L.append(e); return L
def s53():
    L = [terra(.9, 78)]; L.append(E(.1, True).schein(500, 520, 640, (255, 190, 120), .45)); e = E(1.0, mitte=(480, 700), weg=lambda t: (6 * math.sin(t * 16), 0, 1, 0, 1)); mich(e, form(480, 680, 1.05), 1, "eng", "schmerz", 0, 12); L.append(e)
    for i, (x, y, t_, g) in enumerate(((330, 190, "Der Hals!", 84), (770, 320, "Die Farbe!", 78))): b = E(1.3, mitte=(x, y), weg=lambda t, i=i: (0, 0, .2 + .8 * weich((t - i * .7) / .22), 0, 1 if t >= i * .7 else 0)); blase(b, x, y, t_, g, PAPIER, ((70, 190), (-120, 150))[i]); L.append(b)
    return L
def s54():
    L = []; schoepfung(L, lambda t: (0, 5 * math.sin(t * 1.3), 1, 0, 1), None, 1.0, 660); L.insert(2, E(.1, True).schein(560, 640, 460, (255, 230, 170), .6)); p = E(.95, mitte=(540, 660), weg=lambda t: (0, 5 * math.sin(t * 1.3), 1, .03 * math.sin(t * 2), 1)); pinsel(p, (380, 930), (600, 560), 26, LAPIS); L.insert(-2, p); return L

PLAN = [("s01", None, "staub", ""), ("s02", "stammt von einem", "staub", "hart"), ("s03", "Michelangelo ist Anfang", "staub", "tinte"), ("s55", "aber als Bildhauer", "staub", "hart"), ("s04", "Sein David", "staub", "hart"), ("s05", "Da bekommt", "gold", "hart"), ("s06", "Er soll in", "gold", "blende"), ("s07", "Michelangelo wehrt", "", "hart"), ("s08", "schlägt seinen", "gold", "hart"), ("s09", "Doch der Papst", "", "schlag"),
        ("s10", "Also steht", "staub", "tinte"), ("s11", "Ja er steht", "staub", "hart"), ("s12", "Dass er im", "", "hart"), ("s13", "In Wahrheit", "staub", "hart"), ("s14", "Gleich am Anfang", "", "hart"), ("s15", "schief Der Putz", "", "hart"), ("s16", "und auf den frischen", "", "blende"), ("s17", "Michelangelo will", "staub", "hart"), ("s18", "aber der Papst schickt", "gold", "hart"),
        ("s19", "Wie es ihm", "staub", "tinte"), ("s20", "Er schreibt", "", "hart"), ("s21", "und das ist eine", "", "hart"), ("s22", "Vom vielen", "staub", "hart"), ("s23", "wie den Katzen", "", "hart"), ("s24", "Sein Bauch", "staub", "hart"), ("s25", "Dann ist das", "", "hart"), ("s26", "Der Pinsel über", "", "hart"), ("s27", "und macht daraus", "gold", "schlag"),
        ("s28", "Neben das", "", "tinte"), ("s29", "sich selbst krumm", "staub", "hart"), ("s30", "Am Schluss", "gold", "hart"), ("s31", "Ich bin hier", "staub", "blende"), ("s32", "und ein Maler", "", "hart"), ("s33", "Das schreibt", "gold", "schlag"),
        ("s34", "Unten wird", "staub", "tinte"), ("s35", "Wann ist", "", "hart"), ("s36", "Wenn ich kann", "", "hart"), ("s37", "Daraufhin so", "glut", "hart"), ("s38", "Schüler droht", "funken", "schlag"), ("s39", "ihn vom Gerüst", "", "hart"),
        ("s40", "Im Herbst", "gold", "tinte"), ("s41", "Mehr als", "gold", "hart"), ("s42", "Nur der Papst findet", "", "hart"), ("s43", "ohne Gold", "gold", "hart"), ("s44", "Dafür müsste", "staub", "hart"), ("s45", "und das will", "", "hart"), ("s46", "Also erklärt", "staub", "hart"), ("s47", "Heiliger Vater", "gold", "hart"), ("s48", "und die dort", "staub", "hart"), ("s49", "Und die Decke", "gold", "blende"),
        ("s50", "Heute legen", "staub", "tinte"), ("s51", "Nach ein paar", "", "hart"), ("s52", "worüber er sich", "gold", "hart"), ("s53", "Kennst du", "", "hart"), ("s54", "Dem gehört", "gold", "blende")]
ZITATE = [("Der Pinsel über", "Fußboden", "Michelangelo", "Gedicht an einen Freund, um 1509"), ("Ich bin hier", "nicht", "Michelangelo", "Schluss desselben Gedichts"), ("Heiliger Vater", "reich", "Michelangelo zum Papst", "erzählt von Giorgio Vasari")]
TITEL = ("s03", [("MICHELANGELO", 226, "GARABD.TTF", 104, 10, False), ("FLORENZ 1508", 322, "GARABD.TTF", 48, 9, True)]); SCHLUSS = [("Und ein Maler", 230, "GARAIT.TTF", 80, 0, False), ("war er doch.", 318, "GARAIT.TTF", 80, 0, False)]
ZEITEN = {}; STOESSE = [("eine Legende", 1, 0)]; ERSETZEN = {"fünfzehnhundertacht": "1508", "fünfzehnhundertzwölf": "1512"}; STICH = (1.02, 1.0, .97)
