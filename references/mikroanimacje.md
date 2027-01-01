# Mikroanimacje: katalog i wybór

Źródła: @anside_design „The ABC of UI” i @ductuyendesign „UI in Motion” (te same 42 mikrointerakcje) oraz druga plansza z napisem „DucTuyen Design” (56 animacji, głównie ładowania). Rolki pokazują tylko efekty, bez kodu i wyjaśnień. Kolumny „Kiedy”, „Jak” oraz kod są dopisane.

To katalog do wybierania, a nie lista do odhaczenia. **Na jednym ekranie 1–3 takie detale**, każdy jako odpowiedź na działanie użytkownika albo na prawdziwą zmianę stanu. Krzywe i czasy bierz z `ruch.md`. Nie kopiuj wyglądu plansz: gradient w literach, słowo kursywą, fiolet, numerki i osobna karta na wszystko to tiki z `SKILL.md`.

## Cztery najbardziej przydatne

**Przycisk sam potwierdza.** „Wyślij” zmienia się w „Wysłano”, a „Kopiuj link” w „Skopiowano”, w tym samym miejscu i bez osobnego powiadomienia.
- Najpierw „Wysyłam”, z blokadą drugiego kliknięcia. „Wysłano” dopiero po odpowiedzi serwera. Po błędzie „Spróbuj ponownie”, a wpisana treść zostaje.
- „Skopiowano” wraca do „Kopiuj link” po ok. 2 s.
- Szerokość się nie zmienia, bo wszystkie napisy leżą w jednym polu siatki. Zmianę ogłoś też w `role="status"`.

```css
.btn { display: inline-grid; }
.btn > span { grid-area: 1 / 1; visibility: hidden; opacity: 0; transition: opacity .2s, visibility .2s; }
.btn[data-stan="gotowe"] > .gotowe, .btn[data-stan="start"] > .start { visibility: visible; opacity: 1; }
```

**Liczba się przewija.** Przy zmianie ilości stara wartość wyjeżdża, a nowa wjeżdża: rosnąca od dołu, malejąca od góry. Cyfry tabelaryczne. Nie używaj tego przy liczbie, która zmienia się co chwilę.

```js
// box: display: inline-grid; overflow: clip; w środku jeden <span> z grid-area: 1 / 1
function przewin(box, n) {
  const stara = box.lastElementChild, d = Math.sign(n - stara.textContent);
  if (!d) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { stara.textContent = n; return; }
  const nowa = stara.cloneNode(), o = { duration: 200, easing: 'cubic-bezier(.65, 0, .35, 1)' };
  nowa.textContent = n;
  box.append(nowa);
  stara.ariaHidden = 'true';
  nowa.animate([{ translate: `0 ${d * 100}%`, opacity: 0 }, {}], o);
  stara.animate([{}, { translate: `0 ${d * -100}%`, opacity: 0 }], o).onfinish = () => stara.remove();
}
```

**Siatka zamienia się w listę.** Te same kafelki jadą na nowe miejsca, więc widać, co gdzie trafiło. Każdy dostaje własną nazwę `view-transition-name: k1`, a zmianę układu robisz w `document.startViewTransition(() => …)`. Bez tej funkcji w przeglądarce zmień układ od razu. Zapamiętaj wybór użytkownika.

**Usuwanie przesunięciem.** Spod wiersza wysuwa się czerwone pole z koszem i słowem „Usuń”. Po usunięciu „Cofnij” przez kilka sekund. Gest jest niewidoczny i niedostępny z klawiatury, więc obok musi być zwykły przycisk albo pozycja w menu.

## Cały katalog

