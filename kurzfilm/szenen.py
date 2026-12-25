"""Gezeichnete Schauplätze der TikTok-Kurzfilme (cairo). Jede Szene besteht aus Ebenen mit eigener Tiefe, durch die die Kamera
fährt, und aus Bewegtem (Wellen, Flammen, Schnee, Figuren). Farben, Wetter und Formen wechseln mit dem Zufallsstart."""
import math
import random

import cairocffi as cairo
import numpy as np

W, H, RAND = 1080, 1920, 130          # RAND: Überstand der Ebenen für die Kamerafahrt
TAU = math.tau

# oben, Mitte, Horizont, Ferne, Nähe, Licht
FARBEN = {
    "nacht": ((8, 12, 34), (22, 38, 84), (70, 96, 150), (40, 58, 104), (8, 11, 24), (255, 226, 160)),
    "abend": ((38, 22, 62), (142, 52, 84), (250, 150, 92), (112, 52, 88), (24, 12, 32), (255, 208, 130)),
    "morgen": ((64, 104, 150), (150, 178, 196), (255, 214, 170), (120, 146, 170), (30, 48, 66), (255, 240, 200)),
    "petrol": ((4, 26, 38), (10, 72, 86), (96, 176, 160), (20, 82, 92), (4, 18, 26), (255, 232, 150)),
    "gold": ((66, 30, 20), (176, 88, 34), (255, 200, 104), (138, 72, 34), (32, 14, 10), (255, 236, 170)),
    "violett": ((20, 12, 48), (66, 40, 120), (190, 120, 190), (72, 44, 116), (14, 8, 30), (255, 214, 220)),
    "winter": ((20, 34, 60), (74, 108, 146), (190, 212, 226), (104, 136, 166), (22, 34, 54), (255, 220, 150)),
}


def mix(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def col(c, r, a=1.0):
    c.set_source_rgba(r[0] / 255, r[1] / 255, r[2] / 255, a)


def flaeche(w=W + 2 * RAND, h=H + 2 * RAND):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    c.translate(RAND, RAND)
    return s, c


def bild(s):
    s.flush()
    return np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_width(), 4).copy()


class Ebene:
    def __init__(self, tiefe, malen):
        s, c = flaeche()
        malen(c)
        self.tiefe, a = tiefe, bild(s)
        z = np.flatnonzero(a[..., 3].any(1))
        self.y0, self.y1 = (int(z[0]), int(z[-1]) + 1) if len(z) else (0, 1)
        self.a = a[self.y0:self.y1]
        self.deckt = bool(self.a[..., 3].min() == 255)


class Szene:
    """ebenen: von hinten nach vorn, entweder Ebene oder (tiefe, funktion(c, t)) für Bewegtes"""
    def __init__(self, farbe, rng):
        self.f, self.r, self.ebenen, self.farbe = FARBEN[farbe], rng, [], farbe
        self.fahrt = rng.choice([(1, 0), (-1, 0), (.5, -.6), (-.5, -.6)])

    def stand(self, tiefe, malen):
        self.ebenen.append(Ebene(tiefe, malen))

    def lebt(self, tiefe, malen):
        self.ebenen.append((tiefe, malen))


# ---------------------------------------------------------------- Bausteine

def verlauf(c, f, horizont=1250):
    g = cairo.LinearGradient(0, -RAND, 0, horizont)
    for p, x in ((0, f[0]), (.55, f[1]), (1, f[2])):
        g.add_color_stop_rgb(p, *(v / 255 for v in x))
    c.set_source(g)
    c.paint()


def schein(c, x, y, r, f, a=.8):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    for p, k in ((0, 1), (.25, .45), (.6, .12), (1, 0)):
        g.add_color_stop_rgba(p, f[0] / 255, f[1] / 255, f[2] / 255, a * k)
    c.set_source(g)
    c.arc(x, y, r, 0, TAU)
    c.fill()


def kreis(c, x, y, r):
    c.arc(x, y, r, 0, TAU)
    c.fill()


def vieleck(c, pts):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    c.fill()


def gestirn(s, x, y, r, mond):
    def m(c):
        schein(c, x, y, r * 7, s.f[5], .55)
        col(c, mix(s.f[5], (255, 255, 255), .45))
        kreis(c, x, y, r)
        if mond:
            col(c, mix(s.f[5], s.f[1], .22), .7)
            for dx, dy, q in ((-.3, -.2, .2), (.25, .3, .26), (.3, -.4, .12), (-.25, .45, .1)):
                kreis(c, x + dx * r, y + dy * r, q * r)
    s.stand(.05, m)


def sterne(s, n=150, y=1000):
    p = [(s.r.uniform(-60, W + 60), s.r.uniform(-60, y) ** 1.0, s.r.uniform(.8, 3.2), s.r.uniform(0, TAU), s.r.uniform(.6, 2.4)) for _ in range(n)]

    def m(c, t):
        for x, yy, r, a, v in p:
            col(c, (255, 250, 235), (.45 + .4 * math.sin(a + v * t)) * (1 - max(0, yy) / (y * 1.15)))
            kreis(c, x, yy, r)
    s.lebt(.03, m)


def wolken(s, y, n=5, a=.35, hell=None):
    hell = hell or mix(s.f[2], (255, 255, 255), .25)
    st = [(s.r.uniform(-300, 1300), y + s.r.uniform(-130, 130), s.r.uniform(.7, 1.6), s.r.uniform(8, 22), [(s.r.uniform(-150, 150), s.r.uniform(-16, 14), s.r.uniform(34, 78)) for _ in range(9)]) for _ in range(n)]

    def m(c, t):
        for x, yy, g, v, b in st:
            xx = (x + v * t + 400) % 1900 - 400
            for dx, dy, r in b:
                c.save()
                c.translate(xx + dx * g, yy + dy * g)
                c.scale(1.7, .55)
                q = cairo.RadialGradient(0, 0, 0, 0, 0, r * g)
                q.add_color_stop_rgba(0, *(v_ / 255 for v_ in hell), a)
                q.add_color_stop_rgba(1, *(v_ / 255 for v_ in hell), 0)
                c.set_source(q)
                kreis(c, 0, 0, r * g)
                c.restore()
    s.lebt(.08, m)


