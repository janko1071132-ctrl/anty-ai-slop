# Interakcje i detale, które wyglądają na zaprojektowane

Techniki z rolki @charles.unemployed (pokazane na polu hasła), z przełożeniem na inne ekrany. Po usunięciu slopu ekran bywa czysty, ale nijaki. Charakter bierz stąd, a nie z gradientów. Wybierz 1–3, które rozwiązują problem na tym ekranie; wszystkie naraz to znowu nagromadzenie.

| Technika | Na polu hasła | Gdzie indziej |
|---|---|---|
| **Nagradzaj wcześnie, karz późno** | Postęp widać od pierwszego znaku, błąd dopiero po skończeniu pola | Formularze: błąd po `blur` albo wysłaniu, a po poprawce znika od razu, w trakcie pisania |
| **Walidacja w miejscu** | Popularne hasło typu `Password1!` wyłapane od razu | Zajęta nazwa, zły NIP: komunikat przy polu, z podpowiedzią naprawy |
| **Porcjowanie** | Proponowane hasło w krótkich grupach | Numery kont, telefony, kody, długie identyfikatory |
| **Domknięcie** | Obrys zamyka się w pełny kształt, gdy hasło jest silne | Postęp profilu, ukończone kroki, limity |
| **Ciągłość** | Font o stałej szerokości, więc kropka zmienia się w literę w tym samym miejscu | Rozwijanie wiersza w szczegóły, zmiana liczby bez skoku układu (`tabular-nums`) |
| **Nadmiarowość** | Dźwięk odpowiada temu, co widać | Stan pokazany kolorem ORAZ tekstem lub ikoną, nigdy samym kolorem |
| **Materiał z powodem** | Matowe szkło na polu hasła, bo coś zasłania | Tekstura, rozmycie i cień tylko wtedy, gdy coś znaczą |
| **Antropomorfizacja** | Postać odwraca wzrok, gdy pokazujesz hasło | Jeden żartobliwy moment, jeśli pasuje do marki; nie w błędach płatności |

Dwie techniki kłócą się na pierwszy rzut oka: walidacja w miejscu i „karz późno”. Rozróżnienie: informację, która pomaga, pokazuj w trakcie pisania. Zarzut („za krótkie”, „zły format”) pokazuj, gdy użytkownik skończył.

Dostępność: ruch wyłącz przy `prefers-reduced-motion`, dźwięk domyślnie wyłączony, komunikaty błędów powiązane z polem przez `aria-describedby`. Domknięty obrys zamiast etykiety „słabe/silne” wymaga ukrytego tekstu dla czytników ekranu.

## Ekran z kodem SMS
Z rolki @charles.unemployed „Day 2 of Removing AI Slop”. Uwagi techniczne są dopisane.

- Usuń fioletowy gradient, emoji i zbędne zdania. Zostają „Wpisz kod” i numer, na który poszedł.
- Cyfry w dwóch grupach po trzy. Po ostatniej kod wysyła się sam, bez przycisku.
- Każdy stan ma wygląd i słowo: „Sprawdzam”, „Zły kod”, „Potwierdzono”.
- Zostaw „Wyślij ponownie”. W ostatniej wersji z filmu tego brakuje, a bez tego użytkownik bez SMS-a utknie.
- Jedno prawdziwe pole z `autocomplete="one-time-code"` i `inputmode="numeric"`, żeby telefon podpowiedział kod i dało się go wkleić w całości.
- Opalizujące tło z filmu traktuj jak tik 11: tylko gdy pasuje do marki.

## Formularze i kolejne kroki
Z rolki @theecommguy „10 Design tips for better UI/UX” (jego numery). Uwagi techniczne są dopisane.

- **Główny przycisk zawsze w tym samym miejscu (1)** w każdym kroku.
- **Etykieta nad polem (2).** Podpowiedź w środku znika po wpisaniu pierwszej litery. `<label for>` łączy etykietę z polem.
- **Błąd mówi, jak go naprawić (3)**: „Wpisz pełny adres, np. ania@example.com” zamiast „Nieprawidłowe dane”.
- **Powrót do listy w to samo miejsce (4).** Przeglądarka robi to sama. Psuje to dopiero lista doładowywana skryptem, więc wtedy zapamiętaj pozycję.
- **Postęp w kilku krokach (5)**: „Krok 2 z 3” i pasek.
- **Wybrana opcja widoczna od razu (6)**: grubszy obrys i znak wyboru, nie sam odcień tła.
- **Usuwanie z dala od zapisywania (7)**: „Usuń” po lewej, bez tła, „Zapisz” po prawej.
- **Nieaktywny przycisk z wyjaśnieniem (9)**: „Zaakceptuj regulamin, aby przejść dalej”. Często lepiej zostawić go aktywnym i po kliknięciu wskazać, czego brakuje.

## Wyszukiwarka: 11 prób, zanim oddasz
Z rolki @arshan.adili „How users break your app's SEARCH”. Kolumna z oczekiwanym wynikiem jest dopisana.

| Wpisz lub zrób | Co powinno się stać |
|---|---|
| Literówkę | Wyniki dla najbliższego słowa albo „Czy chodziło o…” |
| Emoji | „Brak wyników”, nigdy błąd 500 |
| Nic i Enter | Podpowiedzi albo pierwsza strona wyników, nie cała baza naraz |
| Cały wklejony akapit | Limit długości z komunikatem, nie błąd 414 |
| Nazwę w innym języku lub alfabecie | Ten sam wynik, jeśli produkt działa w tych językach |
| Spację na końcu | To samo co bez spacji |
| Słowo bez znaków („lodz”, „cafe”) | Łódź i Café są w wynikach |
| Coś, czego nie ma | Komunikat, podpowiedź i droga powrotu, nie pusty ekran |
| Szukanie, zanim strona się wczyta | Wyniki pojawiają się po wczytaniu, bez zawieszonego „0” |
| Kliknięcie wyniku w trakcie pisania | Lista nie przeskakuje pod palcem |
| Wstecz | Zapytanie i filtry zostają, najprościej w adresie strony |
