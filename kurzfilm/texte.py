"""Sprechtexte der täglichen TikTok-Kurzfilme. Nur geprüfte Angaben aus der Datenbank, nichts wird dazuerfunden.
Ergebnis: Liste von Abschnitten {art, text, ...}; art steuert Bild und Schrift (siehe film.py)."""
import difflib
import random
import re

ZITAT_ART = ("fakt", "ergaenzen", "wer", "alter")      # Reihenfolge je Tag; was nicht passt, wird übersprungen
WORT_ART = ("raetsel", "luecke", "kennst")
FRAGE_ZITAT = ["Stimmst du zu, oder siehst du das anders?", "Wem würdest du diesen Satz schicken?", "Was bedeutet der Satz für dich?",
               "In welchem Moment hättest du diesen Satz gebraucht?", "Hättest du das gedacht?",
               "Kanntest du den Satz schon?"]
FRAGE_WORT = ["Benutzt du das Wort noch?", "Hättest du es gewusst?", "Wann hast du es zuletzt gehört?", "Bilde einen Satz damit!",
              "Welches Wort soll ich als Nächstes erklären?"]


def sauber(s):
    return " ".join((s or "").split())


def punkt(s):
    s = sauber(s)
    return s if s[-1:] in ".!?…“" and not re.search(r"[^.!?…]“$", s) else s + "."


def ist_mensch(a):
    return bool(a and re.search(r"\d\s*[–-]\s*(um |ca\. |etwa )?\d", a.get("life") or ""))


def alter(q, day):
    """Wie viele Jahre alt der Satz ist (nur bei klarer Jahreszahl nach Christus)"""
    m = re.fullmatch(r"(um |ca\. |etwa )?(\d{3,4})", sauber(q.get("year")))
    if not m:
        return None
    n = day.year - int(m.group(2))
    return (n if not m.group(1) else round(n, -1), bool(m.group(1))) if n >= 40 else None


def teilen(text):
    """Zitat an einer Satzgrenze nahe der Mitte teilen: (Anfang, Ende) oder None"""
    w = text.split()
    if len(w) < 7:
        return None
    k = [i for i in range(3, len(w) - 1) if w[i - 1][-1] in ",;:–" or w[i - 1] == "–"]
    k = [i for i in k if .3 <= i / len(w) <= .75]
    if not k:
        return None
    i = min(k, key=lambda i: abs(i / len(w) - .55))
    return " ".join(w[:i]).rstrip(" –"), " ".join(w[i:]).lstrip("– ")


def kurz_bio(a):
    s = re.split(r"(?<=[a-zäöüß“][.!?])\s+(?=[A-ZÄÖÜ„])", sauber(a.get("bio")))
    return s[0]


def fakt(a, day):
    """Eine Tatsache, die mit Er/Sie/Sein/Ihr beginnt und den Namen nicht verrät"""
    teile = [t for n in a["name"].split() for t in [n] if len(t) > 3]
    f = [sauber(x) for x in (a.get("facts") or "").split("\n") if x.strip()]
    f = [x for x in f if re.match(r"(Er|Sie|Sein|Seine|Ihr|Ihre)\b", x) and not any(t in x for t in teile) and len(x) < 130]
    return f[day.toordinal() % len(f)] if f else None


def zitat(q, autoren, day, art=None):
    text, name = sauber(q["text"]), sauber(q["author"])
    a = next((x for x in autoren if x["name"] == name), None)
    mensch, rng = ist_mensch(a), random.Random(f"zitat-{day}")
    geht = {"fakt": bool(mensch and fakt(a, day)), "ergaenzen": bool(teilen(text)), "wer": bool(mensch and len(text) < 170),
            "alter": bool(alter(q, day))}
    o = day.toordinal()
    art = art or next((x for x in (ZITAT_ART[(o + i) % len(ZITAT_ART)] for i in range(4)) if geht[x]), "schlicht")
    bio = punkt(kurz_bio(a)) if a and a.get("bio") else ""
    if text.strip("„“.!?") in bio:
        bio = ""
    zitatteil = {"art": "zitat", "text": punkt(text), "autor": name, "quelle": sauber(q.get("source"))}
    wer = {"art": "autor", "text": f"{name}. {bio}".strip(), "name": name, "leben": (a or {}).get("life") or "", "beruf": (a or {}).get("profession") or ""}
    if art == "fakt":
        s = [{"art": "haken", "text": punkt(fakt(a, day)) + " Von wem ist die Rede?"}, wer, zitatteil]
    elif art == "ergaenzen":
        x, y = teilen(text)
        s = [{"art": "haken", "text": "Weißt du, wie dieser Satz weitergeht?"}, {"art": "anfang", "text": x, "voll": punkt(text)},
             {**zitatteil, "ab": len(x.split()), "text": punkt(y), "voll": punkt(text)}, wer]
    elif art == "wer":
        jahr = lambda b: int(re.search(r"\d{3,4}", b.get("life") or "0000").group()) if re.search(r"\d{3,4}", b.get("life") or "") else 0
        andere = sorted((b for b in autoren if ist_mensch(b) and b["name"] != name and "v. Chr" not in b["life"]), key=lambda b: abs(jahr(b) - jahr(a)))[:14]
        wahl = [name] + [b["name"] for b in rng.sample(andere, 2)]
        rng.shuffle(wahl)
        s = [{"art": "haken", "text": "Wer hat das gesagt?"}, {**zitatteil, "autor": "", "quelle": ""},
             {"art": "wahl", "text": f"{wahl[0]}, {wahl[1]} oder {wahl[2]}?", "wahl": wahl, "richtig": wahl.index(name), "pause": 2.6}, wer]
    elif art == "alter":
        n, rund = alter(q, day)
        s = [{"art": "haken", "text": f"Dieser Satz ist {'rund ' if rund else ''}{n} Jahre alt."}, zitatteil, wer]
    else:
        s = [{"art": "haken", "text": "Hör dir diesen Satz einmal in Ruhe an."}, zitatteil, wer]
    s.append({"art": "erklaerung", "text": punkt(q["explanation"])} if q.get("explanation") else {"art": "erklaerung", "text": ""})
    s.append({"art": "frage", "text": (lambda L: L[(o * 3) % len(L)])(FRAGE_ZITAT)})
    return art, [x for x in s if x["text"]]


