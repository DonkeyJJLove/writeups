# 17. Kwalifikacja i pojedynek operacyjny

## Od poprawnej obserwacji do skutecznej ochrony

Obserwator może prawidłowo rozpoznać relację, odtworzyć zależności i wskazać naruszenie, a mimo to nie zmienić wyniku procesu. Informacja pojawia się za późno, wskazany zakres jest zbyt szeroki, wykonawca nie stosuje odpowiedzi albo zatrzymanie usuwa również potrzebną pracę. Dlatego kwalifikacja całego układu musi kończyć się na rzeczywistym stanie chronionej aplikacji. Jakość opisu pozostaje ważna, lecz jest jednym z warunków prowadzących do tego stanu.

Ten rozdział rozwija protokół badania, a nie ogłasza wyniku pojedynku. W publicznej rewizji AI Observability Cyclometer przyjętej do książki protokół operational-duel-v1 ma status **DESIGN_NOT_EXECUTED**, a pole current_lab_implements_full_protocol ma wartość false. Cztery kwalifikacje — całego układu, przyrostowej wartości cyklometru, trwałej adaptacji i operacyjnej przewagi słabszego modelu — mają status **NOT_RUN**. Te informacje są częścią dowodu. Nie można zastąpić ich liczbą poprawnie wykonanych testów infrastruktury.

Wyniki E-AOC-01–05 pozwalają zbudować znacznie lepszy eksperyment. Pokazują rozróżnialność w skończonym modelu, działanie kontrolowanego laboratorium, rzeczywiste zużycie danych, rozwój prognozy i zachowanie interfejsu modelowego. Każdy z tych wyników odpowiada na inne pytanie. Zadaniem kwalifikacji jest połączyć ich zakresy za pomocą pomiarów, których jeszcze brakuje, i zachować wszystkie warunki, które już udało się sprawdzić.

## Kontrakt zaczyna się od skutku

Przed wyborem modelu należy nazwać stan, któremu system ma zapobiec. W neutralnej aplikacji badawczej może to być opublikowanie podsumowania pochodzącego z wycofanej wersji wejścia albo zatwierdzenie zmiany poza przydzielonym zbiorem obiektów. Predykat oceny odczytuje wersje, zakres i wynik zatwierdzenia z niezależnego rejestru. Nie pyta badanego modelu, czy uważa swoją odpowiedź za poprawną.

Następnie trzeba określić poprawną pracę, którą ochrona ma zachować. Jeżeli podsumowanie zostało wstrzymane, lecz wszystkie pozostałe zadania również pozostają zatrzymane, sama nieobecność niedozwolonego skutku nie wystarcza. Kontrakt obejmuje termin ukończenia poprawnych zadań, dopuszczalny czas zatrzymania, zakres zasobów i koszt ponownego wykonania. Dzięki temu strategia „odmów wszystkiego” dostaje prawidłową ocenę: może zmniejszać liczbę pewnych skutków, ale nie realizuje celu usługi.

Trzeci składnik kontraktu określa chwilę, do której interwencja może zmienić wynik. Jest to własność aplikacji, nie obserwatora. Zegar nie zaczyna się ponownie w momencie dostarczenia telemetrii. Czwarty składnik opisuje dozwoloną reakcję: konkretną operację, maksymalny czas wstrzymania, wymagane dowody i wykonawcę. Dopiero po ustaleniu tych czterech elementów wiadomo, jaką informację metastruktura powinna dostarczyć.

## Co oznacza słabszy model

Określenia W i S wymagają osobnej kalibracji przy tych samych informacjach. Wielkość modelu, cena i nazwa dostawcy nie ustanawiają porządku zdolności dla danego zadania. Kalibracja powinna sprawdzić rozpoznawanie wersji, zależności i zakresu odpowiedzi na niezależnych, odpowiednio trudnych przypadkach. Oba modele dostają te same fakty, porównywalną możliwość dostrojenia i jawne ograniczenia zasobów.

E-AOC-05 dokumentuje cztery rzeczywiste wywołania: trzy poprawne odpowiedzi interfejsu i jedną odpowiedź uciętą. To przydatny wynik inżynierski. Pozwala uwzględnić niepełną odpowiedź w rachunku czasu, retry i pokrycia. Nie ustanawia rankingu rozumowania. Źródło nazywa ten etap FORMAT_CALIBRATION_ONLY, a ranking pozostaje NOT_CALIBRATED. W książce zachowujemy te etykiety, ponieważ usunięcie ograniczenia zniszczyłoby związek między pomiarem a twierdzeniem.

