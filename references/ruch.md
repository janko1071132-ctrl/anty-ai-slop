# Ruch

Źródła: @charles.unemployed „20 Ways to Make Beautiful AI Animations” (numery w nawiasach) i jego lista zasad dla agenta (punkty z literą „a”), @theglidestudio (powrót), @ugoki.ai (krzywe) i @shiv.remastered (osobna krzywa dla każdej części). Krzywe CSS, przykłady kodu i dostępność są dopisane.

Zanim zaczniesz: animacja musi coś tłumaczyć albo potwierdzać. Te zasady poprawiają ruch, który ma powód. Nie są powodem, żeby dodać nowy (tik 19).

## Krzywe
Dobierz krzywą do każdej części osobno. Jedna na całą stronę, zwykle `linear`, sprawia, że wszystko rusza się sztywno.

| Kiedy | Krzywa | CSS |
|---|---|---|
| Element wchodzi (1) | ease out: szybki start, łagodne hamowanie | `cubic-bezier(.16, 1, .3, 1)` |
| Element wychodzi | ease in: powolny start, potem przyspiesza | `cubic-bezier(.7, 0, .84, 0)` |
| Element zmienia miejsce (9) albo rozmiar, np. pasek nawigacji malejący przy przewijaniu | ease in-out | `cubic-bezier(.65, 0, .35, 1)` |
| Ruch ciągły (wskaźnik ładowania, pasek postępu) | jedyne miejsce na `linear` | `linear` |

**Sprężyna czy nie?** Autorzy się różnią: @ugoki.ai daje kontrolkom lekką sprężynę, @charles.unemployed pisze „no bounce on everyday UI” (13). Domyślnie bez odbicia: menu, panele, okna, karty, wszystko, co użytkownik widzi wiele razy dziennie. Lekka sprężyna `cubic-bezier(.34, 1.4, .64, 1)` tylko przy rzadkim, ważnym momencie albo gdy marka jest żartobliwa.

## Czas
- Menu i listy rozwijane: 150–250 ms (2). 600 ms to za długo.
- Wyjście krótsze od wejścia o około 20% (15), np. 250 ms wejście i 200 ms wyjście.
- Dłuższa droga potrzebuje więcej czasu. „Wróć na górę” przez całą stronę w 300 ms wygląda jak przeskok.
- Wiersze listy wchodzą co 30 ms (3), nie co 200 ms. Przy długiej liście opóźniaj tylko kilka pierwszych.
- Drobny element dogania większy (6): plakietka z liczbą dojeżdża 50 ms po karcie.

## Skąd i dokąd
- Dymki i menu startują od `scale(0.95)` z przezroczystością, nigdy od `scale(0)` (10).
- Wyrastają z przycisku, który je otworzył (11): `transform-origin: top right`, gdy przycisk jest nad prawym rogiem. Znikają w jego stronę (12).
- Przedmiot przenoszony z miejsca na miejsce leci lekkim łukiem (7), w filmie 32 px, a nie po linijce.
- Karta, która się otwiera, to ten sam obiekt, który rośnie (20). W Motion dla Reacta: ten sam `layoutId`. Bez biblioteki: View Transitions API.
- Powrót idzie tą samą drogą: strona zwija się do karty, z której wyszła. Zachowaj miejsce przewinięcia i fokus na tej karcie.
- Kroki formularza wsuwają się z tej strony, w którą idzie użytkownik: „Dalej” z prawej, „Wstecz” z lewej (a).

## Reakcja na użytkownika
- Wciśnięty przycisk: `scale(0.97)`, 150 ms (4).
- Potwierdzenie sukcesu: napis i jedno krótkie pulsowanie (8). Jedno, nie w pętli.
- Przeciągany element idzie dokładnie za palcem lub kursorem (14). Żadnego `transition`, dopóki użytkownik trzyma.
- Za granicą zakresu rosnący opór zamiast twardego zatrzymania (19).
- Po puszczeniu element zachowuje prędkość palca (a): w Motion `animate(y, 0, { type: "spring", duration: 0.5, bounce: 0, velocity })` zamiast stałego czasu.
- Złe hasło: pole drgnie raz, `translateX` 0, -10, 10, -6, 6, -3, 0 px w 360 ms (a). Zawsze razem z komunikatem tekstowym.
- Dymki z podpowiedzią: opóźnienie tylko przy pierwszym. Gdy jeden jest otwarty, następne pokazuj od razu (a).
- Gałka przełącznika rozciąga się w ruchu o około 12% i zwęża w drugiej osi, żeby zachować pole (5): `scale(1.12, .89)`.

## Zmiana stanu
- Stary i nowy stan nachodzą na siebie (16). Bez pustej chwili pomiędzy.
- Ikony zamieniaj płynnie: skala, przezroczystość i lekkie rozmycie naraz (18).
- Zmiana motywu jasny/ciemny bez animacji (a): na czas przełączenia `.theme-switching * { transition: none !important }`. Inaczej każdy element zmienia kolor w innym tempie.
- Zakładki: treść odsłaniaj przycięciem (`clip-path`), a kolor napisu maską podążającą za tłem (17), zamiast przenikania.

## Dostępność i wydajność
- `prefers-reduced-motion: reduce`: usuń przesunięcia, skalowanie, pulsowanie i płynne przewijanie. Zostaw natychmiastową zmianę albo krótkie przenikanie.
- Animuj `transform` i `opacity`. Rozmycie i `clip-path` tylko na małych elementach. Nie animuj `width`, `height`, `top` ani `left`. Wyjątek: mała rozwijana sekcja, `:root { interpolate-size: allow-keywords }` i `transition: height` do `auto` (a). Przeglądarka bez tej funkcji otworzy ją od razu.
- Treść i przyciski działają od razu, bez czekania na koniec animacji.

## Gotowe polecenie
„Entrances: ease-out, 150–250 ms. Exits: 20% shorter, ease-in, toward the trigger. Moves: ease-in-out. Popovers start at scale 0.95 from the trigger. Press: scale 0.97. No bounce on everyday UI. Nothing linear except continuous progress. Respect prefers-reduced-motion.”
