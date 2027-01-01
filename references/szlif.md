# Szlif: lista kontrolna wykończenia

Z rolki @charles.unemployed „20 Tips to Unslop AI Designs”. Numery w nawiasach pochodzą z rolki. Przykłady są z filmu, a wartości w CSS i progi kontrastu dopisane. Sekcje „Domyślne ustawienia”, „Wyrównanie menu” i „Drobiazgi w CSS” pochodzą z innych rolek, podanych przy nich. Przejdź tę listę na końcu, gdy tiki są już usunięte.

Autor radzi zacząć od trzech najłatwiejszych: cyfry tabelaryczne (18), stany ładowania (19), jeden kolor akcentu (11).

## Hierarchia
- **Powiększ główną funkcję (7).** Trzy równe karty zamień na jedną dużą i dwie mniejsze obok. Najpierw zdecyduj, która jest najważniejsza.
- **Wyróżnij jeden przycisk (10).** W cenniku dwa pełne przyciski „Start 14-day trial” walczyły o uwagę. Pełny zostaje przy polecanym planie, drugi dostaje sam obrys.
- **Dodaj kolor akcentu (11).** Czarny „Save changes” dostał kolor marki, a „Cancel” został szary. Jeden akcent, tylko na głównej akcji.
- **Odstęp mówi, co do czego należy** (rolka @metic.studio_official; wnioski dopisane). Autor zmierzył na apple.com/mac: 144 px nad sekcją (112 na telefonie), 48 px pod nagłówkiem, 20 px między kartami, treść do 1260 px. Weź z tego proporcję, nie liczby: nad nagłówkiem wyraźnie więcej niż pod nim (tu 3 razy), a między kartami najmniej. Wtedy widać, że nagłówek należy do tego, co pod nim. Użyj tych samych trzech wartości w każdej sekcji i sprawdź, czy dolny odstęp jednej sekcji nie dodaje się do górnego następnej. Dotyczy stron. W panelach i narzędziach takie odstępy tylko wydłużą przewijanie.
- **Usuń zbędne etykiety (2).** Napis „FAQ” nad nagłówkiem „Questions, answered.” mówi to samo drugi raz.

## Spójność
- **Trzymaj się systemu (5).** W pasku narzędzi obok siebie stały trzy różne style przycisków. Ten sam rodzaj kontrolki ma tę samą wysokość, promień i kolory.
- **Jeden zestaw ikon (12).** Kolorowe emoji zamień na ikony z jednej rodziny: ta sama grubość linii, rozmiar i kolor.
- **Krój mono tylko tam, gdzie coś znaczy (4).** Kod, komendy, identyfikatory. Nie jako ozdoba słowa „terminal” w nagłówku.

## Detale
- **Promień wewnętrzny = zewnętrzny − odstęp (14).** Karta 24 px z odstępem 8 px ma w środku element o promieniu 16 px. Gdy wynik jest zerowy lub ujemny, daj 0 albo mały promień z systemu.
- **Popraw kontrast tekstu (15).** Minimum WCAG AA: 4,5:1 dla zwykłego tekstu, 3:1 dla dużego (od 24 px albo od 18,66 px pogrubionego). Najczęściej zawodzi jasnoszary tekst pomocniczy.
- **Czerń z odcieniem zamiast `#000`** (rolka @metic.studio_official, kontrast policzony osobno). Autor sprawdził 425 nagłówków na apple.com: czysto czarny był jeden, a około trzy czwarte miało `#1D1D1F`. Czysta czerń na jasnym tle wygląda jak dziura, dlatego tekst i ciemne przyciski dostają bardzo ciemny kolor z lekkim odcieniem marki, np. `#231516` przy czerwonej. Wartości Apple traktuj jako wzór proporcji, a nie gotową paletę: szary tekst `#6E6E73` na tle `#F5F5F7` ma 4,66:1, więc jaśniejszego już nie bierz. `#000` jest w porządku jako tło pod wideo, w trybie ciemnym i wtedy, gdy to kolor marki.
- **Wszystkie szarości z tym samym odcieniem** (rolka o szarościach Apple, podpisu autora nie było widać; przeliczenie dopisane). Cztery główne szarości na apple.com mają odrobinę niebieskiego: jasna i ciemna o 2 stopnie na 255, środkowe o 5. Gołym okiem wyglądają na szare, ale pasują do siebie. Apple ma niebieski, Ty weź odcień swojej marki:
  `:root { --h: 20; --tlo: oklch(.97 .003 var(--h)); --linia: oklch(.87 .006 var(--h)); --drugi: oklch(.52 .008 var(--h)); --tekst: oklch(.22 .004 var(--h)) }`
  Najwięcej koloru w środku skali, najmniej na końcach. To dolna granica: wyraźniejszy odcień też jest dobry, byle w każdej szarości ten sam. Jasne tło z żółtym lub pomarańczowym odcieniem trzymaj przy 0,003, bo mocniejsze robi się kremowe (tik 4). `#86868B` na bieli ma tylko 3,62:1, więc nie nadaje się na mały tekst.
