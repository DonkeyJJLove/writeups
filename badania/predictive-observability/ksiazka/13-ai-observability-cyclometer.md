# 13. AI Observability Cyclometer: od rozróżnialności do uczciwego pomiaru przewagi

## 13.1. Co właściwie ma zobaczyć obserwator

Najbardziej użyteczne pytanie w tym studium brzmi: **jakie dodatkowe fakty trzeba zapisać, aby obserwator potrafił odróżnić dwa wykonania istotnie różne dla zadania?** Dopiero następne pytanie dotyczy modelu, który przeczyta te fakty. Taki porządek chroni przed próbą naprawiania większą liczbą parametrów problemu, którego źródłem jest brak informacji.

Podstawą rozdziału jest publiczna migawka `DonkeyJJLove/ai-observability-cyclometer` z commitu `3126a7059e9420461f9697f35c01369f6e492d2b`. Przeczytano przypięte raporty, protokoły i odpowiednie testy. Osobno przeliczono liczniki pilota, siatkę metryk oraz osiem przypadków macierzy percepcji. **Nie uruchomiono ponownie modeli ani laboratorium HTTP.** Historyczny wynik wykonania, zgodność arytmetyczna raportu i nowa reprodukcja są trzema odrębnymi poziomami dowodu.

W tej migawce współistnieją skończony certyfikat kanału obserwacyjnego, wykonane laboratorium inżynierskie, pomiary reprezentacji, dwustrumieniowa próba pamięci i niewykonany projekt porównania operacyjnego. Każdy materiał odpowiada na inne pytanie. Nie wolno ich sumować w jeden wynik „skuteczności AI”. Szczególnie zapis poprawnego pochodzenia zdarzenia nie rozstrzyga, czy dowolne zachowanie w nieinstrumentowanym świecie zostało spowodowane przez AI. Sam certyfikat wyraźnie ogranicza się do zadeklarowanego kanału i skończonego uniwersum. [E-AOC-01]

Praktyczna praca zaczyna się więc od listy pytań: który komponent obsłużył żądanie, która wersja była wtedy zadeklarowana, z jakim wcześniejszym zdarzeniem powiązano pracę, jakie pochodzenie zostało zweryfikowane i czego pomiar w ogóle nie obejmował. Dla każdego pytania trzeba wskazać pole źródłowe, sposób jego wytworzenia i granicę zaufania. Pole bez takiego opisu jest wskazówką interpretacyjną, a nie samodzielnym dowodem.

## 13.2. Przypadek pierwszy: identyczny zwykły ślad, różna odpowiedź

**Wejście.** Raport obejmuje skończone uniwersum 1728 wariantów. Kanał podstawowy O0 zawiera zwykłe obserwacje, które nie rozdzielają wszystkich rozpatrywanych wykonań. **Metoda.** Wykonania grupuje się według identycznego obrazu obserwacyjnego, a następnie sprawdza, czy odpowiedź na zadane pytanie jest stała w każdej grupie. Grupa nierozróżnialnych wykonań jest tutaj nazywana włóknem obserwacji. **Wynik.** O0 ma trzy włókna, każde niejednoznaczne względem pytania; O1 i konwencjonalny kanał odniesienia O2 mają po 1728 włókien. Raport potwierdza odzyskiwanie odpowiedzi z O1 oraz równoważność z O2. [E-AOC-01]

To dobry wynik konstrukcji informacji. Nie dowodzi jednak przewagi konkretnego uczonego modelu. Skoro O2 również rozdziela przypadki, wynik nie uzasadnia przypisania całej korzyści szczególnemu kodowaniu cyklometru. Część korzyści pochodzi z samego dostarczenia odpowiednich faktów. Porównanie algorytmów wymagałoby następnie identycznej informacji wejściowej, kosztów i terminów.

W raporcie występuje także granica `3/1728 = 1/576`, czyli około 0,1736% najlepszej łącznej trafności O0, przy **jednostajnym rozkładzie tego skończonego uniwersum**. O1 odzyskuje odpowiedź dokładnie. Liczby tej nie należy przedstawiać jako terenowej skuteczności detektora. Zmiana rozkładu przypadków zmienia ryzyko, nawet jeśli podział na nierozróżnialne klasy pozostaje taki sam. [E-AOC-01]

