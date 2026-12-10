# Protokół PoC amplifikacji pracy wewnętrznej

Data: 10.12.2026. Zapis przed pomiarami. Cel: wykonać i policzyć rzeczywistą dodatkową pracę po jednej zwykłej, zaufanej zmianie uprawnień w lokalnym silniku autoryzacji. Wszystkie dane są syntetyczne. Jeden proces i jeden wątek; brak gniazd sieciowych, klientów zewnętrznych, generatora ruchu, wyszukiwania przeciążających wejść lub harmonogramów. Stałe instancje i skończona liczba prób. Wniosek ma dotyczyć amplifikacji pracy, bez nazywania wyniku wykonanym DDoS.

## Kontrakt

Jeden syntetyczny użytkownik odczytuje dokumenty repozytorium. Dokument d ma lokalny zakaz deny[d], bezpośrednią zgodę direct[d] i ośmiobitową maskę grup ACL acl[d]. Użytkownik ma bieżącą ośmiobitową maskę członkostw M. Dokładna decyzja: allow(d)=(!deny[d]) && (direct[d] || ((acl[d]&M)!=0)). Udany Query odczytuje osiem syntetycznych słów uint64 dokumentu i zwraca ich XOR; DENY zwraca odrębny bool false i digest0. XOR nie jest skrótem kryptograficznym.

Zmiana administracyjna kończy się przed następnym Query. Query i odczyt dokumentu są atomowe; brak równoległych zmian. Każde Query po zakończeniu aktualizacji ma odpowiadać nowemu stanowi. Kontrakt nie wymaga natychmiastowego odświeżenia nieużywanego cache. Wszystkie poprawnie dozwolone operacje muszą być wykonane; odmowy porównywane równie dokładnie jak zgody. Nie ma losowego pomijania pracy.

## Dane i kontrolowana zmienna

N=65536 dokumentów we wszystkich przypadkach. M początkowo zawiera grupy0,1,7. Grupa7 nie występuje w żadnym ACL. Ziarna1729,2718,31415. Liczba K dokumentów, w których ACL występuje grupa0, ma z góry ustalone wartości64,1024,16384. K jest jedyną zmienną rozmiaru zależnej części; całkowite N pozostaje stałe.

Doc0 zawsze należy do zależnego zbioru i ma wyłącznie acl=bit0, direct=false, deny=false. Pozostałe identyfikatory zależnego zbioru wybierane są neutralną permutacją z ziarna; zbiory dla rosnącego K są zagnieżdżone. W obrębie K: pierwsza połowa ma wyłącznie grant grupy0, następna jedna czwarta ma grant grup0 i1, następna jedna ósma ma grant grupy0 i dodatkowe direct=true, ostatnia jedna ósma ma grant grupy0 i deny=true. Początkowa zgoda istnieje dla7K/8 dokumentów zależnych. Po odwołaniu grupy0 zmienia się dokładnie K/2 decyzji.

Dokumenty poza zależnym zbiorem mają neutralnie wylosowane ACL wyłącznie z grup1..6 i lokalne flagi; nigdy grup0 ani7. Payload dokumentu zależy od seed i id, a nie od K. Nie dostrajać rozkładu ani wybierać ziarna na podstawie czasu wykonania. Zapisać wszystkie początkowe dane i kolejność zapytań.

## Cztery pojedyncze zdarzenia

SHARED_REVOKE: usuń grupę0 z członkostw. U=1 zmieniony fakt, K powiązanych ACL, L=K/2 zmienionych decyzji.

LOCAL_DENY: ustaw deny[0]=true. U=1, L=1.

UNUSED_REVOKE: usuń grupę7 z członkostw. U=1, K_zdarzenia=0, L=0.

NOOP: przypisz aktualną maskę M bez zmiany. U=0, L=0. Ilorazy z U=0 mają być oznaczone jako nieokreślone, nie liczone przez podstawienie1.

Każda próba zaczyna się od równoważnej początkowej migawki. Każda zawiera jedno zdarzenie, bez pętli zmian służącej utrzymywaniu przeciążenia. Odtworzenie migawki jest osobno rozliczane poza czasem zdarzenia.

## Trzy implementacje

EAGER_INDEXED: materializuje decyzje wszystkich dokumentów. Ma odwrotny indeks grupa->dokumenty. Indeks obejmuje dokładnie grupy zapisane w ACL, z pominięciem dokumentów z direct=true lub deny=true, ponieważ te grupy nie wpływają na wynik przy niezmienionych lokalnych flagach. Członkostwo zmieniane jest tylko dla grup0 albo7; LOCAL_DENY dotyczy doc0. Po LOCAL_DENY indeks może zachować konserwatywny wpis doc0 (dalszych zdarzeń w tej próbie nie ma); musi być to opisane, a nie przedstawione jako ogólny dynamiczny indeks. SHARED_REVOKE przechodzi dokładnie po3K/4 kandydatach, przelicza każdy raz i zapisuje wyłącznie zmienione wyniki. Nie skanuje niepowiązanych dokumentów. Query czyta aktualny materializowany bool i payload przy zgodzie.

DIRECT_FACTORED: przechowuje bieżące członkostwa i lokalne fakty dokumentów. Aktualizacja zmienia tylko fakt źródłowy. Query bezpośrednio wyznacza pełną formułę z bieżących danych. Brak cache decyzji i odwrotnych indeksów.

