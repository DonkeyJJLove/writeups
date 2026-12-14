# 05. Projekt instrumentacji oraz czas i przyczynowość

Autor: Sebastian Wieremiejczyk / DonkeyJJLove  
Metoda: predictive-observability, wersja 1.0, 2026-12-14  
Zakres: pozyskiwanie dowodów, ich dostępność i wiązanie z wykonaniem. Raport 128 partycji jest przykładem konstrukcyjnym.

## Emitować fakt tam, gdzie jest znany

Instrumentację projektujemy od miejsca powstawania wiedzy. Czytnik zna wersję danych, którą faktycznie otworzył. Agregator zna zestaw przyjętych wyników. Punkt zatwierdzenia zna efekt, który stał się widoczny. Kolektor logów wie natomiast, co odebrał. Ten ostatni fakt jest potrzebny, lecz nie zastępuje pozostałych.

Wiele problemów obserwowalności powstaje przez przesunięcie twierdzenia do komponentu, który nie może go sprawdzić. Warstwa wejściowa zapisuje wersję z konfiguracji, a analityk odczytuje ją później jako wersję faktycznie użytych danych. Zapis nie musi być fałszywy. Ma po prostu inne znaczenie niż przypisana mu interpretacja. Pierwszą poprawką bywa zmiana nazwy pola i dodanie oddzielnego receiptu odczytu.

Kontrakt instrumentu określa zdarzenie wyzwalające, obserwowany zakres, tożsamość producenta, identyfikatory obiektów i prób oraz warunki emisji. Powinien też wyjaśniać, czego instrument nie potwierdza. Receipt przyjęcia żądania nie potwierdza jego wykonania. Receipt obliczenia nie potwierdza publikacji. Receipt publikacji nie musi odtwarzać wszystkich zależności obliczenia, jeśli nie wiąże ich z wynikiem.

## Cztery czasy jednego dowodu

W modelu informacji rozdzielamy czas zdarzenia, czas odbioru, czas weryfikacji i czas użycia w decyzji. Pierwszy opisuje obserwowany proces. Drugi mówi, kiedy informacja dotarła do obserwatora. Trzeci określa, kiedy przeszła wymaganą kontrolę. Czwarty wskazuje konkretną decyzję, która z niej skorzystała. Te wartości mogą być odległe i nie powinny dzielić jednego pola timestamp.

Receipt może twierdzić, że odczyt nastąpił o 10:00, zostać dostarczony o 10:03 i zostać zweryfikowany o 10:04. Dla decyzji podjętej o 10:02 jest dowodem późniejszym. Nie można liczyć go do ówczesnego wejścia tylko dlatego, że zawiera wcześniejszy czas zdarzenia. W rekonstrukcji historycznej trzeba zachować obie perspektywy: co zaszło oraz co było wtedy wiadome.

Zegary różnych komponentów mogą mieć niepewność. Jeżeli kontrakt nie zapewnia porównywalności timestampów, lepiej zachować przedziały i częściowy porządek niż tworzyć pozornie dokładną sekwencję. Jawne powiązanie odebranego komunikatu z operacją daje relację przyczynową, której nie zastąpi sortowanie. Dokładność zapisu czasu i kompletność przyczynowości to odrębne właściwości.

## Przyczynowy wsad większy niż sto kroków

Konstrukcyjny raport przetwarza partycje 0–127. Każda może mieć kilka prób, a wyniki mogą docierać poza kolejnością. Schemat procesu zawiera czytnik, obliczenie, agregację i publikację. Wystąpienie procesu określa zbiór oczekiwanych partycji oraz docelową wersję danych. Każda próba identyfikuje własny odczyt i wynik.

Fan-out nie oznacza, że wszystkie potomne operacje mają jeden wspólny fakt pochodzenia. Każda próba potrzebuje wiązania z właściwym rodzicem i snapshotem. Fan-in wymaga dokładnego zbioru wejść. Jeśli agregator przyjął R₄₃ z drugiej próby, późniejszy sukces trzeciej próby nie zmienia automatycznie pochodzenia już zatwierdzonego agregatu.

W praktycznej reprezentacji operacja agregacji jest obiektem z manifestem rodziców. Manifest zawiera identyfikatory i wersje faktycznie użytych wyników, regułę agregacji oraz identyfikator uzyskanego produktu. Ta struktura pozwala odpowiedzieć zarówno na pytanie o pochodzenie, jak i o zakres ponownego przeliczenia. Zmiana partycji 43 dotyczy jej zależnych agregatów, a nie każdej czynności wykonanej później według zegara.