def linie(r, y, hoch, rau=.55, stufen=8):
    """Bergkamm oder Hügel als Bruchlinie"""
    p = [y + r.uniform(-.4, .4) * hoch, y + r.uniform(-.4, .4) * hoch]
    for _ in range(stufen):
        q = []
        for a, b in zip(p, p[1:]):
            q += [a, (a + b) / 2 + r.uniform(-.5, .5) * hoch]
        p, hoch = q + [p[-1]], hoch * rau
    n = len(p) - 1
    return [(-RAND + (W + 2 * RAND) * i / n, v) for i, v in enumerate(p)]


def huegel(r, y, hoch, wellen=2):
    a, b, u = r.uniform(0, TAU), r.uniform(0, TAU), r.uniform(.7, 1.2)
    return [(x, y - hoch * (.6 * math.sin(a + u * wellen * x / W * 3) + .3 * math.sin(b + wellen * 2.3 * x / W * 3))) for x in range(-RAND, W + RAND + 10, 10)]


def boden(c, pts, oben, unten=None, tief=700):
    y = min(p[1] for p in pts)
    g = cairo.LinearGradient(0, y, 0, y + tief)
    g.add_color_stop_rgb(0, *(v / 255 for v in oben))
    g.add_color_stop_rgb(1, *(v / 255 for v in (unten or oben)))
    c.set_source(g)
    c.move_to(-RAND, H + RAND)
    for p in pts:
        c.line_to(*p)
    c.line_to(W + RAND, H + RAND)
    c.close_path()
    c.fill()


def hoehe(pts, x):
    return min(pts, key=lambda p: abs(p[0] - x))[1]


def tanne(c, x, y, h, f):
    col(c, f)
    c.rectangle(x - h * .025, y - h * .1, h * .05, h * .14)
    c.fill()
    for i in range(5):
        b, u = h * (.25 - .042 * i), y - h * (.06 + .17 * i)
        vieleck(c, [(x - b, u), (x, u - h * .32), (x + b, u), (x + b * .4, u - h * .035), (x, u + h * .012), (x - b * .4, u - h * .035)])


def baum(c, x, y, h, f, r, laub=None):
    """Laubbaum mit verzweigten Ästen; laub = Farbe oder None für kahl"""
    spitzen = []

    def ast(px, py, w, l, b, n):
        qx, qy = px + l * math.cos(w), py + l * math.sin(w)
        col(c, f)
        c.set_line_width(max(1.5, b))
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(px, py)
        c.curve_to(px + l * .4 * math.cos(w + .15), py + l * .4 * math.sin(w + .15), qx, qy, qx, qy)
        c.stroke()
        if n == 0:
            return spitzen.append((qx, qy))
        for k in ((-1, 1) if n < 5 else (-1, 0, 1)):
            ast(qx, qy, w + k * r.uniform(.3, .55) + r.uniform(-.1, .1), l * r.uniform(.68, .82), b * .64, n - 1)
    ast(x, y, -TAU / 4 + r.uniform(-.06, .06), h * .28, h * .06, 5)
    if laub:
        for qx, qy in spitzen:
            col(c, mix(laub, (255, 255, 255), r.uniform(0, .14)) if r.random() < .5 else mix(laub, (0, 0, 0), r.uniform(0, .25)), .85)
            kreis(c, qx + r.uniform(-9, 9), qy + r.uniform(-9, 9), h * r.uniform(.02, .05))


def haus(c, x, y, b, h, wand, dach, licht, r, schnee=False, turm=False):
    col(c, wand)
    c.rectangle(x, y - h, b, h + 60)
    c.fill()
    d = h * (.95 if turm else .62)
    col(c, dach)
    vieleck(c, [(x - b * .09, y - h), (x + b / 2, y - h - d), (x + b * 1.09, y - h)])
    if schnee:
        col(c, (232, 240, 248))
        vieleck(c, [(x - b * .09, y - h), (x + b / 2, y - h - d), (x + b * 1.09, y - h), (x + b * .98, y - h - 2), (x + b / 2, y - h - d + h * .16), (x + b * .02, y - h - 2)])
    if turm:
        col(c, dach)
        c.rectangle(x + b / 2 - 2.5, y - h - d - b * .55, 5, b * .6)
        c.rectangle(x + b / 2 - b * .16, y - h - d - b * .38, b * .32, 5)
        c.fill()
    n = max(1, int(b / 62))
    for i in range(n):
        for j in range(max(1, int(h / 95))):
            fx, fy = x + b * (i + .5) / n - 13, y - h + 26 + j * 88
            an = r.random() < .68
            if an:
                schein(c, fx + 13, fy + 18, 62, licht, .4)
            col(c, mix(licht, (255, 255, 255), .15) if an else mix(wand, (0, 0, 0), .4))
            c.rectangle(fx, fy, 26, 36)
            c.fill()
            col(c, wand)
            c.rectangle(fx + 12, fy, 2.4, 36)
            c.rectangle(fx, fy + 16, 26, 2.4)
            c.fill()


def mensch(c, x, y, h, f, t=0.0, geht=False, licht=None, blick=1, stock=False, kante=None, hut=True):
    """Gestalt im Mantel. (x, y) = Füße, h = Größe"""
    c.save()
    c.translate(x, y + (abs(math.sin(t * 4.2)) * -h * .012 if geht else 0))
    c.scale(blick * h / 100, h / 100)
    w = math.sin(t * 4.2) * 9 if geht else 3
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for v in (w, -w):
        col(c, f)
        c.set_line_width(6.4)
        c.move_to(0, -36)
        c.line_to(v, -2)
        c.stroke()
        c.set_line_width(5)
        c.move_to(v, -2)
        c.line_to(v + 5, -2)
        c.stroke()

    def mantel():
        c.move_to(-4, -84)
        c.curve_to(-15, -80, -13, -50, -17 - w * .15, -24)
        c.curve_to(-6, -20, 6, -20, 13 + w * .15, -24)
        c.curve_to(12, -50, 13, -78, 4, -84)
        c.close_path()
    mantel()
    col(c, f)
    c.fill()
    if kante:                                       # Lichtkante gegen das Licht
        c.save()
        mantel()
        c.clip()
        col(c, kante, .85)
        c.set_line_width(4)
        c.move_to(4, -84)
        c.curve_to(13, -78, 12, -50, 13 + w * .15, -24)
        c.stroke()
        c.restore()
    col(c, f)
    kreis(c, 1, -90, 7.4)
    if hut:
        c.save()
        c.translate(1, -95)
        c.rotate(-.08)
        c.rectangle(-13, -1.6, 26, 3.4)
        c.rectangle(-7, -10, 14, 9)
        c.fill()
        c.restore()
    c.set_line_width(5)
    if licht or stock:
        c.move_to(5, -74)
        c.curve_to(12, -66, 16, -60, 21, -58)
        c.stroke()
    if stock:
        c.set_line_width(2)
        c.move_to(21, -70)
        c.line_to(23, 0)
        c.stroke()
    if licht:
        q = 1 + .08 * math.sin(t * 9) + .05 * math.sin(t * 23)
        schein(c, 22, -47, 56 * q, licht, .75)
        col(c, (30, 20, 14))
        c.rectangle(17.5, -55, 9, 13)
        c.fill()
        col(c, mix(licht, (255, 255, 255), .6))
        c.rectangle(19.2, -53, 5.6, 9)
        c.fill()
    c.restore()


