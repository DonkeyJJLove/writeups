# 12. Projektowanie eksperymentów

Eksperyment powinien rozdzielać konkurencyjne wyjaśnienia wyniku. Jeśli nowy obserwator ma więcej informacji, większą pamięć i inny model, jego lepsza odpowiedź nie wskazuje jeszcze, który element pomógł. Architektura badania służy wyznaczeniu tych różnic, utrwaleniu warunków oraz przygotowaniu przypadków, które mogą obalić badaną tezę.

Ten rozdział dotyczy organizacji danych, ramion, pamięci i falsyfikatorów. Rachunek niepewności oraz szczegółowe zasady kwalifikacji statystycznej wymagają osobnego omówienia. Tutaj ustalamy, co jest jednostką obserwacji i co naprawdę porównujemy, aby późniejsze obliczenia dotyczyły właściwego eksperymentu.

## 1. Zacznij od tezy, którą da się obalić

Zdanie „metastruktura poprawia obserwowalność” obejmuje zbyt wiele mechanizmów. Możemy sprawdzać, czy nowy kanał rozdziela wcześniej identyczne obserwacje, czy reprezentacja zachowuje odpowiedzi, czy selektor zmniejsza koszt albo czy pamięć poprawia wybór następnego pomiaru. Każda z tych tez wymaga innego kontrastu.

W karcie eksperymentu zapisujemy pytanie, domenę, jednostkę, moment decyzji i warunek porażki. Przykładowa teza konstrukcyjna brzmi: „przy tym samym zestawie zdarzeń i zadaniu o kompletność indeks pochodzenia zmniejsza liczbę odczytów, zachowując odpowiedź pełnej procedury”. Nie obejmuje ona automatycznie lepszej diagnozy przyczyny ani mniejszych kosztów emisji danych.

Osobno zapisujemy, co obali tezę. Może to być choć jeden przypadek utraty wymaganej relacji dla dokładnego kontraktu albo brak zakładanej przewagi kosztowej według wcześniej wybranej miary. W przypadku metod przybliżonych trzeba określić dopuszczalne błędy i pokrycie. Ich późniejsze liczenie nie naprawi niejasnego kryterium.

Warto od razu napisać zdanie, które będzie można opublikować po wyniku negatywnym. Jeżeli autor nie potrafi opisać takiego wyniku bez zmiany pytania, teza prawdopodobnie nie jest jeszcze dostatecznie konkretna.

## 2. Wykonane laboratorium pokazuje granice wniosku

E-AOC-02 to publiczne podsumowanie kampanii w AI Observability Cyclometer, zachowane w commicie 3126a7059e9420461f9697f35c01369f6e492d2b pod ścieżką validation/evidence/adaptive-lab/docker-49176246871/run/summary.json [1]. Raport obejmuje 600 seedów, 14 424 rzeczywiste wywołania przez loopback HTTP oraz 30 bazowych trajektorii domenowych.

GitHub potwierdza historyczny run 49176246871 i job 151278332487 jako completed/success, dla źródła 714aa163a635454c1a1762a7c441ea326d3b04dc [2]. To dowód wykonania określonego stanowiska, a nie tylko obecności testów w repozytorium. Podczas tworzenia książki odczytano te dane; nie przeprowadzono nowej kampanii.

Raport pokazuje identyczne obserwacje O0 i różne O1 przy odmiennych wykonanych skutkach w kontrolowanym silniku. Jednocześnie O2 było aliasem O1, a liczba wywołań modelu wynosiła zero. Wnioski o niezależnej przewadze nad innym tracingiem albo o skuteczności konkretnego LLM wykraczałyby poza architekturę tej kampanii.

600 seedów nie oznacza 600 niezależnych rodzin procesów. Bazowe trajektorie powstały z kombinacji dwóch zasobów, pięciu wartości wejścia i trzech wyników workera. To dobry przykład, dlaczego w protokole trzeba opisać zarówno liczbę wykonań, jak i rzeczywiste źródła różnorodności.