Samo trace_id pozwala grupować zdarzenia, lecz nie wyjaśnia wszystkich zależności. Wspólny identyfikator procesu nie mówi, które dwie próby były alternatywne, które wyniki zostały odrzucone i które weszły do publikacji. Potrzebne są typowane powiązania producent–produkt–konsument. Reprezentacja może je kompresować, ale musi umożliwiać odzyskanie rozróżnień wymaganych przez pytanie.

## Kompletność wymaga oczekiwanego zakresu

Odebranie 128 rekordów nie dowodzi kompletności wsadu. Mogło wystąpić powtórzenie jednej partycji i brak innej. Znany zbiór oczekiwany daje silniejszy warunek: każda partycja z manifestu ma wymagane rozstrzygnięcie, a nie tylko dowolny rekord. Rozstrzygnięciem może być wynik, kontrolowane pominięcie albo jawny błąd, zależnie od kontraktu procesu.

Manifest musi być związany z właściwą generacją. Jeżeli zbiór partycji zmienił się w czasie, kompletność względem starej listy nie rozstrzyga nowego zadania. Dlatego zapisujemy pochodzenie manifestu, jego wersję i chwilę zamknięcia. Przy źródle otwartym potrzebny jest warunek graniczny, na przykład znany offset, numer generacji albo zamknięty zakres identyfikatorów.

Publiczny E-AOC-01 osobno kontroluje, że poprawny częściowy łańcuch nie ustanawia pokrycia, a zachowany checkpoint wykrywa brak końca w zadeklarowanym modelu [1]. Źródło 0n dodatkowo jawnie ogranicza lokalne archiwum: nie ustanawia ono autentyczności producenta ani trwałości zapisu przez samo sprawdzenie łańcucha [2]. Te mechanizmy rozwiązują różne części problemu. Żadnego z nich nie należy nazywać samodzielnym dowodem kompletności całego systemu.

## Świadek braku zmiany

Najtrudniejszym przypadkiem optymalizacji bywa twierdzenie „nie trzeba ponownie czytać, ponieważ nic istotnego się nie zmieniło”. Brak nowych logów nie wystarcza: źródło mogło się zmienić bez emisji, informacja mogła utknąć w kolejce albo obserwator mógł nie obejmować właściwej zależności.

Potrzebny jest aktualny, wiarygodny token generacji obejmujący wszystkie zależności istotne dla pytania. Token nie musi mieć określonej postaci technicznej; może być rewizją, wektorem wersji lub skrótem zamkniętego zakresu. Musi jednak istnieć kontrakt, że istotna zmiana powoduje zmianę tokenu, a jego odczyt rzeczywiście dotyczy aktualnego stanu. Stary wpis cache jest informacją o przeszłości.

Nawet świeży token nie rozwiązuje wyścigu między sprawdzeniem a wykonaniem. Jeśli po weryfikacji generacji G źródło przechodzi do G+1, a operacja używa nowego stanu, decyzja oparta na G nie dotyczy wykonanego skutku. Konieczne jest atomowe związanie sprawdzonej wersji z wykonaniem: na przykład operacja na przypiętym snapshotcie albo warunkowe zatwierdzenie odrzucające zmianę generacji. Mechanizm należy dobrać do własnego systemu i sprawdzić jego rzeczywisty kontrakt.

Dowód pominięcia powinien więc wskazywać pytanie, pominięty odczyt, świeży token, zakres zależności oraz powiązanie z efektem. Jeśli któryś z tych elementów jest nieznany, pominięcie może pozostać hipotezą optymalizacyjną, ale nie powinno być opisane jako zachowujące gwarancję. Ta sama zasada dotyczy cache metastruktury oraz jej obserwatora nadrzędnego.

## Przypadek potwierdzony: modelowy czas w 0n

E-0N-01 jest nowym wykonaniem istniejącego, czystego zestawu tests/test_studio_temporal.py z publicznego 0n przy commicie 09e12648928c26bdfd46d57862b8f630b7c89d5d [3]. W izolowanym podzbiorze siedmiu dokładnych plików uruchomiono polecenie python -B -m unittest discover -s tests -p test_studio_temporal.py -v. Wszystkie 24 testy zakończyły się powodzeniem przy Pythonie 3.12.16; kod wyjścia wyniósł zero. Git blob SHA plików sprawdzono przed uruchomieniem, a ich niezmienność po wykonaniu.

Jeden z testów deklaruje cztery zadania: przygotowanie o czasie 2, szybką gałąź o czasie 3, wolną o czasie 8 i połączenie o czasie 1. Przy jawnych zależnościach zakończenie–rozpoczęcie wynik modelu wynosi 11 sekund. Zmiana deklarowanej szybkiej gałęzi na 12 sekund daje 15 sekund i zmienia gałąź wyznaczającą początek połączenia. To potwierdzony test obliczeń na modelu [3][4].

