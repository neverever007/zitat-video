"""Hintergrundmusik der Wort-Filme, vollständig selbst berechnet (gezupfte Saiten und weiche Fläche), jeden Tag andere Tonart und Folge."""
import wave

import numpy as np

SR = 44100
AKKORDE = {"F": (41, 60, 65, 69), "d": (38, 57, 62, 65), "B": (46, 58, 62, 65), "C": (36, 60, 64, 67), "a": (45, 57, 60, 64)}
FOLGEN = (("F", "d", "B", "C"), ("F", "a", "B", "C"), ("d", "B", "F", "C"), ("F", "C", "d", "B"))


def ton(n, l, hell):
    t = np.arange(int(l * SR)) / SR
    f = 440 * 2 ** ((n - 69) / 12)
    return sum(hell ** (k - 1) / k * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1.6 + .9 * k)) for k in range(1, 7)) * np.minimum(1, t / .004)


def make_music(path, seconds, rng):
    n = int(seconds * SR)
    x = np.zeros((n, 2))
    folge, tr, sch, hell = rng.choice(FOLGEN), rng.choice((-3, -1, 0, 2, 4)), rng.choice((.27, .31, .35)), rng.uniform(.45, .8)
    muster = [rng.choice((1, 2, 3, 2, 1, 3, 0)) for _ in range(8)]

    def rein(y, s, g, p):
        i = int(s * SR)
        y = y[:max(0, n - i)]
        x[i:i + len(y)] += np.outer(y * g, (1 - p, p))
    i = 0
    while i * sch < seconds:
        ak = AKKORDE[folge[(i // 8) % 4]]
        u = i % 8
        if u == 0:
            rein(ton(ak[0] + tr, 3, .5), i * sch, .55, .45)
            t = np.arange(int(8 * sch * SR)) / SR
            h = np.minimum(1, np.minimum(t / .6, (t[-1] - t) / .6)).clip(0)
            for k in ak[1:]:
                rein(np.sin(2 * np.pi * 440 * 2 ** ((k + tr - 69) / 12) * t) * h, i * sch, .06, .5)
        if muster[u]:
            rein(ton(ak[muster[u]] + tr + (12 if u in (3, 6) else 0), 1.8, hell), i * sch, .32, .3 + .05 * u)
        i += 1
    x *= np.minimum(1, np.minimum(np.arange(n) / SR / 1.2, (n - np.arange(n)) / SR / 1.5)).clip(0)[:, None]
    x *= .5 / np.abs(x).max()
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())