def flamme(c, x, y, h, t, a=0.0):
    f = 1 + .1 * math.sin(t * 11 + a) + .06 * math.sin(t * 27 + a)
    n = math.sin(t * 5 + a) * h * .07
    schein(c, x, y - h * .4, h * 7.5 * f, (255, 170, 80), .55)
    for g, cc in ((1, (255, 150, 50)), (.68, (255, 210, 110)), (.36, (255, 248, 220))):
        col(c, cc)
        c.move_to(x, y)
        c.curve_to(x - h * .3 * g, y - h * .2 * g, x - h * .12 * g + n, y - h * .6 * g * f, x + n, y - h * g * f)
        c.curve_to(x + h * .12 * g + n, y - h * .6 * g * f, x + h * .3 * g, y - h * .2 * g, x, y)
        c.fill()


def voegel(s, n=7, y=520):
    p = [(s.r.uniform(-200, 500), y + s.r.uniform(-110, 110), s.r.uniform(13, 24), s.r.uniform(0, TAU)) for _ in range(n)]
    v = s.r.uniform(42, 70)

    def m(c, t):
        col(c, s.f[4], .9)
        for x, yy, g, a in p:
            xx, f = x + v * t, math.sin(t * 7 + a) * g * .5
            c.set_line_width(g * .17)
            c.move_to(xx - g, yy - f)
            c.curve_to(xx - g * .5, yy - f - g * .3, xx - g * .1, yy - 2, xx, yy)
            c.curve_to(xx + g * .1, yy - 2, xx + g * .5, yy - f - g * .3, xx + g, yy - f)
            c.stroke()
    s.lebt(.25, m)


def flocken(s, n=130, art="schnee"):
    p = [(s.r.uniform(-80, W + 80), s.r.uniform(0, H + 60), s.r.uniform(.3, 1), s.r.uniform(0, TAU)) for _ in range(n)]
    warm = s.f[5]

    def m(c, t):
        for x, y, g, a in p:
            if art == "schnee":
                yy, xx = (y + t * (70 + 190 * g)) % (H + 60) - 30, x + 34 * math.sin(a + t * (.5 + g))
                col(c, (244, 248, 255), .35 + .5 * g)
                kreis(c, xx, yy, 2 + 6 * g ** 2)
            elif art == "regen":
                yy, xx = (y + t * (900 + 700 * g)) % (H + 60) - 30, x
                col(c, (200, 220, 240), .12 + .22 * g)
                c.set_line_width(1 + 1.6 * g)
                c.move_to(xx, yy)
                c.line_to(xx - 7, yy + 44 * g)
                c.stroke()
            elif art == "laub":
                yy, xx = (y + t * (50 + 90 * g)) % (H + 60) - 30, x + 70 * math.sin(a + t * .8)
                c.save()
                c.translate(xx, yy)
                c.rotate(a + t * (1 + g))
                c.scale(1, .3 + .5 * abs(math.sin(t * 1.7 + a)))
                col(c, mix((214, 120, 40), (150, 50, 30), a / TAU), .5 + .5 * g)
                kreis(c, 0, 0, 5 + 8 * g)
                c.restore()
            else:                                   # Glühwürmchen, Staub, Funken
                yy, xx = y * .9 + 40 * math.sin(a + t * .5) - (t * 26 * g if art == "staub" else 0), x + 46 * math.sin(a * 2 + t * .4)
                k = .5 + .5 * math.sin(a + t * (1.2 + g))
                if g > .72 and art == "gluehen":
                    schein(c, xx, yy, 34, warm, .5 * k)
                col(c, mix(warm, (255, 255, 255), .4), (.2 + .6 * k) * (g if art == "staub" else 1))
                kreis(c, xx, yy, 1.4 + 2.2 * g)
    s.lebt(1.25, m)


def nebel(s, y, a=.35, tiefe=.5):
    def m(c):
        g = cairo.LinearGradient(0, y - 150, 0, y + 170)
        f = mix(s.f[2], (255, 255, 255), .12)
        for p, k in ((0, 0), (.5, a), (1, 0)):
            g.add_color_stop_rgba(p, *(v / 255 for v in f), k)
        c.set_source(g)
        c.rectangle(-RAND, y - 150, W + 2 * RAND, 320)
        c.fill()
    s.stand(tiefe, m)


# ---------------------------------------------------------------- Schauplätze (Blickfang zwischen y 500 und 1150)

def himmel(s, horizont=1250, mond=None):
    s.stand(0, lambda c: verlauf(c, s.f, horizont))
    dunkel = s.farbe not in ("gold", "morgen")
    if dunkel:
        sterne(s)
    x, y = s.r.choice([s.r.uniform(200, 400), s.r.uniform(680, 880)]), s.r.uniform(430, 640)
    gestirn(s, x, y, s.r.uniform(58, 100), dunkel if mond is None else mond)
    return x, y


def berge(s):
    himmel(s)
    wolken(s, 760, 5, .3)
    for i, (y, h, z) in enumerate(((930, 560, .12), (1040, 420, .24), (1170, 300, .42))):
        p, f = linie(s.r, y, h), mix(mix(s.f[2], s.f[3], .4 + .3 * i), s.f[4], .18 * i)
        s.stand(z, lambda c, p=p, f=f, i=i: (boden(c, p, f, mix(f, s.f[2], .35)), [schnee_kante(c, p, y) for _ in range(1) if i == 0]))
        nebel(s, y + 160, .3, z)
    p = huegel(s.r, 1290, 70, 1)

    def vorn(c):
        boden(c, p, mix(s.f[4], s.f[3], .25), s.f[4])
        for _ in range(26):
            x = s.r.uniform(-100, W + 100)
            if abs(x - 560) > 150:
                tanne(c, x, hoehe(p, x) + 14, s.r.uniform(120, 300), mix(s.f[4], s.f[3], s.r.uniform(0, .22)))
    s.stand(.8, vorn)
    y = hoehe(p, 560)
    s.lebt(.8, lambda c, t: mensch(c, 500 + 14 * t, hoehe(p, 500 + 14 * t) + 6, 190, s.f[4], t, True, stock=True, kante=s.f[5]))


