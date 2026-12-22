# Szlif: lista kontrolna wykończenia

Z rolki @charles.unemployed „20 Tips to Unslop AI Designs”. Numery w nawiasach pochodzą z rolki. Przykłady są z filmu, a wartości w CSS i progi kontrastu dopisane. Sekcje „Domyślne ustawienia”, „Wyrównanie menu” i „Drobiazgi w CSS” pochodzą z innych rolek, podanych przy nich. Przejdź tę listę na końcu, gdy tiki są już usunięte.

Autor radzi zacząć od trzech najłatwiejszych: cyfry tabelaryczne (18), stany ładowania (19), jeden kolor akcentu (11).

## Hierarchia
- **Powiększ główną funkcję (7).** Trzy równe karty zamień na jedną dużą i dwie mniejsze obok. Najpierw zdecyduj, która jest najważniejsza.
- **Wyróżnij jeden przycisk (10).** W cenniku dwa pełne przyciski „Start 14-day trial” walczyły o uwagę. Pełny zostaje przy polecanym planie, drugi dostaje sam obrys.
- **Dodaj kolor akcentu (11).** Czarny „Save changes” dostał kolor marki, a „Cancel” został szary. Jeden akcent, tylko na głównej akcji.
- **Usuń zbędne etykiety (2).** Napis „FAQ” nad nagłówkiem „Questions, answered.” mówi to samo drugi raz.

## Spójność
- **Trzymaj się systemu (5).** W pasku narzędzi obok siebie stały trzy różne style przycisków. Ten sam rodzaj kontrolki ma tę samą wysokość, promień i kolory.
- **Jeden zestaw ikon (12).** Kolorowe emoji zamień na ikony z jednej rodziny: ta sama grubość linii, rozmiar i kolor.
- **Krój mono tylko tam, gdzie coś znaczy (4).** Kod, komendy, identyfikatory. Nie jako ozdoba słowa „terminal” w nagłówku.

## Detale
- **Promień wewnętrzny = zewnętrzny − odstęp (14).** Karta 24 px z odstępem 8 px ma w środku element o promieniu 16 px. Gdy wynik jest zerowy lub ujemny, daj 0 albo mały promień z systemu.
- **Popraw kontrast tekstu (15).** Minimum WCAG AA: 4,5:1 dla zwykłego tekstu, 3:1 dla dużego (od 24 px albo od 18,66 px pogrubionego). Najczęściej zawodzi jasnoszary tekst pomocniczy.
- **Łam nagłówki świadomie (16).** Jedno słowo w ostatniej linii wygląda na przypadek. `text-wrap: balance` na nagłówkach, potem sprawdź na telefonie.
- **Wyrównuj okiem, nie pikselami (17).** Trójkąt „play” wyśrodkowany matematycznie wygląda na przesunięty w lewo, więc przesuń go lekko w prawo.
- **Cyfry tabelaryczne (18).** `font-variant-numeric: tabular-nums` w tabelach, licznikach i kwotach, które się zmieniają. Bez tego liczba skacze na boki.

## Stany
- **Dodaj stany ładowania (19).** Pusta tabela wygląda na zepsutą. Pokaż szkielet o układzie docelowych wierszy. Dopilnuj też stanu pustego i błędu.
- **Animuj to, co daje informację (20).** „Add to cart” zmienia się w „Added” po kliknięciu. Taki ruch potwierdza akcję, w odróżnieniu od sekcji wjeżdżających przy przewijaniu. Czas, krzywe i kierunek ruchu: `ruch.md`.

## Domyślne ustawienia, które zdradzają szablon
Z rolki @millee.md „20 ways to unslop your AI website designs” (jej numery; reszta powtarza tiki albo punkty powyżej).