- **Łam nagłówki świadomie (16).** Jedno słowo w ostatniej linii wygląda na przypadek. `text-wrap: balance` na nagłówkach, potem sprawdź na telefonie.
- **Wyrównuj okiem, nie pikselami (17).** Trójkąt „play” wyśrodkowany matematycznie wygląda na przesunięty w lewo, więc przesuń go o 1/6 szerokości w prawo: `translate: calc(100% / 6)` (wzór @ariakitjs). `viewBox` ikony musi być przycięty do samego trójkąta. Tak samo ikona ciężka u dołu, np. pobieranie: podnieś ją, w filmie @charles.unemployed o 2 px (góra 10, dół 14 zamiast 12 i 12).
- **Duży tekst obok małego: równo górą** (uwaga użytkownika do osi czasu). Gdy rok, liczba albo nagłówek stoi obok opisu, góra cyfr ma być na równi z górą wielkich liter w pierwszej linijce opisu. Samo `align-items: start` równa pola, nie litery, i duży tekst wychodzi za wysoko lub za nisko. Daj obu elementom `text-box: trim-start cap alphabetic` i zostaw `align-items: start`. W teście w Chromium wyszło równo z dokładnością do 1 px. Starsze przeglądarki tego nie znają, więc jeśli muszą działać, zamiast tego przesuń duży tekst o zmierzoną różnicę (`margin-top`). Nie łącz obu sposobów. Sprawdź na powiększonym zrzucie. Gdy na telefonie duży tekst stoi nad opisem, zdejmij `margin-top`.
- **Cyfry tabelaryczne (18).** `font-variant-numeric: tabular-nums` w tabelach, licznikach i kwotach, które się zmieniają. Bez tego liczba skacze na boki. Krój musi mieć takie cyfry, a gdy zmienia się ich liczba (9 na 10), potrzebne jest też wyrównanie do prawej albo stała szerokość.

## Stany
- **Dodaj stany ładowania (19).** Pusta tabela wygląda na zepsutą. Pokaż szkielet o układzie docelowych wierszy. Dopilnuj też stanu pustego i błędu.
- **Animuj to, co daje informację (20).** „Add to cart” zmienia się w „Added” po kliknięciu. Taki ruch potwierdza akcję, w odróżnieniu od sekcji wjeżdżających przy przewijaniu. Czas, krzywe i kierunek ruchu: `ruch.md`.

## Domyślne ustawienia, które zdradzają szablon
Z rolki @millee.md „20 ways to unslop your AI website designs” (jej numery; reszta powtarza tiki albo punkty powyżej).