Liczby 11 i 15 nie są pomiarami fizycznego czasu zadań. Kod nie uruchamia tych zadań, nie przydziela zasobów i nie mierzy kolejki wykonawczej. Dokumentacja TEMPORAL_RELATIONS opisuje analizę deklarowanych ograniczeń oraz zachowanie UNKNOWN, blokady nieaktualnych rewizji i brak automatycznych zależności z geometrii [5]. Oddzielenie modelu od procesu pozwala używać obliczenia bez nadawania mu nieuprawnionej rangi.

W tym samym pakiecie testów znajduje się 500-węzłowy łańcuch deklarowanych zależności, kontrola nieznanych czasów, przepełnień i czystości scenariusza. Potwierdzenie tych asercji jest dowodem zachowania implementacji na określonych przypadkach. Nie stanowi testu wydajności produkcyjnego planisty ani dowodu, że dowolny system da się bezbłędnie opisać takimi ograniczeniami.

## Przypadek potwierdzony: późniejsze okno kosztuje czas

E-SEM-04 dokumentuje dostępność sygnału w C16C [6]. W głównym przydziale 283 z 419 przypadków zażądało późniejszego okna, a 136 zakończyło obserwację po 12 sekundach. Opublikowana średnia wynosi około 20,105 sekundy. Rachunek (136·12 + 283·24)/419 odtwarza tę wartość.

To arytmetyka wynikająca z polityki dostępności okien. Nie jest pomiarem opóźnienia od sensora do operatora w produkcji. Nie obejmuje automatycznie kolejek, kosztu obliczeń ani czasu dostarczenia alertu. Nie oznacza też, że retrospektywne źródło fizycznie nie wykonało pozostałych pomiarów. Protokół wyraźnie odróżnia żądanie późnego okna od końcowego alarmu [7].

Dodatkowa informacja poprawia rozstrzygnięcie kosztem późniejszej dostępności. Jeśli termin operacyjny wynosi 12 sekund, wynik z 24 sekund odpowiada na inne pytanie czasowe. System może wtedy zwrócić wstępne podejrzenie, pozostać nierozstrzygnięty albo zastosować inną politykę. Wybór należy zapisać przed oceną, ponieważ zmiana definicji terminu po eksperymencie ukrywa koszt.

## Kontrprzykład: pewność po fakcie

Załóżmy, że o 12:00 obserwator wybrał mały kontekst bez receiptu partycji 43. O 12:01 publikacja została zatwierdzona. O 12:02 dotarł komplet dowodów, z których wynika, że wynik był prawidłowy. Raport mówiący „decyzja została potwierdzona pełnym dowodem” jest nieprecyzyjny. Pełny dowód potwierdza późniejszą ocenę skutku, nie ówczesną podstawę wyboru.

Poprawna rekonstrukcja przechowuje dwie osie: historię procesu oraz historię wiedzy. W pierwszej wynik może być prawidłowy. W drugiej obserwator może przekroczyć własny kontrakt, decydując bez wymaganego faktu. Te osie pomagają uniknąć zarówno niesłusznego przypisania winy za poprawny proces, jak i niesłusznego uznania szczęśliwego wyniku za dowód dobrej metody.

## Obserwacja samego kanału

Brak receiptu może mieć kilka przyczyn: czynność nie nastąpiła, producent nie wyemitował zapisu, transport go opóźnia albo obserwator go nie przyjął. Te historie mogą wyglądać identycznie z perspektywy końcowej bazy. Dlatego instrumentacja wymaga również małego zestawu faktów o własnym kanale: zakresu oczekiwanych producentów, pozycji odbioru i jawnego zamknięcia określonej partii.

Nie chodzi o dodawanie drugiego pełnego strumienia opisującego pierwszy. Często wystarczy manifest liczby i tożsamości oczekiwanych elementów, monotoniczna pozycja źródła oraz informacja o przerwach. Właściwy wybór zależy od kontraktu. Sam heartbeat potwierdza pewien kontakt z producentem, ale nie dowodzi, że wszystkie zdarzenia procesu zostały zapisane.

Przy odbudowie obserwatora z checkpointu trzeba znać granicę przetworzenia. Odpowiedź uzyskana po odczytaniu starego checkpointu może być poprawna dla jego prefiksu, lecz nieaktualna dla bieżącego procesu. Dopiero dogonienie wymaganej pozycji i sprawdzenie wersji zależności pozwala nadać jej aktualny zakres. Sam fakt zakończenia odtwarzania pliku nie ustala, do jakiej chwili wiedza jest kompletna.

