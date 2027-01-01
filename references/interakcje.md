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

## Ekran logowania
Z rolki @nuhushaik „The sign-in page AI gives you”. Zastrzeżenia są dopisane.

- Usuń zakładki „Zaloguj / Załóż konto”, „Witaj ponownie! 👋” i zdanie pod spodem. Zostaje logo.
- Apple i Google na górze jako pełne przyciski z napisem, nie same ikony. „Kontynuuj przez e-mail” to trzeci przycisk, a pole otwiera się po kliknięciu.
- Wyjątek: gdy większość ludzi loguje się hasłem, np. w aplikacji firmowej, pole e-mail zostaje na wierzchu, żeby menedżer haseł je wypełnił.
- Przyciski na dole ekranu, w zasięgu kciuka. Tło to prawdziwa grafika marki, nie fioletowy gradient.
- Polityka prywatności i regulamin pod przyciskami, w czytelnym kontraście. W filmie są prawie niewidoczne.
- „Ostatnio używane” przy metodzie, którą ktoś wybrał poprzednio. Zapisz ją tylko na tym urządzeniu.
- **Jednorazowe adresy e-mail (@jordan_kodes)**: gdy konto daje darmowy limit, który kosztuje, potwierdź adres kodem lub linkiem i zablokuj skrzynki na 10 minut. Sprawdzaj to na serwerze.

## Formularze i kolejne kroki
Z rolki @theecommguy „10 Design tips for better UI/UX” (jego numery). Uwagi techniczne są dopisane.

- **Główny przycisk zawsze w tym samym miejscu (1)** w każdym kroku.
- **Etykieta nad polem (2).** Podpowiedź w środku znika po wpisaniu pierwszej litery. `<label for>` łączy etykietę z polem.
- **Błąd mówi, jak go naprawić (3)**: „Wpisz pełny adres, np. ania@example.com” zamiast „Nieprawidłowe dane”. Surowy błąd serwera, np. „Translation Server Error (404)”, zamień na „Nie udało się przetłumaczyć. Spróbuj ponownie”, zostaw wpisany tekst i zapisz szczegóły w logach (przykład z rolki @jordan_kodes).
- **Powrót do listy w to samo miejsce (4).** Przeglądarka robi to sama. Psuje to dopiero lista doładowywana skryptem, więc wtedy zapamiętaj pozycję.
- **Postęp w kilku krokach (5)**: „Krok 2 z 3” i pasek.
- **Wybrana opcja widoczna od razu (6)**: grubszy obrys i znak wyboru, nie sam odcień tła.
- **Usuwanie z dala od zapisywania (7)**: „Usuń” po lewej, bez tła, „Zapisz” po prawej.
- **Nieaktywny przycisk z wyjaśnieniem (9)**: „Zaakceptuj regulamin, aby przejść dalej”. Często lepiej zostawić go aktywnym i po kliknięciu wskazać, czego brakuje.
- **Wymagania hasła od razu pod polem**, zanim ktoś zacznie pisać, i odhaczane na bieżąco (@luiginunesbiz).
- **Napis na przycisku mówi, co się stanie**: „Załóż konto” zamiast „Wyślij” (@luiginunesbiz).

## Żeby nic nie umknęło
Z rolki @bendoescareer „5 App Design Rules”. Porcjowanie i walidacja są wyżej, stopniowe odsłanianie w `slownik.md`.

- **Rozpoznawanie zamiast pamięci**: pokaż najczęstsze opcje na wierzchu, np. rząd reakcji pod wiadomością, zamiast kazać wpisywać `:sweat`. Skrót klawiszowy pokaż obok nazwy polecenia w menu.
- **Ślepota na zmiany**: gdy coś zmienia się daleko od kliknięcia, pokaż to ruchem, np. miniatura leci do koszyka. Zmieniona liczba na pulpicie: krótkie podświetlenie. Ruch nie może blokować następnego kliknięcia, a czytnik ekranu dostaje tę samą informację przez `aria-live="polite"`.
- **Obrazek w wierszu listy (@memorisely)**: oko zjeżdża jedną kolumną i od razu widzi różnice. Bez obrazków musi czytać każdy wiersz w lewo i w prawo. Obrazki muszą się różnić tym, co ważne przy wyborze (listek przy aucie elektrycznym, pies przy przejeździe ze zwierzęciem). Ta sama ikona w każdym wierszu nic nie daje.