Własny projekt warto budować analogicznie. Najpierw należy wskazać parę historii o tej samej obserwacji i różnym wymaganym rozstrzygnięciu. Następnie zaprojektować najmniejszy dodatkowy świadek rozdzielający tę parę. Dopiero wtedy powstaje sensowny test jakości obserwatora. Jeśli nie umiemy wskazać takiej pary, łatwo pomylić atrakcyjny format raportu z rzeczywistym przyrostem informacji.

Weryfikacja wspólnego prefiksu obejmuje w certyfikacie 1224 grupy. Jej sens metodologiczny polega na sprawdzeniu, czy projekcja wcześniejszego stanu nie zdradza późniejszego rozstrzygnięcia. To szczególnie ważne przy analizie długich partii: opis kroku dziesiątego nie może po cichu zawierać etykiety poznanej po kroku setnym. [E-AOC-01]

## 13.3. Pochodzenie, relacja i czas mają różne znaczenie

Identyfikator śladu pomaga połączyć rekordy. Nie zastępuje jednak weryfikacji autora, zakresu obserwacji ani uprawnienia do działania. W3C Trace Context definiuje propagację kontekstu, a w części dotyczącej bezpieczeństwa opisuje granice zaufania do danych przekazanych przez wywołującego. Z tego wynika praktyczna reguła projektu: identyfikator korelacyjny i dowód pochodzenia powinny mieć odrębne pola oraz odrębne reguły walidacji. [W3C-TRACE]

Podobnie relacja „A poprzedza B w logu” nie jest automatycznie relacją „A spowodowało B”. W systemie rozproszonym sensowny porządek zależności opiera się na porządku lokalnym i komunikacji; sam porządek znaczników czasu nie odtwarza całej przyczynowości. Dla pracy asynchronicznej trzeba zachować jawne powiązania wystąpień. OpenTelemetry przewiduje odwołania do innych `SpanContext` przez links, również pomiędzy różnymi śladami. [LAMPORT] [OTEL-LINKS]

Certyfikat AOC sprawdza kilka granic takiej konstrukcji: sam znacznik nie daje autorytetu obserwatora, poprawny częściowy łańcuch nie ustanawia kompletności, a niezaufane deklaracje pochodzenia nie otrzymują statusu zweryfikowanego. Jednocześnie jawnie wyłącza gwarancję przy przejęciu zaufanego klucza oraz dla działań poza obserwowaną granicą. To nie są dopiski do wyniku; to część jego znaczenia. [E-AOC-01]

Dla praktycznej analizy partii warto przechowywać osobno: identyfikator wystąpienia, jawne odwołanie do poprzednika, wersję zasobu, czas zdarzenia, czas dostępności dla obserwatora i status weryfikacji. Gdy któregoś elementu brakuje, wynik powinien zachować tę niewiedzę. Uzupełnianie brakującego rodzica na podstawie bliskości czasowej może być hipotezą analityczną, ale nie powinno nadpisywać dowodu źródłowego.

## 13.4. Przypadek drugi: 600 losowań nie oznacza 600 rodzin scenariuszy

Wykonane laboratorium zawiera 600 niezależnych seedów w zadeklarowanym sposobie losowania, 14 424 rzeczywiste wywołania odtworzenia i zero wywołań modeli. Raport określa wykonanie jako `REAL_LOOPBACK_HTTP`, a fazę jako `ENGINEERING_NOT_CONFIRMATORY`. Wszystkie kontrole dla każdego seedu zakończyły się powodzeniem. Dla siedmiu wariantów polityki zapisano po 600 prób, z kontrolą obecności efektu bez egzekwowania reguły i jego zatrzymania w wariancie chronionym. [E-AOC-02]

Istotne ograniczenie znajduje się obok dużego licznika: obserwowano tylko 30 różnych trajektorii domenowych, co odpowiada górnej granicy nośnika generatora: dwóm zasobom, pięciu wartościom i trzem wynikom pracy. Oznacza to wiele losowań z wąskiej rodziny. Wynik dobrze sprawdza spójność transportu, wiązania obserwacji i lokalnej reguły w tym laboratorium. Nie obejmuje dowolnych aplikacji, klas awarii ani zachowań modeli.

W raporcie podano opisową jednostronną górną granicę ryzyka niepowodzenia około 0,498% przy założeniu niezależności seedów. Nie wolno przenosić tej liczby na populację nieznanych scenariuszy. Losowanie kolejnego seedu z tego samego generatora i wybór nowej instalacji są różnymi procedurami próbkowania. [E-AOC-02]