W praktycznym panelu warto więc pokazać oddzielnie stan procesu i stan kanału dowodowego. Proces może działać prawidłowo, podczas gdy obserwator pozostaje opóźniony. Kanał może działać prawidłowo i wiernie raportować błąd procesu. Rozdzielenie tych przypadków pomaga wybrać właściwą naprawę i zapobiega traktowaniu braku wiedzy jako dowodu prawidłowości.

## Koszt instrumentacji i granica rekurencji

Nowy receipt ma koszt wytworzenia, przesłania, przechowania, indeksowania i sprawdzenia. Więcej szczegółów może zmniejszać koszt późniejszej analizy, ale zwiększać koszt działania procesu. Pomiar powinien objąć obie strony. Jeżeli źródło nadal emituje wszystko, a obserwator tylko czyta mniej, raportujemy oszczędność odczytu. Jeżeli generowanie faktu zostało rzeczywiście pominięte na podstawie wiarygodnego świadka, możemy badać osobno oszczędność emisji.

Obserwator instrumentacji również wymaga danych. Zamiast budować nieskończony łańcuch obserwatorów, ustalamy niewielki rdzeń weryfikacji, budżet audytu i warunki uruchomienia pełnej kontroli. Wyższa warstwa może sprawdzać próbkę dowodów, świeżość generacji oraz zgodność decyzji z pełnym wariantem. Jej własny koszt wchodzi do bilansu.

Produktem projektu jest mapa miejsc wiedzy, schemat receiptów, manifest oczekiwanego zakresu, model przyczynowości i plan pomiaru kosztu. Warunek rozstrzygnięcia wymaga właściwych wersji, kompletnego zakresu oraz dostępności dowodu przed terminem. W optymalizacji z pominięciem dochodzą świeży token i atomowe związanie z efektem.

## Ćwiczenie z rozwiązaniem

**Zadanie.** Cache zawiera odpowiedź dla generacji G. Czytnik potwierdza G o 10:00, decyzja zapada o 10:01, a publikacja o 10:02 odczytuje bieżące źródło. Między 10:01 a 10:02 źródło zmienia się na G+1. Czy poprawność cache dla G uzasadnia publikację? Zaproponuj brakujący warunek.

**Rozwiązanie.** Poprawność cache dotyczy G. Publikacja korzystająca z G+1 nie jest związana z tą samą podstawą. Potrzebny jest przypięty snapshot G albo atomowy warunek zatwierdzenia sprawdzający generację używaną przez operację. W razie zmiany należy uzyskać nową podstawę decyzji lub zachować nierozstrzygnięcie zgodnie z kontraktem.

Receipt odczytany po publikacji może wyjaśnić, co rzeczywiście użyto, ale nie usuwa wcześniejszej luki. Zapis dowodu pominięcia powinien wskazywać zarówno świeżość tokenu, jak i sposób związania ze skutkiem. Sama krótka różnica czasu między sprawdzeniem a użyciem nie stanowi gwarancji. Przykład jest konstrukcją projektową służącą analizie wyścigu.

## Źródła przypięte do wersji

1. [E-AOC-01: structural-proof.json, ai-observability-cyclometer@3126a7059e9420461f9697f35c01369f6e492d2b](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/current/structural-proof.json).
2. [Zakres lokalnego archiwum: src/lion_polyhedral/evidence.py, 0n@09e12648928c26bdfd46d57862b8f630b7c89d5d](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/src/lion_polyhedral/evidence.py).
3. [E-0N-01: tests/test_studio_temporal.py, ten sam commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/tests/test_studio_temporal.py). [Receipt wykonania E-0N-01](../evidence/0n-temporal/receipt.json) dokumentuje 24/24, środowisko, polecenie, stdout/stderr i skróty dokładnych źródeł.
4. [Implementacja: src/lion_studio/temporal.py, ten sam commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/src/lion_studio/temporal.py).
5. [Kontrakt obliczeń: docs/TEMPORAL_RELATIONS.md, ten sam commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/docs/TEMPORAL_RELATIONS.md).
6. [E-SEM-04: cycle16/results_C/timing_and_audit.json, do-t-semantic-cyclometer@98762b6fcec335c9ca3340ed5956e42c76e6fe48](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/timing_and_audit.json).
7. [Protokół drugiego okna: cycle16/PROTOKOL_C.md, ten sam commit semantycznego cyklometru](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/PROTOKOL_C.md).