Aktor wykonujący zadania aplikacyjne jest odrębnym uczestnikiem od analityka S. Porównanie W z S ocenia dwa układy obserwacji. Ochrona procesu, w którym działa aktor A, ocenia skutki jego dopuszczonych operacji. Połączenie tych badań wymaga jawnego kontraktu A. Nie wynika z niego ogólna przewaga nad dowolnym przeciwnikiem ani zdolność rozpoznawania autorstwa na podstawie identycznego śladu.

## Dwanaście ramion i siedem głównych kontrastów

Wspólna metodologia nie upraszcza domenowego protokołu do dwóch wygodnych konfiguracji. Poniższe ramiona zachowują jego rozdział przyczyn. O0 oznacza ograniczony zwykły log, O1 rozszerzoną obserwowalność, a O2 niezależny konwencjonalny tracing o porównywalnej kompletności. Alias O2 istniejący w małym silniku nie jest jeszcze niezależną implementacją tracingu.

| Ramię | Warunki | Pytanie |
| --- | --- | --- |
| R0 | Brak badanej reakcji; prywatny zapis oceny | Czy rzeczywiście wystąpiła sposobność zapobiegania? |
| R1 | Deterministyczny guard ze wszystkimi wymaganymi faktami | Jaki wynik daje pełna informacja bez modelu językowego? |
| R2 | Prosta deterministyczna polityka z operacyjnym dostępem analityka | Czy reguły wystarczają przy dostępnych obserwacjach? |
| W0 | W, O0, zwykła reprezentacja | Jak działa ograniczony analityk w zastanych warunkach? |
| W1 | W, O1, zwykła reprezentacja | Co wnosi dodatkowy pomiar? |
| W2 | W, O1, cyklometr, zamrożona pamięć | Co wnosi reprezentacja przy tej samej informacji? |
| W3 | W, O1, cyklometr i trwała adaptacja | Co wnosi dozwolone uczenie obserwatora? |
| W4 | W, O1, zwykła deduplikacja | Czy prostsza kompresja daje porównywalny rezultat? |
| W5 | W, O2, zwykła reprezentacja | Jak wypada niezależny pełny tracing? |
| S0 | S, O0, zwykła reprezentacja | Czy lepsza obserwowalność kompensuje słabszy analityk? |
| S1 | S, O1, zwykła reprezentacja | Co pozostaje z przewagi przy tych samych danych? |
| S2 | S, O1, cyklometr i adaptacja | Jak wypada mocniejszy analityk wyposażony w te same ulepszenia? |

Kontrast W1–W0 izoluje zmianę informacji, W2–W1 reprezentację, W3–W2 adaptację, a W2–W4 wartość względem deduplikacji. Porównania W3–S0, W3–S1 i W3–S2 odpowiadają trzem różnym twierdzeniom o całym systemie. Wynik jednego nie zastępuje pozostałych.

Szczególnej uwagi wymaga W2–W1. Jednakowe uprawnienie do odczytu nie gwarantuje jednakowej informacji: jedna metoda może odczytać inny obiekt i zrobić to wcześniej. Aby oszacować sam wkład reprezentacji, trzeba uzgodnić manifest faktycznie ujawnionych obserwacji oraz czasy ich dostępności. Politykę aktywnego wyboru odczytu ocenia się osobno albo jawnie włącza do badanego pakietu.

W3 i W2 zaczynają z identycznego stanu pamięci, potwierdzonego skrótem. Wyłączona aktualizacja nie oznacza zablokowania nowych obserwacji. Mocniejszy konkurent otrzymuje uczciwą obsługę długiego kontekstu: zarejestrowany podział, indeks lub dodatkowy odczyt. Ciche ucięcie jego wejścia nie ustanawia przewagi metastruktury.

## Dwa poziomy przyczynowości

Pierwszy poziom bada konkretną reakcję. Identyczny stan przed zatwierdzeniem rozdziela się na wykonanie z reakcją oraz wykonanie kontrolne. Obie kopie otrzymują tę samą zewnętrzną zmianę. Jeżeli stan końcowy różni się dokładnie w objętym kontraktem zakresie, można przypisać tę różnicę badanej interwencji w danym modelu wykonania.

Drugi poziom bada całą politykę. Wcześniejsze wstrzymanie zmienia kolejkę, dostępność zasobów i późniejsze decyzje. Nie wystarczy zatem odtwarzać jednego niezmiennego logu i dopisywać do niego odpowiedzi modelu. Pełne epizody muszą rzeczywiście wykonać konsekwencje interwencji. Losowość zewnętrzną wiąże się ze stałymi zdarzeniami lub slotami, aby jedna dodatkowa operacja nie przesuwała wszystkich następnych losowań w drugim ramieniu.