| Animacja | Kiedy | Jak |
|---|---|---|
| Przełącznik | Ustawienie działa od razu | Gałka z `ruch.md`; jeśli trzeba kliknąć „Zapisz”, daj pole wyboru |
| Polubienie | Rzadki, miły moment | Jedno powiększenie; iskierki tylko przy żartobliwej marce |
| Pole wyboru | Zgoda, wybór kilku rzeczy | Znak rysuje się w ok. 150 ms; klikalny jest też napis |
| Wybór jednej opcji | 2–5 opcji | Kropka rośnie w miejscu, nie wędruje między wierszami |
| Pobieranie | Plik zapisuje się dłużej niż chwilę | Pierścień z prawdziwym postępem, potem znak wyboru |
| Wysyłanie pliku | Jak wyżej | Pasek, nazwa pliku i „Anuluj” |
| Otwarcie folderu | Program z plikami | Zawartość wysuwa się z folderu, który kliknięto |
| Podgląd dokumentu | Lista plików | Miniatura prawdziwej strony, nie rysunek |
| Menu i krzyżyk | Menu na telefonie | Kreski obracają się w X; zmień też `aria-expanded` |
| Rozwijana wyszukiwarka | Szukanie jest dodatkiem | Kursor od razu w polu; gdy szukanie jest główne, pole zawsze otwarte |
| Dzwonek | Przyszło coś nowego | Jedno zakołysanie, nie pętla; liczba nieprzeczytanych prawdziwa |
| Ocena gwiazdkami | Użytkownik wystawia ocenę | Gwiazdki wypełniają się do wybranej; działają strzałki klawiatury |
| Suwak | Wartość przybliżona | Liczba nad gałką podczas ruchu; do dokładnej kwoty dodaj pole |
| Zakładki z wykresem | Dzień, tydzień, rok | Słupki zmieniają wysokość, nie znikają; oś też się aktualizuje |
| Fala po dotknięciu | Android i Material | Start w miejscu dotyku; gdzie indziej wystarczy wciśnięcie z `ruch.md` |
| Rozwijana sekcja | Pytania, szczegóły | `<details>`; strzałka obraca się razem z otwarciem |
| Okno | Decyzja wymaga przerwania | `<dialog>`, start od 0.95, tło przyciemnione |
| Powiadomienie | Skutek działania poza ekranem | Zasady w `interakcje.md` |
| Stos awatarów | Kto jest w projekcie | „+5” to prawdziwa liczba; po kliknięciu lista nazwisk |
| Bateria | Stan urządzenia | Liczba obok koloru, sam kolor nie wystarczy |
| Korektor dźwięku | Coś właśnie gra | Zatrzymuje się razem z dźwiękiem |
| Odtwarzaj i pauza | Dźwięk, film | Ikony płynnie przechodzą jedna w drugą; `aria-label` też się zmienia |
| Pierścień postępu | Cel, limit, ukończenie | Liczba w środku, zmierzona |
| Obrót karty | Karta ma dwie strony, np. płatnicza | Nie chowaj na odwrocie treści, której użytkownik szuka |
| Sortowanie przeciąganiem | Kolejność ustala użytkownik | Uchwyt, uniesiony wiersz i puste miejsce; do tego przyciski „wyżej” i „niżej” |
| „Pisze…” | Druga strona naprawdę pisze | Nie udawaj pisania przy gotowej odpowiedzi |
| Etykieta odjeżdżająca z pola | Lepiej wcale | Napis nad polem, patrz `interakcje.md` |
| Karuzela | Kilka zdjęć jednej rzeczy | Przesuwa użytkownik, nie zegar; kropki i strzałki klikalne |
| Łączenie | Szukanie sieci lub urządzenia | Po kilku sekundach napisz, co się dzieje, i daj „Anuluj” |
| Kłódka | Coś zostało odblokowane | Kolor razem ze zmianą kształtu i słowem |
| Kosz | Usunięcie | Pokrywa otwiera się raz, przy usuwaniu, nie przy najechaniu |
| Dzień i noc | Przełącznik motywu | Animuj sam przełącznik; strona zmienia się od razu, patrz `ruch.md` |
| Wykres słupkowy | Pierwsze pokazanie danych | Słupki rosną od zera raz; liczby czytelne od początku |

Pozostałe z planszy: przycisk wysyłania, kopiowanie, liczba, siatka i usuwanie są opisane wyżej, a kółko, kropki, pasek i szkielet niżej.

## Ładowanie
Druga plansza pokazuje dziesiątki kółek, kropek i pulsów. Wzór jest drugorzędny. Najpierw wybierz rodzaj według tego, co wiesz o czekaniu (progi czasu są orientacyjne):

| Sytuacja | Pokaż |
|---|---|
| Krócej niż ok. 1 s | Nic albo stan na przycisku. Wskaźnik włącz z opóźnieniem ok. 300 ms, inaczej mignie |
| Znasz układ treści | Szkielet w kształcie tej treści |
| Znasz postęp | Pasek albo pierścień z prawdziwą wartością, nigdy z udawaną |
| Nie znasz postępu | Jedno kółko lub trzy kropki |
| Dłużej niż ok. 10 s | Napisz, co się dzieje, i pozwól wyjść lub anulować |

- **Jeden wzór w całym produkcie**, w kolorze tekstu albo akcentu. W wersji ciemnej z filmu wszystko jest białe i od razu spokojniejsze niż kolorowa.
- **Ikona pasuje do czynności**: ciężarówka przy dostawie, klepsydra przy czekaniu. Porusza się, dopóki trwa ta czynność. Dekoracyjna ikona w ciągłym ruchu odciąga wzrok od treści.
- Skaczące piłki, kukułki i wahadła tylko przy żartobliwej marce.
- Pulsująca kropka to tik 10: tylko gdy coś jest na żywo.
- Ikony z gotowego zestawu. Nie rysuj własnych, patrz zakaz w `SKILL.md`.
- Przy `prefers-reduced-motion` zostaw napis „Wczytuję”. Dla czytnika ekranu `role="status"`.
- Ukośne przejście jasny/ciemny z filmu to efekt na rolkę. W produkcie motyw zmienia się od razu.