def schnee_kante(c, p, y):
    col(c, (240, 246, 252), .5)
    for (x0, a), (x1, b) in zip(p, p[1:]):
        if a < y - 40:
            c.set_line_width(5)
            c.move_to(x0, a + 2)
            c.line_to(x1, b + 2)
            c.stroke()


def meer(s):
    mx, my = himmel(s, 1010)
    wolken(s, 700, 6, .32)
    turm = s.r.random() < .5
    x0 = 780 if mx < 540 else 270

    def fels(c):
        p = [(x0 - 260, 1060), (x0 - 190, 985), (x0 - 90, 930), (x0 + 60, 912), (x0 + 150, 950), (x0 + 230, 1000), (x0 + 330, 1060)]
        col(c, s.f[4])
        vieleck(c, p)
        col(c, (226, 218, 204))
        vieleck(c, [(x0 - 42, 925), (x0 - 27, 620), (x0 + 27, 620), (x0 + 42, 925)])
        col(c, (176, 52, 44))
        for a in (.12, .52):
            u, v = 925 - 305 * a, 925 - 305 * (a + .2)
            vieleck(c, [(x0 - 42 + 15 * a, u), (x0 - 42 + 15 * (a + .2), v), (x0 + 42 - 15 * (a + .2), v), (x0 + 42 - 15 * a, u)])
        col(c, (0, 0, 0), .25)
        vieleck(c, [(x0 + 6, 925), (x0 + 6, 620), (x0 + 27, 620), (x0 + 42, 925)])
        col(c, s.f[4])
        c.rectangle(x0 - 40, 608, 80, 13)
        c.rectangle(x0 - 23, 560, 46, 50)
        vieleck(c, [(x0 - 34, 562), (x0, 516), (x0 + 34, 562)])
        c.fill()

    def strahl(c, t):
        w = t * .8
        for k in (0, math.pi):
            b = math.cos(w + k)
            g = cairo.LinearGradient(x0, 0, x0 + 900 * b, 0)
            g.add_color_stop_rgba(0, 1, .93, .7, .55)
            g.add_color_stop_rgba(1, 1, .93, .7, 0)
            c.set_source(g)
            vieleck(c, [(x0, 578), (x0 + 900 * b, 520 - 60), (x0 + 900 * b, 640 + 60), (x0, 592)])
        schein(c, x0, 585, 130, (255, 236, 180), .9)
        col(c, (255, 250, 225))
        c.rectangle(x0 - 15, 568, 30, 34)
        c.fill()
    if turm:
        s.stand(.35, fels)
        s.lebt(.35, strahl)

    def wellen(c, t):
        for i in range(9):
            u = i / 8
            y, a = 1010 + 640 * u ** 1.5, 5 + 34 * u
            f = mix(mix(s.f[2], s.f[1], .5), s.f[4], u ** .7)
            col(c, f)
            c.move_to(-RAND, H + RAND)
            for x in range(-RAND, W + RAND + 20, 20):
                c.line_to(x, y + a * (.6 * math.sin(x / (90 + 160 * u) + t * (1.1 + .2 * i) + i * 2) + .4 * math.sin(x / (50 + 60 * u) - t * .9 + i)))
            c.line_to(W + RAND, H + RAND)
            c.fill()
            for j in range(9):                     # Glitzern unter Sonne oder Mond
                x = mx + math.sin(j * 7.1 + i * 3 + t * .7) * (40 + 170 * u)
                col(c, s.f[5], .5 * max(0, math.sin(t * 2.3 + j * 2 + i)))
                c.rectangle(x - 16 - 18 * u, y + 14 + j * 5 * u + 6 * i % 9, 32 + 40 * u, 2.4 + 4 * u)
                c.fill()
    s.lebt(.45, wellen)
    if not turm:
        def schiff(c, t):
            x, y, w = 440 + 16 * t, 1120 + 11 * math.sin(t * 1.3), .045 * math.sin(t * 1.05)
            c.save()
            c.translate(x, y)
            c.rotate(w)
            c.scale(1.35, 1.35)
            col(c, s.f[4])
            c.move_to(-150, -40)
            c.curve_to(-110, 40, 90, 44, 150, -52)
            c.curve_to(90, -30, -80, -26, -150, -40)
            c.fill()
            for mxx, hh in ((-70, 250), (20, 320), (95, 220)):
                c.rectangle(mxx - 3, -hh, 6, hh)
                c.fill()
            segel = mix(s.f[5], (255, 255, 255), .3)
            for mxx, hh, b in ((-70, 250, 46), (20, 320, 60), (95, 220, 40)):
                for k in range(3):
                    y0, y1 = -hh + 14 + k * hh * .28, -hh + 14 + (k + .9) * hh * .28
                    bb = b * (.7 + .2 * k)
                    col(c, mix(segel, s.f[1], .12 * k + .1))
                    c.move_to(mxx - bb, y0)
                    c.line_to(mxx + bb, y0)
                    c.curve_to(mxx + bb + 24, (y0 + y1) / 2, mxx + bb + 20, y1 - 6, mxx + bb + 6, y1)
                    c.line_to(mxx - bb + 6, y1)
                    c.curve_to(mxx - bb + 20, y1 - 6, mxx - bb + 22, (y0 + y1) / 2, mxx - bb, y0)
                    c.fill()
            c.restore()
            for k in range(15):                      # Gischt an der Wasserlinie
                u = (k + .5) / 15 * 2 - 1
                col(c, mix(s.f[5], (255, 255, 255), .4), .3 + .25 * math.sin(t * 3 + k * 1.9))
                c.save()
                c.translate(x + 215 * u, y + 52 - 30 * u * u + 5 * math.sin(t * 2 + k))
                c.scale(1, .24)
                kreis(c, 0, 0, 26 + 9 * math.sin(k * 2.3 + t))
                c.restore()
        s.lebt(.6, schiff)
    voegel(s, 6, 800)