## 3. Oddziel informację, reprezentację i uczenie

Podstawowy układ porównań powinien rozdzielać co najmniej trzy pytania. Pierwsze dotyczy informacji: co zmienia dodanie brakującej relacji? Drugie dotyczy reprezentacji: co zmienia uporządkowanie tej samej informacji? Trzecie dotyczy pamięci: co zmienia dopuszczone doświadczenie przy tym samym kodzie i pytaniu?

| Porównanie projektowe | Co pozostaje wspólne | Co celowo się różni |
| --- | --- | --- |
| Kanał ograniczony i rozszerzony | zadanie, silnik odpowiedzi | dostępne fakty |
| Pełny zapis i indeks | fakty, pytania, termin | organizacja informacji |
| Deduplikacja i selekcja predykcyjna | źródło, zakres odtwarzania | mechanizm redukcji |
| Pamięć zamrożona i aktualizowana | punkt startowy, próby oceny | dozwolone aktualizacje |
| Dwa modele | informacja, narzędzia, kontrakt | model odpowiedzi |

Tabela przedstawia plan, a nie wyniki wykonanych eksperymentów. Nie wszystkie kontrasty muszą być badane w pierwszej kampanii. Trzeba jednak wskazać, które pozostają poza zakresem. Porównanie całych systemów może być użyteczne operacyjnie, ale nie identyfikuje samo przyczyny przewagi.

E-AOC-06 pokazuje wartość uwzględnienia deduplikacji, która w stabilnym przypadku daje mniejszy zapis niż wariant predykcyjny [3]. Pominięcie tej bazy pozostawiłoby tylko łatwe porównanie z pełnym kontekstem. Silny prosty konkurent chroni eksperyment przed przypisaniem złożonemu mechanizmowi korzyści dostępnej znacznie taniej.

## 4. Podziel dane według pochodzenia

Podział przypadkowych rekordów bywa niewystarczający. Zdarzenia z jednego wykonania dzielą identyfikatory, warunki i przyczynę wyniku. Jeśli trafią do różnych części zbioru, model może rozpoznać znany proces zamiast nauczyć się reguły przydatnej dla nowych procesów. Podział powinien uwzględniać jednostkę, na którą chcemy przenosić wniosek.

W badaniu nowej rodziny procesów oddzielamy całe rodziny. W badaniu przyszłości stosujemy odpowiednią granicę czasu, zachowując historię dostępną przed nią. W ocenie adaptacji oddzielamy strumienie i ich pamięci. Przekształcenia tego samego przypadku pozostają w tej samej grupie pochodzenia, chyba że świadomie badamy inne, węższe pytanie.

Zbiór rozwojowy służy projektowaniu. Zbiór kalibracyjny służy ustaleniu parametrów przewidzianych w protokole. Zbiór oceny służy sprawdzeniu zamrożonej konfiguracji. Gdy wynik oceny zostaje wykorzystany do poprawki, ten materiał staje się częścią historii rozwoju. Nie może bez dodatkowego uzasadnienia dalej udawać niezależnej próby.

Podział zapisujemy jako listę identyfikatorów i regułę pochodzenia. Dzięki temu późniejsza kontrola może wykryć przeciek przez wspólny artefakt, powtórzenie scenariusza albo próbę z tej samej konfiguracji fizycznej. Sama deklaracja procentowego podziału danych nie zapewnia takiej kontroli.

## 5. Prawda referencyjna i dostępność informacji

Prawda referencyjna powinna powstawać niezależnie od odpowiedzi ocenianego obserwatora. W kontrolowanym silniku może pochodzić ze stanu końcowego i wykonanych przejść. W danych rzeczywistych może wynikać z późniejszego audytu, pomiaru referencyjnego lub uzgodnionych etykiet. Każda podstawa ma własne ograniczenia, które należą do opisu eksperymentu.

