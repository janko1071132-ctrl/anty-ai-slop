---
name: anty-ai-slop
description: Usuwa "AI slop" z designu i tekstu, czyli zestaw tików, po których od razu widać, że stronę, landing page, dashboard albo copy wygenerował model (fioletowe gradienty, kremowe tło, strzałki na każdym przycisku, jedno słowo kursywą w nagłówku, rozmyte poświaty, trzy karty z ikonami, zmyślone statystyki, rysunki i obrazki zrobione przez AI zamiast zdjęć, "quiet", "real", zdania z dwóch słów). Użyj zawsze, gdy budujesz lub poprawiasz UI, stronę, landing, dashboard, komponent albo copy na stronę, gdy użytkownik prosi o "unslop", "de-slop", "żeby nie wyglądało jak AI", "anty ai", "po ludzku", o review designu lub tekstu pod kątem AI-owości, albo gdy wkleja zrzut, HTML/CSS/React lub tekst do oceny. Działa po polsku i po angielsku.
---

# Anty AI slop

Źródła: @maxaieveryday („20 Signs a Design Is AI Slop”), @niki.aroca (przeróbka AI-owego dashboardu), @charles.unemployed (techniki interakcji, ekran z kodem SMS, środek optyczny ikon, zasady ruchu i typografii dla agenta, „20 Tips to Unslop AI Designs”, „20 Ways to Make Beautiful AI Animations” i „20 Design Words You Should Know”), @murphmaxxing (przeróbka strony głównej), @ugoki.ai (krzywe ruchu), @shiv.remastered (krzywe dla części strony, powiadomienia), @theglidestudio (powrót), @uxy.app (okno potwierdzenia, ustawienia), @ariakitjs (odstępy w przycisku, ikona „play”, menu po najechaniu), @theecommguy (formularze, sklep), @luiginunesbiz (formularze, okno „Are you sure?”, karta produktu), @bendoescareer („5 App Design Rules”), @nuhushaik (ekran logowania), @memorisely (obrazki w listach), @motion_ui_interface („Six more laws”), @mutazdotdev (klawiatura), @jordan_kodes (błędy serwera, jednorazowe adresy), @tunestechtips (próba logo), @julianxuofficial („18 things to give to Claude to UNSLOP your website”), @arshan.adili (testy wyszukiwarki, próba na wielu telefonach), @webin20sec (cyfry tabelaryczne), @metic.studio_official (czerń i szarości z odcieniem, gładkie rogi, odstępy sekcji, ceny), @burylogabriel (nauka z poprawek), @millee.md („20 ways to unslop your AI website designs” i „20 reasons why your app looks vibecoded”), @tamimalarafat (wyrównanie menu), @anside_design i @ductuyendesign (katalogi mikroanimacji) oraz skill [unslop](https://github.com/heydamir/unslop) Damira Sokolovsky'ego (@heydamir), CC BY 4.0. Część wzorców w `references/tekst.md` pochodzi ze skilla [humanizer](https://github.com/blader/humanizer) (Siqi Chen, MIT). Sekcje „Kierunek” i „Ile zmieniać” to skrócona adaptacja skilla unslop; zachowaj tę informację w kopiach.

Najważniejsza zasada z pierwszej rolki: **żaden z tych elementów nie jest zły sam w sobie, to ich nagromadzenie krzyczy AI.** Nie chodzi więc o zakaz każdej strzałki czy każdego serifa. Chodzi o to, żeby żaden element nie trafiał na stronę z domysłu. Każdy ma mieć powód wynikający z produktu, marki albo treści. Jeśli powodem jest tylko „tak się teraz robi”, to jest slop.

## Obrazy: tylko prawdziwe zdjęcia

To twardy zakaz. Nie znosi go kierunek, „znak własny” ani brak zdjęć pod ręką.

**Pod żadnym pozorem nie rób z własnej inicjatywy rysunków ani obrazków.** Dotyczy to ilustracji w SVG, CSS i canvas, scenek, postaci, budynków, maskotek, rysunkowych map, wzorów z emoji oraz obrazów z generatora, także jako tła. Takie grafiki od razu wyglądają jak AI slop. Wyjątek jest jeden: użytkownik sam o nie poprosił. Prośba o „ładną stronę” albo „coś z obrazkami” to nie prośba o rysunek, tylko o zdjęcia.

Używaj wyłącznie zdjęć, które ktoś zrobił aparatem:

1. **Skąd**: najpierw zdjęcia użytkownika, potem zbiory z podanym autorem i licencją (Wikimedia Commons, Openverse, Flickr, Library of Congress, Unsplash, Pexels), potem materiały prasowe, jeśli ich warunki na to pozwalają. Zdjęcie znalezione w wyszukiwarce, bez licencji, odpada.
2. **Czy to nie AI**: otwórz stronę zdjęcia i sprawdź autora, datę, opis i kategorie. Data sprzed 2022 roku praktycznie wyklucza generator. Zdjęcie bez autora albo z dopiskiem „AI-generated” odpada. Potem obejrzyj plik: dłonie, napisy, odbicia.
3. **Czy pokazuje to, o czym mówi tekst**: ten budynek, ten produkt, to miasto. Podpis mówi, co widać i z którego roku. Nie podpisuj podobnego miejsca jako właściwego.
4. **Autor i licencja** przy zdjęciu albo na dole strony, z linkiem do źródła. Przy CC BY i CC BY-SA to obowiązek; zaznacz też, że zdjęcie przycięto.
5. **Technicznie**: `alt` z opisem, `width` i `height`, plik zmniejszony do rozmiaru, w jakim się wyświetla.

**Nie ma pasującego zdjęcia albo sieć blokuje źródło?** Powiedz o tym i poproś o dostęp lub o zdjęcia. Jeśli się nie da, zostaw sam tekst albo podpisane puste miejsce, np. `[zdjęcie: wejście do lokalu]`. Nigdy nie zastępuj zdjęcia rysunkiem.

Zakaz nie obejmuje logo użytkownika, zrzutów z jego produktu, wykresów z prawdziwych danych ani zwykłych ikon przycisków z gotowego zestawu (lupa, koszyk, zamknij).

## Kiedy co robić

- **Budujesz UI lub stronę od zera**: zanim napiszesz kod, ustal kierunek: kolor marki, krój pisma, gęstość, najważniejszą akcję. Potem pisz według zasad poniżej. Po skończeniu przejdź checklistę 20 tików.
- **Poprawiasz istniejący design** (kod, zrzut, opis): zrób audyt (lista tików z cytatem lub miejscem), potem przeróbkę według sekcji „Jak od-slopić”.
- **Review / „czy to wygląda jak AI?”**: wypisz znalezione tiki z numerami z listy, policz je i daj werdykt: 0–2 to OK, 3–5 to „pachnie AI”, 6+ to slop. Każdy tik z jedną konkretną poprawką.
- **Sam tekst** (post, mail, opis bez UI): przeczytaj `references/tekst.md` i `references/wzorce.md`. Gdy użytkownik odsyła poprawioną wersję, wyciągnij z niej zasady jego stylu (sekcja „Głos użytkownika” w `tekst.md`).
- **Potoczna uwaga do wyglądu** („coś skacze”, „jest krzywo”, „zrób, żeby to siadło”): znajdź objaw w `references/slownik.md` i popraw tylko jego.

Jeśli masz powłokę, uruchom skaner na plikach: `python3 scripts/scan.py plik.html` (działa też na .css, .jsx, .tsx, .vue, .md, .txt oraz na `-` ze stdin). Łapie wzorce w kodzie i w copy, wypisuje numery linii i sumę. To sito, a nie wyrocznia: nie widzi rytmu ani hierarchii, więc i tak oceń wynik oczami.

## Kierunek (zanim zmienisz piksel)

Samo usunięcie tików daje ekran czysty, ale anonimowy, czyli następny szablon. Zapisz najpierw pięć krótkich linii, wyprowadzonych z produktu, a nie z trendów:

- **Produkt**: co robi i dla kogo, jednym zdaniem.
- **Charakter**: 2–3 konkretne słowa. „Nowoczesny”, „czysty”, „minimalistyczny” i „premium” odpadają, bo opisują każdy szablon.
- **Świat**: miejsce lub materiał, do którego produkt należy (notatnik: papier i tusz; monitoring: przyrządy i nocna zmiana). Stąd bierz odcień neutralnych kolorów i akcent.
- **Moment**: jedno, najwyżej dwa miejsca, gdzie ekran jest bogaty w kolor i detal. Reszta jest spokojna.
- **Znak własny**: jeden mały detal, który miałby tylko ten produkt.

Prawdziwa marka użytkownika (logo, kolor, krój) ma pierwszeństwo przed listą tików. Jeśli marka jest fioletowa z wyboru, fiolet zostaje.

## Ile zmieniać

- **Dużo tików**: pełna przeróbka. Pokaż audyt i kierunek i poczekaj na zgodę, chyba że użytkownik powiedział „po prostu zrób”.
- **Kilka tików**: popraw tylko to, co wykazał audyt. Paletę, krój i układ zostaw; większe pomysły wypisz jako propozycje.
- **Brak tików**: powiedz to wprost i daj najwyżej 2–3 drobne sugestie. Nie zmieniaj dobrego ekranu po to, żeby był inny.

Funkcje, treść i kolejność sekcji zostają, chyba że użytkownik chce inaczej.

## 20 tików AI w designie

Nazwy oryginalne (po angielsku), żeby łatwo było je skojarzyć z rolką. Przy każdym: co to jest i co zrobić zamiast.

**Typografia i copy**
1. **Arrows on every button**: `→` lub `↗` w każdym CTA. Strzałka tylko tam, gdzie link naprawdę prowadzi gdzie indziej (zewnętrzny, następny krok).
2. **Little dots between words** (interpunkty): `macOS · Linux · Windows`. Użyj zwykłej listy, przecinków albo logotypów platform.
3. **Overusing eyebrows**: mały napis WERSALIKAMI z rozstrzeloną literą nad każdym nagłówkiem („THE GAP”). W rolce: na 93% AI-owych stron. Zostaw maksymalnie jeden, jeśli niesie informację (nazwa sekcji w długim dokumencie).
5. **One italic word in the headline**: „Ship from the *shell*.”, często w innym kolorze lub serifem. Na połowie AI-owych stron. Nagłówek w jednym kroju; wyróżnij treścią, nie kursywą.
8. **The word „quiet”**: „Four quiet rules”, „quietly powerful”. Ulubione słowo Claude'a. Wytnij.
12. **Instrument Serif**: domyślny „elegancki” serif AI. Jeśli marka nie ma kroju, wybierz świadomie coś innego i uzasadnij, albo zostań przy jednym dobrym sans.
16. **The word „real”**: „for people who do the *real* work”. Każdy model to robi. Wytnij.
17. **Made up stats**: „97.29% uptime”, „12B+ requests”. Nigdy niezmierzone. Liczby tylko od użytkownika; jeśli ich nie ma, zostaw `[liczba]` albo usuń blok.
18. **Two word sentences**: „One gateway. Every agent.” Ulubione GPT. Napisz normalne zdanie, które mówi, co produkt robi.

**Kolor, tło, efekty**
4. **Cream backgrounds**: kremowe tło, często `#F4F1EA`. Kolor tła wynika z marki; domyślnie czysta biel lub neutralna szarość.
- **Fiolet** (z rolki o dashboardzie): fioletowy gradient jako domyślny kolor „AI”. Jeden kolor akcentu z marki; gradient najwyżej jako drobna zmiana tonu w obrębie jednego koloru.
6. **Sparkle icons** ✨ (także na przyciskach, które nie mają nic wspólnego z AI). Usuń. Ikona ma mówić, co robi przycisk.
10. **Pulsing green dots**: „live”, „NOMINAL” na każdej stronie. Tylko jeśli coś naprawdę jest na żywo i status jest prawdziwy.
11. **Blurry glows behind the hero**: rozmyte plamy światła bez źródła. Usuń; tło ma być spokojne albo mieć prawdziwe zdjęcie.
13. **Colored left borders**: karta lub cytat z kolorowym paskiem po lewej, czyli „callout” w stylu Claude'a. Zwykły blok, ewentualnie tło.
20. **Dithering**: ziarniste, ditherowane gradienty i grafiki. Tylko jeśli to świadomy element marki.

**Układ i ruch**
7. **Everything in a card**: każda treść w zaokrąglonej ramce z cieniem. Ulubione Gemini. Grupuj odstępem i typografią; karta tylko dla rzeczy, które naprawdę są osobnymi obiektami.
9. **Numbered sections**: 01, 02, 03 nad sekcjami. Na 17% AI-owych stron. Numeruj tylko prawdziwe kroki procesu.
14. **Three icon cards in a row**: ikona, tytuł, dwa zdania, razy trzy. „The most common tell”, czyli najczęstszy tik. Pokaż produkt (zrzut, demo, przykład) albo jedną rzecz porządnie zamiast trzech ogólników.
15. **Pills above the headline**: „New”, „v2.4”, „AI-powered” w pigułce nad H1. Tylko przy prawdziwym, aktualnym ogłoszeniu z linkiem.
19. **Sections fading on scroll**: slide up, fade in, i tak w kółko. Treść ma być od razu widoczna; animacja najwyżej w jednym miejscu, gdzie coś tłumaczy.

## Jak od-slopić (proces z rolki o dashboardzie)

Kolejność ma znaczenie: najpierw porządek, potem charakter.

1. **Jedna skala odstępów.** Autor zaczyna od pytania „dlaczego tu jest 32 px, a tam 8 px?”. Wybierz skalę (np. 4/8/16/24/32/48) i trzymaj się jej wszędzie.
2. **Wytnij dekoracje AI**: fiolet, baner powitalny („Welcome back, Emma! 👋” z gwiazdkami i pigułką „AI-powered”), emoji, poświaty.
3. **Uprość typografię**: jeden krój, 2–3 rozmiary, wagi zamiast kolorów i kursywy.
4. **Najważniejsze akcje na górę** (np. „Create Report”). Zastanów się, po co użytkownik tu przychodzi.
5. **Kontekst na hover zamiast szumu**: po najechaniu na przycisk pokaż, czego dotyczy (np. „View July Report”).
6. **Usuń duplikaty danych**: autor usunął cały rząd kart z saldem, bo to samo saldo było już na wykresie. Każda liczba na ekranie raz.
7. **Przywróć kolor świadomie**: jeden płaski akcent w jednym głównym bloku. W rolce był to niebieski gradient i to za niego autor zebrał krytykę w komentarzach („was doing great till the gradient”, „you removed the slop then added it back in”). Zamiana fioletowego gradientu na niebieski to ten sam slop w innym kolorze.
   - **Proporcje 60-30-10** (temat innej rolki @niki.aroca): około 60% powierzchni to kolor bazowy (tło), 30% drugi kolor (panele, sekcje, nawigacja), 10% akcent (główny przycisk, zaznaczenie, jedna ważna liczba). To punkt wyjścia do oceny na oko, a nie pomiar. W aplikacjach akcentu bywa mniej niż 10% i to jest w porządku. Jeśli akcent jest na wszystkim, nic nie wyróżnia.
8. **Nawigacja tam, gdzie pasuje**: przy kilku sekcjach boczny pasek można zamienić na zakładki u góry; zysk to miejsce na treść.
9. **Grupuj powiązane rzeczy**: każda kategoria wydatków dostaje własne miejsce, zamiast jednego wykresu kołowego z legendą.
10. **Dodaj prawdziwe detale**: gęstszy wykres, ułożone karty, rozpoznawalne logotypy kontrahentów. Detal z domeny produktu sprawia, że design wygląda na zrobiony przez kogoś, kto zna temat.

Powyższa kolejność dotyczy głównie aplikacji i dashboardów. Dla landing page i strony firmowej przeczytaj `references/hero.md`: 18 kroków od szablonu do strony, która mówi, co firma sprzedaje.

Gdy ekran jest już uporządkowany, a ma formularz, stany albo mikrointerakcje, przeczytaj `references/interakcje.md`: osiem technik, które dają charakter bez dekoracji, logowanie, formularze, sklep i koszyk, ekran startowy aplikacji, klawiatura na telefonie, powiadomienia, ustawienia, ekran z kodem SMS, menu otwierane najechaniem, próba na wielu telefonach i 11 prób dla wyszukiwarki.

## Kontrola przed oddaniem

- Obrazy: ani jednego własnego rysunku i ani jednego obrazu z AI, o które użytkownik nie prosił. Każde zdjęcie ma autora, źródło i licencję.
- Przejdź `references/szlif.md`: hierarchia, spójność, detale i stany (odstępy sekcji, kontrast, czerń i szarości z odcieniem, promienie, łamanie nagłówków, duży tekst równo z małym, cyfry tabelaryczne, ładowanie), domyślne ustawienia szablonu, wyrównanie menu, okno potwierdzenia, odstępy w przycisku, typografia i drobiazgi w CSS.
- Jeśli coś się rusza, sprawdź to z `references/ruch.md`: krzywe, czasy, kierunek, reakcja na dotyk. Zanim dodasz mikroanimację albo wskaźnik ładowania, wybierz go z `references/mikroanimacje.md`; najwyżej 1–3 na ekran.
- Policz tiki z listy 1–20 (i fiolet). Przy 3 lub więcej popraw, zanim oddasz.
- Każdy kolor, krój, animacja i ikona ma powód, który umiesz podać w jednym zdaniu.
- Test zamiany: gdyby podmienić nazwę produktu, czy nagłówek i ekran pasowałyby do konkurencji? Jeśli tak, wróć do kierunku.
- Żadnych zmyślonych liczb, opinii klientów ani logotypów „zaufali nam”, których użytkownik nie podał.
- Copy przejdź według `references/tekst.md`: bez „quiet”, „real”, zdań z dwóch słów i ozdobnych myślników.
- W odpowiedzi do użytkownika krótko wypisz, co usunąłeś i dlaczego (3–6 punktów), a nie esej.