- **Krój inny niż Inter (3).** Inter jest domyślnym wyborem modeli. Jeśli marka go nie wymaga, wybierz krój z charakterem, z polskimi znakami. Inter wybrany świadomie zostaje.
- **Jeden przycisk w hero zamiast dwóch (6).** Zamiast pary „Zacznij” i „Dowiedz się więcej” daj jedną akcję, a obok pokaż produkt. @julianxuofficial dopuszcza dwie, ale nigdy trzy.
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

## Okno potwierdzenia
Z rolki @uxy.app. Dwa ostatnie punkty są dopisane.

- **Tytuł to konkretne pytanie**: „Anulować przejazd?” zamiast „Czy na pewno?”.
- **Jedno zdanie o skutku**: „Zapłacisz 5 $ opłaty” zamiast pięciu linii ogólników.
- **Przyciski mówią, co zrobią**: „Zostaw przejazd” i „Anuluj przejazd”, nigdy „Anuluj” i „OK”. Bez wersalików.
- **Równy odstęp**: 24 px z każdej strony.
- **Co wyróżnić**: autor wyróżnia „Anuluj przejazd”. Gdy skutku nie da się cofnąć, użyj koloru ostrzegawczego, a fokus na start daj bezpiecznej opcji.
- **„Zapisać zmiany?”** potrzebuje dwóch nazwanych wyjść, „Zapisz” i „Odrzuć”. Sam krzyżyk nie mówi, co stanie się ze zmianami.

Z rolki @luiginunesbiz o oknach „Are you sure?”:

- **Nazwij rzecz, która zniknie**: „Trwale usunie plik »Project brief.pdf«”, a nie „Tej operacji nie można cofnąć”.
- **Tekst do lewej, przyciski do prawej.** Wyśrodkowane okno ma w każdym wierszu inny początek.
- **Bezpieczny przycisk pierwszy**, usuwający na końcu: „Anuluj”, „Usuń plik”. „Anuluj” jest tu jasne, bo sama czynność nie jest anulowaniem.

## Odstępy w przycisku
Z rolki @ariakitjs. Przy `padding: 8px 16px` boki wyglądają na inne niż góra, bo wiersz ma nad literami własny zapas. Policz go:

```css
button {
  --py: .5em;
  --px: calc(var(--py) + (1lh - 1cap) / 2);
  padding: var(--py) var(--px);
  gap: var(--px);
  display: inline-flex;
}
button .icon { height: 1lh; aspect-ratio: 1; margin-inline: calc(var(--py) - var(--px)); }
```

Odstęp jest wtedy równy z każdej strony liter i ikony, przy każdym rozmiarze tekstu.

Strzałka obok napisu: plik ikony ma zwykle własny pusty margines i dokłada go do odstępu. Daj mniej po stronie ikony (@charles.unemployed: 12 px przy tekście, 9 px przy strzałce) albo przytnij `viewBox`.

## Typografia w CSS
Z opisu posta @charles.unemployed (zasady typografii dla agenta). Uwagi o polskim tekście i dostępności są dopisane.

- **Zakładki nie skaczą po pogrubieniu**: zarezerwuj szerokość pogrubionego napisu. `.tab { display: inline-grid }`, a napis i ukryta kopia w tym samym polu `grid-area: 1 / 1`: `.tab::after { content: attr(data-text) / ""; font-weight: 700; visibility: hidden }`.
- **Napis w przycisku dokładnie na środku**: `text-box: trim-both cap alphabetic`. Nie łącz z wyliczanym odstępem z „Odstępy w przycisku”, bo oba usuwają ten sam zapas.
- **Podkreślenie linku**: `text-underline-offset: .2em`, żeby nie przecinało „g”, „y” ani ogonków.
- **Indeks górny**: `sup { line-height: 0; position: relative; vertical-align: baseline; top: -.5em }`, żeby nie rozpychał wierszy.
- **Nagłówek płynny**: `font-size: clamp(2rem, 1rem + 5vw, 4rem)`. Część w `rem` musi zostać, bo dzięki niej działa powiększanie tekstu.
- **Skróty w tekście**: `font-variant-caps: all-small-caps`, jeśli krój ma kapitaliki.
- **Cudzysłowy drukarskie**: po polsku „ ”, po angielsku “ ”. Nigdy proste.
- **Długa nazwa pliku**: skracaj nazwę, a rozszerzenie zostaw widoczne (osobny element z `flex-shrink: 0`).
- **Wąska kolumna**: `hyphens: auto` i właściwy `lang` na `<html>`, dla polskiej strony `lang="pl"`.
- **Tytuł karty**: najwyżej dwie linie (`-webkit-line-clamp: 2`). Pełny tytuł musi być na stronie, do której karta prowadzi.