Historyczny workflow `49176246871`, uruchomiony dla commitu `714aa163a635454c1a1762a7c441ea326d3b04dc`, ma wynik `success`; zadanie `docker-lab` obejmowało wykonanie 600 instancji, osiem warunków percepcji i osobną weryfikację. Jest to potwierdzenie konkretnego historycznego przebiegu, nie deklaracja, że cały późniejszy commit książki został wykonany w tamtym zadaniu. [AOC-CI]

Własny raport powinien zawsze podawać jednocześnie liczbę wywołań, liczbę losowań, liczbę unikatowych trajektorii i szerokość generatora. Duży pierwszy licznik nie może zasłaniać małego ostatniego.

## 13.5. Przypadki trzeci i czwarty: kompresja kontekstu oraz odmowa kompresji

Macierz percepcji obejmuje osiem syntetycznych warunków po 120 zdarzeń. W stabilnym przypadku kontekst zmalał z 38 969 do 9471 bajtów; pokazano osiem zdarzeń, a 112 pominięto w kontekście. Predyktor wykonał 114 trafnych prognoz i sześć abstencji. To pozytywny wynik redukcji reprezentacji dla tego wejścia. [E-AOC-06]

Kontrola podstawowa zmienia jednak ocenę przewagi algorytmicznej. Dokładna deduplikacja oraz kodowanie serii uzyskały po 8679 bajtów. Kandydat był więc o 792 bajty większy od prostszych odniesień. Można powiedzieć, że ograniczył kontekst wobec pełnego zapisu; nie można powiedzieć, że wygrał z najlepszą sprawdzoną prostą reprezentacją. Nie wykonano tu wywołań modelu, zatem mniejsze wejście nie jest jeszcze dowodem lepszej decyzji ani mniejszego kosztu modelowego. [E-AOC-06]

| Wejście macierzy | Pełny kontekst | Kontekst kandydata | Wynik istotny dla interpretacji |
| --- | ---: | ---: | --- |
| Stabilne powtórzenie | 38 969 B | 9471 B | 114 trafień na 114 prognoz; prostsze odniesienie ma 8679 B |
| Nagła zmiana | 39 029 B | 11 128 B | 109 trafień na 110 prognoz; zmienione zdarzenie zachowane |
| Zmienna wersja | 40 539 B | 40 539 B | Brak certyfikowanego powtórzenia, zero pominięć |
| Zmienny identyfikator śladu | 38 922 B | 38 922 B | Brak redukcji i 120 abstencji |
| Drgania czasu | 38 972 B | 38 972 B | Brak redukcji i 120 abstencji |

Źródło wszystkich wierszy: [E-AOC-06].

Wyniki zerowe są użyteczne. Pokazują, że implementacja nie usuwa automatycznie zmiany wersji albo czasu tylko po to, aby uzyskać korzystny procent kompresji. Nagła zmiana ujawnia inną granicę: predykcja może być błędna, a konstrukcja nadal zachować istotny rekord. Dobre kodowanie i doskonałe przewidywanie nie są tym samym wymaganiem.

Trzeba również precyzyjnie nazwać koszt. Macierz mierzy serializowany kontekst po przetworzeniu zdarzeń. Nie dowodzi, że źródłowych zdarzeń w ogóle nie odczytano. W odrębnym zestawie 24 sond pełna i wybrana reprezentacja miały po 1 783 889 bajtów, z zerem przewidzianych i pominiętych zdarzeń. Te dwa eksperymenty nie są sprzeczne: korzystają z różnych wejść i mierzą inne realizacje tej samej możliwości. [E-AOC-03]

## 13.6. Przypadek piąty: lepsza prognoza bez oszczędności

Próba `progression-dev-3` porównuje dwa strumienie, dwa ramiona i cztery checkpointy: 0, 8, 32 oraz 128. Daje to 16 wierszy metryk, ale tylko dwie jednostki strumieniowe. Checkpoint oznacza liczbę ukończonych partii pracy, nie liczbę pojedynczych zdarzeń. We wszystkich checkpointach oceniano te same zdarzenia; koszt obejmował pełny samowystarczalny JSON ze słownikiem. [E-AOC-04] [AOC-PLAN]

W strumieniu stochastycznym liczba trafień wzrosła z 16/31 do 30/31, a w powracającym z 17/30 do 30/30. Średnia trafności strumieni wzrosła z około 54,14% do 98,39%. Abstencje pozostawały w mianowniku możliwości prognozy. To opisowy sygnał, że pamięć pomagała przewidywać w tych dwóch przygotowanych strumieniach. [E-AOC-04]

