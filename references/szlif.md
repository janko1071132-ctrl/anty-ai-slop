# Szlif: lista kontrolna wykończenia

Z rolki @charles.unemployed „20 Tips to Unslop AI Designs”. Numery w nawiasach pochodzą z rolki. Przykłady są z filmu, a wartości w CSS i progi kontrastu dopisane. Przejdź tę listę na końcu, gdy tiki są już usunięte.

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
- **Animuj to, co daje informację (20).** „Add to cart” zmienia się w „Added” po kliknięciu. Taki ruch potwierdza akcję, w odróżnieniu od sekcji wjeżdżających przy przewijaniu. Uwzględnij `prefers-reduced-motion`.

## Ruch
Z rolki @ugoki.ai. Stała prędkość wygląda jak robot: ruch rusza i zatrzymuje się nagle. Krzywe CSS są dopisane.

| Kiedy | Krzywa | Wrażenie | CSS |
|---|---|---|---|
| Element wchodzi | ease out | szybki start, łagodne hamowanie | `cubic-bezier(.16, 1, .3, 1)` |
| Element wychodzi | ease in | powolny start, potem przyspiesza | `cubic-bezier(.7, 0, .84, 0)` |
| Kontrolki (przycisk, przełącznik) | sprężyna | lekko przekracza cel i wraca | `cubic-bezier(.34, 1.4, .64, 1)` |

Autor mówi „nic liniowego”. Wyjątek: ruch ciągły, czyli kręcący się wskaźnik ładowania i pasek postępu, zostaje `linear`.

Gotowe polecenie z rolki: „Entrances: ease out. Exits: ease in. Interface: spring, slight overshoot. Nothing linear.”

Krzywa poprawia animację, która ma powód. Nie jest powodem, żeby dodać nową (tik 19).

## Już opisane w SKILL.md
Zbędne plakietki (1), kursywa w nagłówku (3), pokazanie produktu (6), grupowanie odstępem (8), konkretne nagłówki (9, przykład: „Curiosity, meet clarity.” na „Cited answers from papers.”), usunięcie ozdób (13).
