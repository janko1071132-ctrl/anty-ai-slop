# Przeróbka strony głównej w 18 krokach

Z rolki @murphmaxxing „How to sell websites worth $30K with AI”. Autor zamienia fioletowy szablon biura podróży („Discover Your Next Unforgettable Adventure”, plakietka AI, trzy karty z emoji) w stronę organizatora trekkingów Fieldline. Kwota z tytułu to hasło z rolki, nie obietnica.

Kroki są pogrupowane; w nawiasie numer z rolki. Przykłady pokazują zasadę. Nie kopiuj gór, złota i układu do każdego projektu, bo powstanie nowy szablon.

**Obraz i kolor**
- **Jedno prawdziwe zdjęcie** (1) na całą szerokość, pokazujące to, co firma sprzedaje. Najlepiej zdjęcie klienta; jeśli go nie ma, poproś albo zostaw oznaczone miejsce. Nigdy rysunek ani obraz z AI, chyba że użytkownik o to prosi (`SKILL.md`, sekcja „Obrazy”).
- **Usuń gradient** (2) i **poświatę** (15).
- **Tekst za obiektem** (3): wielka nazwa częściowo zasłonięta przez szczyty. Trzy warstwy: zdjęcie, tekst, wycięty pierwszy plan (PNG/WebP z przezroczystością albo `mask-image`). Nazwa musi pozostać czytelna, a wycięta warstwa ma `alt=""`.
- **Akcent ze zdjęcia** (4): kolor przycisku pobrany z obrazu (tu złoto zachodu słońca). Sprawdź kontrast, minimum 4,5:1.
- **Szkło tylko raz** (11): półprzezroczysty panel w jednym miejscu, tam gdzie tekst leży na zdjęciu.

**Tekst**
- **Usuń gradient z liter** (5) i **plakietkę AI** (6).
- **Powiedz, co sprzedajesz** (7): zamiast „Discover Your Next Unforgettable Adventure” jest „Six days on foot, one guide, and nobody else past the first ridge.” Czas, forma, obietnica.
- **Popraw sierotę** (8): jedno słowo w ostatniej linii nagłówka. `text-wrap: balance`, a w polskim także twarda spacja po „i”, „w”, „z”, „o”, „a”, „u”.
- **Nazwij przycisk po tym, co się stanie** (13): „See summer dates” zamiast „Start Your Journey”.
- **Jeden przycisk** (14): druga akcja najwyżej jako zwykły link.
- **Logo to słowo** (16): nazwa dobrym krojem zamiast emoji lub ikonki w gradiencie. Znak rysuj tylko na prośbę użytkownika: zrób wtedy szkice i trzy wersje wektorowe, a potem sprawdź każdą w 16 px i w jednym kolorze (@tunestechtips; 16 px dopisane).

**Dowody i detale**
- **Usuń karty z emoji** (9), a w ich miejsce daj **prawdziwe liczby** (10): jedna karta konkretnej oferty (trasa, dystans, przewyższenie, noclegi, cena od).
- **Pokaż wolne miejsca** (12), np. „8 spots left”. Tylko z prawdziwych, aktualnych danych. Zmyślona dostępność wprowadza klientów w błąd i w UE może być nieuczciwą praktyką rynkową. Bez danych pomiń ten krok.
- **Detale w rogach** (17): drobne napisy przy krawędziach, np. współrzędne albo sezon. Muszą coś znaczyć i być czytelne; najwyżej dwa.
- **Niech strona się przewija** (18): pierwszy ekran ma zapowiadać ciąg dalszy, a reszta strony trzymać ten sam poziom. To nie zachęta do animowania każdej sekcji (tik 19).

Liczby, opinie i dostępność bierz od użytkownika. Czego brakuje, oznacz jako `[dystans]`, `[cena]` i wypisz w odpowiedzi.