def wort(w, andere, day, art=None):
    """andere: weitere Wörter als falsche Antworten"""
    rng, o, name = random.Random(f"wort-{day}"), day.toordinal(), sauber(w["wort"])
    satz, definition = sauber(w.get("beispielsatz")), punkt(w["definition"])
    syn = [s for s in w.get("synonyme") or [] if s and difflib.SequenceMatcher(None, s.lower(), name.lower()).ratio() < .7]
    woerter = satz.split()
    treffer = [i for i, x in enumerate(woerter) if re.sub(r"[^\wäöüß]", "", x.lower()).startswith(name.lower()) and len(re.sub(r"[^\wäöüß]", "", x)) <= len(name) + 2]
    falsch = [x for x in andere if x["wort"] != name and x.get("wortart") == w.get("wortart") and x.get("synonyme")]
    geht = {"raetsel": bool(syn and len(falsch) >= 2), "luecke": len(treffer) == 1 and len(woerter) >= 5 and len(falsch) >= 2, "kennst": True}
    art = art or next(x for x in (WORT_ART[(o + i) % 3] for i in range(3)) if geht[x])
    erklaert = {"art": "erklaerung", "text": definition, "wort": name}
    beispiel = {"art": "beispiel", "text": punkt(satz), "wort": name} if satz else None
    titel = {"art": "wort", "text": f"{name}.", "wort": name, "laut": w.get("lautschrift") or "", "wortart": w.get("wortart") or ""}
    if art == "raetsel":
        wahl = [syn[0]] + [x["synonyme"][0] for x in rng.sample(falsch, 2)]
        rng.shuffle(wahl)
        s = [{**titel, "text": f"Was bedeutet {name}?"},
             {"art": "wahl", "text": f"{wahl[0]}, {wahl[1]} oder {wahl[2]}?", "wahl": wahl, "richtig": wahl.index(syn[0]), "pause": 2.6}, erklaert, beispiel]
    elif art == "luecke":
        i = treffer[0]
        form = re.search(r"[\wäöüÄÖÜß]+", woerter[i]).group()
        wahl = [name] + [x["wort"] for x in rng.sample(falsch, 2)]
        rng.shuffle(wahl)
        s = [{"art": "haken", "text": "Welches Wort fehlt hier?"},
             {"art": "luecke", "text": punkt(satz), "luecke": i, "form": form,
              "sprech": punkt(" ".join(woerter[:i] + [woerter[i].replace(form, "hm hm")] + woerter[i + 1:]))},
             {"art": "wahl", "text": f"{wahl[0]}, {wahl[1]} oder {wahl[2]}?", "wahl": wahl, "richtig": wahl.index(name), "pause": 2.4},
             {**titel, "text": f"{name}: {definition}"}]
    else:
        s = [{"art": "haken", "text": f"Kennst du das Wort {name}?"}, {**titel, "text": erklaert["text"]}, beispiel]
        if len(syn) > 1:
            s.append({"art": "erklaerung", "text": f"Ähnlich sind {syn[0]} und {syn[1]}.", "wort": name})
    s.append({"art": "frage", "text": FRAGE_WORT[(o * 2) % len(FRAGE_WORT)]})
    return art, [x for x in s if x and x["text"]]


def beschreibung_zitat(q, art, day):
    """Beschreibung für TikTok, ohne ein Rätsel zu verraten"""
    kopf = {"wer": "Wer hat das gesagt? Erst raten, dann schauen.", "ergaenzen": "Wie geht der Satz weiter? Erst raten, dann schauen."}.get(art)
    kopf = kopf or f"„{sauber(q['text'])}“ — {sauber(q['author'])}"
    themen = {"Natur & Staunen": "#natur", "Liebe & Freundschaft": "#liebe", "Humor": "#humor", "Wissen & Weisheit": "#wissen", "Kunst & Sprache": "#literatur",
              "Glaube & Seele": "#hoffnung", "Freiheit & Gesellschaft": "#geschichte"}
    return f"{kopf}\n\n#zitate {themen.get(q.get('theme'), '#philosophie')} #lernenmittiktok"


def beschreibung_wort(w, art, day):
    kopf = {"raetsel": f"Was bedeutet {w['wort']}? Erst raten, dann schauen.", "luecke": "Welches Wort fehlt? Schreib deinen Tipp in die Kommentare."}.get(art, f"{w['wort']}: {sauber(w['definition'])}")
    return f"{kopf}\n\n#deutsch #wortschatz #lernenmittiktok"