def wald(s):
    s.stand(0, lambda c: (verlauf(c, s.f, 1300), schein(c, 560, 760, 620, mix(s.f[5], s.f[2], .3), .75)))
    for i, (n, b) in enumerate(((16, 26), (11, 44), (7, 80))):
        f = mix(mix(s.f[2], s.f[3], .55 + .3 * i), s.f[4], .32 * i)

        def m(c, n=n, b=b, f=f, i=i):
            boden(c, huegel(s.r, 1210 + 70 * i, 24, 1), f, s.f[4])
            for k in range(n):
                x = -RAND + (W + 2 * RAND) * (k + s.r.uniform(.1, .9)) / n
                if i == 2 and 330 < x < 760:
                    continue
                bb, nn = b * s.r.uniform(.7, 1.3), s.r.uniform(-24, 24)
                col(c, f)
                vieleck(c, [(x - bb * .8, 1330 + 60 * i), (x - bb * .42, 900), (x - bb * .36 + nn, -RAND), (x + bb * .36 + nn, -RAND), (x + bb * .42, 900), (x + bb * .8, 1330 + 60 * i)])
                for _ in range(5):
                    y, v, l = s.r.uniform(60, 900), s.r.choice([-1, 1]), s.r.uniform(70, 200)
                    c.set_line_width(bb * .16)
                    c.move_to(x, y)
                    c.curve_to(x + v * l * .4, y - 14, x + v * l * .7, y - 50, x + v * l, y - 96)
                    c.stroke()
        s.stand((.15, .35, .8)[i], m)
        if i < 2:
            nebel(s, 1130 + 60 * i, .34, .2 + .2 * i)

    def strahlen(c, t):
        for k in range(5):
            x = 170 + k * 190
            g = cairo.LinearGradient(0, -100, 0, 1250)
            g.add_color_stop_rgba(0, *(v / 255 for v in s.f[5]), .17 + .07 * math.sin(t * .7 + k * 2))
            g.add_color_stop_rgba(1, *(v / 255 for v in s.f[5]), 0)
            c.set_source(g)
            vieleck(c, [(x + 170, -120), (x + 250, -120), (x + 30, 1260), (x - 130, 1260)])
    s.lebt(.4, strahlen)
    s.lebt(.6, lambda c, t: mensch(c, 545, 1270 + 1.2 * t, 235 + 1.5 * t, s.f[4], t, True, licht=(255, 196, 110), kante=s.f[5]))
    flocken(s, 60, "gluehen")


def stadt(s, winter=False):
    himmel(s)
    wolken(s, 640, 4, .28)
    for i, (y, n, b, z) in enumerate(((1090, 9, 150, .2), (1210, 7, 200, .42), (1400, 5, 280, .8))):
        f = mix(s.f[3], s.f[4], .15 + .38 * i)

        def m(c, y=y, n=n, b=b, f=f, i=i):
            kirche = s.r.randrange(2, n - 2) if n > 5 else -1
            for k in range(n):
                x, h = -RAND + (W + 2 * RAND) * k / n + s.r.uniform(-14, 14), b * s.r.uniform(.95, 1.75)
                t = i < 2 and k == kirche
                haus(c, x + (b * .25 if t else 0), y + 20, b * (.5 if t else s.r.uniform(.78, .98)), h * (1.45 if t else 1),
                     mix(f, (90, 60, 60), s.r.uniform(0, .16)), mix(f, (0, 0, 0), .35), s.f[5], s.r, winter, t)
            boden(c, huegel(s.r, y + 14, 6, 1), (206, 220, 234) if winter else f, mix(s.f[1], (190, 206, 224), .4) if winter else s.f[4])
        s.stand(z, m)
        nebel(s, y + 20, .2, z)
    rauch = [(s.r.uniform(120, 960), s.r.uniform(760, 960), s.r.uniform(0, 9)) for _ in range(5)]

    def dampf(c, t):
        for x, y, a in rauch:
            for k in range(9):
                u = ((t * .22 + k / 9 + a) % 1)
                col(c, mix(s.f[2], (255, 255, 255), .3), .17 * (1 - u))
                kreis(c, x + 40 * u * math.sin(u * 5 + a) + 50 * u, y - 260 * u, 9 + 42 * u)
    s.lebt(.45, dampf)
    if winter:
        flocken(s, 150)


def winterdorf(s):
    stadt(s, True)