Obserwator dostaje tylko informacje dostępne przed terminem decyzji. Rejestrujemy czas zdarzenia oraz czas jego udostępnienia. Późniejsze potwierdzenie może zmienić ocenę dawnej prognozy, lecz nie należy do jej ówczesnego wejścia. Ten warunek dotyczy także pamięci, indeksów i pomocniczych opisów.

E-AOC-01 zawiera kontrolę 1224 grup wspólnej przeszłości oraz sprawdzenie, że przyszłe różnice nie zmieniają wcześniejszej projekcji [4]. Skończony certyfikat obejmuje 1728 wykonań, a dokumentacja rozróżnia rozwój od wskazanego zakresu sprawdzania [5]. Są to wyniki konkretnego modelu, nie automatyczna gwarancja każdego przyszłego dostawcy danych.

Praktyczny test przecieku tworzy parę przypadków identycznych do pewnego momentu, ale różnych później. Ich wejścia do obserwatora przed rozgałęzieniem muszą być identyczne, z uwzględnieniem pamięci i metadanych. Jeśli różnią się już wcześniej, trzeba wyjaśnić źródło tej wiedzy, zanim zinterpretuje się wysoką trafność.

## 6. Pamięć i kolejność należą do protokołu

Adaptacyjny obserwator powinien najpierw utrwalić prognozę oraz identyfikację stanu, potem otrzymać bieżącą obserwację, zostać oceniony i dopiero wtedy wykonać dozwoloną aktualizację. Przestawienie tych kroków tworzy możliwość oceniania odpowiedzi po zobaczeniu wyniku. Chronologia jest częścią eksperymentu, a nie szczegółem implementacji.

Ramiona zaczynają z uzgodnionego, porównywalnego stanu. Jeżeli badamy wpływ pamięci, jedna konfiguracja może się aktualizować, a druga pozostawać zamrożona. Nie można jednak dopuścić, by aktualizacje jednej gałęzi trafiały do wspólnego magazynu drugiej. Dotyczy to także cache, indeksów i ręcznych notatek użytych później przez operatora.

Próby kontrolne przy różnych punktach doświadczenia powinny mieć porównywalną trudność. W przeciwnym razie pozorna poprawa może wynikać z łatwiejszych przypadków. Sekwencja doświadczeń i sposób wyboru prób muszą zostać zapisane przed analizą efektu.

Protokół E-AOC-07 wymienia kolejność prognozy, utrwalenia stanu, obserwacji, oceny i aktualizacji oraz zakazuje dostarczania obserwatorowi informacji z wyroczni [6]. Jest to jednak dokument projektowy o statusie DESIGN_NOT_EXECUTED. Obecność właściwej reguły w planie nie dowodzi, że pełne badanie już ją zrealizowało.

## 7. Falsyfikatory przygotuj przed wynikami

Dobrą rodzinę falsyfikatorów budujemy z wymaganych rozróżnień. Dla pochodzenia potrzebne są podobne wyniki z różnych prób. Dla terminowości potrzebny jest poprawny dowód dostarczony za późno. Dla kompletności potrzebne są komunikaty sukcesu bez rozstrzygającej relacji do wymaganego zbioru obiektów. Wszystkie te przypadki mogą być bezpiecznymi konstrukcjami we własnym symulatorze.

Dodajemy zmiany, które powinny zachować odpowiedź, takie jak spójna zamiana technicznych nazw. Dodajemy też zmiany, które powinny ją zmienić, oraz przypadki, w których poprawne jest nierozstrzygnięcie. Taka trójka chroni zarówno przed kruchością reprezentacji, jak i przed obserwatorem odpowiadającym zbyt pewnie.

Ważne są przypadki niosące koszt. Nieznana wersja, utracony pomiar i brak możliwości zakończenia przed terminem muszą zostać uwzględnione w rachunku pokrycia. Nie należy po zakończeniu kampanii przenosić ich do kategorii „poza zadaniem”, jeśli mieściły się w pierwotnej specyfikacji.

