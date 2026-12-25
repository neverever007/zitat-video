"""Sprechtexte der täglichen TikTok-Kurzfilme. Nur geprüfte Angaben aus der Datenbank, nichts wird dazuerfunden.
Ergebnis: Liste von Abschnitten {art, text, ...}; art steuert Bild und Schrift (siehe film.py)."""
import difflib
import random
import re

ZITAT_ART = ("wer", "fakt", "alter")      # Reihenfolge je Tag; was nicht passt, wird übersprungen
WORT_ART = ("raetsel", "satz", "kennst")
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
    """Das ganze Zitat ist immer der erste Abschnitt und steht ab dem ersten Bild da (Wunsch des Nutzers vom 25.12.2026)."""
    text, name = sauber(q["text"]), sauber(q["author"])
    a = next((x for x in autoren if x["name"] == name), None)
    mensch, rng, o = ist_mensch(a), random.Random(f"zitat-{day}"), day.toordinal()
    geht = {"fakt": bool(mensch and fakt(a, day)), "wer": bool(mensch and len(text) < 170), "alter": bool(alter(q, day))}
    art = art or next((x for x in (ZITAT_ART[(o + i) % len(ZITAT_ART)] for i in range(len(ZITAT_ART))) if geht[x]), "schlicht")
    bio = punkt(kurz_bio(a)) if a and a.get("bio") else ""
    if text.strip("„“.!?") in bio:
        bio = ""
    s = [{"art": "zitat", "text": punkt(text), "autor": "" if art == "wer" else name, "quelle": "" if art == "wer" else sauber(q.get("source"))}]
    wer = {"art": "autor", "text": f"{name}. {bio}".strip(), "name": name, "leben": (a or {}).get("life") or "", "beruf": (a or {}).get("profession") or ""}
    if art == "wer":
        jahr = lambda b: int(re.search(r"\d{3,4}", b.get("life") or "0000").group()) if re.search(r"\d{3,4}", b.get("life") or "") else 0
        andere = sorted((b for b in autoren if ist_mensch(b) and b["name"] != name and "v. Chr" not in b["life"]), key=lambda b: abs(jahr(b) - jahr(a)))[:14]
        wahl = [name] + [b["name"] for b in rng.sample(andere, 2)]
        rng.shuffle(wahl)
        s.append({"art": "wahl", "text": f"Wer hat das gesagt? {wahl[0]}, {wahl[1]} oder {wahl[2]}?", "frage": "Wer hat das gesagt?", "wahl": wahl,
                  "richtig": wahl.index(name), "pause": 2.6})
    elif art == "fakt":
        wer["text"] = f"{name}. {punkt(fakt(a, day))}"
    elif art == "alter":
        n, rund = alter(q, day)
        s.append({"art": "haken", "text": f"Dieser Satz ist {'rund ' if rund else ''}{n} Jahre alt."})
    s.append(wer)
    s.append({"art": "erklaerung", "text": punkt(q["explanation"]) if q.get("explanation") else ""})
    s.append({"art": "frage", "text": FRAGE_ZITAT[(o * 5) % len(FRAGE_ZITAT)]})
    return art, [x for x in s if x["text"]]


def wort(w, andere, day, art=None):
    """andere: weitere Wörter als falsche Antworten"""
    rng, o, name = random.Random(f"wort-{day}"), day.toordinal(), sauber(w["wort"])
    satz, definition = sauber(w.get("beispielsatz")), punkt(w["definition"])
    syn = [s for s in w.get("synonyme") or [] if s and difflib.SequenceMatcher(None, s.lower(), name.lower()).ratio() < .7]
    falsch = [x for x in andere if x["wort"] != name and x.get("wortart") == w.get("wortart") and x.get("synonyme")]
    geht = {"raetsel": bool(syn and len(falsch) >= 2), "satz": bool(satz), "kennst": True}
    art = art or next(x for x in (WORT_ART[(o + i) % 3] for i in range(3)) if geht[x])
    erklaert = {"art": "erklaerung", "text": definition, "wort": name}
    beispiel = {"art": "beispiel", "text": punkt(satz), "wort": name} if satz else None
    aehnlich = {"art": "erklaerung", "text": f"Ähnlich sind {syn[0]} und {syn[1]}.", "wort": name} if len(syn) > 1 else None
    # Das Wort steht immer groß ab dem ersten Bild da (Wunsch des Nutzers vom 25.12.2026)
    titel = {"art": "wort", "wort": name, "laut": w.get("lautschrift") or "", "wortart": w.get("wortart") or ""}
    if art == "raetsel":
        wahl = [syn[0]] + [x["synonyme"][0] for x in rng.sample(falsch, 2)]
        rng.shuffle(wahl)
        s = [{**titel, "text": f"{name}. Was bedeutet das?"},
             {"art": "wahl", "text": f"{wahl[0]}, {wahl[1]} oder {wahl[2]}?", "frage": f"{name} bedeutet:", "stumm": True, "wahl": wahl, "richtig": wahl.index(syn[0]), "pause": 2.6},
             erklaert, beispiel]
    elif art == "satz":
        s = [{**titel, "text": f"{name}. {punkt(satz)}"}, erklaert, aehnlich]
    else:
        s = [{**titel, "text": f"{name}. {definition}"}, beispiel, aehnlich]
    s.append({"art": "frage", "text": FRAGE_WORT[(o * 2) % len(FRAGE_WORT)]})
    return art, [x for x in s if x and x["text"]]


def beschreibung_zitat(q, art, day):
    """Beschreibung für TikTok, ohne ein Rätsel zu verraten"""
    satz = f"„{sauber(q['text'])}“"
    kopf = f"{satz}\nWer hat das gesagt?" if art == "wer" else f"{satz} — {sauber(q['author'])}"
    themen = {"Natur & Staunen": "#natur", "Liebe & Freundschaft": "#liebe", "Humor": "#humor", "Wissen & Weisheit": "#wissen", "Kunst & Sprache": "#literatur",
              "Glaube & Seele": "#hoffnung", "Freiheit & Gesellschaft": "#geschichte"}
    return f"{kopf}\n\n#zitate {themen.get(q.get('theme'), '#philosophie')} #lernenmittiktok"


def beschreibung_wort(w, art, day):
    kopf = f"{w['wort']}: Weißt du, was das bedeutet?" if art == "raetsel" else f"{w['wort']}: {sauber(w['definition'])}"
    return f"{kopf}\n\n#deutsch #wortschatz #lernenmittiktok"