def stube(s):
    """Schreibtisch am Fenster bei Kerzenlicht"""
    holz, wand = mix(s.f[4], (74, 40, 24), .6), mix(s.f[4], (60, 36, 34), .5)
    s.stand(0, lambda c: (col(c, wand), c.paint(), schein(c, 640, 1010, 900, (255, 160, 80), .32)))
    fx, fy, fb, fh = 200, 420, 440, 600

    def draussen(c):
        c.rectangle(fx, fy, fb, fh)
        c.clip()
        verlauf(c, s.f, fy + fh)
        schein(c, fx + 300, fy + 150, 240, s.f[5], .6)
        col(c, mix(s.f[5], (255, 255, 255), .5))
        kreis(c, fx + 300, fy + 150, 36)
        boden(c, linie(s.r, fy + 470, 170), s.f[3], s.f[4])
        r = s.r
        for _ in range(6):
            tanne(c, r.uniform(fx, fx + fb), fy + fh + 10, r.uniform(90, 190), s.f[4])
    s.stand(.12, draussen)

    def moebel(c):
        col(c, holz)
        for q in ((fx - 26, fy - 26, fb + 52, 26), (fx - 26, fy + fh, fb + 52, 34), (fx - 26, fy, 26, fh), (fx + fb, fy, 26, fh), (fx + fb / 2 - 8, fy, 16, fh), (fx, fy + fh * .42, fb, 14)):
            c.rectangle(*q)
        c.fill()
        x = 750                                      # Regal
        for j in range(3):
            y = 560 + j * 200
            col(c, holz)
            c.rectangle(x - 20, y, 420, 18)
            c.fill()
            q = x
            while q < 1140:
                b, h = s.r.uniform(20, 42), s.r.uniform(100, 156)
                col(c, mix(s.r.choice([(140, 50, 44), (46, 84, 96), (170, 122, 60), (70, 84, 56), (96, 60, 92)]), s.f[4], .3))
                c.rectangle(q, y - h, b, h)
                c.fill()
                col(c, (226, 190, 120), .55)
                c.rectangle(q, y - h * .82, b, 4)
                c.rectangle(q, y - h * .22, b, 4)
                c.fill()
                q += b + 3
    s.stand(.25, moebel)

    def tisch(c):
        g = cairo.LinearGradient(0, 1180, 0, 1500)
        g.add_color_stop_rgb(0, *(v / 255 for v in mix(holz, (255, 170, 90), .24)))
        g.add_color_stop_rgb(1, *(v / 255 for v in mix(holz, (0, 0, 0), .5)))
        c.set_source(g)
        c.rectangle(-RAND, 1190, W + 2 * RAND, 1000)
        c.fill()
        for k, (cc, b) in enumerate((((132, 44, 40), 250), ((40, 78, 92), 220), ((176, 128, 64), 236))):
            col(c, mix(cc, s.f[4], .15))
            c.rectangle(150 + k * 9, 1158 - 40 * k, b, 40)
            c.fill()
            col(c, (232, 214, 176))
            c.rectangle(154 + k * 9 + b - 14, 1164 - 40 * k, 14, 28)
            c.fill()
        col(c, (236, 220, 184))
        vieleck(c, [(420, 1262), (650, 1206), (850, 1244), (640, 1318)])
        col(c, (70, 50, 40), .8)
        c.set_line_width(3)
        for k in range(6):
            c.move_to(470 + 24 * k, 1262 + 7 * k)
            c.line_to(640 + 24 * k - s.r.uniform(0, 50), 1222 + 7 * k)
            c.stroke()
        col(c, (24, 22, 30))
        vieleck(c, [(850, 1200), (858, 1140), (906, 1140), (916, 1200)])
        col(c, (238, 232, 220))                      # Feder
        c.move_to(884, 1146)
        c.curve_to(890, 1040, 960, 930, 1010, 880)
        c.curve_to(1010, 980, 960, 1070, 890, 1146)
        c.fill()
        col(c, (232, 222, 200))
        c.rectangle(672, 1040, 44, 176)
        c.fill()
        col(c, (176, 130, 60))
        c.rectangle(640, 1206, 108, 16)
        c.fill()
    s.stand(.7, tisch)
    s.lebt(.7, lambda c, t: flamme(c, 694, 1040, 86, t))
    flocken(s, 46, "staub")


def feld(s):
    himmel(s)
    wolken(s, 700, 6, .38)
    s.stand(.15, lambda c: boden(c, huegel(s.r, 1100, 46), mix(s.f[2], s.f[3], .6), s.f[3]))
    s.stand(.3, lambda c: boden(c, huegel(s.r, 1190, 40), mix(s.f[3], s.f[4], .2), s.f[4]))
    p, x0 = huegel(s.r, 1270, 40, 1), s.r.choice([330, 720])
    laub = s.r.choice([(196, 96, 40), (84, 120, 60), (190, 60, 60), (214, 150, 60), None])
    s.stand(.6, lambda c: (boden(c, p, mix(s.f[3], s.f[4], .55), s.f[4]), baum(c, x0, hoehe(p, x0) + 12, 720, s.f[4], s.r, mix(laub, s.f[3], .22) if laub else None)))
    x1 = 1080 - x0
    s.lebt(.6, lambda c, t: mensch(c, x1, hoehe(p, x1) + 6, 180, s.f[4], t, blick=1 if x1 < x0 else -1, kante=s.f[5]))
    halme = [(s.r.uniform(-120, W + 120), s.r.uniform(1400, 1720), s.r.uniform(70, 170), s.r.uniform(0, TAU)) for _ in range(330)]
    halme.sort(key=lambda q: q[1])

    def gras(c, t):
        for x, y, h, a in halme:
            u = (y - 1400) / 320
            n = h * (.16 + .16 * math.sin(t * 1.5 + x / 150 + a * .25))
            col(c, mix(mix(s.f[3], s.f[5], .18), s.f[4], .25 + .75 * u))
            c.set_line_width(3 + 2 * u)
            c.move_to(x, y + 60)
            c.curve_to(x, y - h * .3, x + n * .4, y - h * .7, x + n, y - h)
            c.stroke()
    s.lebt(1.0, gras)
    if laub:
        flocken(s, 26, "laub")
    voegel(s, 7, 620)


def weg(s):
    himmel(s, 1050)
    wolken(s, 720, 5, .32)
    s.stand(.14, lambda c: boden(c, linie(s.r, 1000, 230), mix(s.f[2], s.f[3], .7), s.f[3]))
    nebel(s, 1070, .35, .2)

    def land(c):
        boden(c, huegel(s.r, 1100, 14, 1), mix(s.f[3], s.f[4], .35), s.f[4])
        g = cairo.LinearGradient(0, 1090, 0, 1800)
        g.add_color_stop_rgb(0, *(v / 255 for v in mix(s.f[5], s.f[2], .4)))
        g.add_color_stop_rgb(1, *(v / 255 for v in mix(s.f[3], s.f[4], .3)))
        c.set_source(g)
        c.move_to(566, 1096)
        c.curve_to(760, 1180, 330, 1260, 420, 1420)
        c.curve_to(480, 1560, 700, 1700, 560, 2100)
        c.line_to(1150, 2100)
        c.curve_to(1010, 1700, 640, 1540, 590, 1420)
        c.curve_to(480, 1270, 850, 1180, 578, 1096)
        c.fill()
    s.stand(.4, land)

    def saum(c):
        r = s.r
        for v in (-1, 1):
            for k in range(6):
                u = k / 5
                tanne(c, 540 + v * (200 + 420 * u + r.uniform(-20, 20)), 1130 + 330 * u ** 1.4, 160 + 360 * u, mix(s.f[3], s.f[4], .45 + .55 * u))
    s.stand(.55, saum)
    s.lebt(.5, lambda c, t: mensch(c, 520 - 2 * t, 1395 - 5 * t, 230 - 3 * t, s.f[4], t, True, licht=(255, 200, 120), kante=s.f[5]))
    flocken(s, 40, "gluehen")