Falsyfikatorem konkretnej tezy o selekcji może być obowiązek powrotu do pełnego odczytu. Jeżeli system ten obowiązek spełnia, chroni jakość, choć nie osiąga oszczędności. Dlatego jedna próba może dostarczyć pozytywnego wyniku dla zachowania informacji i negatywnego dla kosztu. Protokół powinien przewidywać oba rozstrzygnięcia.

## 8. Plan, wykonanie i archiwum to różne obiekty

Pakiet eksperymentu powinien zawierać zamrożony protokół, identyfikację kodu, manifest danych, konfigurację, stan początkowy, plan podziału oraz sposób niezależnego sprawdzenia wyników. Po wykonaniu dodajemy identyfikację środowiska, logi przebiegu, statusy zakończenia i surowe pomiary. Raport jest interpretacją tego pakietu.

Napisany test potwierdza istnienie sprawdzenia w kodzie. Udany job potwierdza wykonanie określonej ścieżki w określonym środowisku. Przypięty raport pozwala później zbadać liczby. Żaden z tych obiektów osobno nie uzasadnia wszystkich tez. Szczególnie ważne jest ustalenie, czy job uruchomił interesującą kampanię, czy tylko sprawdził format plików.

E-AOC-07 planuje 12 ramion i 10 800 wywołań obserwatora przy podanych założeniach planistycznych [6]. Są to liczby planu. Dokument pozostawia kwalifikację głównych tez jako NOT_RUN, a podstawowy termin decyzji nie jest jeszcze ustalony. Nie wolno połączyć tych liczb z udanym runem E-AOC-02 i ogłosić wykonania całego planu.

Archiwum powinno zachować tę różnicę wprost. Późniejszy commit przechowujący raport nie zmienia commita, z którego wykonano test. Jeśli kod zostaje poprawiony po kampanii, nowa wersja potrzebuje własnego sprawdzenia dla tez zależnych od tej poprawki.

## 9. Przeprowadź przegląd instrumentacji

Przed główną oceną warto wykonać mały przegląd instrumentacji. Sprawdzamy, czy liczniki mają właściwe jednostki, czy każda próba ma identyfikator, czy błędy są zapisywane i czy wyjścia obserwatora łączą się z odpowiednią prawdą referencyjną. To etap rozwojowy; jego przypadki nie powinny później pozorować świeżej, niezależnej oceny.

Przegląd powinien obejmować kontrolowany błąd. Jeżeli usunięcie wymaganego wyniku nadal kończy się zielonym raportem, trzeba ustalić, czy problem leży w obserwatorze, w wyroczni, czy w agregacji statusów. Test musi być zdolny do niepowodzenia z właściwego powodu.

Sprawdzamy również, czy brak pliku, przerwany proces albo pusta próbka nie są interpretowane jako zero błędów. Zero wykrytych pomyłek ma sens dopiero przy znanym mianowniku i wykonanej ścieżce. Licznik zaplanowanych przypadków nie może zastępować licznika przypadków rzeczywiście zakończonych.

Niezależne przeliczenie raportów jest przydatną kontrolą arytmetyczną. Nie odtwarza jednak zachowania modelu ani środowiska. W pakiecie zapisujemy osobno ponowne policzenie liczb z istniejących danych i ponowne wykonanie eksperymentu. To rozróżnienie pozwala innemu badaczowi wiedzieć, którą warstwę dowodu faktycznie sprawdzono.

## 10. Warunki zakończenia badania

PASS przypisujemy konkretnej tezie, dla której protokół został wykonany, dane są kompletne w wymaganym zakresie, a warunki jakości i kosztu zostały spełnione. Ogólny sukces procesu technicznego nie zastępuje oceny tych warunków. Kampania może zakończyć się poprawnie i zarazem obalić hipotezę o przewadze.

FAIL oznacza wykazane naruszenie kryterium lub nieprawidłowość unieważniającą dane. W drugim przypadku trzeba nazwać warstwę: awaria instrumentacji nie jest automatycznie porażką modelu. Jest porażką uzyskania zaplanowanego dowodu i wymaga naprawy przed dalszym wnioskowaniem.