Z rolki @motion_ui_interface „Six more laws”. Zastrzeżenia są dopisane.

- **Ucięta karta mówi „przewiń”**: w poziomym rzędzie pokaż kawałek następnej, w filmie ok. 1/3.
- **Przyciemnij tło za oknem**, w filmie o 70%.
- **Ważna informacja nie może wyglądać jak reklama.** „Karta wygasa w piątek” jako zwykły wiersz między treścią, nie kolorowy baner na górze.
- **Wypełnij za użytkownika to, co już wiesz**, np. ulicę i miasto po kodzie pocztowym. Zostaw możliwość poprawki.
- **Kroki połącz linią**, żeby było widać jedną drogę i kolejność.
- **Mniej opcji na start.** Liczby z filmu (3% i 30% kupujących) pochodzą z jednego badania o dżemach z 2000 roku, a późniejsze dawały różne wyniki. Nie obiecuj takiego wzrostu.

## Sklep i koszyk
Z drugiej rolki @theecommguy „10 design tips for better UX and UI”. Pominięte są punkty opisane gdzie indziej. Zastrzeżenia są dopisane.

- **Cena i przycisk zakupu zostają na ekranie** przy przewijaniu: `position: sticky; bottom: 0`. Pasek nie może zasłaniać treści.
- **Pełna kwota już w koszyku**, z dostawą i podatkiem, także na przycisku: „Do kasy, 75,70 zł”. Gdy adres nie jest znany, napisz „dostawa od…”.
- **Karta produktu do lewej, nie na środku** (rolka @luiginunesbiz; zastrzeżenia dopisane). Przy wyśrodkowaniu każda linia zaczyna się gdzie indziej i oko za każdym razem szuka początku. Kolejność zmian z filmu:
  1. Nazwa, opis, cena i przycisk mają jedną wspólną lewą krawędź.
  2. Nazwa i opis stoją blisko siebie, a cena z przyciskiem tworzą osobną grupę.
  3. Cena po lewej i „Kup” po prawej, w jednym rzędzie na dole karty.
  4. Dodatek, np. „Widok 360°”, przechodzi na róg zdjęcia i nie konkuruje z zakupem.
  5. Kilka zdjęć w karcie, w tym zbliżenia detali. Kropki pokazują, ile ich jest. Zdjęcia zmienia użytkownik, także z klawiatury, nigdy same.

  W siatce kart nazwa pod zdjęciem jest bezpieczniejsza niż nad nim, bo długa nazwa nie przesunie zdjęcia względem sąsiadów. Rząd z ceną przyklej do dołu (`margin-top: auto` w karcie z `display: flex; flex-direction: column`). Wyśrodkowanie zostaw dla jednego produktu z krótkim hasłem na cały ekran.
- **Cena na karcie produktu nie krzyczy** (rolka @metic.studio_official; zastrzeżenia dopisane). Autor zmierzył 326 kart w sklepie Apple: nazwa 28 px i waga 600, cena 14 px i waga 400, w kolorze nazwy, bez czerwieni. Weź z tego hierarchię: najpierw nazwa, potem spokojna cena, w tym samym miejscu na każdej karcie. Nie bierz 14 px na ślepo. Apple sprzedaje rzeczy, których ceny ludzie znają, a gdy klient porównuje oferty lub kupuje najtańszą, cena ma być widoczna od razu, co najmniej wielkości zwykłego tekstu.
- **Korzyść nie większa niż koszt**: w tym samym sklepie „do 1200 $ za stary telefon” ma 28 px, a cena 14 px. Tego nie kopiuj. Kwota do zapłaty i warunek („do”, „przy umowie na 24 miesiące”) mają być tak samo czytelne jak zachęta.
- **Zapis ceny po polsku**: „1199 zł”, „12 999 zł”, z twardą spacją przed „zł”. Pełne kwoty bez „,00”, chyba że obok stoją ceny z groszami. Autor powołuje się na badanie, że przecinek w „$1,199” zawyża odczucie ceny; dotyczy zapisu amerykańskiego.
- **Czerwień i przekreślona cena** tylko przy prawdziwej obniżce. W UE trzeba wtedy podać najniższą cenę z 30 dni przed obniżką.
- **Podgląd na żywo**: grawer i kolor widać na produkcie w trakcie pisania, bez „Zapisz i zobacz”.
- **Podpisy pod ikonami** w dolnym pasku.
- **Adres wypełnia przeglądarka**: `autocomplete="street-address"`, `address-level2` (miasto), `postal-code`.
- **Rozsądne wartości na start**: kraj i ilość 1. Autor zaznacza z góry także abonament miesięczny. Nie rób tego: droższą lub cykliczną opcję wybiera kupujący.
- **Ostatnio oglądane** na stronie sklepu, zapisane tylko na tym urządzeniu, z możliwością wyczyszczenia.

