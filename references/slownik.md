# Słownik: od „coś tu nie gra” do nazwy i poprawki

Z rolki @charles.unemployed „20 Design Words You Should Know” (numery w nawiasach) i jej opisu. Kolumna „Poprawka” i zastrzeżenia są dopisane.

Użyj, gdy ktoś opisuje problem potocznie („zrób, żeby to siadło”, „jakoś skacze”). Znajdź objaw, nazwij go i popraw tylko to. W odpowiedzi najpierw napisz po ludzku, co było nie tak, a termin podaj w nawiasie.

## Tekst
| Objaw | Pojęcie | Poprawka |
|---|---|---|
| Dziura między dwiema literami, np. „To”, „AV” | Kerning (1) | Zostaw `font-kerning: normal`. Ręcznie poprawiaj tylko logo i bardzo duży napis |
| Wersaliki zbite, duży nagłówek rozlazły | Tracking (5), `letter-spacing` | Wersaliki ok. `.04em`, duży nagłówek ok. `-.02em`. Zwykłego tekstu nie rozstrzeliwuj |
| Dwa kroje w tym samym rozmiarze wyglądają na różne | Wysokość x (7) | Dopasuj rozmiar okiem albo `font-size-adjust` |
| Akapit zbity lub rozjechany | Interlinia, leading (9) | Tekst `1.5`, duży nagłówek `1.05–1.2`. Sprawdź, czy ogonki i kreski (ą, Ś) się nie stykają |
| Tekst ciągnie się przez cały ekran | Długość wiersza (15) | Ok. 65 znaków: `max-width: 55ch` (`ch` to szerokość zera, więc `65ch` daje wyraźnie więcej niż 65 znaków) |
| Jedno słowo samo w ostatniej linii | Wdowa, widow (12) | Nagłówek `text-wrap: balance`, akapit `text-wrap: pretty`. Po polsku także `&nbsp;` po „w”, „z”, „i”, „o” |
| Liczby skaczą, kolumna się nie równa | Cyfry tabelaryczne (3) | Patrz `szlif.md` |

## Układ i kolor
| Objaw | Pojęcie | Poprawka |
|---|---|---|
| Wyśrodkowane, a wygląda na krzywe | Środek optyczny (2) | Patrz `szlif.md` |
| Strona skacze przy wczytywaniu, klikam nie to | Przesunięcie układu, layout shift (4) | Zarezerwuj miejsce: `width` i `height` na obrazach, stała wysokość dla reklam i osadzeń |
| Przycisk wchodzi pod pasek iPhone'a | Bezpieczny obszar (13) | `padding-bottom: max(16px, env(safe-area-inset-bottom))` i `viewport-fit=cover` w znaczniku viewport |
| Kolory „tej samej jasności” wyglądają różnie | OKLCH (11) | Patrz `szlif.md` |

## Obsługa
| Objaw | Pojęcie | Poprawka |
|---|---|---|
| Trudno trafić palcem w ikonę | Pole dotyku (8) | Klikalny obszar ok. 44×44 px, choćby ikona miała 16 px. Minimum WCAG 2.2 AA to 24×24 px |
| Nie widać, że to można kliknąć | Afordancja (16) | Przycisk wygląda jak przycisk, link jak link. Sam kursor nie wystarczy, bo na telefonie go nie ma |
| Po kliknięciu trzeba czekać na serwer | Optymistyczna aktualizacja (6) | Pokaż wynik od razu, a przy błędzie cofnij i powiedz o tym. Nie dla płatności, usuwania i innych nieodwracalnych akcji |
| Długa lista do przewijania | Pole z podpowiedziami, combobox (17) | Pole, które filtruje listę. Użyj gotowego, dostępnego komponentu: strzałki, Enter, Escape, czytnik ekranu |
| Za dużo opcji naraz | Stopniowe odsłanianie (19) | Najczęstsze na wierzchu, reszta pod „Więcej opcji”. Nie chowaj ceny, ostrzeżeń ani rezygnacji |
| Pusty ekran podczas ładowania | Szkielet, skeleton screen (opis) | Zarys w układzie docelowej treści, patrz `szlif.md` |
| Pusty ekran, bo nic tu jeszcze nie ma | Stan pusty (opis) | Jedno zdanie, co tu będzie, i przycisk do pierwszego kroku |

## Ruch
| Objaw | Pojęcie | Poprawka |
|---|---|---|
| Menu pojawia się znikąd | Animacja z miejsca kliknięcia (10) | Patrz `ruch.md` |
| Wszystko wpada naraz | Kolejne wejścia, stagger (14) | Co 30 ms, patrz `ruch.md`. Nie na każdej sekcji strony |
| Szybkie klikanie zacina animację | Animacja z możliwością przerwania (18) | Nowy ruch rusza z bieżącej pozycji. `transition` robi to samo z siebie, `@keyframes` nie |
| Karta znika, a szczegóły pojawiają się osobno | Wspólny element, shared element transition (20) | Patrz `ruch.md` |
