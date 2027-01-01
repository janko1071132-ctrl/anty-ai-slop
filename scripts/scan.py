#!/usr/bin/env python3
"""Skaner AI slopu w designie (HTML/CSS/JSX/TSX/Vue) i w tekście (PL + EN).

Użycie:
    python3 scan.py plik.html [plik2.css ...]
    echo "tekst" | python3 scan.py -

Wypisuje trafienia z numerem linii, numerem tiku z listy w SKILL.md i podpowiedzią,
a na końcu liczbę różnych tików i werdykt (0-2 OK, 3-5 pachnie AI, 6+ slop).
To sito, nie wyrocznia: nie ocenia hierarchii, rytmu ani sensu.
"""
import re
import sys

I = re.IGNORECASE

# (etykieta tiku, regex, flagi, podpowiedź) - sprawdzane linia po linii
LINE_PATTERNS = [
    # --- design: 20 tików z rolki @maxaieveryday + fiolet z rolki o dashboardzie ---
    ("D1 strzałki", r"[→↗]|&rarr;|ArrowRight|ArrowUpRight", 0, "strzałka w CTA: tylko gdy link naprawdę prowadzi dalej"),
    ("D2 interpunkty", r"\S\s·\s\S|&middot;", 0, "kropki między słowami: lista, przecinki albo logotypy"),
    ("D3 eyebrow", r"(uppercase|text-transform:\s*uppercase)[^\n]{0,120}(tracking-|letter-spacing)|(tracking-\[?0?\.\d|tracking-wide)[^\n]{0,120}uppercase", I, "mały napis wersalikami nad nagłówkiem: maks. jeden i tylko z informacją"),
    ("D5 kursywa w nagłówku", r"<h[1-3][^>]*>[^\n]*<(em|i)[\s>]|<h[1-3][^>]*italic", I, "jedno słowo kursywą w nagłówku: wyróżnij treścią"),
    ("D6 sparkles", r"✨|\bSparkles?\b|sparkle", 0, "ikona iskierek: ikona ma mówić, co robi przycisk"),
    ("D8 quiet", r"\bquiet(ly)?\b", I, "słowo 'quiet': wytnij"),
    ("D9 numerowane sekcje", r">\s*0[1-9]\s*<|[\"'`]0[1-9][\"'`]", 0, "01/02/03: tylko dla prawdziwych kroków"),
    ("D10 pulsująca kropka", r"animate-(ping|pulse)|@keyframes\s+pulse", I, "pulsująca kropka 'live': tylko gdy status jest prawdziwy"),
    ("D11 poświata", r"blur-(2xl|3xl|\[\d{2,}px\])|filter:\s*blur\(\s*\d{2,}px|radial-gradient", I, "rozmyta poświata bez źródła: usuń"),
    ("D12 Instrument Serif", r"Instrument[ _+-]?Serif", I, "domyślny serif AI: wybierz krój świadomie"),
    ("D+ Space Grotesk", r"Space[ _+-]?Grotesk", I, "domyślny krój modeli: wybierz świadomie"),
    ("D+ gradient w literach", r"bg-clip-text|background-clip:\s*text", I, "gradient w napisie: jeden kolor"),
    ("D13 kolorowa lewa ramka", r"border-l-(2|4|8|\[)|border-left:\s*\d+px\s+solid", I, "callout z kolorowym paskiem: zwykły blok"),
    ("D14 trzy karty", r"grid-cols-3|repeat\(\s*3\s*,", I, "trzy karty w rzędzie? pokaż produkt zamiast ogólników"),
    ("D15 pigułka nad H1", r">\s*(New|Nowość|v\d+(\.\d+)+|AI[- ]powered|Beta)\s*<", I, "pigułka 'New/v2.4' nad nagłówkiem: tylko przy prawdziwym ogłoszeniu"),
    ("D16 real", r"\breal (work|teams?|people|builders|engineers|results)\b|\bthe real\b", I, "słowo 'real': wytnij"),
    ("D17 zmyślone liczby", r"\b\d{2}[.,]\d{1,2}\s?%|\b\d+(\.\d+)?\s?[KMB]\+|\b\d{1,3}x\b(?![\w-])", 0, "statystyka: czy ktoś to zmierzył? jeśli nie, usuń"),
    ("D19 fade na scrollu", r"data-aos|whileInView|IntersectionObserver|ScrollTrigger|\bfade-?(in|up)\b|slide-?up|\breveal\b", I, "sekcje wjeżdżające przy scrollu: treść widoczna od razu"),
    ("D20 dithering", r"dither", I, "dithering: tylko jako świadomy element marki"),
    ("D+ obraz z AI", r"midjourney|dall[-·]?e\b|stable[ -]?diffusion|image\.pollinations|ai[-_ ]generated", I, "obraz z generatora: daj prawdziwe zdjęcie"),
    ("D+ fiolet", r"#(7c3aed|8b5cf6|a855f7|9333ea|6d28d9|a78bfa|c084fc|7e22ce)\b|\b(purple|violet|fuchsia)-[1-9]00\b|from-(purple|violet|indigo)-", I, "fiolet 'AI': jeden akcent z marki"),
    ("D+ baner powitalny", r"Welcome back|Witaj ponownie|👋", I, "baner powitalny: usuń, daj od razu najważniejsze dane i akcje"),
    # --- tekst ---
    ("T myślnik", r"\s[—–]\s|\w—\w", 0, "myślnik jako ozdobnik: kropka, przecinek, dwukropek"),
    ("T emoji", r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", 0, "emoji"),
    ("T otwieracz", r"w dzisiejszym\s+\w*\s*świecie|w (erze|dobie) (cyfrowej|ai|sztucznej)|nie jest tajemnicą|in today's [\w\s-]{0,25}world", I, "pusty otwieracz"),
    ("T wypełniacz", r"warto (zauważyć|podkreślić|wspomnieć)|należy pamiętać|it'?s worth noting|let'?s dive in|at the end of the day|here'?s the thing", I, "wypełniacz"),
    ("T nadęte słowo", r"\bkluczow\w+|\bkompleksow\w+|\bholistyczn\w+|\binnowacyjn\w+|\bprzełomow\w+|\brewolucyjn\w+|\bdelv(e|es|ing)\b|\btapestry\b|\btestament to\b|\bseamless(ly)?\b|\brobust\b|\bleverag\w+|\belevate\b|\bunlock\b|\bunleash\b|\bgame[- ]changer\b|\bpivotal\b", I, "nadęte słowo: daj konkret"),
    ("T marketing", r"\bodkryj\b|\bzanurz się\b|\bodblokuj\b|na wyższy poziom|pełen potencjał|pełnię potencjału", I, "marketingowy czasownik"),
    ("T fałszywy kontrast", r"nie tylko\b[^.!?\n]{0,80}\bale (także|również|też)|not (just|only)\b[^.!?\n]{0,80}\bbut\b|nie chodzi o\b[^.!?\n]{0,60}chodzi o|to (coś )?więcej niż", I, "konstrukcja 'nie tylko X, ale Y' / 'to nie X, to Y'"),
    ("T ceremonia", r"\bpodsumowując\b|\breasumując\b|mam nadzieję, że (to )?(pomoże|się przyda)|czy chcesz, żebym|świetne pytanie|\bin conclusion\b|i hope this helps|great question", I, "ceremonia: wytnij"),
    ("T pożyczony autorytet", r"\b(eksperci|specjaliści|badania) (twierdzą|podkreślają|pokazują|wskazują|dowodzą)\b|\b(experts|studies) (say|agree|show|suggest)\b", I, "powołanie się na nikogo: podaj źródło albo wytnij"),
    ("T kalka", r"robi(ć)? sens|na koniec dnia|adresowa\w+ (problem|kwesti)", I, "kalka z angielskiego"),
]

# Dwa zdania z dwóch słów pod rząd: "One gateway. Every agent."
UP = "A-ZĄĆĘŁŃÓŚŹŻ"
TWO_WORD = re.compile(rf"(?<![\w'-])[{UP}][\w'-]*\s+[\w'-]+[.!]\s+[{UP}][\w'-]*\s+[\w'-]+[.!](?!\w)")

COMPILED = [(tag, re.compile(rx, fl), hint) for tag, rx, fl, hint in LINE_PATTERNS]
HEX = re.compile(r"#([0-9a-fA-F]{6})\b")


def is_cream(hexstr):
    r, g, b = (int(hexstr[i:i + 2], 16) for i in (0, 2, 4))
    return r >= 0xF0 and g >= 0xE6 and 0xD0 <= b <= 0xF2 and r > b + 6 and r >= g >= b


def scan(text):
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for tag, rx, hint in COMPILED:
            for m in rx.finditer(line):
                hits.append((n, tag, m.group(0).strip(), hint))
        for m in HEX.finditer(line):
            if is_cream(m.group(1)):
                hits.append((n, "D4 kremowe tło", m.group(0), "kremowe tło (#F4F1EA i okolice): kolor z marki albo biel"))
        for m in TWO_WORD.finditer(line):
            hits.append((n, "D18 zdania z 2 słów", m.group(0), "slogan z dwuwyrazowych zdań: napisz normalne zdanie"))
        if re.search(r"bg-(stone|amber|orange)-50\b", line):
            hits.append((n, "D4 kremowe tło", "bg-*-50", "kremowe tło: kolor z marki albo biel"))
    # D7: wszystko w kartach - liczone na cały plik
    cards = len(re.findall(r"rounded-(xl|2xl|3xl)|border-radius:\s*(1[2-9]|2\d)px", text))
    if cards >= 8:
        hits.append((0, "D7 wszystko w kartach", f"{cards}x duże zaokrąglenia", "grupuj odstępem i typografią, karta tylko dla osobnych obiektów"))
    # Własne rysunki: duże SVG wpisane w stronę. Ikony (viewBox do 64) i proste kształty pomijamy.
    for m in re.finditer(r"<svg\b[^>]*>.*?</svg>", text, re.S | I):
        box = re.search(r"viewBox=[\"'{]*\s*[-\d.]+[ ,]+[-\d.]+[ ,]+([\d.]+)", m.group(0), I)
        shapes = len(re.findall(r"<(path|circle|ellipse|rect|polygon|polyline|line)\b", m.group(0), I))
        if shapes >= 5 and (not box or float(box.group(1)) > 64):
            hits.append((text.count("\n", 0, m.start()) + 1, "D+ własny rysunek", f"<svg> z {shapes} kształtów", "rysunek zamiast zdjęcia: daj prawdziwe zdjęcie (wykres z danych i logo klienta mogą zostać)"))
    return hits


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    all_tags = set()
    for src in args:
        text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8", errors="replace").read()
        hits = scan(text)
        print(f"== {src}: {len(hits)} trafień")
        for n, tag, frag, hint in hits:
            where = f"linia {n}" if n else "cały plik"
            frag = frag if len(frag) <= 70 else frag[:67] + "..."
            print(f"  {where}: [{tag}] «{frag}» → {hint}")
        all_tags |= {h[1] for h in hits}
    design = sorted(t for t in all_tags if t.startswith("D"))
    text_t = sorted(t for t in all_tags if t.startswith("T"))
    print(f"\nRóżne tiki designu: {len(design)} {design}")
    print(f"Różne tiki tekstu: {len(text_t)} {text_t}")
    k = len(design) + len(text_t)
    verdict = "OK" if k <= 2 else ("pachnie AI" if k <= 5 else "slop")
    print(f"Werdykt (wg liczby różnych tików, nie trafień): {verdict}")


if __name__ == "__main__":
    main()