def sternwarte(s):
    s.stand(0, lambda c: verlauf(c, s.f, 1300))

    def milch(c):
        for _ in range(170):
            u = s.r.random()
            x, y = -100 + 1280 * u + s.r.gauss(0, 60), 1050 - 900 * u + s.r.gauss(0, 90)
            schein(c, x, y, s.r.uniform(50, 150), mix(s.f[2], s.r.choice([(255, 220, 240), (200, 220, 255)]), .5), .07)
        for _ in range(900):
            u = s.r.random()
            col(c, (255, 252, 240), s.r.uniform(.2, .9))
            kreis(c, -100 + 1280 * u + s.r.gauss(0, 120), 1050 - 900 * u + s.r.gauss(0, 120), s.r.uniform(.6, 2))
    s.stand(.05, milch)
    sterne(s, 190, 1200)
    schnuppen = [(1.2 + i * 2.7 + s.r.uniform(0, 1), s.r.uniform(200, 900), s.r.uniform(250, 600)) for i in range(6)]

    def fall(c, t):
        for a, x, y in schnuppen:
            u = (t - a) / .7
            if 0 < u < 1:
                g = cairo.LinearGradient(x + 420 * u, y + 170 * u, x + 420 * u - 210, y + 170 * u - 85)
                g.add_color_stop_rgba(0, 1, 1, 1, 1 - u)
                g.add_color_stop_rgba(1, 1, 1, 1, 0)
                c.set_source(g)
                c.set_line_width(5)
                c.move_to(x + 420 * u, y + 170 * u)
                c.line_to(x + 420 * u - 210, y + 170 * u - 85)
                c.stroke()
    s.lebt(.06, fall)
    s.stand(.2, lambda c: boden(c, linie(s.r, 1190, 170), mix(s.f[3], s.f[4], .3), s.f[4]))
    p = huegel(s.r, 1330, 60, .7)

    def vorn(c):
        boden(c, p, s.f[4], mix(s.f[4], (0, 0, 0), .4))
        y = hoehe(p, 620)
        col(c, s.f[4])
        c.set_line_width(9)
        for dx in (-50, 0, 54):
            c.move_to(620, y - 150)
            c.line_to(620 + dx, y + 10)
            c.stroke()
        c.save()
        c.translate(620, y - 158)
        c.rotate(-.62)
        c.rectangle(-90, -16, 200, 32)
        c.rectangle(105, -22, 26, 44)
        c.rectangle(-116, -9, 30, 18)
        c.fill()
        col(c, s.f[5], .5)
        c.rectangle(-90, -16, 200, 5)
        c.fill()
        c.restore()
    s.stand(.7, vorn)
    s.lebt(.7, lambda c, t: mensch(c, 480, hoehe(p, 480) + 6, 215, s.f[4], t, kante=s.f[2]))


def bruecke(s):
    mx, _ = himmel(s, 1050)
    wolken(s, 680, 5, .3)
    s.stand(.15, lambda c: boden(c, linie(s.r, 1010, 200), mix(s.f[2], s.f[3], .65), s.f[3]))

    def stein(c):
        f = mix(s.f[3], s.f[4], .5)
        col(c, f)
        c.move_to(-RAND, 1230)
        c.line_to(-RAND, 960)
        c.curve_to(300, 880, 780, 880, W + RAND, 960)
        c.line_to(W + RAND, 1230)
        for x, r in ((880, 150), (540, 175), (200, 150)):
            c.line_to(x + r, 1230)
            c.arc_negative(x, 1180, r, 0, math.pi)
            c.line_to(x - r, 1230)
        c.close_path()
        c.fill()
        col(c, mix(f, s.f[5], .3))
        c.set_line_width(9)
        c.move_to(-RAND, 958)
        c.curve_to(300, 878, 780, 878, W + RAND, 958)
        c.stroke()
        for x in (60, 370, 710, 1020):
            y = 958 - 60 * math.sin(math.pi * (x + RAND) / (W + 2 * RAND))
            col(c, s.f[4])
            c.rectangle(x - 4, y - 118, 8, 122)
            c.fill()
            schein(c, x, y - 130, 120, (255, 200, 120), .7)
            col(c, (255, 240, 200))
            kreis(c, x, y - 130, 12)
    s.stand(.4, stein)
    s.lebt(.4, lambda c, t: mensch(c, 470 + 17 * t, 903, 165, s.f[4], t, True, kante=(255, 200, 120)))

    def wasser(c, t):
        g = cairo.LinearGradient(0, 1195, 0, 1700)
        g.add_color_stop_rgb(0, *(v / 255 for v in mix(s.f[2], s.f[1], .45)))
        g.add_color_stop_rgb(1, *(v / 255 for v in s.f[4]))
        c.set_source(g)
        c.rectangle(-RAND, 1200, W + 2 * RAND, 900)
        c.fill()
        for x in (60, 370, 710, 1020, mx):
            for k in range(16):
                u = k / 15
                col(c, (255, 206, 130), .5 * (1 - u) * (.55 + .45 * math.sin(t * 2.6 + k * 1.7 + x)))
                b = 22 + 40 * u
                c.rectangle(x - b + 16 * math.sin(t * 1.4 + k * 1.3), 1216 + 330 * u, 2 * b, 6)
                c.fill()
        x, y = 640 - 13 * t, 1390 + 5 * math.sin(t * 1.4)
        col(c, mix(s.f[4], (0, 0, 0), .3))
        c.move_to(x - 150, y - 26)
        c.curve_to(x - 100, y + 40, x + 100, y + 40, x + 150, y - 26)
        c.curve_to(x + 80, y - 4, x - 80, y - 4, x - 150, y - 26)
        c.fill()
        mensch(c, x + 34, y + 26, 150, mix(s.f[4], (0, 0, 0), .3), 0, licht=(255, 200, 120), blick=-1, kante=s.f[5])
    s.lebt(.55, wasser)