Jednocześnie liczba bajtów pozostała niezmienna: 14 964 i 14 637 na strumień w obu ramionach. Nie pominięto żadnego źródłowego odczytu. W checkpointcie 128 średni koszt CPU wzrósł z 14 017 492,5 do 19 383 003,5 ns, czyli o około 38,28%. Raport oznacza pierwotny wynik kosztowy jako `INCONCLUSIVE`; proponowane minimum wynosiło 30 niezależnych strumieni, a dostępne były dwa. [E-AOC-04] [AOC-SUMMARY]

Ten przypadek wyznacza bardzo praktyczny sposób rozliczania pamięci. Osobno oceniamy jakość prognozy, rozmiar przekazanej reprezentacji, liczbę odczytów, koszt zastosowania stanu i koszt jego uczenia. Poprawa pierwszej wielkości nie ustanawia poprawy pozostałych. Także zapis stanu zajmuje miejsce: końcowe checkpointy w tej próbie mają 3979 i 3980 bajtów, a koszty aktualizacji są zapisane oddzielnie. [AOC-LEARNING]

W macierzy percepcji występuje dodatkowa kontrola: po wcześniejszej ekspozycji prognozy ośmiozdarzeniowej sondy są identyczne z prognozami zimnego wywołania. Tamta funkcja nie zachowuje stanu między wywołaniami. Nie należy więc przypisywać jej trwałego uczenia tylko dlatego, że dobrze wykorzystuje powtórzenia wewnątrz jednego okna. [E-AOC-06]

## 13.7. Przypadek szósty: cztery wywołania kalibrują format

Pilot modeli zawiera jeden przypadek, dwa modele i dwie reprezentacje. W czterech wywołaniach zapisano trzy odpowiedzi `ok` oraz jedną `truncated_response`. Zdarzenie ucięcia ma `decision=null`; nie zostało zamienione na domyślną decyzję. Plan ogranicza liczbę wywołań do czterech, a faza nosi jednoznaczną nazwę `FORMAT_CALIBRATION_ONLY`. Ranking możliwości ma status `NOT_CALIBRATED`. [E-AOC-05]

Status `ok` oznacza powodzenie obsługi odpowiedzi według kontraktu, nie automatycznie trafne rozstrzygnięcie zadania. Cztery wywołania nie dostarczają podstaw do ogólnego porównania modeli, odporności na zmianę danych ani skuteczności w terminie. Liczba trzech poprawnie obsłużonych odpowiedzi nie jest „75-procentową skutecznością ochrony”.

W analizie takiego pilota najpierw sprawdza się, czy oba formaty zawierają te same dopuszczone fakty, czy nie ujawniają klucza i czy timeout lub ucięcie pozostaje widocznym niepowodzeniem. Dopiero po naprawieniu transportu można zamrozić właściwy eksperyment porównawczy. Testy źródłowe sprawdzają między innymi równość faktów po dekodowaniu i brak decyzji przy ucięciu. Ich odczyt w ramach książki nie jest nowym wykonaniem tych testów. [AOC-PILOT-TEST]

## 13.8. Jak przełożyć przypadek na własną analizę partii

Najpierw należy zbudować pełną ścieżkę odniesienia, która przechowuje wszystkie dopuszczone fakty. Później można dodać reprezentację słownikową, predykcję kolejnego motywu oraz mechanizm wyboru informacji. Każda warstwa powinna mieć własną kontrolę: dokładny powrót do danych, zgodność decyzji, jawne rozliczenie kosztu i zachowanie zdarzenia odbiegającego od wzorca.

Dla partii stu kroków protokół powinien rozróżniać pamięć sprzed partii i uczenie z jej kolejnych prefiksów. Prognozę dla kroku trzeba utrwalić przed jego odsłonięciem. Aktualizacja po obserwacji jest dozwolona, jeżeli została zadeklarowana jednakowo dla porównywanych ramion. W przeciwnym razie można omyłkowo porównywać obserwatora uczącego się z przyszłości z obserwatorem zamrożonym.

Przydatny wzorzec testu znajduje się w `test_metastructure.py`: po prefiksie `ABABA` prognoza pozostaje taka sama niezależnie od tego, czy następnie nadejdzie oczekiwane `B`, czy zaskakujące `C`. Rozszerzenie przyszłego sufiksu nie powinno zmieniać zapisanych wcześniejszych prognoz. Inne kontrole oddzielają typy wartości, zachowują identyfikatory wystąpień i wymagają uwzględnienia kosztu słownika. [AOC-META-TEST]

