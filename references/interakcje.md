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
