"""Drehbuch für Tage ohne eigene Geschichte: Rätsel, Bedeutung, Beispiel und Verwandte des Worts, nur aus den geprüften Angaben der Datenbank.
Bilder kommen über Stichwörter im Satz; ohne Treffer spielt eine Figur die Zeile."""
import difflib, random, re
STICH = [("schneemann", "schneemann"), ("schnee|flocke|gestöber|graupel", "/schnee flocke"), ("zapfen|frost|eis\\b|eises|gefrier|kälte|kalt", "/schneit zapfen"), ("winter", "/schnee schneemann"), ("christbaum|tanne|advent", "tanne"), ("weihnacht|geschenk", "geschenk"), ("feuer|kamin|flamme|glut", "feuer"), ("kerze|lichtmess|leucht|schimmer", "kerze"),
         ("kirche|pfarrer|gottes|messe|altar|kloster|heilig|gebet|fromm", "kirche"), ("buch|bücher|lesen|liest|las\\b|roman|literatur", "/buecher buch"), ("brief|post\\b", "brief"), ("schreib|text|dichter|gedicht|notiz", "zettel"), ("telefon|anruf|nachricht|handy", "handy \"…\""), ("haus|wohn|dach|heim|nachbar", "/dorf haus"), ("dorf|stadt|gasse|straße", "/dorf haus"),
         ("hund", "hund"), ("vogel|vögel|\\bnest|schwalbe|amsel", "/wiese vogel"), ("melodie|musik|lied|sing|klang|gesang|\\bohr", "note"), ("meer|schiff|segel|insel|küste|hafen", "/meer schiff"), ("berg|gipfel|alpen|wander", "/berge kompass"), ("\\breise|\\bfern|urlaub|unterwegs", "koffer"), ("flug|flieg", "flugzeug"), ("welt|länder|erde\\b", "erde"),
         ("sonne|sommer|hitze|warm|wärme", "/wiese sonne"), ("mond|nacht|abend|schlaf|traum", "/sterne mond"), ("stern|himmel|weltall", "/sterne stern"), ("wolke|regen|wetter|nebel|sturm|wind", "wolke"), ("blume|blüh|blüte|frühling|garten|knospe", "/wiese blume"), ("baum|bäume|wald|laub|herbst", "/wiese baum"), ("geld|kost|münz|bezahl|spar|kauf|gewinn", "muenzen"),
         ("\\btee\\b|kaffee|tasse|gemütlich|behaglich", "tasse"), ("\\bwein\\b|sekt|anstoß|trink|feier|\\bfest\\b", "glas"), ("\\bbier\\b|krug|kneipe", "krug"), ("torte|kuchen|süß|geburtstag|\\bessen\\b|speise", "torte"), ("\\blieb|herz|zuneig|freund|\\bgüt|gutm|wohlwoll|zärt", "herz"), ("könig|kaiser|fürst|herrsch|krone|adel", "krone"), ("zeit|stunde|spät|früh|morgen|\\balte?n?\\b|epoche", "uhr \"8:10\""), ("jahr|monat|tag\\b", "kalender \"HEUTE\" \"!\""),
         ("\\brecht|gericht|gesetz|urteil|gerecht|ausgleich", "waage"), ("idee|gedanke|klug|weis|denk|geist|verstand|versteh|vernunft|einsicht", "birne"), ("\\bsuch|forsch|genau|sorgf|neugier|wissbeg", "lupe"), ("ziel|weg\\b|richtung|losgeh|führ", "kompass"), ("entscheid|wahl|unentschl|zöger", "schild \"Ja\" \"Nein\""), ("maske|verkleid|karneval|fastnacht|narr|theater", "/konfetti maske"),
         ("arbeit|technik|maschine|plan", "zahnrad"), ("sagen|sagt|rede|gered|sprech|sprach|ausruf|wort", "blase \"…\""), ("schatz|geheim|verborg|kiste|\\balt", "truhe"), ("spiegel|eitel|selbst|schön", "spiegel"), ("schlüssel|tür|öffn", "schluessel"), ("griech|latein|antik|röm", "/tempel statue"), ("\\bwein|traur|kummer|leid|schmerz", "wolke")]
HOOK = ["Weißt du, was das Wort {w} bedeutet?", "{w}. Das hast du schon gehört, aber was heißt es genau?", "Hand aufs Herz: Hast du das Wort {w} schon einmal benutzt?", "Kannst du in einem Satz erklären, was {w} bedeutet?"]
ENDE = ["Benutz es heute einmal und schau, wer dich fragend ansieht.", "Schick das jemandem, der schöne Wörter sammelt.", "Schreib einen eigenen Satz damit in die Kommentare.", "Speicher dir das Wort, dann hast du es beim nächsten Mal parat.", "Wem fällt noch ein Wort dafür ein? Ab damit in die Kommentare."]
ERNST = r"opfer|holocaust|\btod|\btot|sterb|gestorben|trauer|krieg|gedenk|mord|grab\b|leiden|krank|operation|not\b"      # hier keine Rätsel, kein Konfetti, keine Scherze
sauber = lambda s: re.sub(r"\s+", " ", re.sub(r"\s*[–—]\s*", ", ", re.sub(r"\([^)]*\)|\[[^]]*\]", "", s or ""))).replace(" ,", ",").replace("…", "").strip()
punkt = lambda s: s if re.search(r"[.!?]“?$", s) else s + "."


