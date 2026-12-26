"""Der große Mondschwindel 1835: Mondtürkis, Koralle und Zeitungspapier. Eigene Figuren: Mondmenschen mit Fledermausflügeln, zweibeinige Biber, einhörnige Ziege, Bison, Herschel, Locke, Tante Caroline, Zeitungsjunge, Astronaut; Riesenfernrohr, Linse, Zeitung."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nacht import *
weich = lambda u: min(1, max(0, u)) ** 2 * (3 - 2 * min(1, max(0, u)))
E = Ebene
mal = lambda c, k: tuple(int(min(255, v * k)) for v in c)
HE = dict(h=(236, 188, 150), s=(166, 104, 82), t=(40, 26, 34), l=(170, 78, 70), b=(60, 40, 38))
MM = dict(h=(240, 196, 140), s=(176, 104, 72), t=(70, 28, 38), l=(150, 58, 52), b=(110, 42, 30))      # Mondmenschen
ROT, JA, WE = (206, 66, 54), (52, 84, 96), (186, 132, 66)
KUPFER, KUPFER2 = (206, 104, 52), (112, 44, 38)
TUERKIS, TIEF = (34, 122, 128), (8, 26, 40)
KORALLE, KORALLE2 = (244, 112, 88), (140, 44, 62)
MBODEN, MBODEN2 = (150, 208, 196), (52, 110, 118)
PAPIER, PAPIER2, TINTE = (240, 226, 190), (178, 158, 122), (34, 30, 38)
SONNE, MESSING, MESSING2 = (255, 206, 104), (222, 168, 74), (120, 76, 34)
FB = lambda g: schrift("GARABD.TTF", g)
_n = lambda s: re.sub(r"[^a-zäöüß0-9 ]", "", s.lower())
_W = json.load(open(Path(__file__).resolve().parent / "worte.json", encoding="utf8")); _w = [_n(x[0]) for x in _W]
def wz(p, v=0): q = _n(p).split(); return _W[next(i for i in range(len(_w)) if _w[i:i + len(q)] == q) + v][1]
seit = lambda szene, p, v=0: wz(p, v) - wz(szene) + .10
mond = lambda hell=1.0, seed=3: grund(mal(TIEF, hell * 1.2), mal(TUERKIS, hell), seed, .45)
papierwelt = lambda hell=1.0, seed=5: grund(mal((190, 150, 96), hell), mal((74, 46, 40), hell), seed, .4)
nacht_ = lambda hell=1.0, seed=7: grund(mal((22, 30, 58), hell), mal((92, 60, 84), hell), seed, .45)
korall = lambda hell=1.0, seed=9: grund(mal((196, 74, 66), hell), mal((62, 20, 42), hell), seed, .5)
def ft(e, f, x, y, t, g, col=TINTE, extra=0): a = f([(0, 0), (1, 0)]); w = math.degrees(math.atan2(a[1][1] - a[0][1], a[1][0] - a[0][0])); X, Y = f([(x, y)])[0]; e.text((X, Y), t, FB(int(g * f.s)), col, dreh=-w + extra)


# ── Köpfe ──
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


def jacke(e, f, farbe=JA, weste=WE, seite=1, lang=1400, tuch=ROT):
    s = f.s; p = e.f(f([(-60, 180), (-140, 226), (-290, 280), (-372, 440), (-400, lang), (400, lang), (372, 440), (290, 280), (140, 226), (60, 180)]), farbe)
    e.in_(p, f([(seite * 90, 100), (seite * 120, 420), (seite * 90, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .5)); e.in_(p, f([(seite * 240, 100), (seite * 244, 480), (seite * 210, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .2)); e.rillen(p, .2, 30 * s, 9 * s, mal(farbe, .25), 1 if seite > 0 else 0, .5)
    e.f(f([(-82, 210), (82, 210), (0, 560)]), (240, 232, 214), False); q = e.f(f([(-96, 330), (0, 560), (96, 330), (120, lang), (-120, lang)]), weste, False); e.in_(q, f([(seite * 20, 300), (seite * 300, 300), (seite * 300, lang), (seite * 20, lang)]), mal(weste, .5), False)
    for v in (-1, 1): e.f(f([(v * 76, 196), (v * 150, 226), (v * 176, 390), (v * 120, 430), (v * 100, 640), (v * 96, 340)]), mal(farbe, 1.25 if v != seite else .42), False)
    for y in range(620, 900, 80): e.f(f(kreis(0, y, 11)), mal(weste, .35))
    e.f(f([(-70, 190), (0, 222), (70, 190), (78, 236), (0, 268), (-78, 236)]), tuch); e.f(f([(-14, 236), (14, 236), (44, 340), (-30, 330)]), mal(tuch, .75))


def hals(e, f, C): e.f(f([(-58, 110), (58, 110), (72, 250), (-72, 250)]), C["s"], False)
def zylinder(e, f, col=(34, 36, 50), band=ROT, h=250, seite=1):
    p = e.f(f([(-118, -120), (-128, -120 - h), (0, -136 - h), (128, -120 - h), (118, -120)]), col, False); e.in_(p, f([(seite * 40, 0), (seite * 40, -500), (seite * 300, -500), (seite * 300, 0)]), mal(col, .35), False); e.s(f([(-90, -140), (-98, -110 - h)]), 12 * f.s, mal(col, 2.0)); e.f(f([(-120, -120), (120, -120), (122, -164), (-122, -164)]), band, False); e.f(f([(-196, -128), (-90, -112), (0, -106), (90, -112), (196, -128), (180, -96), (0, -78), (-180, -96)]), mal(col, 1.25))
def mann(e, f, art="zylinder", bart="koteletten", farbe=(70, 60, 74), seite=1, augen="offen", mund="ernst", blickx=0, C=HE, haar=(110, 74, 48), weste=(120, 60, 54), koerper=True):
    if koerper: hals(e, f, C); jacke(e, f, farbe, weste, seite, tuch=(238, 232, 220))
    if bart == "voll": e.f(f([(-122, 10), (-128, 90), (-90, 200), (0, 262), (90, 200), (128, 90), (122, 10)]), haar)
    kopf(e, f, C, seite, augen, mund, blickx, alt=True)
    e.f(f([(-122, -20), (-134, -100), (-90, -178), (0, -204), (90, -178), (134, -100), (122, -20), (104, -96), (40, -128), (-50, -120), (-104, -90)]), haar)
    if bart in ("koteletten", "voll"):
        for v in (-1, 1): q = e.f(f([(v * 128, -60), (v * 100, -40), (v * 98, 40), (v * 72, 96 if bart == "koteletten" else 150), (v * 96, 160), (v * 140, 90)]), haar if v != seite else mal(haar, .5)); e.rillen(q, 1.4, 16 * f.s, 5 * f.s, mal(haar, .4), 1, .4, 4)
    if bart == "schnauz": e.f(f([(0, 80), (40, 78), (82, 104), (40, 104), (0, 96), (-40, 104), (-82, 104), (-40, 78)]), haar)
    if bart == "voll": q = e.f(f([(-98, 90), (-60, 150), (0, 152), (60, 150), (98, 90), (84, 200), (0, 258), (-84, 200)]), haar); e.rillen(q, 1.57, 18 * f.s, 6 * f.s, mal(haar, .4), 1, .4, 6)
    if art == "zylinder": zylinder(e, f, seite=seite)


# ── Hände ──
def arm(e, pts, w, col, seite=1): e.s(pts, w + 10, SCHWARZ, True, False); e.s(pts, w, col, True, False); e.s([(x, y + w * .28) for x, y in pts], w * .34, mal(col, .45), True, False)
def finger(e, pts, w, h): e.s(pts, w + 9, SCHWARZ, True, False); e.s(pts, w, h, True, False); p = pts[-1]; e.f(kreis(p[0], p[1], w * .5), h)
def faust(e, f, C=HE, aermel=JA, v=1, lang=700):
    """Geballte Hand, Handmitte (0, 0), Ärmel nach unten"""
    s = f.s; m = lambda p: f([(x * v, y) for x, y in p]); q = e.f(m([(-66, 90), (66, 90), (120, lang), (-120, lang)]), aermel, False); e.in_(q, m([(20, 60), (150, 60), (170, lang + 20), (20, lang + 20)]), mal(aermel, .5), False); e.s(m([(-70, 104), (70, 104)]), 26 * s, (236, 228, 210), False, False)
    p = e.f(m([(-64, 92), (-78, 10), (-66, -60), (0, -78), (66, -56), (78, 14), (60, 92)]), C["h"]); e.in_(p, m([(24, -100), (30, 100), (140, 100), (140, -100)]), C["s"])
    for y in (-46, -10, 26, 58): e.f(m([(-82, y - 16), (8, y - 20), (22, y), (8, y + 18), (-82, y + 16), (-94, y)]), C["h"]); e.s(m([(-80, y + 18), (-20, y + 21), (14, y + 16)]), 6 * s, C["t"])
    e.s(m([(66, 40), (50, -20), (6, -70)]), 40 * s, C["t"]); e.s(m([(66, 40), (50, -20), (6, -70)]), 30 * s, C["h"])
def langhand(e, f, C=HE, aermel=JA, auf=False, lang=900):
    """Waagerechte Hand, Finger nach rechts, Handgelenk bei (-90, 0); auf: Handfläche nach oben"""
    s = f.s; q = e.f(f([(-80, -58), (-lang, -110), (-lang, 130), (-80, 66)]), aermel, False); e.in_(q, f([(-60, 14), (-lang, 20), (-lang, 160), (-60, 90)]), mal(aermel, .45), False); e.s(f([(-86, -62), (-86, 70)]), 30 * s, (236, 228, 210), False, False)
    F = [[(40, y), (120, y + (2 if not auf else 8)), (196 - abs(i - 1) * 14, y + (14 if not auf else -6))] for i, y in enumerate((-34, -8, 18, 42))]
    for p in F: finger(e, f(p), 30 * s, C["h"])
    p = e.f(f([(-84, -50), (0, -62), (62, -48), (74, 10), (58, 56), (-10, 66), (-84, 56)]), C["h"]); e.in_(p, f([(-100, 20), (100, 10), (100, 90), (-100, 90)]), C["s"]); finger(e, f([(-30, -40), (30, -78), (92, -84)]), 32 * s, C["h"])


# ── Mondwelt ──
def sterne(L, n=70, seed=2, y1=900):
    r = np.random.default_rng(seed); e = E(.08); [e.f(kreis(r.uniform(0, W), r.uniform(0, y1), g := r.uniform(1.6, 4.6), n=8), mal((226, 240, 232), r.uniform(.5, 1))) for _ in range(n)]; L.append(e)
def erde(L, x, y, r, t=.14):
    e = E(t); p = e.f(kreis(x, y, r, n=44), (70, 150, 190)); f = form(x, y, r / 100)
    for q in ([(-70, -60), (-20, -84), (10, -50), (-16, -20), (-30, 20), (-56, 0)], [(-20, 24), (14, 30), (6, 70), (-14, 92), (-24, 56)], [(34, -70), (90, -50), (96, 10), (60, 30), (44, -6), (24, -30)]): e.in_(p, f(q), (196, 178, 104))
    e.in_(p, f([(34, -120), (54, -30), (40, 40), (10, 120), (160, 120), (160, -120)]), (16, 40, 66)); [e.in_(p, f([(-90, a), (-20, a - 8), (40, a + 4), (-20, a + 5)]), (232, 240, 236)) for a in (-36, 14, 52)]
    e.s(kreis(x, y, r - 3, n=44) + [(x + r - 3, y)], 6, (190, 226, 226), True, False); L += [E(.1, True).schein(x, y, r * 2.4, (90, 170, 190), .55), e]
def boden(L, y=860, t=.7, col=MBODEN, seed=1, krater=6):
    r = np.random.default_rng(seed); e = E(t); X = np.linspace(-100, 1180, 9); p = e.f([(-120, 2000)] + [(x, y + r.uniform(-34, 34)) for x in X] + [(1200, 2000)], col, True); e.in_(p, [(-200, y + 210), (400, y + 160), (1300, y + 230), (1300, 2100), (-200, 2100)], mal(col, .72))
    for i in range(krater): x, yy, a = r.uniform(20, 1060), y + r.uniform(90, 330), r.uniform(44, 110); e.f(kreis(x, yy, a, a * .3), mal(col, .42)); e.f(kreis(x + 5, yy + a * .09, a * .84, a * .2), mal(col, .6)); e.s([(x - a, yy), (x, yy + a * .33), (x + a, yy)], 7, mal(col, 1.25))
    L.append(e)
def berge(L, y=860, col=MBODEN2, seed=4, h=240, t=.35):
    r = np.random.default_rng(seed); e = E(t); x = -80
    while x < 1100:
        b, a = r.uniform(170, 300), r.uniform(.5, 1) * h; q = [(x, y + 60), (x + b * .42, y - a), (x + b * .56, y - a * .86), (x + b, y + 60)]; e.f(q, col, False); e.f([(x + b * .42, y - a), (x + b * .56, y - a * .86), (x + b, y + 60), (x + b * .5, y + 60)], mal(col, .5), False); x += b * .72
    L.append(e)
def pflanze(e, x, y, s=1.0, art=0, col=KORALLE, dreh=0.0):
    f = form(x, y, s, dreh=dreh)
    if art == 0:      # Fächerkoralle
        for a, l in ((-.7, 150), (-.35, 210), (0, 240), (.35, 200), (.7, 140)): b = (math.sin(a) * l, -math.cos(a) * l); e.s(f([(0, 0), (b[0] * .4, b[1] * .6), b]), 22 * s, mal(col, .8 if a > .1 else 1), True, False); e.f(f(kreis(b[0], b[1], 20)), mal(col, 1.12 if a <= .1 else .85))
    else:      # Mohn
        e.s(f([(0, 0), (12, -110), (0, -210)]), 12 * s, (40, 110, 92), True, False); [e.f(f([(0, -210), (v * 70, -236), (v * 76, -296), (v * 20, -290)]), mal(col, 1 if v < 0 else .72)) for v in (-1, 1)]; e.f(f([(-34, -230), (0, -300), (34, -230), (0, -206)]), mal(col, 1.2)); e.f(f(kreis(0, -232, 14)), TINTE)
def mondland(L, hell=1.0, by=860, er=(800, 300, 130), seed=1, deko=True):
    L.append(mond(hell, seed + 2)); sterne(L, seed=seed)
    if er: erde(L, *er)
    berge(L, by, seed=seed + 3); boden(L, by, seed=seed)
    if deko: e = E(.75); pflanze(e, 90, by + 70, 1.0, 0); pflanze(e, 1000, by + 80, .9, 1); pflanze(e, 930, by + 110, .7, 1, (255, 150, 96)); L.append(e)

def zott(e, f, x, y, a, b, n, tief, col, seed=1):
    """Zottige Fellform"""
    r = np.random.default_rng(seed); w = np.linspace(0, 2 * math.pi, 2 * n + 1)[:-1]; return e.f(f([(x + (a + (tief * r.uniform(.6, 1.2) if i % 2 else 0)) * math.cos(q + .06 * (i % 2)), y + (b + (tief * r.uniform(.6, 1.2) if i % 2 else 0)) * math.sin(q + .06 * (i % 2))) for i, q in enumerate(w)]), col, False)
def fell(e, f, pts, l=26, w=7, col=KUPFER2): [e.s(f([(x, y), (x + l * .1, y + l * .5), (x - l * .1, y + l)]), w * f.s, col) for x, y in pts]
def fluegel(e, f, v=1, haut_=(196, 78, 84), hell=1.0):
    """Fledermausflügel ab Schulter (0, 0) nach außen, Spannweite etwa 560"""
    m = lambda p: f([(x * v, y) for x, y in p]); hg = (250, -250); sp_ = [(560, 60), (420, 230), (250, 300), (90, 330)]; P = [(0, 0), (110, -170), hg, (420, -170), sp_[0]]
    for a, b in zip(sp_, sp_[1:]): P += [((a[0] * .75 + b[0] * .25) * .9, (a[1] * .7 + b[1] * .3) - 44), ((a[0] * .3 + b[0] * .7) * .88, (a[1] * .3 + b[1] * .7) - 56), b]
    P += [(30, 200)]; c = mal(haut_, hell); p = e.f(m(P), c, False); e.in_(p, m([(0, 40), (200, 60), (560, 10), (620, 400), (0, 400)]), mal(c, .62)); e.rillen(p, 1.2 * v, 40 * f.s, 7 * f.s, mal(c, .4), 1, .5, 5)
    for z in sp_: e.s(m([hg, ((hg[0] + z[0]) / 2 + 26, (hg[1] + z[1]) / 2 - 10), z]), 17 * f.s, mal(KUPFER2, .75), True, False)
    e.s(m([(0, 0), (110, -170), hg]), 34 * f.s, KUPFER, True, False); e.s(m([hg, (420, -170), sp_[0]]), 20 * f.s, KUPFER, True, False); e.f(m([(236, -240), (250, -310), (272, -244)]), PAPIER)
def mkopf(e, g, seite=1, augen="offen", mund="ernst", blickx=0):
    for v in (-1, 1): e.f(g([(v * 70, -130), (v * 150, -310), (v * 196, -90)]), KUPFER if v != seite else KUPFER2, False); e.f(g([(v * 100, -140), (v * 146, -258), (v * 168, -110)]), KORALLE2, False)
    zott(e, g, 0, -10, 158, 206, 24, 34, KUPFER, 3); e.f(g([(seite * 60, -200), (seite * 150, -120), (seite * 164, 40), (seite * 90, 190), (seite * 70, 0)]), KUPFER2)
    kopf(e, g, MM, seite, augen, mund, blickx, .96)
    e.f(g([(-122, -70), (-128, -190), (0, -224), (128, -190), (122, -70), (92, -128), (70, -84), (44, -136), (14, -92), (-16, -140), (-46, -88), (-70, -134), (-96, -84)]), KUPFER, False); fell(e, g, [(x, -190 + abs(x) * .2) for x in (-90, -50, -10, 30, 70)], 40, 9)
    for v in (-1, 1): e.f(g([(v * 124, -60), (v * 92, -20), (v * 108, 20), (v * 84, 60), (v * 98, 100), (v * 60, 130), (v * 70, 180), (v * 150, 130), (v * 156, 0)]), KUPFER if v != seite else KUPFER2, False)
def mondmensch(L, x, y, s, seite=1, augen="offen", mund="ernst", blickx=0, arme="haengen", flug=0.0, tempo=3.0, tiefe=1.0, hoch=1.0, weg=None, tilt=0.0):
    """Ganze Figur, Kopf bei -265, Füße bei 440; Flügel als eigene Ebenen, die schlagen"""
    f = form(x, y, s); basis = weg or (lambda t: (0, 0, 1, 0, 1))
    for v in (-1, 1):
        q = f([(v * 80, -110)])[0]
        def w(t, v=v): b = basis(t); return (b[0], b[1], b[2], b[3] + v * (flug * math.sin(t * tempo) - tilt), b[4])
        e = E(tiefe * .96, mitte=tuple(q), weg=w); fluegel(e, form(q[0], q[1], s * hoch), v, hell=1.0 if v != seite else .72); L.append(e)
    e = E(tiefe, mitte=(x, y), weg=weg)
    for v in (-1, 1): c = KUPFER if v != seite else mal(KUPFER, .62); e.s(f([(v * 46, 150), (v * 62, 280), (v * 54, 420)]), 78 * s, c, True, False); e.f(f([(v * 20, 412), (v * 80, 408), (v * 122, 446), (v * 24, 448)]), MM["s"]); fell(e, f, [(v * 50, 230), (v * 72, 290), (v * 48, 340)], 34, 8)
    A = {"haengen": [(116, -90), (156, 40), (138, 150)], "zeigen": [(116, -90), (190, -30), (250, -150)], "hoch": [(116, -100), (210, -170), (220, -320)]}[arme]
    for v in (-1, 1):
        a = A if (v == 1 or arme == "hoch") else [(116, -90), (156, 40), (138, 150)]; c = KUPFER if v != seite else mal(KUPFER, .62); e.s(f([(v * p, r) for p, r in a]), 54 * s, c, True, False); z = np.array(a[-1]) - np.array(a[-2]); z = z / np.hypot(*z)
        for d in (-.5, -.15, .2, .55): cs, sn = math.cos(d), math.sin(d); u = (z[0] * cs - z[1] * sn, z[0] * sn + z[1] * cs); e.s(f([(v * a[-1][0], a[-1][1]), (v * (a[-1][0] + u[0] * 70), a[-1][1] + u[1] * 70)]), 17 * s, MM["h"], True, False)
    p = e.f(f(sp([(0, -160), (90, -150), (146, -110), (138, 20), (96, 110), (104, 200), (0, 214)])), KUPFER); e.in_(p, f([(seite * 40, -200), (seite * 60, 0), (seite * 30, 260), (seite * 300, 260), (seite * 300, -200)]), KUPFER2); r = np.random.default_rng(8); fell(e, f, [(r.uniform(-100, 90), r.uniform(-120, 160)) for _ in range(22)], 34, 8, mal(KUPFER2, .85))
    mkopf(e, form(*f([(0, -290)])[0], s * .74), seite, augen, mund, blickx); L.append(e); return f

def biber(e, f, blick=0, arm=0, seite=1, froh=True):
    """Aufrechter Biber ohne Schwanz, von vorn: Kopf bei -190, Füße bei 330"""
    s = f.s; F, F2 = (150, 88, 52), (78, 40, 34)
    for v in (-1, 1): e.f(f([(v * 30, 290), (v * 110, 286), (v * 170, 330), (v * 36, 336)]), (214, 130, 74) if v != seite else (140, 74, 50)); [e.s(f([(v * (80 + i * 24), 300), (v * (92 + i * 26), 330)]), 5 * s, F2) for i in range(3)]
    p = zott(e, f, 0, 110, 170, 206, 26, 20, F, 4); e.in_(p, f([(seite * 50, -140), (seite * 80, 100), (seite * 40, 360), (seite * 300, 360), (seite * 300, -140)]), F2); e.f(f([(-90, 40), (0, 0), (84, 44), (96, 180), (0, 270), (-100, 180)]), (206, 150, 96)); fell(e, f, [(-60, 80), (-20, 60), (20, 90), (-50, 140), (0, 150), (40, 170), (-20, 200)], 26, 6, (140, 84, 52))
    for v in (-1, 1): e.f(f(kreis(v * 104, -290, 38)), F if v != seite else F2); e.f(f(kreis(v * 104, -286, 20)), KORALLE2)
    k = zott(e, f, 0, -190, 142, 122, 24, 16, F, 6); e.in_(k, f([(seite * 50, -340), (seite * 74, -180), (seite * 50, -40), (seite * 300, -40), (seite * 300, -340)]), F2)
    for v in (-1, 1): e.f(f(kreis(v * 54, -220, 27, 30)), SCHWARZ); e.f(f(kreis(v * 54, -220, 21, 24)), (246, 240, 224)); e.f(f(kreis(v * 54 + blick, -216, 12, 14)), SCHWARZ); e.f(f(kreis(v * 54 + blick - 4, -222, 4)), (255, 255, 250)); e.s(f([(v * 22, -258), (v * 54, -272), (v * 90, -254)]), 13 * s, F2)
    e.f(f([(-70, -150), (0, -180), (70, -150), (60, -108), (0, -96), (-60, -108)]), (206, 150, 96)); e.f(f([(-30, -178), (0, -190), (30, -178), (0, -146)]), SCHWARZ); [e.f(f([(a, -108), (a + 21, -108), (a + 20, -56), (a + 1, -56)]), (250, 238, 200), False) for a in (-22, 1)]; e.s(f([(0, -108), (0, -56)]), 4 * s, SCHWARZ, False, False); e.s(f([(-58, -118), (0, -106), (58, -118)]), 8 * s, SCHWARZ)
    [e.s(f([(v * 60, -140 + i * 12), (v * 150, -156 + i * 26)]), 4 * s, F2) for v in (-1, 1) for i in range(3)]
    for v in (-1, 1):
        a = [(v * 140, 0), (v * 196, 80), (v * 120, 130)] if not arm or v == -1 else [(v * 140, 0), (v * 214, -10), (v * 236, -110)]; e.s(f(a), 66 * s, SCHWARZ, True, False); e.s(f(a), 56 * s, F if v != seite else F2, True, False); [e.s(f([a[-1], (a[-1][0] - (v * 30 if a[-1][1] > 0 else 14 * i), a[-1][1] + (14 * i if a[-1][1] > 0 else -38))]), 15 * s, SCHWARZ, True, False) for i in (-1, 0, 1)]

ZB, ZB2 = (104, 146, 200), (44, 66, 116)
def ziege(e, f, papier=False):
    """Bläuliche Ziege mit einem Horn, Blick nach rechts; Hufe bei 300, Hornspitze bei -480"""
    s = f.s; c, c2 = (ZB, ZB2) if not papier else (PAPIER, PAPIER2)
    for x, k in ((-150, .7), (120, .7), (-200, 1), (70, 1)): e.s(f([(x, 60), (x + (16 if x < 0 else 4), 170), (x, 290)]), 44 * s, mal(c, k * .95), True, False); e.f(f([(x - 26, 270), (x + 24, 270), (x + 32, 306), (x - 30, 306)]), TINTE, False)
    p = e.f(f([(-240, -60), (-120, -110), (60, -110), (150, -170), (180, -280), (260, -260), (250, -120), (180, 40), (60, 110), (-140, 110), (-240, 50)]), c); e.in_(p, f([(-300, 40), (-60, 50), (120, 10), (220, -100), (300, -100), (300, 200), (-300, 200)]), c2); fell(e, f, [(x, y) for x, y in ((-190, -30), (-130, -60), (-60, -50), (10, -60), (80, -40), (-160, 20), (-90, 10), (-20, 20), (130, -110), (170, -170))], 44, 9, c2)
    e.f(f([(-236, -50), (-290, -100), (-270, -30), (-236, -10)]), c); e.f(f([(180, -330), (110, -372), (130, -310), (190, -290)]), c2)
    h = e.f(f([(176, -330), (230, -380), (290, -352), (376, -262), (372, -222), (320, -212), (240, -230), (190, -260)]), c); e.in_(h, f([(180, -262), (280, -270), (400, -240), (400, -180), (180, -180)]), c2); e.f(f([(300, -216), (352, -214), (336, -120), (300, -60), (290, -140)]), (236, 236, 220) if not papier else c); e.s(f([(312, -196), (318, -110)]), 6 * s, c2)
    e.f(f(kreis(268, -314, 21)), SCHWARZ); e.f(f(kreis(268, -314, 15)), SONNE); e.f(f([(256, -318), (280, -318), (280, -311), (256, -311)]), SCHWARZ, False); e.f(f(kreis(362, -252, 7)), SCHWARZ); e.s(f([(376, -232), (340, -238), (310, -230)]), 6 * s, SCHWARZ)
    q = e.f(f([(206, -362), (262, -368), (300, -640)]), (250, 228, 170), False); [e.s(f([(210 + i * 13, -392 - i * 40), (264 + i * 6, -404 - i * 40)]), 7 * s, (170, 110, 60)) for i in range(5)]

def bison(e, f):
    """Bison nach rechts, Hufe bei 300"""
    s = f.s; B, B2, B3 = (128, 74, 50), (62, 32, 34), (184, 116, 70)
    for x, k in ((-230, .6), (90, .6), (-290, 1), (30, 1)): e.s(f([(x, 80), (x + 14, 190), (x, 290)]), 62 * s, mal(B2, 1.1 if k == 1 else .7), True, False); e.f(f([(x - 34, 268), (x + 30, 268), (x + 38, 308), (x - 40, 308)]), TINTE, False)
    p = e.f(f([(-360, 0), (-330, -130), (-180, -190), (-40, -290), (110, -340), (230, -270), (290, -120), (240, 70), (90, 150), (-120, 110), (-300, 120)]), B); e.in_(p, f([(-400, 40), (-150, 10), (60, 50), (300, 0), (300, 220), (-400, 220)]), B2); e.s(f([(-350, -60), (-400, 30), (-386, 130)]), 16 * s, B2)
    zott(e, f, 130, -110, 160, 176, 22, 40, B2, 5); fell(e, f, [(x, y) for x, y in ((-250, -90), (-190, -110), (-120, -140), (-60, -190), (-200, -30), (-110, -60), (0, -230), (60, -270), (130, -280), (40, -170), (90, -190))], 52, 12, B2)
    zott(e, f, 270, -60, 122, 140, 20, 26, B, 7); e.f(f([(196, 40), (340, 40), (300, 190), (250, 150), (230, 200)]), B2, False); e.f(f([(230, 0), (350, -20), (380, 40), (340, 84), (250, 76)]), B3); e.f(f(kreis(356, 26, 10, 7)), SCHWARZ); e.s(f([(262, 62), (320, 66), (362, 56)]), 7 * s, SCHWARZ)
    for a, b in ((190, -1), (330, 1)): e.f(f([(a - 24, -130), (a + 24, -120), (a + b * 76, -190), (a + b * 72, -270), (a + b * 40, -200)]), PAPIER)
    e.f(f([(180, -110), (270, -150), (374, -106), (366, -40), (270, -20), (184, -44)]), B3); e.rillen(np.array(f([(180, -110), (270, -150), (374, -106), (366, -40), (270, -20), (184, -44)])), 1.5, 22 * s, 7 * s, B2, 1, .3, 4)      # Hautlappen über den Augen
    for x in (226, 322): e.f(f(kreis(x, -20, 17)), SCHWARZ); e.f(f(kreis(x + 3, -20, 11)), SONNE); e.f(f(kreis(x + 5, -20, 6)), SCHWARZ)

# ── Zeitung, Fernrohr, Menschen ──
def blatt(e, f, b, h, kopfz="THE SUN", seed=1, von=-1.0):
    """Zeitungsblatt mit Kopf und Spalten; ab Höhe von*h beginnen die Textzeilen"""
    s = f.s; e.f(f([(-b + 14, -h + 16), (b + 16, -h + 18), (b + 18, h + 18), (-b + 16, h + 16)]), (24, 16, 22), False); p = e.f(f([(-b, -h), (b, -h + 4), (b - 4, h), (-b + 4, h - 4)]), PAPIER, False); e.in_(p, f([(b * .62, -h), (b * 1.1, -h), (b * 1.1, h), (b * .5, h)]), mal(PAPIER, .84), False)
    if kopfz: ft(e, f, 0, -h + 74, kopfz, 118); [e.s(f([(-b + 30, -h + y), (b - 30, -h + y)]), w * s, TINTE, False, False) for y, w in ((140, 7), (152, 3))]
    r = np.random.default_rng(seed); n = 3; bw = (2 * b - 60) / n
    for k in range(n):
        x = -b + 30 + k * bw
        for y in np.arange(von * h + 20, h - 24, 21): e.s(f([(x + 8, y), (x + bw * (r.uniform(.4, .9) if r.random() < .15 else .93), y)]), 6 * s, (120, 104, 88), False, False)
        if k: e.s(f([(x, von * h + 8), (x, h - 20)]), 3 * s, TINTE, False, False)
    return p
def gross(e, f, x0=-440, seite=1):
    """Riesenfernrohr im Holzgerüst, zeigt nach rechts oben; Fuß bei y 300"""
    s = f.s; H1, H2 = (168, 108, 62), (84, 48, 36)
    for a in (-250, -60, 150): e.s(f([(a, 300), (a + 60, -170 - (a + 250) * .5)]), 26 * s, H1, False, False); e.s(f([(a + 170, 300), (a + 60, -170 - (a + 250) * .5)]), 26 * s, H2, False, False)
    for y in (60, 200): e.s(f([(-280, y), (340, y)]), 20 * s, H2, False, False)
    g = form(*f([(0, -170)])[0], s, dreh=-.55); p = e.f(g([(-400, -78), (400, -118), (400, 118), (-400, 78)]), (84, 128, 132), False); e.in_(p, g([(-420, 16), (420, 20), (420, 140), (-420, 140)]), (24, 48, 60), False); e.s(g([(-390, -52), (390, -86)]), 14 * s, (176, 214, 206))
    for x, h in ((-400, 84), (-130, 98), (140, 110), (384, 130)): e.f(g([(x - 18, -h), (x + 18, -h), (x + 18, h), (x - 18, h)]), MESSING, False); e.f(g([(x - 18, 20), (x + 18, 20), (x + 18, h), (x - 18, h)]), MESSING2, False)
    e.f(g([(-470, -34), (-400, -40), (-400, 40), (-470, 34)]), MESSING2, False); e.f(g(kreis(404, 0, 26, 118)), (190, 236, 232)); e.f(g(kreis(410, 10, 15, 90)), (110, 180, 190)); return g
def maennlein(e, x, y, s, col=(26, 24, 36), hut_=True):
    f = form(x, y, s); e.f(f([(-20, 0), (20, 0), (26, 70), (-26, 70)]), col); e.s(f([(-10, 66), (-14, 130)]), 15 * s, col, False, False); e.s(f([(10, 66), (16, 130)]), 15 * s, col, False, False); e.f(f(kreis(0, -20, 17)), HE["h"]); e.s(f([(-18, 14), (-36, 56)]), 12 * s, col, False, False); e.s(f([(18, 14), (48, -24)]), 12 * s, col, False, False)
    if hut_: e.f(f([(-28, -30), (28, -30), (28, -36), (17, -36), (17, -70), (-17, -70), (-17, -36), (-28, -36)]), SCHWARZ, False)
HH = (112, 76, 54)
def herschel(e, f, seite=1, augen="offen", mund="ernst", blickx=0, koerper=True, haar=HH):
    """John Herschel: hohe Stirn, wirres Haar, Koteletten, Halsbinde"""
    if koerper: hals(e, f, HE); jacke(e, f, (58, 74, 110), (190, 144, 84), seite, tuch=(244, 236, 220))
    r = np.random.default_rng(5)
    for a in np.linspace(math.radians(176), math.radians(364), 17): l = r.uniform(196, 244); e.f(f([(112 * math.cos(a - .16), -60 + 120 * math.sin(a - .16)), (l * .8 * math.cos(a - .04), -70 + l * .9 * math.sin(a - .04)), (l * .84 * math.cos(a + .1), -64 + l * math.sin(a + .1)), (112 * math.cos(a + .2), -60 + 120 * math.sin(a + .2))]), haar if math.cos(a) * seite < .35 else mal(haar, .5))
    kopf(e, f, HE, seite, augen, mund, blickx, alt=True)
    for v in (-1, 1): c = haar if v != seite else mal(haar, .5); e.f(f([(v * 134, -120), (v * 96, -104), (v * 104, -20), (v * 90, 60), (v * 82, 104), (v * 128, 86), (v * 152, 0)]), c)
    e.f(f([(-118, -98), (-120, -170), (-40, -214), (60, -214), (120, -170), (118, -98), (74, -150), (-10, -168), (-60, -136)]), haar); [e.s(f([(x, -200), (x + 26, -176), (x + 30, -150)]), 6 * f.s, mal(haar, .5)) for x in (-60, -10, 40)]
def herr(e, f, haar, jack, weste=(150, 70, 60), hut_=False, seite=1, augen="offen", mund="ernst", blickx=0, bart="koteletten"): mann(e, f, "zylinder" if hut_ else "", bart, jack, seite, augen, mund, blickx, HE, haar, weste)
def dame(e, f, seite=1, augen="offen", mund="ernst", blickx=0, kleid=(150, 60, 74), haar=(210, 206, 200), alt=False):
    hals(e, f, HE); p = e.f(f([(-60, 180), (-190, 240), (-300, 330), (-360, 520), (-400, 1400), (400, 1400), (360, 520), (300, 330), (190, 240), (60, 180)]), kleid); e.in_(p, f([(seite * 70, 100), (seite * 120, 500), (seite * 80, 1400), (seite * 600, 1400), (seite * 600, 100)]), mal(kleid, .45)); e.f(f([(-90, 190), (0, 230), (90, 190), (150, 260), (0, 330), (-150, 260)]), (244, 236, 220))
    zott(e, f, 0, -40, 186, 206, 18, 26, (246, 238, 222), 9); kopf(e, f, HE, seite, augen, mund, blickx, .94, alt)
    for v in (-1, 1): [e.f(f(kreis(v * (100 + 10 * (i % 2)), -90 + i * 42, 32)), haar if v != seite else mal(haar, .6)) for i in range(4)]
    e.f(f([(-112, -90), (-100, -160), (0, -196), (100, -160), (112, -90), (50, -132), (0, -142), (-50, -132)]), haar); e.s(f([(-170, -120), (-90, -206), (0, -232), (90, -206), (170, -120)]), 40 * f.s, (252, 246, 232), True, False); e.s(f([(-166, -110), (-86, -190), (0, -214), (86, -190), (166, -110)]), 12 * f.s, KORALLE, True, False)
def brief(e, f, b=170, h=110, siegel=True): e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), SCHWARZ, False); e.f(f([(-b + 6, -h + 6), (b - 6, -h + 6), (b - 6, h - 6), (-b + 6, h - 6)]), PAPIER, False); e.s(f([(-b + 8, -h + 8), (0, h * .2), (b - 8, -h + 8)]), 7 * f.s, PAPIER2, False, False); siegel and e.f(f(kreis(0, h * .2, 26)), ROT)
def stempel(L, x, y, t, g, col=ROT, dreh=9, t0=0.0, b=None):
    f = FB(g); b = b or f.getlength(t) / 2 + 40; h = g * .62; e = E(1.3, mitte=(x, y), weg=lambda q: (0, 0, 1 + 1.6 * (1 - weich((q - t0) / .16)), 0, 1 if q >= t0 else 0)); F = form(x, y, 1, dreh=-math.radians(dreh)); e.f(F([(-b, -h), (b, -h), (b, h), (-b, h)]), PAPIER, False); e.s(F([(-b, -h), (b, -h), (b, h), (-b, h), (-b, -h)]), 13, col, False, False); ft(e, F, 0, 0, t, g, col); L.append(e)
def blase(e, x, y, t, g, col=PAPIER, spitze=(0, 150), b=None):
    f = FB(g); b = b or f.getlength(t) / 2 + 54; h = g * .95; e.f([(x - 34, y + h * .6), (x + spitze[0], y + spitze[1]), (x + 34, y + h * .6)], SCHWARZ, False); e.f(kreis(x, y, b + 7, h + 7, 30), SCHWARZ); e.f(kreis(x, y, b, h, 30), col); e.f([(x - 25, y + h * .6), (x + spitze[0] * .94, y + spitze[1] * .92), (x + 25, y + h * .6)], col, False); e.text((x, y - 4), t, f, TINTE)

# ── Einstellungen ──
def s01():  # Mondmensch, ganz nah
    L = []; mondland(L, 1.25, 900, (850, 300, 170), 1); mondmensch(L, 520, 1000, 1.6, 1, "offen", "ernst", 6, flug=.03, tempo=1.5, hoch=.8); return L
def s02():  # Flügel auf
    L = []; mondland(L, 1.3, 900, None, 2); L.insert(2, E(.1, True).schein(540, 520, 760, (255, 150, 110), .6)); mondmensch(L, 540, 640, .92, 1, "eng", "froh", 0, "haengen", .26, 7, weg=lambda t: (0, 60 - 90 * weich(t / 1.1) + 14 * math.sin(t * 7), 1, 0, 1)); return L
def s03():  # Zeitung
    L = [papierwelt(1.0)]; L.append(E(.1, True).schein(540, 520, 800, SONNE, .35)); e = E(1.0, mitte=(540, 640), weg=lambda t: (0, 0, .3 + .7 * weich(t / .4), 5 * (1 - weich(t / .4)), 1)); f = form(540, 630, 1.0, dreh=-.05); blatt(e, f, 400, 500, von=.62); ft(e, f, 0, -300, "MENSCHEN", 100); ft(e, f, 0, -206, "AUF DEM MOND", 82)
    p = e.f(f([(-300, -140), (300, -140), (300, 290), (-300, 290)]), (30, 66, 76), False); e.in_(p, f(kreis(170, -40, 60)), (232, 226, 190)); e.in_(p, f([(-320, 220), (0, 190), (320, 230), (320, 320), (-320, 320)]), MBODEN2); g = form(*f([(-10, 90)])[0], .42, dreh=-.05); [fluegel(e, form(*g([(v * 80, -110)])[0], .42, dreh=-.05), v) for v in (-1, 1)]
    e.s(g([(-46, 150), (-54, 420)]), 32, KUPFER, False, False); e.s(g([(46, 150), (54, 420)]), 32, KUPFER2, False, False); e.f(g(sp([(0, -160), (90, -150), (146, -110), (138, 20), (96, 110), (104, 200), (0, 214)])), KUPFER); mkopf(e, form(*g([(0, -290)])[0], .31, dreh=-.05)); L.append(e); return L
def s04():  # New York 1835
    L = [grund((30, 70, 84), (226, 130, 84), 13, .35)]; L.append(E(.1, True).schein(760, 760, 560, SONNE, .6)); r = np.random.default_rng(4); h = E(.35)
    for x in range(-60, 1100, 96): hh = r.uniform(120, 230); h.f([(x, 990), (x, 900 - hh), (x + 48, 860 - hh), (x + 92, 900 - hh), (x + 92, 990)], mal((140, 84, 76), r.uniform(.8, 1.05)), False); [h.f([(x + 14 + (i % 2) * 36, y), (x + 32 + (i % 2) * 36, y), (x + 32 + (i % 2) * 36, y + 26), (x + 14 + (i % 2) * 36, y + 26)], (255, 214, 140) if r.random() < .5 else (74, 40, 48), False) for i in range(4) for y in [930 - hh + (i // 2) * 50]]
    h.f([(470, 990), (470, 640), (590, 640), (590, 990)], (120, 66, 66), False); h.f([(480, 640), (530, 440), (580, 640)], (84, 44, 54), False); h.s([(530, 450), (530, 400)], 8, TINTE, False, False); h.f(kreis(530, 700, 30), PAPIER); h.s([(530, 700), (530, 680)], 5, TINTE, False, False); h.s([(530, 700), (546, 706)], 5, TINTE, False, False); L.append(h)
    w = E(.6); w.f([(-80, 960), (1160, 960), (1160, 2000), (-80, 2000)], (48, 92, 104), False); [w.s([(x, y), (x + 60, y + 8), (x + 130, y)], 7, (236, 190, 140)) for x, y in ((80, 1010), (330, 1060), (600, 1020), (860, 1056), (180, 1110), (680, 1110))]; L.append(w)
    for x, s, t in ((250, 1.0, .9), (840, .8, .8)):
        e = E(t, mitte=(x, 1000), weg=lambda t, x=x: (26 * t * (1 if x < 500 else -.6), 5 * math.sin(t * 2 + x), 1, .015 * math.sin(t * 1.6 + x), 1)); f = form(x, 1000, s); e.f(f([(-190, -20), (200, -30), (150, 50), (-140, 50)]), (54, 30, 38), False); e.s(f([(-180, -6), (190, -14)]), 10 * s, KORALLE, False, False)
        for m, hh in ((-100, 380), (30, 440), (130, 330)): e.s(f([(m, -20), (m, -hh)]), 11 * s, (54, 30, 38), False, False); [e.f(f([(m - w_, -hh + a), (m + w_, -hh + a), (m + w_ * 1.12, -hh + a + 86), (m, -hh + a + 74), (m - w_ * 1.12, -hh + a + 86)]), PAPIER if m < 100 else PAPIER2, False) for a, w_ in ((20, 38), (118, 50), (216, 58)) if hh - a - 86 > 40]
        L.append(e)
    return L
def s05():  # Zeitungsjunge
    L = [korall(1.1)]; L.append(E(.1, True).schein(540, 480, 760, SONNE, .5)); h = E(.3); [h.f([(x, 2000), (x, y), (x + 170, y), (x + 170, 2000)], (92, 32, 48), False) for x, y in ((-40, 500), (150, 620), (790, 560), (960, 450))]; L.append(h)
    e = E(1.0); f = form(420, 640, 1.0); hals(e, f, HE); jacke(e, f, (86, 104, 84), (120, 74, 54), 1, tuch=KORALLE); kopf(e, f, HE, 1, "gross", "auf", 6)
    e.f(f([(-128, -84), (-150, -160), (-60, -226), (70, -230), (160, -160), (132, -84)]), (92, 74, 62)); e.f(f([(20, -90), (40, -226), (160, -160), (132, -84)]), (48, 36, 38)); e.f(f([(-120, -100), (0, -126), (126, -100), (168, -66), (0, -84), (-150, -66)]), (62, 48, 46)); L.append(e)
    z = E(1.15, mitte=(790, 800), weg=lambda t: (0, 14 * math.sin(t * 6), 1, .05 * math.sin(t * 6), 1)); arm(z, [(690, 1000), (800, 860), (806, 600)], 110, (86, 104, 84)); g = form(806, 400, .62, dreh=.07); blatt(z, g, 270, 330, von=.1); ft(z, g, 0, -110, "SENSATION", 88, ROT); ft(z, g, 0, -20, "MOND!", 100); faust(z, form(806, 620, .62), HE, (86, 104, 84), -1, 200); L.append(z); return L
def s06():  # Herschel
    L = [nacht_(1.25)]; sterne(L, 90, 6); L.append(E(.1, True).schein(540, 500, 700, (120, 190, 200), .5)); e = E(1.0); herschel(e, form(540, 540, 1.28), 1, "offen", "ernst", 0); L.append(e); return L
def tafelberg(L, col=(70, 50, 82), y=900, t=.3): e = E(t); p = e.f([(-100, y), (60, y - 60), (210, y - 250), (260, y - 280), (800, y - 290), (850, y - 250), (960, y - 80), (1180, y), (1180, 2000), (-100, 2000)], col, False); e.rillen(p, 1.45, 46, 13, mal(col, .55), 0, .4, 6); L.append(e)
def s07():  # Riesenfernrohr in Südafrika
    L = [nacht_(1.3, 11)]; sterne(L, 90, 9, 700); m = E(.12); m.f(kreis(900, 230, 96, n=36), (240, 236, 206)); [m.f(kreis(900 + a, 230 + b, r), (196, 198, 176)) for a, b, r in ((-30, -26, 20), (30, 20, 26), (-20, 40, 14))]; L += [E(.1, True).schein(900, 230, 420, (170, 220, 210), .6), m]; tafelberg(L); b = E(.7); b.f([(-100, 1010), (400, 980), (1200, 1020), (1200, 2000), (-100, 2000)], (60, 48, 56)); L.append(b)
    e = E(1.0); gross(e, form(470, 700, 1.12)); maennlein(e, 170, 910, .8); maennlein(e, 900, 910, .8); L.append(e); return L
def s08():  # Linse, sieben Tonnen
    L = [papierwelt(.95, 21)]; L.append(E(.1, True).schein(540, 480, 700, (180, 230, 220), .5)); e = E(1.0, mitte=(540, 200), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 1.7), 1)); [e.s([(540, -40), (540 + v * 290, 300)], 16, (92, 62, 44), False, False) for v in (-1, 1)]
    e.f(kreis(540, 520, 366, n=60), MESSING2); e.f(kreis(534, 514, 352, n=60), MESSING); p = e.f(kreis(540, 520, 306, n=60), (132, 200, 204)); e.in_(p, [(300, 300), (520, 200), (420, 520), (280, 700), (160, 600)], (206, 244, 236)); e.in_(p, [(640, 820), (860, 520), (900, 700), (760, 900)], (62, 126, 142)); e.text((540, 480), "7", FB(300), TINTE); e.text((540, 670), "TONNEN", FB(92), TINTE); [e.f(kreis(540 + 334 * math.cos(a), 520 + 334 * math.sin(a), 11), MESSING2) for a in np.linspace(0, 6.28, 17)]; L.append(e)
    m = E(1.15); m.f([(-80, 1100), (1160, 1100), (1160, 2000), (-80, 2000)], (70, 42, 38), False); [maennlein(m, x, 960, 1.05) for x in (110, 230, 860, 975)]; [m.s([(x + 50, 936), (540 + (x - 540) * .72, 760)], 7, (232, 206, 150), False, False) for x in (110, 230, 860, 975)]; L.append(m); return L
def s09():  # Auge und Rundblick
    L = [grund((20, 40, 50), (10, 16, 26), 23, .5)]; f = form(540, 620, 1.0); d = E(.5); p = d.f(f(kreis(0, 0, 420, n=60)), TUERKIS); d.in_(p, f([(-500, 120), (-200, 70), (100, 110), (500, 60), (500, 500), (-500, 500)]), MBODEN); [d.f(f(kreis(x, y, a, a * .3)), MBODEN2) for x, y, a in ((-160, 210, 80), (130, 180, 60), (30, 300, 90))]
    d.f(f(kreis(200, -190, 70)), (70, 150, 190)); [pflanze(d, 540 + x, 620 + y, .7, a) for x, y, a in ((-250, 130, 0), (230, 130, 1), (290, 150, 1))]; L.append(d); s = E(.6, mitte=(540, 700), weg=lambda t: (-150 + 90 * t, 0, 1, 0, 1)); biber(s, form(540, 690, .42)); L.append(s)
    r = E(1.0); r.s(f(kreis(0, 0, 640, n=80) + [(640, 0)]), 460, (12, 12, 18), True, False); r.s(f(kreis(0, 0, 424, n=70) + [(424, 0)]), 38, MESSING2, True, False); r.s(f(kreis(-3, -4, 420, n=70) + [(417, -4)]), 18, MESSING, True, False); L.append(r); return L
def s10():  # Bisons
    L = []; mondland(L, 1.3, 840, (240, 280, 110), 3); b = E(.8, mitte=(300, 700), weg=lambda t: (30 * t, 6 * abs(math.sin(t * 5 + 1)), 1, 0, 1)); bison(b, form(200, 730, .5)); L.append(b); e = E(1.0, mitte=(560, 800), weg=lambda t: (-60 + 46 * t, 10 * abs(math.sin(t * 5)), 1, .01 * math.sin(t * 5), 1)); bison(e, form(590, 730, 1.12)); L.append(e); return L
def s11():  # Ziege
    L = []; mondland(L, 1.2, 900, (250, 300, 130), 4); L.insert(3, E(.1, True).schein(640, 560, 640, (255, 170, 130), .45)); e = E(1.0, mitte=(500, 1000), weg=lambda t: (0, -60 * abs(math.sin(t * 3.4)) * (t < 1.85), 1, -.03 * math.sin(t * 3.4), 1)); ziege(e, form(470, 780, 1.12)); L.append(e); return L
def s12():  # Biber auf zwei Beinen
    L = []; mondland(L, 1.3, 900, (850, 270, 120), 5); 
    for x, y, s, k, t_ in ((840, 830, .62, 2, .85), (430, 700, 1.22, 0, 1.0)): e = E(t_, mitte=(x, y + 330 * s), weg=lambda t, k=k: (-30 + 26 * t, -12 * abs(math.sin(t * 6 + k)), 1, .06 * math.sin(t * 6 + k), 1)); biber(e, form(x, y, s), 6); L.append(e)
    return L
def rauchf(L, x, y, col=(220, 226, 214), g=1.0, dx=50, tiefe=.8):
    for i in range(3): e = E(tiefe, mitte=(x, y), unschaerfe=8, weg=lambda t, i=i: (dx * ((t * .3 + i / 3) % 1), -240 * ((t * .3 + i / 3) % 1), .6 + 1.3 * ((t * .3 + i / 3) % 1), 0, .75 * math.sin(math.pi * ((t * .3 + i / 3) % 1)))); [e.f(kreis(x + a * g, y + b * g, 42 * g), col) for a, b in ((0, 0), (34, -22), (-28, -30), (6, -56))]; L.append(e)
def huette(e, f):
    """Kuppel aus Ästen, Tür links der Mitte offen"""
    p = e.f(f([(-330, 300), (-310, 60), (-200, -130), (0, -210), (200, -130), (310, 60), (330, 300)]), (134, 88, 58)); e.in_(p, f([(90, -260), (130, 0), (90, 320), (400, 320), (400, -260)]), (70, 40, 38)); r = np.random.default_rng(6)
    for _ in range(46): x, y, a, l = r.uniform(-290, 290), r.uniform(-170, 280), r.uniform(-.5, .5), r.uniform(60, 130); q = f([(x - l * math.cos(a), y - l * math.sin(a)), (x + l * math.cos(a), y + l * math.sin(a))]); (abs(x) < 300 - max(0, -y) * 1.1) and e.s(q, 13 * f.s, (186, 128, 78) if x < 90 else (104, 62, 48), False)
    e.f(f([(-46, -190), (46, -190), (38, -262), (-38, -262)]), (92, 56, 46), False); e.f(f([(-130, 304), (-126, 90), (0, 10), (126, 90), (130, 304)]), (30, 16, 24))
def flamme(L, x, y, s, t_=1.0):
    for i, (c, g) in enumerate((((232, 84, 36), 1.0), ((255, 160, 60), .7), ((255, 236, 160), .4))): e = E(t_, mitte=(x, y), weg=lambda t, i=i: (4 * math.sin(t * 13 + i), 0, 1 + .07 * math.sin(t * 17 + i * 2), .06 * math.sin(t * 9 + i), 1)); f = form(x, y, s * g); e.f(f([(-110, 20), (-130, -90), (-70, -180), (-80, -270), (-10, -210), (20, -350), (70, -220), (110, -240), (130, -90), (100, 20), (0, 50)]), c); L.append(e)
def s14():  # Feuer
    L = [mond(.75, 25)]; sterne(L, 60, 8); boden(L, 900, .6, mal(MBODEN, .55), 7); L.append(E(.6, True, flacker=.25).schein(540, 800, 800, GLUT, .75))
    rauchf(L, 540, 330, (150, 160, 160), .9, 40, .7); hu = E(.7); huette(hu, form(540, 640, 1.15)); L.append(hu); L.append(E(.7, True, flacker=.3).schein(540, 860, 300, GLUT, .8))
    for x, s_ in ((205, -1), (875, 1)): e = E(.95, mitte=(x, 1000), weg=lambda t, s_=s_: (0, 0, 1, -.03 * s_ + .02 * math.sin(t * 2.6 + s_), 1)); biber(e, form(x, 780, .84), -8 * s_, 0, s_); L.append(e)
    h = E(1.0); [h.s([(540 - 150 * v, 1050), (540 + 130 * v, 980)], 44, (92, 52, 40), False, False) for v in (-1, 1)]; L.append(h); flamme(L, 540, 990, .8); return L
def s15():  # Landung
    L = [mond(1.3, 27)]; sterne(L, 80, 12); erde(L, 540, 330, 250); boden(L, 960, .6, MBODEN, 9)
    for i, (x, y, s) in enumerate(((190, 300, .34), (880, 270, .3), (540, 660, .66))): mondmensch(L, x, y, s, 1, "eng", "ernst", 0, "haengen", .34, 8 + i, .6 + .2 * i, weg=lambda t, i=i: ((-60, 60, 0)[i] * (1 - weich(t / 2.2)), -330 * (1 - weich(t / (2.6 - .3 * i))) + 60, 1, 0, 1))
    return L
def s16():  # vier Fuß
    L = []; mondland(L, 1.2, 760, None, 8, False); mondmensch(L, 440, 430, .74, 1, "offen", "ernst", 8, flug=.04, tempo=2, hoch=.62); e = E(1.0, mitte=(800, 760), weg=lambda t: (0, 0, 1, 0, weich((t - .3) / .4))); e.f([(764, 140), (850, 140), (850, 760), (764, 760)], SCHWARZ, False); e.f([(770, 146), (844, 146), (844, 754), (770, 754)], MESSING, False)
    for i in range(17): y = 754 - i * 38; e.s([(770, y), (770 + (44 if i % 4 == 0 else 22), y)], 6, TINTE, False, False)
    for i in range(1, 5): e.text((900, 754 - i * 152 + 4), str(i), FB(64), PAPIER)
    e.s([(560, 146), (764, 146)], 6, PAPIER, False, False); L.append(e); return L
def s17():  # Gesicht und Fell
    L = [korall(.95, 29)]; L.append(E(.1, True).schein(540, 400, 600, SONNE, .4)); e = E(1.0, mitte=(540, 420), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 1.6), 1)); f = form(540, 400, 1.08); p = e.f([(100, 2000), (190, 720), (380, 590), (700, 590), (890, 720), (980, 2000)], KUPFER2); r = np.random.default_rng(3); fell(e, form(0, 0), [(r.uniform(230, 850), r.uniform(640, 1000)) for _ in range(40)], 50, 12, KUPFER); mkopf(e, f, 1, "offen", "froh", 0); L.append(e); return L
def s18():  # ein Flügel gegen das Licht, die Erde scheint durch
    L = [mond(1.1, 31)]; sterne(L, 60, 14); erde(L, 720, 420, 190); w = lambda t: (0, 0, 1, .10 * math.sin(t * 2.6), 1)
    e = E(.95, mitte=(300, 560), weg=w); fluegel(e, form(300, 560, 1.32), 1, (236, 104, 92), 1.05); L.append(e); g = E(.96, mitte=(300, 560), weg=w); g.f(kreis(720, 420, 150, n=40), (255, 176, 130, 120)); L.append(g); L.append(E(.96, True).schein(720, 420, 420, (255, 190, 130), .6))
    e = E(1.0, mitte=(200, 900), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 2), 1)); f = form(170, 760, 1.05); zott(e, f, 0, 40, 150, 260, 24, 26, KUPFER, 5); r = np.random.default_rng(9); fell(e, f, [(r.uniform(-110, 110), r.uniform(-120, 200)) for _ in range(24)], 44, 10); e.s([(210, 700), (330, 760), (420, 660)], 60, KUPFER, True, False); [e.s([(420, 660), (420 + a, 660 + b)], 18, MM["h"], True, False) for a, b in ((60, -30), (66, 0), (50, 28))]; mkopf(e, form(200, 460, .84), -1, "offen", "froh", 12); L.append(e); return L
def s19():  # Gespräch
    L = []; mondland(L, 1.3, 900, (540, 250, 100), 10); mondmensch(L, 270, 800, 1.02, -1, "offen", "auf", 14, "zeigen", .03, 2, hoch=.5, weg=lambda t: (0, 0, 1, .02 * math.sin(t * 5), 1)); mondmensch(L, 820, 800, 1.02, 1, "gross", "froh", -14, "haengen", .03, 2.4, hoch=.5, weg=lambda t: (0, 0, 1, .02 * math.sin(t * 4 + 2), 1)); return L
def s20():  # Tempel
    L = []; mondland(L, 1.25, 900, (200, 260, 100), 11); L.insert(3, E(.1, True).schein(540, 560, 700, SONNE, .5)); e = E(.85); BLA, BLA2 = (72, 128, 206), (30, 54, 112)
    e.f([(130, 960), (950, 960), (900, 900), (180, 900)], BLA2, False)
    for i, x in enumerate(np.linspace(220, 860, 6)): e.f([(x - 34, 900), (x + 34, 900), (x + 28, 520), (x - 28, 520)], BLA, False); e.f([(x + 6, 900), (x + 34, 900), (x + 28, 520), (x + 6, 520)], BLA2, False); e.s([(x - 18, 890), (x - 14, 530)], 7, (160, 206, 240), False, False)
    e.f([(170, 524), (910, 524), (890, 470), (190, 470)], MESSING, False); e.f([(170, 524), (910, 524), (906, 504), (174, 504)], MESSING2, False); q = e.f([(180, 470), (300, 300), (420, 400), (540, 210), (660, 400), (780, 300), (900, 470)], SONNE, False); e.in_(q, [(540, 100), (620, 480), (1000, 480), (1000, 100)], MESSING2, False); e.f(kreis(540, 196, 44), (180, 84, 56)); e.f(kreis(532, 188, 30), KORALLE); L.append(e)      # Dach wie Flammen mit Kugel
    mondmensch(L, 300, 910, .4, -1, "offen", "ernst", 0, "hoch", .2, 5); mondmensch(L, 800, 400, .36, 1, "offen", "ernst", 0, "haengen", .34, 8, weg=lambda t: (-40 * t, 20 * math.sin(t * 3), 1, 0, 1)); return L
def s21():  # Leser
    L = [papierwelt(1.05, 33)]; L.append(E(.1, True).schein(540, 440, 700, SONNE, .4))
    a = E(.85); herr(a, form(820, 440, .86), (150, 146, 140), (70, 60, 78), hut_=True, augen="gross", mund="auf", blickx=-8); dame(a, form(250, 460, .86), -1, "gross", "auf", 8, haar=(120, 70, 46)); L.append(a); b = E(1.0); herr(b, form(540, 520, 1.0), (96, 58, 40), (50, 88, 92), (190, 120, 60), False, 1, "gross", "auf", 0); L.append(b)
    z = E(1.2, mitte=(540, 1000), weg=lambda t: (0, 5 * math.sin(t * 9), 1, .008 * math.sin(t * 11), 1)); f = form(540, 950, .9); blatt(z, f, 330, 196, von=.02); 
    for v in (-1, 1): [finger(z, [(540 + v * 350, 890 + i * 34), (540 + v * 270, 894 + i * 34)], 32, HE["h"] if v < 0 else HE["s"]) for i in range(4)]
    L.append(z); return L
def s22():  # Schluss
    L = [papierwelt(.8, 35)]; e = E(1.0); f = form(540, 600, 1.0, dreh=.04); blatt(e, f, 390, 480, von=-.56); L.append(e); stempel(L, 540, 620, "SCHLUSS", 150, t0=.35); return L
def s23():  # Sonne durch die Linse
    L = [grund((250, 176, 90), (170, 70, 52), 37, .35)]; so = E(.2, mitte=(230, 260), weg=lambda t: (0, 0, 1, .15 * t, 1)); [so.f([(230 + 170 * math.cos(a - .1), 260 + 170 * math.sin(a - .1)), (230 + 270 * math.cos(a), 260 + 270 * math.sin(a)), (230 + 170 * math.cos(a + .1), 260 + 170 * math.sin(a + .1))], (255, 226, 130), False) for a in np.linspace(0, 6.28, 17)[:-1]]; so.f(kreis(230, 260, 160, n=40), (255, 240, 176)); L.append(so); L.append(E(.2, True).schein(230, 260, 700, SONNE, .8))
    L.append(E(.7, True).strahl([(280, 330), (420, 200), (720, 440), (470, 760)], (255, 230, 150), .7, 12)); L.append(E(1.1, True, flacker=.15).strahl([(470, 760), (720, 440), (880, 1010), (850, 1040)], (255, 250, 200), 1.3, 9)); e = E(1.0); g = form(590, 600, 1.0, dreh=.75); e.f(g(kreis(0, 0, 84, 262, 40)), MESSING2); e.f(g(kreis(-4, 0, 74, 250, 40)), MESSING); p = e.f(g(kreis(0, 0, 50, 218, 40)), (170, 226, 220)); e.in_(p, g([(-60, -230), (-6, -230), (-20, 0), (-10, 230), (-60, 230)]), (236, 252, 240))
    e.s([(560, 760), (470, 1080)], 34, (92, 52, 42), False, False); e.s([(560, 760), (680, 1080)], 34, (54, 30, 32), False, False); L.append(e); b = E(1.0); b.f([(-80, 1060), (1160, 1050), (1160, 2000), (-80, 2000)], (92, 44, 44), False); L.append(b); L.append(E(1.1, True, flacker=.3).schein(868, 1030, 300, (255, 220, 130), 1.4)); rauchf(L, 868, 990, (90, 60, 60), .8, 40, 1.1); return L
def s24():  # Brand
    L = [grund((120, 34, 34), (230, 100, 44), 39, .5)]; tafelberg(L, (70, 22, 36), 900); L.append(E(.4, True, flacker=.25).schein(540, 760, 900, GLUT, .9)); flamme(L, 330, 640, 1.0, .8); flamme(L, 760, 640, 1.1, .8); e = E(.95); e.f([(240, 1060), (240, 700), (840, 700), (840, 1060)], (132, 70, 66), False); e.f([(210, 706), (870, 706), (870, 670), (210, 670)], (34, 18, 26), False); q = e.f([(280, 672), (300, 520), (420, 400), (540, 370), (660, 400), (780, 520), (800, 672)], (178, 108, 92)); e.in_(q, [(600, 300), (700, 680), (1000, 680), (1000, 300)], (104, 48, 56)); [e.s([(540, 376), (540 + a * .7, 500), (540 + a, 668)], 7, (92, 40, 48)) for a in (-190, -90, 200)]; e.f([(500, 376), (590, 376), (620, 672), (490, 672)], (30, 14, 24), False)
    g = form(600, 470, .8, dreh=-.75); e.f(g([(-160, -60), (260, -84), (260, 84), (-160, 60)]), (60, 104, 112), False); e.f(g([(240, -96), (276, -96), (276, 96), (240, 96)]), MESSING2, False); [e.f([(x, 960), (x, 830), (x + 40, 790), (x + 80, 830), (x + 80, 960)], (255, 190, 90), False) for x in (300, 500, 700)]; L.append(e); flamme(L, 350, 610, .5, 1.0); flamme(L, 800, 640, .45, 1.0); flamme(L, 340, 940, .4, 1.05); flamme(L, 540, 940, .45, 1.05); flamme(L, 745, 940, .4, 1.05); m = E(1.2); [maennlein(m, x, 1000, 1.0, (24, 14, 22)) for x in (110, 960)]; L.append(m); return L
def s25():  # keine Riesenlinse: Pappkulisse
    L = [korall(.8, 41)]; e = E(.9, mitte=(500, 1060), weg=lambda t: (0, 0, 1, .012 * math.sin(t * 2), 1)); gross(e, form(480, 720, 1.1)); L.append(e); k = E(1.2, mitte=(540, 600)); T0 = max(.4, seit("In Wahrheit", "In Wahrheit", 4))
    for (a, b), d in ((((190, 260), (890, 980)), 0), (((890, 260), (190, 980)), .18)): x = E(1.2, mitte=a, weg=lambda t, d=d: (0, 0, max(.02, weich((t - T0 - d) / .16)), 0, 1 if t >= T0 + d else 0)); x.s([a, ((a[0] + b[0]) / 2 + 14, (a[1] + b[1]) / 2), b], 74, SCHWARZ, True, True); x.s([a, ((a[0] + b[0]) / 2 + 14, (a[1] + b[1]) / 2), b], 54, ROT, True, True); L.append(x)
    return L
def s26():  # Ziege und Biber kippen als Pappfiguren um
    L = [papierwelt(.9, 43)]; L.append(E(.1, True).schein(540, 400, 700, SONNE, .45)); b = E(.6); b.f([(-80, 1040), (1160, 1040), (1160, 2000), (-80, 2000)], (112, 66, 48), False); [b.s([(540 + (x - 540) * .7, 1040), (x, 1500)], 7, (62, 34, 34), False, False) for x in range(-400, 1500, 170)]; L.append(b); TB = seit("Keine Ziegen", "Keine Biber")
    for x, y, s, fn, t0, v in ((380, 830, .72, ziege, .35, -1), (780, 800, .74, biber, TB + .25, 1)): e = E(1.0, mitte=(x, y + 310 * s), weg=lambda t, t0=t0, v=v: (0, 0, 1, v * 1.45 * min(1, max(0, (t - t0) / .55)) ** 2, 1)); f = form(x, y, s); e.s(f([(0, 320), (0, 100)]), 26, (150, 100, 62), False, False); fn(e, f); e.f(f([(-190, 306), (190, 306), (200, 344), (-200, 344)]), (186, 132, 80), False); L.append(e)
    return L
def s28():  # alles erfunden: Feder schreibt
    L = [papierwelt(.7, 45)]; L.append(E(.1, True).schein(300, 300, 700, GLUT, .5)); e = E(.8); f = form(520, 660, 1.0, dreh=-.07); e.f(f([(-390, -470), (390, -470), (390, 440), (-390, 440)]), PAPIER, False); [ft(e, f, x, y, t, g) for x, y, t, g in ((0, -370, "MOND", 130), (0, -250, "Bison", 72), (0, -160, "Ziege, ein Horn", 72), (0, -70, "Biber", 72), (0, 20, "Mensch + Flügel", 72))]; e.s(f([(-250, 78), (0, 86), (250, 74)]), 10, ROT); L.append(e)
    h = E(1.1, mitte=(700, 900), weg=lambda t: (46 * math.sin(t * 3.1), 12 * math.sin(t * 13), 1, .03 * math.sin(t * 6), 1)); arm(h, [(1130, 1180), (930, 1010), (800, 900)], 150, (70, 60, 84)); h.f([(716, 792), (842, 556), (980, 366), (960, 560), (850, 720), (736, 806)], (246, 240, 226)); h.s([(680, 850), (760, 720), (960, 400)], 10, PAPIER2); h.f([(672, 862), (690, 818), (712, 830)], TINTE, False)
    p = h.f([(700, 860), (760, 800), (850, 830), (880, 930), (800, 980), (720, 940)], HE["h"]); h.in_(p, [(700, 920), (900, 890), (900, 1000), (700, 1000)], HE["s"]); [finger(h, [(840 - i * 6, 850 + i * 34), (760 - i * 6, 826 + i * 36), (712 + i * 8, 838 + i * 36)], 36, HE["h"] if i < 2 else HE["s"]) for i in range(3)]; L.append(h); return L
def s29():  # Locke
    L = [korall(.9, 47)]; L.append(E(.1, True).schein(540, 460, 700, SONNE, .5)); b = E(.4); [blatt(b, form(x, y, .5, dreh=d), 230, 290, von=-.3) for x, y, d in ((150, 330, -.15), (940, 300, .12), (110, 760, .1), (980, 740, -.1))]; L.append(b)
    e = E(1.0); f = form(540, 520, 1.22); herr(e, f, (70, 44, 38), (62, 56, 86), (206, 150, 70), False, 1, "eng", "froh", 12); [e.f(f(kreis(x, -178 - 18 * math.cos(x * .02), 34)), (70, 44, 38)) for x in (-100, -60, -20, 20, 60, 100)]; g = form(*f([(118, -70)])[0], 1.0, dreh=.5); e.f(g([(0, 60), (-22, -40), (0, -260), (34, -120), (22, -20)]), (246, 240, 226)); e.s(g([(4, 90), (4, -220)]), 8, PAPIER2); L.append(e); return L
def s30():  # Herschel ist echt
    L = [nacht_(1.0, 49)]; sterne(L, 60, 15); L.append(E(.5, True).strahl([(480, -20), (600, -20), (860, 1100), (220, 1100)], (255, 240, 200), .55, 26)); e = E(1.0); herschel(e, form(540, 560, 1.12), 1, "offen", "froh", 0); L.append(e); stempel(L, 780, 900, "ECHT", 130, (40, 130, 110), 10, max(.4, seit("Nur John Herschel", "Nur John Herschel", 4) - .05)); return L
def s31():  # am echten Teleskop
    L = [nacht_(1.1, 51)]; r = np.random.default_rng(3); m = E(.08); [m.f(kreis(x := r.uniform(-40, 1120), 760 - x * .62 + r.normal(0, 90), g := r.uniform(1.5, 5), n=8), mal((236, 226, 240), r.uniform(.45, 1))) for _ in range(330)]; sterne(L, 60, 16); L += [E(.08, True).strahl([(-60, 900), (-60, 640), (1140, -70), (1140, 170)], (170, 150, 210), .5, 60), m]; tafelberg(L, (44, 40, 70), 960); b = E(.7); b.f([(-100, 1050), (1200, 1040), (1200, 2000), (-100, 2000)], (34, 30, 46), False); L.append(b); e = E(1.0); HZ, HZ2 = (182, 124, 74), (92, 54, 44)
    for v in (-1, 1): e.s([(620 + v * 210, 1060), (620, 300)], 26, HZ if v < 0 else HZ2, False, False)
    e.s([(480, 820), (760, 820)], 18, HZ2, False, False); g = form(620, 560, 1.0, dreh=-1.0); p = e.f(g([(-380, -56), (330, -56), (330, 56), (-380, 56)]), (96, 132, 136), False); e.in_(p, g([(-400, 8), (400, 8), (400, 90), (-400, 90)]), (40, 62, 76), False); [e.f(g([(x - 12, -62), (x + 12, -62), (x + 12, 62), (x - 12, 62)]), MESSING, False) for x in (-370, -20, 320)]; e.f(g(kreis(332, 0, 18, 56)), SCHWARZ)
    e.f([(196, 1060), (330, 1060), (318, 910), (208, 910)], HZ2, False); e.f([(180, 916), (346, 916), (346, 886), (180, 886)], HZ, False); f = form(262, 640, .5); e.f(f([(-120, 180), (-180, 300), (-160, 520), (160, 520), (180, 300), (120, 180)]), (58, 74, 110)); e.s([(230, 886), (330, 900), (344, 1040)], 62, (38, 34, 52), True, False); e.s([(320, 780), (380, 800), (424, 850)], 42, (58, 74, 110), True, False); e.f(kreis(426, 852, 20), HE["h"]); herschel(e, f, -1, "offen", "froh", 14, False); L.append(e); return L
def s32():  # er lacht
    L = [grund((230, 160, 84), (120, 54, 56), 53, .4)]; L.append(E(.1, True).schein(540, 460, 700, SONNE, .6)); e = E(1.0, mitte=(540, 800), weg=lambda t: (0, 9 * abs(math.sin(t * 9)), 1, .025 * math.sin(t * 9), 1)); herschel(e, form(540, 480, 1.14), 1, "zu", "lach"); L.append(e); z = E(1.2, mitte=(540, 1040), weg=lambda t: (0, 6 * math.sin(t * 9), 1, .01 * math.sin(t * 9), 1)); f = form(540, 960, .8, dreh=.03); blatt(z, f, 330, 190, von=.02); [finger(z, [(540 + v * 290, 900 + i * 32), (540 + v * 226, 904 + i * 32)], 30, HE["h"] if v < 0 else HE["s"]) for v in (-1, 1) for i in range(4)]; L.append(z); return L
def s33():  # Briefe regnen
    L = [nacht_(1.3, 55)]; L.append(E(.1, True).schein(540, 420, 700, (240, 190, 130), .45)); r = np.random.default_rng(12)
    def regen(t_, n, s0, seed):
        r = np.random.default_rng(seed)
        for i in range(n): x, d, w = (r.uniform(80, 1000) if t_ < 1 else (110, 960, 190, 890)[i]), r.uniform(0, 1.4), r.uniform(-1, 1); e = E(t_, mitte=(x, 0), weg=lambda t, d=d, w=w: (30 * w * math.sin(t * 2), -160 + 760 * ((t * .8 + d) % 1.9), 1, w * (.5 + t), 1)); f = form(x, 0, s0); brief(e, f); ft(e, f, 0, -58, "?", 90, TINTE) if i % 2 else 0; L.append(e)
    regen(.6, 6, .5, 3); e = E(1.0); herschel(e, form(540, 580, 1.12), 1, "gross", "ernst", 0); L.append(e); h = E(1.1); [brief(h, form(x, y, .8, dreh=d)) for x, y, d in ((130, 1000, .2), (400, 1040, -.15), (680, 1040, .12), (950, 1000, -.25), (250, 950, -.3), (850, 940, .3))]; L.append(h); regen(1.25, 4, .72, 8); return L
def s34():  # Tante Caroline liest
    L = [grund((104, 128, 104), (44, 40, 52), 57, .45)]; L.append(E(.1, True).schein(250, 420, 600, GLUT, .6)); k = E(.8); kerze(k, None, 170, 620, 260, 46); k.f([(100, 880), (240, 880), (260, 920), (80, 920)], MESSING, False); L.append(k); L.append(E(.8, True, flacker=.25).schein(170, 580, 420, GLUT, .7))
    e = E(1.0); dame(e, form(590, 490, 1.1), 1, "offen", "ernst", -6, (92, 76, 124), (226, 222, 216), True); L.append(e); z = E(1.15, mitte=(560, 960), weg=lambda t: (0, 4 * math.sin(t * 3), 1, .012 * math.sin(t * 2.4), 1)); f = form(560, 960, 1.0, dreh=-.03); z.f(f([(-250, -170), (250, -170), (250, 170), (-250, 170)]), SCHWARZ, False); z.f(f([(-243, -163), (243, -163), (243, 163), (-243, 163)]), PAPIER, False); ft(z, f, 0, -104, "Liebe Tante", 78); [z.s(f([(-200, y), (0, y + 5), (190 - (y % 3) * 40, y)]), 7, (120, 104, 88)) for y in (-40, 0, 40, 80)]; [finger(z, f([(v * 280, -10 + i * 34), (v * 212, -6 + i * 34)]), 32, HE["h"] if v < 0 else HE["s"]) for v in (-1, 1) for i in range(4)]; L.append(z); return L
def s35():  # von allen Seiten
    L = [korall(.95, 59)]; e = E(.9); herschel(e, form(540, 400, .98), 1, "eng", "schmerz", 0); L.append(e)
    for i, (x, y, d, s) in enumerate(((60, 210, .35, .74), (40, 520, -.1, .8), (1020, 230, math.pi - .35, .74), (1040, 540, math.pi + .1, .8))):
        c = ((70, 100, 96), (120, 70, 60), (84, 70, 110), (150, 104, 60))[i]; u = (math.cos(d), math.sin(d)); e = E(1.15, mitte=(x, y), weg=lambda t, u=u, i=i: (u[0] * 26 * math.sin(t * 6 + i * 1.5), u[1] * 26 * math.sin(t * 6 + i * 1.5), 1, 0, 1)); f = form(x, y, s, dreh=d, flip=False); q = e.f(f([(-300, -70), (30, -60), (30, 66), (-300, 90)]), c, False); e.s(f([(34, -66), (34, 72)]), 30 * s, (240, 232, 214), False, False)
        e.f(f([(46, -48), (130, -56), (180, -20), (176, 50), (110, 66), (46, 58)]), HE["h"]); finger(e, f([(140, -34), (230, -34), (310, -30)]), 38 * s, HE["h"]); [finger(e, f([(170, 6 + j * 28), (196, 14 + j * 26), (140, 20 + j * 24)]), 28 * s, HE["s"]) for j in range(2)]; L.append(e)
    return L
def s36():  # vier Sprachen
    L = [nacht_(1.25, 61)]; L.append(E(.1, True).schein(540, 420, 640, (255, 150, 110), .5)); e = E(.9); herschel(e, form(540, 500, .84), 1, "gross", "schmerz", 0); L.append(e); T0 = [seit("Auf Englisch", w) - d for w, d in (("Englisch", .1), ("Französisch", .1), ("Italienisch", .1), ("Deutsch", .35))]
    for (x, y, t, c, sp_), t0 in zip(((262, 210, "The moon?", PAPIER, (110, 130)), (815, 190, "La lune ?", (190, 226, 220), (-90, 140)), (232, 560, "La luna?", (250, 190, 150), (170, 10)), (846, 560, "Der Mond?", SONNE, (-190, 10))), T0): b = E(1.15, mitte=(x, y), weg=lambda t, t0=t0: (0, 0, max(.02, 1 + .25 * math.sin(min(1, max(0, (t - t0) / .3)) * 3.14)), .02 * math.sin(t * 5), 1 if t >= t0 else 0)); blase(b, x, y, t, 60, c, sp_, 165); L.append(b)
    return L
def s37():  # Landefähre
    L = [grund((6, 10, 18), (20, 40, 52), 63, .4)]; sterne(L, 110, 18, 1000); erde(L, 250, 290, 150); boden(L, 960, .6, (196, 204, 198), 12); L.append(E(.9, True, flacker=.3).schein(600, 900, 420, (255, 220, 160), .7)); e = E(1.0, mitte=(600, 700), weg=lambda t: (0, -260 * (1 - weich(t / 3.2)), 1, .04 * (1 - weich(t / 3)) * math.sin(t * 2), 1)); f = form(600, 700, 1.05); G, G2 = (226, 170, 80), (130, 84, 40); S1, S2 = (206, 212, 212), (98, 110, 122)
    e.f(f([(-46, 90), (46, 90), (80, 170), (-80, 170)]), S2, False)
    for v in (-1, 1): c = G if v < 0 else G2; e.s(f([(v * 130, 40), (v * 250, 240)]), 18, c, False, False); e.s(f([(v * 130, -20), (v * 220, 190)]), 11, c, False, False); e.f(f([(v * 200, 240), (v * 300, 240), (v * 280, 264), (v * 220, 264)]), S1 if v < 0 else S2, False)
    q = e.f(f([(-170, -40), (170, -40), (190, 20), (170, 100), (-170, 100), (-190, 20)]), G, False); e.in_(q, f([(50, -60), (300, -60), (300, 120), (30, 120)]), G2, False); e.rillen(q, .5, 34, 8, G2, 0, .6, 3); p = e.f(f([(-120, -44), (-160, -130), (-110, -240), (0, -270), (110, -240), (160, -130), (120, -44)]), S1, False); e.in_(p, f([(40, -300), (60, -40), (300, -40), (300, -300)]), S2, False); [e.f(f([(v * 24, -190), (v * 90, -200), (v * 60, -130)]), (20, 34, 48), False) for v in (-1, 1)]; e.f(f([(-34, -110), (34, -110), (34, -48), (-34, -48)]), (40, 50, 62), False); e.s(f([(0, -270), (0, -340)]), 9, S1, False, False); e.f(f([(-60, -350), (60, -350), (30, -318), (-30, -318)]), S1); L.append(e); return L
def astronaut(e, f, seite=1):
    """Astronaut von vorn, Helmmitte (0, -300), Füße bei 440"""
    s = f.s; A, A2 = (232, 234, 228), (128, 144, 154)
    e.f(f([(-170, -190), (170, -190), (176, 130), (-176, 130)]), A2, False)
    for v in (-1, 1): c = A if v != seite else A2; e.s(f([(v * 60, 150), (v * 72, 290), (v * 70, 410)]), 112 * s, c, True, False); [e.s(f([(v * 66 - 54, y), (v * 66 + 54, y)]), 7 * s, mal(c, .6)) for y in (240, 280, 350)]; e.f(f([(v * 10, 380), (v * 130, 380), (v * 164, 446), (v * 8, 448)]), mal(c, .8), False)
    for v in (-1, 1): c = A if v != seite else A2; e.s(f([(v * 130, -150), (v * 226, -20), (v * 200, 120)]), 92 * s, c, True, False); e.f(f(kreis(v * 196, 140, 48)), (90, 104, 116)); [e.s(f([(v * 180, y), (v * 262, y + 10)]), 7 * s, mal(c, .6)) for y in (-50, 0, 40)]
    p = e.f(f(sp([(0, -210), (110, -200), (160, -130), (140, 60), (130, 190), (0, 210)])), A); e.in_(p, f([(seite * 40, -240), (seite * 50, 230), (seite * 300, 230), (seite * 300, -240)]), A2); e.f(f([(-84, -80), (84, -80), (84, 60), (-84, 60)]), (176, 186, 188), False); [e.f(f(kreis(x, -40, 15)), c) for x, c in ((-46, KORALLE), (0, MESSING), (46, TUERKIS))]; e.s(f([(-60, 26), (60, 26)]), 14 * s, (60, 74, 86), False, False)
    e.f(f(kreis(0, -300, 156, 150, 36)), A2 if seite < 0 else A); h = e.f(f(kreis(0, -300, 150, 144, 36)), A); e.in_(h, f([(seite * 70, -500), (seite * 90, -300), (seite * 60, -120), (seite * 300, -120), (seite * 300, -500)]), A2); g = e.f(f(kreis(0, -294, 112, 96, 36)), (96, 60, 30)); g = e.f(f(kreis(0, -294, 102, 86, 36)), MESSING); e.in_(g, f([(-120, -260), (0, -274), (120, -256), (120, -180), (-120, -180)]), (236, 232, 214)); e.in_(g, f([(-120, -400), (120, -400), (120, -330), (0, -318), (-120, -330)]), MESSING2); e.f(f([(-76, -330), (-40, -362), (-30, -350), (-62, -310)]), (255, 246, 214))
def s38():  # Mensch auf dem Mond
    L = [grund((6, 10, 18), (20, 40, 52), 65, .4)]; sterne(L, 110, 19, 900); erde(L, 860, 280, 130); boden(L, 900, .6, (200, 206, 200), 13); f = E(.9); [f.f(kreis(x, y, 38, 17), (92, 104, 110)) for x, y in ((130, 1040), (230, 1080), (320, 1036))]; L.append(f); e = E(1.0, mitte=(520, 900), weg=lambda t: (-50 + 50 * weich(t / 1.6), -70 * math.sin(math.pi * min(1, t / 1.6)), 1, .06 * math.sin(math.pi * min(1, t / 1.6)), 1)); astronaut(e, form(520, 690, 1.0)); L.append(e); return L
def s39():  # die Biber sind doch da
    L = [grund((6, 10, 18), (20, 40, 52), 67, .4)]; sterne(L, 110, 20, 900); erde(L, 200, 470, 90); boden(L, 900, .6, (200, 206, 200), 14); a = E(.85, mitte=(790, 900), weg=lambda t: (0, 0, 1, .05 * math.sin(t * 1.5), 1)); astronaut(a, form(800, 740, .82)); L.append(a)
    for x, s, d in ((215, .66, 1.0), (430, .74, 1.5)): e = E(1.05, mitte=(x, 900), weg=lambda t, d=d: (0, 330 * (1 - weich((t - d) / .5)), 1, .03 * math.sin(t * 3 + d), 1 if t > d - .1 else 0)); biber(e, form(x, 880, s), 9, 0); L.append(e)
    r = E(1.15); p = r.f([(-80, 1300), (-60, 930), (90, 880), (250, 900), (420, 872), (560, 930), (650, 1060), (680, 1300), (300, 1330)], (164, 174, 172)); r.in_(p, [(-200, 1060), (120, 1010), (330, 1040), (480, 960), (560, 860), (900, 800), (900, 1500), (-200, 1500)], (92, 106, 112)); [r.s(k, 9, (60, 72, 82)) for k in ([(120, 900), (150, 960), (120, 1020)], [(400, 890), (380, 950), (430, 1010), (410, 1060)], [(270, 960), (300, 1000)])]; L.append(r); return L


PLAN = [("s01", None, "staub", ""), ("s02", "Mit Flügeln", "gold", "hart"), ("s03", "steht es in", "staub", "hart"), ("s04", "New York", "gold", "blende"), ("s05", "Das Blatt", "staub", "hart"), ("s06", "Der berühmte", "staub", "hart"), ("s07", "hat in Südafrika", "gold", "blende"), ("s08", "Allein die Linse", "staub", "hart"), ("s09", "Und mit jedem", "", "tinte"),
        ("s10", "Erst Bisons", "staub", "hart"), ("s11", "Dann bläuliche", "gold", "hart"), ("s12", "Dann Biber", "staub", "hart"), ("s14", "Sie wohnen", "glut", "hart"), ("s15", "Und dann landen", "gold", "schlag"), ("s16", "Sie waren im", "staub", "hart"), ("s17", "bis auf das", "staub", "hart"), ("s18", "und hatten Flügel", "gold", "hart"),
        ("s19", "Sie reden", "staub", "hart"), ("s20", "Sie bauen", "gold", "hart"), ("s21", "Viele Leser", "staub", "blende"), ("s22", "Dann ist plötzlich", "", "hart"), ("s23", "Die Sonne", "funken", "hart"), ("s24", "das Observatorium", "glut", "schlag"), ("s25", "In Wahrheit", "", "tinte"), ("s26", "Keine Ziegen", "staub", "hart"), ("s28", "Alles erfunden", "staub", "hart"), ("s29", "wohl von einem", "staub", "hart"),
        ("s30", "Nur John Herschel", "staub", "tinte"), ("s31", "Er sitzt wirklich", "gold", "blende"), ("s32", "Zuerst amüsiert", "gold", "hart"), ("s33", "Doch die Fragen", "", "hart"), ("s34", "Noch achtzehnhundertsiebenunddreißig", "staub", "blende"), ("s35", "Von allen Seiten", "", "hart"), ("s36", "Auf Englisch", "", "schlag"), ("s37", "Hundertvierunddreißig", "", "tinte"), ("s38", "landen wirklich", "staub", "hart"), ("s39", "Biber finden", "staub", "hart")]
ZITATE = [("Sie waren im", "Haut", "Über die Mondmenschen", "The Sun, 28. August 1835"), ("Von allen Seiten", "Deutsch", "John Herschel", "an seine Tante Caroline, 1837")]
TITEL = ("s04", [("NEW YORK", 226, "GARABD.TTF", 112, 14, False), ("AUGUST 1835", 322, "GARABD.TTF", 48, 9, True)]); SCHLUSS = [("Worauf bist du", 230, "GARAIT.TTF", 80, 0, False), ("schon reingefallen?", 318, "GARAIT.TTF", 80, 0, False)]
ZEITEN = {}; STOESSE = [("sieben Tonnen", 0, 0)]; ERSETZEN = {"achtzehnhundertfünfunddreißig": "1835", "achtzehnhundertsiebenunddreißig": "1837"}; STICH = (1.0, 1.0, .97)