## Drobiazgi w CSS
Z posta @charles.unemployed. Zastrzeżenia są dopisane.

- **Obramowania z przezroczystością**: `rgb(0 0 0 / .12)`, a na ciemnym `rgb(255 255 255 / .12)`. Pasują do każdego tła.
- **Palety w OKLCH**: równa wartość L wygląda równie jasno, czego HSL nie daje.
- **Gradienty** `linear-gradient(90deg in oklch, …)` nie szarzeją w środku. Przy odległych barwach przechodzą jednak przez dodatkowe kolory; wtedy użyj `in oklab`.
- **Ikony**: grubość linii dopasuj do grubości tekstu obok.
- **Gładkie rogi jak w systemie Apple** (rolka @metic.studio_official; mnożnik i zastrzeżenia dopisane): zwykły `border-radius` skleja prostą z łukiem koła, a „squircle” wchodzi w zakręt stopniowo. Sama podmiana kształtu daje róg wyraźnie bardziej kanciasty, więc zwiększ promień około 1,8 raza:
  `.karta { border-radius: 24px }` `@supports (corner-shape: squircle) { .karta { border-radius: 44px; corner-shape: squircle } }`
  Działa od Chrome i Edge 139 oraz Safari 27.3, w Firefoksie jeszcze nie (dane MDN, grudzień 2026). Reszta zobaczy zwykły róg i to wystarczy, nie dokładaj do tego biblioteki. Różnicę widać na dużych kartach, zdjęciach i ikonach aplikacji, a poniżej ok. 12 px prawie wcale. Pigułek i kółek nie ruszaj, bo przestaną być okrągłe. W Figmie: Corner Smoothing 60%.
- **Karuzela**: miękkie krawędzie przez `mask: linear-gradient(90deg, transparent, black 15% 85%, transparent)`.
- **Tryb ciemny**: to nie odwrócone kolory trybu jasnego. Im bliżej użytkownika, tym jaśniej: tło najciemniejsze, karty jaśniejsze, okna i arkusze najjaśniejsze, np. `#000`, `#1c1c1e`, `#2c2c2e` jak w systemie Apple. Cienia prawie nie widać.
- **Sekcja na cały ekran**: nie `100vh`, bo na telefonie wychodzi poza widok. Autor podaje `100dvh`, ale ta wartość zmienia się przy przewijaniu i układ może skakać. Dla hero bezpieczniejsze jest `min-height: 100svh`.
- **Zdjęcie produktu na białym tle**: `mix-blend-mode: multiply` ukrywa biel, ale tylko na jasnym tle. Na ciemnym potrzebny jest plik z przezroczystością.

## Zdjęcia
@julianxuofficial na końcu podmienia grafikę na obrazy z generatora. Tego kroku nie powtarzaj: w tym skillu obrazy to tylko prawdziwe zdjęcia, także w tle (zasady w `SKILL.md`, sekcja „Obrazy”). Zdjęcie sprzedawanego produktu musi pokazywać ten produkt.

## Już opisane w SKILL.md
Zbędne plakietki (1), kursywa w nagłówku (3), pokazanie produktu (6), grupowanie odstępem (8), konkretne nagłówki (9, przykład: „Curiosity, meet clarity.” na „Cited answers from papers.”), usunięcie ozdób (13).