Eksperyment kończy się kartą wyniku, która zawiera nazwę pytania, granicę informacji, jednostkę próbkowania, punkt zamrożenia, mianownik kosztu oraz jawne niepowodzenia. Jeśli karta pokazuje „lepsza prognoza, bez oszczędności”, taki wynik pozostaje wartościowy. Określa następny problem konstrukcyjny, zamiast tworzyć pozorną kwalifikację.

## 13.9. Audyt metody przed następnym przebiegiem

Przed nowym eksperymentem potrzebne są trzy osobne rejestry: rejestr wejść, rejestr decyzji oraz rejestr oceny. Pierwszy zapisuje, co i kiedy rzeczywiście było dostępne. Drugi zawiera wynik obserwatora wraz z wersją jego stanu. Trzeci dołącza prawdę i oblicza metryki po utrwaleniu decyzji. Taki podział pozwala znaleźć zarówno wyciek etykiety, jak i zwykłą pomyłkę przy łączeniu rekordów. Klucz porównania powinien identyfikować pojedyncze wystąpienie, a nie tylko powtarzalny kształt komunikatu. To propozycja organizacji kolejnego badania, nie deklaracja, że wszystkie historyczne materiały używały identycznego schematu.

Przy ocenie reprezentacji audytor najpierw sprawdza przypadek, w którym kompresja nie może się opłacić. Krótki rekord może kosztować mniej niż słownik i odwołanie do niego. Odpowiedzią powinien być jawny powrót do zapisu pełnego, z zachowaniem identycznej treści. Następnie sprawdza przypadek pozornie powtarzalny: ten sam tekst, lecz inna wersja, inny rodzic albo inny status pochodzenia. Test nie powinien wymagać korzystnego procentu redukcji. Powinien wymagać, aby istotna dla pytania różnica nie zniknęła. Takie podejście odpowiada kontrolom rekonstrukcji i fallbacku zapisanym w testach metastruktury. [AOC-META-TEST]

Przy ocenie pamięci trzeba ustalić, czy porównywane ramiona widziały tę samą historię. Stan przygotowany przez dodatkowe operacje stanowi dodatkowy zasób. Nie jest wadą eksperymentu, jeśli taki zasób jest przedmiotem badania, lecz jego koszt i pochodzenie muszą pozostać widoczne. Warto utrwalić stan początkowy, dozwolone aktualizacje i dokładnie te same sondy oceny. Jeżeli po zmianie checkpointu zmienia się także trudność sondy, nie wiadomo już, czy rośnie kompetencja obserwatora, czy tylko ułatwiono zadanie.

Przy ocenie błędu prognozy potrzebny jest rozdział między niespodzianką a utratą informacji. Niespodziewany rekord może zostać poprawnie pokazany analitykowi, mimo nietrafnej predykcji. Błąd powstaje dopiero w konkretnej warstwie: predyktor źle przewidział, selektor ukrył istotny fakt albo model źle zinterpretował pełny zestaw faktów. Jedna ogólna etykieta „porażka” utrudnia poprawę systemu. Rejestr powinien więc zachować przewidywanie sprzed obserwacji, faktycznie odebrany rekord, decyzję o jego pokazaniu oraz późniejsze rozstrzygnięcie zadania.

Następny krok to kontrola mianowników. Trafność wśród udzielonych odpowiedzi i trafność wśród wszystkich możliwości odpowiadają na różne pytania. Gdy obserwator częściej abstynuje, pierwsza wielkość może rosnąć bez poprawy drugiej. Dlatego należy publikować równocześnie liczbę możliwości, liczbę prognoz, liczbę trafień i liczbę abstencji. W próbie dwustrumieniowej ten rozdział jest zapisany bezpośrednio w polach `forecast_total`, `forecast_made` i `forecast_correct`; można go sprawdzić bez uruchamiania predyktora. [E-AOC-04]

Ostatnia kontrola dotyczy języka raportu. Słowo „zachowano” wymaga wskazania, co zachowano: bajty, wartości po dekodowaniu, odpowiedź na konkretne zapytanie czy decyzję modelu. Słowo „szybciej” wymaga początku i końca zegara. Słowo „uczenie” wymaga opisania stanu, który przechodzi między próbami. Słowo „przewaga” wymaga nazwania odniesienia. Dopiero po takim doprecyzowaniu raport nadaje się do wykorzystania przez inny zespół. Czytelnik może wtedy odtworzyć dopuszczalny wniosek, nawet jeśli nie podziela hipotezy o przyszłej wartości całej konstrukcji.