INCONCLUSIVE stosujemy, gdy badanie nie rozdziela wyjaśnień, brakuje istotnych przypadków, prawda referencyjna jest niepewna albo nie wykonano koniecznego ramienia. NOT_RUN opisuje jeszcze inny stan: brak wykonania. Rozróżnienie tych etykiet chroni plan badań przed zamianą w pozorny katalog potwierdzonych rezultatów.

Po analizie sporządzamy listę tez utrzymanych, obalonych i otwartych. Kolejny eksperyment wybieramy według najważniejszej nierozstrzygniętej zależności. Nie musi to być największa kampania. Czasem jeden dobrze zaprojektowany kontrprzykład wyjaśnia więcej niż powtórzenie tysięcy podobnych przebiegów.

## 11. Ćwiczenie z rozwiązaniem

**Konstrukcja dydaktyczna.** Dostępnych jest dwanaście strumieni należących do trzech rodzin procesów, po cztery w każdej. Każdy strumień zawiera wiele zdarzeń i kilka przekształconych kopii tych samych przypadków. Celem jest sprawdzenie transferu do nieznanej rodziny. Czy wystarczy losowo przydzielić 80% zdarzeń do rozwoju i 20% do oceny?

Nie. Taki podział może umieścić ten sam proces i jego kopie po obu stronach granicy. Dla celu transferowego trzeba odseparować całe rodziny. Przykładowy plan przeznacza dwie rodziny na rozwój i kalibrację, a trzecią na zamrożoną ocenę. Wszystkie kopie jednego przypadku pozostają w tej samej grupie.

Ten plan ma wyraźne ograniczenie: pojedyncza odłożona rodzina nie wystarcza do szerokiego twierdzenia o wszystkich nowych rodzinach. Wynik należy opisać jako transfer do tej konkretnej rodziny. Szersze badanie wymaga dodatkowych niezależnych rodzin lub wcześniej zaprojektowanej procedury obejmującej ich zróżnicowanie.

Druga część: obserwator adaptacyjny po ocenie pierwszego strumienia zachowuje pamięć, a baza zaczyna każdy strumień od zera. Czy porównanie izoluje wartość reguły aktualizacji? Nie, jeśli różne warunki startowe nie były celem kontrastu. Należy uzgodnić punkt początkowy i sposób resetu albo jawnie nazwać badanie porównaniem całych, asymetrycznych systemów.

Trzecia część odwołuje się do E-AOC-07. Czy zaplanowane 10 800 wywołań można wpisać do tabeli wykonanych prób? Nie. Pole DESIGN_NOT_EXECUTED oraz statusy NOT_RUN wskazują plan. Dopiero identyfikacja wykonania, właściwych wejść i rzeczywistych rezultatów pozwoli zmienić tę kwalifikację.

## Bibliografia i przypięte źródła

1. **E-AOC-02.** DonkeyJJLove/ai-observability-cyclometer, commit **3126a7059e9420461f9697f35c01369f6e492d2b**, [validation/evidence/adaptive-lab/docker-49176246871/run/summary.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/summary.json).
2. [Run 49176246871, job 151278332487](https://github.com/DonkeyJJLove/ai-observability-cyclometer/actions/runs/49176246871/job/151278332487), head **714aa163a635454c1a1762a7c441ea326d3b04dc**, completed/success; [ci-verification.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/ci-verification.json).
3. **E-AOC-06.** To samo repozytorium i commit archiwum, [validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json).
4. **E-AOC-01.** To samo repozytorium i commit, [validation/evidence/current/structural-proof.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/current/structural-proof.json).
5. To samo repozytorium i commit, [docs/STRUCTURAL_ADVANTAGE.md](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/docs/STRUCTURAL_ADVANTAGE.md). Zakres pytań, skończony świat i ograniczenia certyfikacji.
6. **E-AOC-07, DESIGN_NOT_EXECUTED.** To samo repozytorium i commit, [labs/adaptive_observability/protocols/operational-duel-v1.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/labs/adaptive_observability/protocols/operational-duel-v1.json).