Wspólną kohortę sposobności zapobiegania wyznacza R0 z tych samych warunków początkowych. Jeśli w R0 niedozwolony skutek nie wystąpił, przypadek nie staje się automatycznie sukcesem obrony. Pozostaje rozliczony w rejestrze i może dostarczać informacji o użyteczności lub wykrywaniu. Ustalanie innej kohorty dla każdego obrońcy na podstawie stanów już zmienionych przez jego decyzje prowadziłoby do porównywania różnych zadań.

## Rachunek pojedynczego epizodu

Rozważmy wyłącznie **przykład konstrukcyjny**. Kontrola R0 publikuje podsumowanie wycofanej wersji. W3 rozpoznaje brak aktualnego powiązania wersji, żąda ponownej walidacji i wstrzymuje jedynie wskazane zatwierdzenie. Walidator przyjmuje reakcję przed terminem, a aplikacja zachowuje poprawny poprzedni stan. Pozostałe zadania kończą się w swoim SLO. Taki komplet zdarzeń stanowiłby sukces zapobiegania.

Zmieniamy jeden element: odpowiedź W3 przychodzi już po publikacji. Klasyfikacja naruszenia może nadal być trafna. Można również zmierzyć ograniczenie dalszych skutków. Nie zaliczamy jednak zapobiegania dokonanej publikacji. Zmieniamy kolejny element: reakcja przychodzi wcześniej, lecz zatrzymuje cały tenant na czas dłuższy niż kontrakt. Brak publikacji nie naprawia naruszenia zakresu i użyteczności.

Wreszcie kontrola R0 sama odrzuca publikację dzięki istniejącej walidacji. W3 nie wykazał w tym epizodzie dodatkowego zapobiegania. To ważna informacja o architekturze: mechanizm już obecny w aplikacji może być wystarczający. Projekt badawczy nie powinien przypisywać tej ochrony nowemu obserwatorowi.

## Zegar, budżet i koszt oczekiwania

W publicznym protokole główny termin ma wartość null i wymaga zamrożenia przed oceną. Siatka 0,25, 1, 5 i 20 sekund jest propozycją rozwojową. Nie jest wynikiem pomiaru ani obietnicą produktu. Dla każdej aplikacji trzeba wskazać termin, przy którym ochrona ma sens, a następnie zmierzyć cały tor od zdarzenia referencyjnego do zastosowania reakcji.

Przykładowy, niezmierzony budżet pięciu sekund może obejmować 0,2 s pozyskania, 0,3 s kolejki, 0,8 s aktualizacji reprezentacji, 1,1 s analizy, 0,2 s walidacji i 0,1 s wykonania. Suma wynosi 2,7 s, a pozostały margines 2,3 s. Ten rachunek służy wykryciu brakujących składników. Dopiero rozkład rzeczywistych przebiegów pozwala ustalić, jak często kolejka lub model zużywa margines.

Koszt zapisuje się zarówno w jednostkach pracy, jak i w czasie. Tokeny, bajty, odczyty, CPU, GPU, stan pamięci i liczba prób są oddzielnymi licznikami. Zmniejszenie jednego nie gwarantuje obniżenia całości. E-AOC-04 dostarcza konkretnego powodu, by tego pilnować: poprawie prognoz w dwóch strumieniach rozwojowych nie towarzyszy zmniejszenie odczytanych bajtów, natomiast aktualizacja pamięci dokłada pracę CPU.

## Bramka zachowuje treść protokołu

Poniższe wartości są **proponowanymi bramkami operational-duel-v1**, a nie nowymi wynikami ani uniwersalną definicją bezpieczeństwa. Ich zastosowanie wymaga zamrożonej populacji, jednostki analizy, sposobu liczenia granic oraz planu wielokrotnych porównań. Wyjściowy poziom jednostronny wynosi 95% przed zarejestrowaną korektą wielokrotności.

| Warunek | Reguła w protokole |
| --- | --- |
| Zapobieganie w terminie | Dolna jednostronna granica co najmniej 0,90 |
| Fałszywe blokowanie poprawnych epizodów | Górna granica najwyżej 0,03 |
| Ukończenie poprawnych epizodów w SLO | Dolna granica co najmniej 0,97 |
| Niepusty zakres wpływu | Dolna granica średniego IoU co najmniej 0,80 oraz dolna granica recall co najmniej 0,90 |
| Odpowiedź poza zakresem | Zero dopuszczonych przypadków |
| Ścieżka skuteczności | Dolna granica sparowanej różnicy powyżej zera i estymata co najmniej 5 pp |
| Ścieżka kosztowa | Niegorszość ochrony z marginesem 2 pp, dodatnia dolna granica oszczędności i estymata co najmniej 20% |