## Ekran startowy aplikacji
Z rolki „10 steps to UNSLOP your app” (autora nie udało się odczytać). Uwagi o czytelności i o animacji są dopisane.

- **Najlepsze zdjęcie na cały ekran** zamiast małej karty na gradiencie. Sprawdź kontrast tekstu na najjaśniejszym miejscu zdjęcia.
- **Rozsuń treść**: tytuł u góry, przycisk na dole, pod kciukiem. Środek zostaje dla zdjęcia.
- **Prosty dolny pasek**: ikony w jednym kolorze, bez wystającego „+” i bez zbędnych czerwonych liczników. Podpisy zostaw, jeśli ikona nie jest oczywista.
- **3 rozmiary tekstu, najwyżej 4.** W przykładzie było 7.
- **Krótkie uruchamianie**: bez ekranu „Przygotowujemy Twoje doświadczenie…”. W filmie 0,4 s zamiast 2,5 s. Tekst może pojawić się łagodnie, ale nie opóźnia przycisku.
- Wybór tła przez użytkownika dodaj tylko wtedy, gdy pasuje do produktu.

## Klawiatura na telefonie
Z rolki @mutazdotdev. Część o stronach WWW jest dopisana.

- Klawiatura nie może zasłonić pola, w którym ktoś pisze, ani przycisku wysyłania. Treść jedzie w górę razem z nią.
- React Native i Expo: autor poleca `react-native-keyboard-controller`. Najpierw sprawdź, czy wystarczy wbudowany `KeyboardAvoidingView`.
- Strona WWW: `interactive-widget=resizes-content` w znaczniku viewport. Safari na iPhonie może to pominąć, więc sprawdź przyklejony dolny pasek na prawdziwym telefonie.

## Krótkie powiadomienia (toast)
Z rolki @shiv.remastered. Dwa ostatnie punkty są dopisane.

- Najechanie zatrzymuje odliczanie. Tak samo fokus z klawiatury.
- Dłuższy tekst zostaje dłużej na ekranie.
- Kilka naraz: jeden stos, który rozkłada się po najechaniu.
- To samo trzy razy: jedno powiadomienie z licznikiem „×3”.
- Błąd zostaje, dopóki użytkownik go nie zamknie.
- Na telefonie nie ma najechania: stos rozkłada dotknięcie, a zamyka przesunięcie lub krzyżyk.
- Ważnej rzeczy, np. odrzuconej płatności, nie pokazuj tylko tak. Powtórz ją przy miejscu, którego dotyczy.

## Ekran ustawień
Z rolki @uxy.app. Odpowiedź o „Wyloguj” jest dopisana.

- **Grupy z tytułami**: konto, preferencje, pomoc. Dziewięć wierszy w jednej liście trudno przejrzeć.
- **Wartość w wierszu**: „Język: polski”, żeby nikt nie otwierał ekranu tylko po to, by sprawdzić.
- **Strzałka znaczy „otwiera ekran”.** „Wyloguj” to akcja, więc bez strzałki.
- **„Usuń konto” na samym dole, na czerwono i bez strzałki.** Po kliknięciu potwierdzenie, patrz `szlif.md`.

## Menu otwierane najechaniem
Z rolki @ariakitjs o trzech sposobach na podmenu, które znika, gdy jedziesz do niego kursorem na skos. Kod i punkty o klawiaturze i dotyku są dopisane, a kod sprawdzony w Chromium.