- **Krój inny niż Inter (3).** Inter jest domyślnym wyborem modeli. Jeśli marka go nie wymaga, wybierz krój z charakterem, z polskimi znakami. Inter wybrany świadomie zostaje.
- **Jeden przycisk w hero zamiast dwóch (6).** Zamiast pary „Zacznij” i „Dowiedz się więcej” daj jedną akcję, a obok pokaż produkt.
- **Bez świecących cieni (9) i matowego szkła (12).** Cień neutralny. Szkło tylko wtedy, gdy coś naprawdę zasłania (patrz `interakcje.md`).
- **Bez gradientów w tle sekcji (17).** Sekcje oddzielaj płaskim kolorem i odstępem.
- **Bez paska liczb (14).** „10K+, 99.9%, 24/7” zamień na jedną prawdziwą opinię albo wynik klienta. Jeśli ich nie ma, usuń blok.
- **Przestyluj domyślny shadcn (18).** Kolory, promienie, krój i stany pod markę. Nietknięty zestaw widać od razu.
- **Własna ikona karty i metadane (20).** Tytuł „Vite + React + TS” i domyślna ikona to znak niedokończonej strony. Ustaw tytuł, opis, favicon i obrazek do udostępniania.

Z drugiej rolki @millee.md „20 reasons why your app looks vibecoded” (jej numery; pozostałe punkty już są w tym skillu).

- **Bez gradientu w literach nagłówka (2).** Jeden kolor. Wyróżnij treścią albo rozmiarem.
- **Ikony Lucide wszędzie (10).** To domyślny zestaw modeli. Zostaw ikony tam, gdzie pomagają coś znaleźć, a rodzinę wybierz pod krój i markę.
- **Bez światła podążającego za kursorem (13).** Nic nie mówi, a na telefonie go nie ma.
- **Przycisk nie blednie po najechaniu (14).** Zmień odcień tła zamiast `opacity`, bo przezroczystość osłabia też kontrast napisu.
- **Space Grotesk z Instrument Serif (19).** Nowa domyślna para modeli. Zamiana Intera na nią to ten sam szablon.

## Wyrównanie menu
Z rolki @tamimalarafat. Wyrównuj do tego, co stoi w miejscu, a nie do tła, które pojawia się po najechaniu.

- Menu boczne: tytuł sekcji zaczyna się na lewej krawędzi ikon, nie szarego prostokąta. Zwykle to różnica 8 px.
- Tabela: nagłówek kolumny równo z tekstem w komórkach. Ustawienia: nagłówek równo z etykietami, nie z krawędzią karty.
- Test: jedna pionowa linia po lewej krawędzi ikon. Nic nie powinno za nią wystawać.

## Drobiazgi w CSS
Z posta @charles.unemployed. Zastrzeżenia są dopisane.

- **Obramowania z przezroczystością**: `rgb(0 0 0 / .12)`, a na ciemnym `rgb(255 255 255 / .12)`. Pasują do każdego tła.
- **Palety w OKLCH**: równa wartość L wygląda równie jasno, czego HSL nie daje.
- **Gradienty** `linear-gradient(90deg in oklch, …)` nie szarzeją w środku. Przy odległych barwach przechodzą jednak przez dodatkowe kolory; wtedy użyj `in oklab`.
- **Ikony**: grubość linii dopasuj do grubości tekstu obok.
- **Karuzela**: miękkie krawędzie przez `mask: linear-gradient(90deg, transparent, black 15% 85%, transparent)`.
- **Tryb ciemny**: głębię pokazuj jaśniejszą powierzchnią, bo cienia prawie nie widać.
- **Sekcja na cały ekran**: nie `100vh`, bo na telefonie wychodzi poza widok. Autor podaje `100dvh`, ale ta wartość zmienia się przy przewijaniu i układ może skakać. Dla hero bezpieczniejsze jest `min-height: 100svh`.
- **Zdjęcie produktu na białym tle**: `mix-blend-mode: multiply` ukrywa biel, ale tylko na jasnym tle. Na ciemnym potrzebny jest plik z przezroczystością.

## Już opisane w SKILL.md
Zbędne plakietki (1), kursywa w nagłówku (3), pokazanie produktu (6), grupowanie odstępem (8), konkretne nagłówki (9, przykład: „Curiosity, meet clarity.” na „Cited answers from papers.”), usunięcie ozdób (13).