## 13.10. Ćwiczenie z rozwiązaniem

**Zadanie.** Zespół przedstawia trzy zdania: „zmniejszyliśmy koszt obserwacji o 75,7%”, „po uczeniu uzyskaliśmy 98,39%, więc mamy już przewagę operacyjną” oraz „trzy z czterech odpowiedzi dowodzą przewagi formatu”. Korzystając z przypadków rozdziału, popraw każde zdanie i wskaż brakujący pomiar.

**Rozwiązanie.** Pierwsze zdanie należy ograniczyć do stabilnego syntetycznego wejścia i bajtów kontekstu: `1 − 9471/38969 ≈ 75,70%`. Należy dodać, że prosta deduplikacja ma 8679 B, a źródłowy odczyt nie został w tym porównaniu wyeliminowany. Brakuje pomiaru całkowitego kosztu pozyskania i decyzji przy tej samej jakości. [E-AOC-06]

Drugie zdanie powinno mówić o opisowej średniej dwóch strumieni. Nie wolno pomylić `((30/31)+(30/30))/2` z dowodem na populację nowych procesów. Bajty nie zmalały, koszt CPU wzrósł, a kwalifikacja operacyjna nie została uruchomiona. Brakuje niezależnych strumieni, zamrożonego porównania i pomiaru skutku w terminie. [E-AOC-04]

Trzecie zdanie powinno opisywać kalibrację formatu: trzy odpowiedzi obsłużono, jedną ucięto. Brakuje powtarzanego, zadaniowo skalibrowanego porównania z ustalonymi mianownikami i regułą traktowania brakujących odpowiedzi. Sam protokół dwunastu ramion ma status `DESIGN_NOT_EXECUTED`, a jego główny termin pozostaje niewybrany. Zaplanowane 10 800 wywołań jest pozycją planu, nie wynikiem pomiaru. [E-AOC-05] [E-AOC-07]

## Bibliografia i źródła

- [E-AOC-01] — `validation/evidence/current/structural-proof.json`: skończony certyfikat rozróżnialności, kontrola prefiksu, granice pochodzenia.
- [E-AOC-02] i [E-AOC-03] — raport wykonanego laboratorium i osobne liczniki sond percepcji.
- [E-AOC-04], [AOC-PLAN] i [AOC-LEARNING] — wiersze pomiarów, protokół dwustrumieniowy oraz koszty uczenia.
- [E-AOC-05] — status kalibracji formatu; [AOC-PILOT-TEST] — źródłowe testy jej kontraktu.
- [E-AOC-06] — osiem przypadków percepcji, proste odniesienia i kontrola stanu między wywołaniami.
- [E-AOC-07] — niewykonany protokół porównania operacyjnego; [AOC-META-TEST] — testy porządku prognozy, rekonstrukcji i pamięci.
- [AOC-CI] — historyczny workflow laboratorium, uruchomienie `49176246871`.
- [W3C-TRACE] — W3C, *Trace Context*, Recommendation, 23 listopada 2021.
- [OTEL-LINKS] — OpenTelemetry, *Tracing API*, sekcja Link.
- [LAMPORT] — Leslie Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System*, 1978.

[E-AOC-01]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/current/structural-proof.json
[E-AOC-02]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/summary.json
[E-AOC-03]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/summary.json
[E-AOC-04]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/metrics.json
[AOC-PLAN]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/run-plan.json
[AOC-SUMMARY]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/summary.json
[AOC-LEARNING]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/learning-cost.json
[E-AOC-05]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/model-calibration-2/summary.json
[AOC-PILOT-TEST]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/tests/test_model_pilot.py
[E-AOC-06]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json
[E-AOC-07]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/labs/adaptive_observability/protocols/operational-duel-v1.json
[AOC-META-TEST]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/tests/test_metastructure.py
[AOC-CI]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/actions/runs/49176246871
[W3C-TRACE]: https://www.w3.org/TR/2021/REC-trace-context-1-20211123/
[OTEL-LINKS]: https://opentelemetry.io/docs/specs/otel/trace/api/#link
[LAMPORT]: https://lamport.azurewebsites.net/pubs/time-clocks.pdf