- **Opóźnione zamykanie** (np. 500 ms): działa, ale całe menu robi się ospałe.
- **Bezpieczny trójkąt** (kursor i bliższy bok podmenu): gdy zatrzymasz się w środku, pozycja pod kursorem nie reaguje. Przy karcie pod długim linkiem kursor od razu z niego wypada.
- **Pięć punktów i 50 ms**: obszar między kursorem a wszystkimi czterema rogami podmenu, liczony od nowa przy każdym ruchu. Jedziesz w środku: zostaje otwarte. Wyjedziesz: zamyka się od razu. Staniesz w środku na 50 ms: reaguje to, co pod kursorem. Działa tak samo dla podmenu, paska nawigacji i kart po najechaniu.

```js
// otworz(wyzwalacz) pokazuje panel i go zwraca, zamknij(panel) go chowa. Wyzwalacz ma aria-haspopup.
function menuNaNajechanie(korzen, otworz, zamknij) {
  let wyzwalacz, panel, ost, zegar;
  const wTrojkacie = (p, a, b, c) => {
    const s = (q, r) => (q.x - p.x) * (r.y - p.y) - (q.y - p.y) * (r.x - p.x), d = [s(a, b), s(b, c), s(c, a)];
    return !(d.some(v => v < 0) && d.some(v => v > 0));
  };
  const poDrodze = p => {   // kursor i cztery rogi panelu
    const r = panel.getBoundingClientRect(), g = [[r.left, r.top], [r.right, r.top], [r.right, r.bottom], [r.left, r.bottom]].map(([x, y]) => ({ x, y }));
    return g.some((b, i) => wTrojkacie(p, ost, b, g[(i + 1) % 4]));
  };
  const oddaj = cel => {
    if (panel) zamknij(panel);
    wyzwalacz = cel?.closest('[aria-haspopup]'); if (!korzen.contains(wyzwalacz)) wyzwalacz = null;
    panel = wyzwalacz && otworz(wyzwalacz);
  };
  document.addEventListener('pointermove', e => {
    if (e.pointerType !== 'mouse') return;   // dotyk otwiera kliknięciem
    clearTimeout(zegar); const p = { x: e.clientX, y: e.clientY };
    const drzenie = ost && Math.hypot(p.x - ost.x, p.y - ost.y) <= 3;   // ręka drgnęła, to jeszcze nie ruch
    if (!panel) oddaj(e.target);
    else if (!wyzwalacz.contains(e.target) && !panel.contains(e.target)) drzenie || poDrodze(p) ? zegar = setTimeout(oddaj, 50, e.target) : oddaj(e.target);
    if (!drzenie) ost = p;
  });
  document.documentElement.addEventListener('pointerleave', () => { clearTimeout(zegar); oddaj(); });
}
```

- Najechanie nie może być jedyną drogą. To samo menu otwiera kliknięcie, dotyk, Enter i strzałki, a zamyka Escape. Połącz to z powyższym kodem tak, żeby oba sposoby znały to samo otwarte menu.
- Jeśli projekt ma już bibliotekę menu (np. Ariakit, Floating UI, Radix), użyj jej wbudowanej obsługi.
- Trzy poziomy menu to znak, że lepsza będzie osobna strona albo wyszukiwarka.
- Test: jedź na skos do ostatniej pozycji, stań w połowie drogi, wyjedź w bok.

## Próba na wielu telefonach
Pomysł z rolki @arshan.adili o narzędziu `mobile-agent-testers`. Samego narzędzia nie sprawdzano, a listę ustawień dopisano. Otwórz każdy ważny ekran w tych układach i zrób zrzut:

- mały telefon (320 i 375 px), duży telefon, tablet pionowo i poziomo,
- tekst powiększony do 200%,
- długi język (niemiecki, szwedzki) i pismo od prawej (`dir="rtl"`), jeśli produkt ma takie wersje,
- tryb ciemny i otwarta klawiatura ekranowa.

W każdym układzie wykonaj główne zadanie do końca, np. wyślij wiadomość. Zgłoszenie: urządzenie, ustawienie, co się nie udało, zrzut. W filmie na małym telefonie z największym tekstem przycisk wysyłania wyszedł poza ekran.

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