def buehne(s):
    rot, rot2 = s.r.choice([((150, 26, 32), (66, 8, 16)), ((36, 60, 120), (12, 18, 48)), ((112, 36, 96), (40, 10, 38))])
    s.stand(0, lambda c: (col(c, mix(rot2, (0, 0, 0), .55)), c.paint(), schein(c, 540, 1000, 700, (255, 214, 150), .4)))

    def licht(c, t):
        for v in (-1, 1):
            x = 540 + v * 380
            z = 540 + 30 * math.sin(t * .6)
            g = cairo.LinearGradient(x, 200, z, 1250)
            g.add_color_stop_rgba(0, 1, .92, .72, .42)
            g.add_color_stop_rgba(1, 1, .92, .72, .05)
            c.set_source(g)
            vieleck(c, [(x - 20, 180), (x + 20, 180), (z + 200, 1270), (z - 200, 1270)])
    s.lebt(.2, licht)

    def holz(c):
        g = cairo.LinearGradient(0, 1200, 0, 1700)
        g.add_color_stop_rgb(0, .5, .3, .17)
        g.add_color_stop_rgb(1, .1, .05, .04)
        c.set_source(g)
        c.rectangle(-RAND, 1210, W + 2 * RAND, 900)
        c.fill()
        c.save()
        c.translate(540, 1275)
        c.scale(1, .2)
        schein(c, 0, 0, 330, (255, 236, 190), .85)
        c.restore()
        col(c, (30, 14, 10), .6)
        c.set_line_width(4)
        for k in range(-9, 10):
            c.move_to(540 + k * 74, 1210)
            c.line_to(540 + k * 190, 2050)
            c.stroke()
    s.stand(.4, holz)
    s.lebt(.45, lambda c, t: mensch(c, 540, 1290, 400, (20, 12, 18), t, blick=1 if int(t / 4) % 2 == 0 else -1, stock=True, kante=(255, 214, 150)))

    def vorhang(c):
        for v in (-1, 1):
            for k in range(7):
                x = 540 + v * (345 + k * 62)
                g = cairo.LinearGradient(x - 34, 0, x + 34, 0)
                for p, f in ((0, rot2), (.45, rot), (1, rot2)):
                    g.add_color_stop_rgb(p, *(q / 255 for q in f))
                c.set_source(g)
                c.move_to(x - 34, -RAND)
                c.line_to(x + 34, -RAND)
                c.curve_to(x + 34 + v * 20, 700, x + 30 + v * 60, 1000, x + 34 + v * 46, 1500)
                c.line_to(x - 34 + v * 46, 1500)
                c.curve_to(x - 34 + v * 60, 1000, x - 34 + v * 20, 700, x - 34, -RAND)
                c.fill()
        for k in range(8):
            x = -60 + k * 172
            g = cairo.LinearGradient(0, 60, 0, 330)
            g.add_color_stop_rgb(0, *(q / 255 for q in rot2))
            g.add_color_stop_rgb(1, *(q / 255 for q in rot))
            c.set_source(g)
            c.move_to(x - 86, -RAND)
            c.line_to(x - 86, 150)
            c.curve_to(x - 60, 330, x + 60, 330, x + 86, 150)
            c.line_to(x + 86, -RAND)
            c.fill()
            col(c, (224, 176, 90))
            c.set_line_width(9)
            c.move_to(x - 86, 150)
            c.curve_to(x - 60, 330, x + 60, 330, x + 86, 150)
            c.stroke()
    s.stand(.85, vorhang)
    flocken(s, 50, "staub")


def lager(s):
    """Lagerfeuer unter Bäumen"""
    s.stand(0, lambda c: verlauf(c, s.f, 1250))
    sterne(s, 160, 1000)
    s.stand(.15, lambda c: boden(c, linie(s.r, 1010, 260), mix(s.f[2], s.f[3], .75), s.f[3]))

    def baeume(c):
        for k in range(12):
            x = -60 + k * 110 + s.r.uniform(-30, 30)
            tanne(c, x, 1240, s.r.uniform(300, 620) * (.6 if 300 < x < 800 else 1), mix(s.f[3], s.f[4], .6))
        boden(c, huegel(s.r, 1230, 14, 1), mix(s.f[4], (90, 50, 30), .3), s.f[4])
    s.stand(.4, baeume)

    def feuer(c, t):
        schein(c, 540, 1230, 760 * (1 + .03 * math.sin(t * 8)), (255, 150, 70), .36)
        mensch(c, 290, 1330, 250, mix(s.f[4], (0, 0, 0), .2), 0, kante=(255, 170, 90))
        mensch(c, 800, 1335, 225, mix(s.f[4], (0, 0, 0), .2), 0, blick=-1, kante=(255, 170, 90), hut=False)
        for k, (dx, h) in enumerate(((-52, 120), (50, 130), (-20, 190), (22, 170), (0, 230))):
            flamme(c, 540 + dx, 1318, h, t, k * 2.1) if k == 4 else flamme_klein(c, 540 + dx, 1318, h, t, k * 2.1)
        col(c, (44, 24, 16))
        c.set_line_width(26)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for a, b in (((440, 1340), (640, 1306)), ((440, 1306), (640, 1340))):
            c.move_to(*a)
            c.line_to(*b)
            c.stroke()
        for k in range(34):
            u = (t * .35 + k * .137) % 1
            col(c, (255, 190, 90), 1 - u)
            kreis(c, 540 + 90 * math.sin(k * 3.3 + u * 5) * (.3 + u), 1260 - 640 * u, 4 * (1 - u) + 1)
    s.lebt(.6, feuer)


def flamme_klein(c, x, y, h, t, a):
    n, f = math.sin(t * 6 + a) * h * .09, 1 + .14 * math.sin(t * 12 + a)
    for g, cc in ((1, (240, 110, 40)), (.6, (255, 190, 90))):
        col(c, cc, .9)
        c.move_to(x - h * .22 * g, y)
        c.curve_to(x - h * .3 * g, y - h * .4 * g, x + n, y - h * .6 * g, x + n, y - h * g * f)
        c.curve_to(x + n, y - h * .6 * g, x + h * .3 * g, y - h * .4 * g, x + h * .22 * g, y)
        c.fill()


SZENEN = {"berge": berge, "meer": meer, "wald": wald, "stadt": stadt, "winterdorf": winterdorf, "stube": stube, "feld": feld, "weg": weg,
          "sternwarte": sternwarte, "bruecke": bruecke, "buehne": buehne, "lager": lager}
PASST = {"berge": ("morgen", "abend", "violett", "gold", "petrol"), "meer": ("nacht", "abend", "morgen", "petrol", "gold", "violett"), "wald": ("petrol", "gold", "nacht", "morgen"),
         "stadt": ("nacht", "abend", "violett", "petrol"), "winterdorf": ("winter", "nacht"), "stube": ("nacht", "abend", "petrol", "violett"), "feld": ("gold", "abend", "morgen", "violett"),
         "weg": ("abend", "violett", "petrol", "nacht"), "sternwarte": ("nacht", "violett", "petrol"), "bruecke": ("nacht", "abend", "violett", "petrol"), "buehne": ("abend",), "lager": ("nacht", "petrol", "violett")}


def baue(name, rng, farbe=None):
    s = Szene(farbe if farbe in PASST[name] else rng.choice(PASST[name]), rng)
    SZENEN[name](s)
    return s