def stuecke(s, n=9):
    """Satz an Satzzeichen in Einstellungen von höchstens rund n Wörtern teilen"""
    out = []
    for t in re.split(r"(?<=[,;:.!?])\s+", s):
        w = t.split()
        if out and len(out[-1].split()) + len(w) <= (10 if len(out[-1].split()) < 3 else 5): out[-1] += " " + t; continue
        while len(w) > n: k = max(4, len(w) // 2) if len(w) < 2 * n else n; out.append(" ".join(w[:k])); w = w[k:]
        out.append(" ".join(w))
    return [x for x in out if x]


def drehbuch(w, weitere, day):
    r = random.Random(f"wortfilm-{day}"); name = sauber(w["wort"]); grund = ["blau", "rot", "gelb", "nacht", "gruen", "abend", "tag", "honig", "rose", "grau"]; r.shuffle(grund); Z, alt = [], []; wer = ["frau", "mann", "opa", "oma", "junge", "maedchen", "gelehrter", "dichter"]; r.shuffle(wer); zu = set()
    still = bool(re.search(ERNST, " ".join(str(w.get(k) or "") for k in ("wort", "definition", "beispielsatz")).lower()))
    if still: grund[:] = ["nacht", "grau", "blau", "abend", "honig"]
    def bild(text, mi="froh"):
        g = grund[len(Z) % len(grund)]; p = wer[len(Z) % len(wer)]
        if still: mi = "ernst"
        if re.search(r"\b(oma|großmutter|opa|großvater|kind(er)?)\b", text.lower()): p = "oma" if re.search("oma|mutter", text.lower()) else "opa" if re.search("opa|vater", text.lower()) else "maedchen"
        for st, sp in STICH:
            if still and sp.split()[-1] not in ("kerze", "buch", "kirche", "zettel"): continue
            if sp not in zu and re.search(st, text.lower()):
                zu.add(sp); k, d = (sp.split(" ", 1) if sp[0] == "/" else ("", sp)); g = {"/schnee": "nacht", "/schneit": "eis", "/wiese": "gruen", "/dorf": "abend", "/sterne": "nacht"}.get(k, g)
                return f"{g}{k}: {d}" if len(Z) % 2 else f"{g}{k}: {p} {mi} l; {d} r"
        return f"{g}: {p} {mi}" if len(Z) % 3 else f"{g}/strahlen: {p} {mi}"
    def dazu(text, spec=None, mi="froh"): Z.append((text, spec or bild(text, mi)))
    for i, t in enumerate(stuecke(("Weißt du, was das Wort {w} bedeutet?" if still else HOOK[day.toordinal() % len(HOOK)]).format(w=name))): dazu(t, f"{grund[0]}/strahlen: {wer[0]} staunt" if i == 0 and not still else None, "denkt")
    syn = [s for s in w.get("synonyme") or [] if s and difflib.SequenceMatcher(None, s.lower(), name.lower()).ratio() < .7]; falsch = [x["synonyme"][0] for x in weitere if x.get("wortart") == w.get("wortart") and x.get("synonyme") and x["synonyme"][0] not in syn]
    if syn and len(set(falsch)) >= 2 and not still:
        wahl = [syn[0]] + r.sample(sorted(set(falsch)), 2); r.shuffle(wahl); dazu("Du hast drei Möglichkeiten.", f"{grund[3]}: zahl \"3\"")
        for a, x, g in zip(("Erstens:", "Zweitens:", "Oder drittens:"), wahl, ("blau", "gelb", "rot")): dazu(f"{a} {x}{'?' if x == wahl[2] else ','}", f"{g}: tafel \"{x}\"")
        dazu("Kurz nachdenken, die Zeit läuft.", "nacht/sterne: uhr \"11:58\" ~zitter"); dazu(f"Richtig ist: {syn[0]}.", f"gruen/konfetti: haken ro; tafel \"{syn[0]}\" m")
    dazu("Und jetzt ganz genau.", "honig/buecher: gelehrter ernst l; lupe r")
    for t in stuecke(punkt(sauber(w["definition"]))): dazu(t)
    if sauber(w.get("beispielsatz")):
        dazu("So klingt es im Alltag:", f"{grund[1]}: {wer[1]} {'ernst' if still else 'ruft'} l; blase \"…\" ro")
        for t in stuecke(punkt(sauber(w["beispielsatz"]))): dazu(t)
    if len(syn) > 1: dazu(f"Fast dasselbe bedeuten {syn[0]} und {syn[1]}.", "nacht/buecher: gelehrter ernst l; buch r" if still else "tag/wiese: junge froh l; maedchen froh r")
    if still:
        dazu("Ein Wort, das man nicht vergessen sollte.", "nacht: kerze"); return Z
    dazu(f"Aber {name} klingt einfach besonders.", f"{grund[4]}/strahlen: herz"); E_ = stuecke(ENDE[day.toordinal() % len(ENDE)]); [dazu(t, "abend/sterne: brief ~treib" if i == 0 else f"{grund[2]}/konfetti: {wer[2]} lach l; {wer[3]} lach r") for i, t in enumerate(E_)]
    return Z