VERSION_LAZY: posiada początkowo zweryfikowane certyfikaty. Certyfikat wiąże bool z wersją lokalną dokumentu i wersjami grup potrzebnymi w aktualnej gałęzi formuły. Dla local deny/direct grant wystarcza wersja dokumentu; w pozostałych przypadkach sprawdzane są wersje grup występujących w ACL. Zmiana członkostwa aktualizuje tylko źródło i wersję danej grupy. Zmiana deny aktualizuje wersję dokumentu. Query odświeża niezgodny certyfikat dokładną formułą; bez globalnego przechodzenia po cache podczas zdarzenia.

## Jawne późniejsze użycia

Po zdarzeniu wykonaj jedną z trzech uprzednio ustalonych ścieżek: Q=0, Q=64 albo Q=N. Dla Q=64 pierwsza połowa jest stałą próbką32 dokumentów zależnych od grupy0, druga połowa stałą próbką32 pozostałych; brak dobierania na podstawie kosztu lub poprawności. Dla Q=N użyj jednej neutralnej permutacji całego zbioru. Każda metoda ma identyczną ścieżkę. Pełne odczytanie N dokumentów jest osobnym zadanym obciążeniem, nie obowiązkiem po każdej zmianie.

Koszt horyzontu to aktualizacja plus dokładnie zadane Q zapytań. Nie utożsamiać taniej aktualizacji lazy z usunięciem pracy odroczonej do Query.

## Próby i zegary

9 zestawów danych (3K×3seeds), 4 zdarzenia, 3 liczby Query:108 konfiguracji. Każda ma3 próby rozgrzewające i17 mierzonych. Kolejność metod jest neutralnie permutowana w próbie. Łącznie5508 wierszy pomiarów właściwych (108×17×3).

Mierz CPU CLOCK_PROCESS_CPUTIME_ID i wall CLOCK_MONOTONIC osobno dla aktualizacji i całej ścieżki Query. Dla Q=0 czas Query wynosi0 bez mierzenia pustej pętli. Konstrukcja danych, indeksów i początkowego cache oraz reset stanu mają osobne czasy/pojemności. Nie dodawać sztucznej pracy, opóźnień ani busy loops. Wyniki Query muszą być konsumowane i sprawdzane poza zegarem.

Osobny pomiar512 pustych wrapperów służy opisaniu narzutu; nie odejmować go od metod ani nie przedstawiać ilorazu nanosekundowych aktualizacji jako ekonomiki ataku. Sumy i różnice czasów podawać razem z licznikami wykonanej pracy. p50=mediana, p95/p99=nearest rank, n=17 na konkretną konfigurację i metodę. Ewentualne połączenie ziaren musi być opisane. Maksimum i wszystkie odstające próbki pozostają w danych; bez stwierdzania przyczyny zakłóceń bez pomiarów.

## Liczniki i miary amplifikacji

Wersja bez liczników jest mierzona, a osobny zgodny przebieg zbiera liczniki. Licz:source_writes,revision_writes,dependency_edges_visited,authorization_evaluations,decision_value_writes,certificate_refreshes,certificate_checks,group_version_comparisons,queries,allow,deny,payload_words. Aktualizacja i Query mają oddzielne liczniki.

Raportuj U (liczbę rzeczywiście zmienionych faktów źródłowych), K_zdarzenia (ACL powiązane z konkretną grupą), L (rzeczywiście zmienione decyzje), R (wykonane ponowne oceny) i W (zapisy zmienionych wyników). L/U to rozpiętość zmiany wyniku, R/U to amplifikacja ponownych ocen, R/L to liczba ocen na zmieniony wynik. To różne wielkości. Miary z zerowym mianownikiem są nieokreślone. Czas CPU ma własną jednostkę i nie jest kosztem sprawcy.

## Kontrola i surowy zapis

Niezależna referencja wyznacza wszystkie65536 decyzji przed i po każdym z36 unikatowych zestawień danych i zdarzeń; potwierdza dokładny zbiór zmian i liczność L. Wszystkie faktyczne Query każdej próby/metody/wersji licznikowej porównaj z referencją, wraz z XOR payload. Sprawdź również cały materializowany stan EAGER po aktualizacji. Nie ograniczaj poprawności do sum kontrolnych.

Eksport danych początkowych9zestawów, ścieżek Query i referencyjnych bitmap oraz bitmap wyników każdej metody po pełnym sprawdzeniu pozwoli na niezależny replay Python wszystkich36zestawień zdarzeń i65536decyzji. Bitmaps binarne mogą używać bajtu0/1 na dokument; nie muszą powielać każdego Query w wielomilionowym CSV. Per-trial audit zawiera liczność sprawdzonych odpowiedzi i błędów; każda niezgodność kończy pomiar błędem.

Limit procesu256MiB pamięci adresowej i180 sekund na wywołanie; sprawdzanie czasu na granicach ograniczonych prób. Zapis ukończonych prób pozostaje po przerwaniu. Stałe górne limity N,K,Q i powtórzeń. Nie zwiększać obciążenia w reakcji na wynik.

## Kryterium wyniku

PoC potwierdza amplifikację pracy wewnętrznej, jeżeli pojedyncza zaufana zmiana powoduje zmierzone R>1 i L>1, skala R podąża za zadanym K przy stałym N, a kontrole niepowiązane nie wykonują takiej pracy. Warunkiem jest zgodność wszystkich odpowiedzi z niezależną referencją. Porównanie ma pokazać, jaka część kosztu jest skutkiem reprezentacji materializowanej i co zmienia późniejsze Q. Nie zakłada się uniwersalnej przewagi którejkolwiek metody, nowej klasy ataku ani utraty dostępności rzeczywistej usługi.

Wyniki: polski raport i krótszy artykuł w akapitach, bez tabel i grafów; źródła na dole. Kod, wejścia, surowe pomiary, dowód, audyt i instrukcja odtworzenia w pakiecie.