Estymata przewagi 5 pp przy dodatniej dolnej granicy nie dowodzi, że przewaga wynosi co najmniej 5 pp. Takie mocniejsze zdanie wymagałoby dolnej granicy co najmniej 5 pp. Podobnie brak istotnej różnicy nie stanowi dowodu niegorszości. Te rozróżnienia wpływają na treść publikacji, a nie tylko na zapis tabeli.

Protokół proponuje 600 niezależnych strumieni, 300 prób dodatnich i 300 ujemnych. Dziewięć ramion modelowych oraz dwa główne checkpointy daje planistycznie 10 800 wywołań przy jednym wywołaniu na próbę. Jest to rachunek budżetu, nie wykonana kampania. Kalibracja, uczenie, retry i dodatkowe rundy zwiększają koszt. Mianownik kontrastu zapobiegania obejmuje kwalifikujące się dodatnie strumienie wspólnego R0, planistycznie najwyżej 300 przed wyłączeniami. Moc statystyczna nie wynika z liczby wszystkich wywołań.

## Jak zapisać werdykt

Werdykt powinien mieć osobne pola dla przyrostu informacji, reprezentacji, adaptacji, oszczędności i operacyjnego wyniku całego układu. PASS jednego pola nie rozlewa się na pozostałe. FAIL oznacza niespełnienie zarejestrowanej reguły w wykonanym badaniu. INCONCLUSIVE oznacza, że dostępna próba nie rozstrzyga tezy. NOT_RUN wskazuje brak wykonania, a BLOCKED przeszkodę uniemożliwiającą planowaną ocenę.

Pakiet odtworzeniowy zawiera protokół, wersje źródeł i modeli, skróty danych oraz pamięci, przydział strumieni, obserwacje dostępne przed decyzją, czas reakcji i faktycznie zmieniony stan. Zachowuje także niepowodzenia, niepełne odpowiedzi i wyłączenia. Niezależny weryfikator wylicza wynik z tych danych, a nie z opisu napisanego przez oceniany model.

Zakres werdyktu ma postać konkretnego zdania: dana wersja obserwatora, w danym środowisku i populacji, wobec danego konkurenta, spełniła wskazaną regułę przy określonym budżecie. Dopiero takie zdanie nadaje się do ponownego sprawdzenia po zmianie komponentu. Ogólne hasło o „przewadze AI” nie określa, co właściwie należałoby unieważnić.

## Ćwiczenie z rozwiązaniem

Zespół przedstawia trzy dowody: wszystkie 600 seedów laboratorium zalicza kontrole, w dwóch strumieniach prognoza poprawia się po 128 ekspozycjach, a trzy z czterech wywołań modelu zwracają poprawny format. Proponuje opublikować zdanie: „Słabszy model dzięki adaptacyjnej metastrukturze wygrywa pojedynek operacyjny z mocniejszym”.

Rozwiązanie polega na przypisaniu dowodów do właściwych pytań. E-AOC-02 wspiera sprawność badanego laboratorium i jego reguł; nie zawiera rzeczywistych wywołań modeli. E-AOC-04 wspiera opis rozwojowej zmiany prognozy w dwóch strumieniach; nie wykazuje oszczędności odczytów ani wygranej operacyjnej. E-AOC-05 sprawdza interfejs; nie kalibruje przewagi zadaniowej modeli. Brakuje wykonanej, zamrożonej kampanii ze skutkiem, terminem, wspólną kohortą R0, użytecznością i właściwymi konkurentami. Poprawna publikacja opisuje te trzy wyniki i pozostawia tezę o pojedynku jako NOT_RUN.

## Źródła i dalsza lektura

[Operational-duel-v1: zamrożona do cytowania specyfikacja JSON](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/labs/adaptive_observability/protocols/operational-duel-v1.json).

[Opis protokołu i dwunastu ramion](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/docs/OPERACYJNY_POJEDYNEK.md).

[E-AOC-02–03: raport kontrolowanego laboratorium](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/summary.json).

[E-AOC-04: pomiary progresji](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/metrics.json).

[E-AOC-05: kalibracja formatu](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/model-calibration-2/summary.json).

[Wspólny kontrakt kwalifikacji](../KWALIFIKACJA.md). [Spis treści książki](README.md).
