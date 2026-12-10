# Silnik pomiarowy: ograniczony, lokalny PoC

`poc.cpp` implementuje wyłącznie model zapisany przed pomiarami w `PROTOKOL.md`.
Jest to jednowątkowy program C++20, bez sieci, klientów zewnętrznych, generatora
ruchu, poszukiwania wejść i adaptacyjnego zwiększania obciążenia. Każda próba
odtwarza początkową migawkę, stosuje jedno zaufane zdarzenie administracyjne,
następnie wykonuje ustaloną ścieżkę zapytań. Wynik może wykazać dodatkową pracę
wewnętrzną; sam nie wykazuje niedostępności rzeczywistej usługi.

## Kompilacja i uruchomienie

Wymagany Linux/POSIX, `g++` obsługujący C++20 oraz około 130 MiB wolnego miejsca
na kompletny niekompresowany eksport dziewięciu zestawów. Program nie korzysta
z zewnętrznych bibliotek. Flagi kompilacji są stałe:

```bash
g++ -std=c++20 -O3 -Wall -Wextra -pedantic poc.cpp -o poc
./poc --suite smoke --out smoke_output
./poc --suite main --out main_output
python3 validate.py --output main_output
```

Smoke zawiera wyłącznie pierwszy zadeklarowany zestaw: `K=64, seed=1729`.
Zachowuje `N=65536`, wszystkie cztery zdarzenia, trzy ścieżki Query i 3+17 prób
każdej metody. Oczekuje 612 wierszy mierzonych oraz 108 rozgrzewających. Nie
zastępuje pełnego eksperymentu. Jego walidacja:

```bash
python3 validate.py --output smoke_output --allow-partial
```

Pełne wykonanie daje 5508 wierszy mierzonych i 972 rozgrzewające. Opcjonalne
ograniczenie zakresu wybiera wyłącznie ciągły podzbiór dziewięciu ustalonych
zestawów; nie zmienia modelu ani powtórzeń:

```bash
./poc --suite main --out part_0 --dataset-start 0 --dataset-count 3
./poc --suite main --out part_1 --dataset-start 3 --dataset-count 3
./poc --suite main --out part_2 --dataset-start 6 --dataset-count 3
```

Indeksy zestawów biegną najpierw po `K=[64,1024,16384]`, a wewnątrz po
`seed=[1729,2718,31415]`. Domyślny zakres main to wszystkie dziewięć zestawów.
Każde wywołanie wymaga nowego lub pustego katalogu. Zakończone dane nie są
automatycznie nadpisywane. Łączenie części, jeżeli było potrzebne, należy jawnie
odnotować; każda część ma własne 512 próbek zegara i własny limit procesu.

## Ograniczenia i zatrzymanie

Program ustawia twardy `RLIMIT_AS=256 MiB` i alarm ścienny na 180 s. Obsługa
`SIGALRM`, `SIGINT` i `SIGTERM` jedynie ustawia bezpieczną flagę. Flaga i upływ
180 s są sprawdzane przed i po każdej ograniczonej próbie metody oraz przed
budową zestawu. Zatrzymanie odbywa się na granicy próby; możliwe przekroczenie
budżetu odpowiada dokończeniu jednej już rozpoczętej, ograniczonej operacji.
Nie ma obietnicy twardego przerwania w środku operacji dyskowej. Wiersze
ukończonych prób są opróżniane z buforów po każdej próbie. `status.json` zapisuje
ukończenie, liczby wierszy, czas całego procesu i szczytowy RSS raportowany przez
`getrusage`. Limit przestrzeni adresowej i szczytowy RSS są różnymi wielkościami.

Stałe `N,K,Q` i liczby prób są w kodzie; CLI nie pozwala ich zwiększać. Błąd
zgodności przerywa program. Mierzonych prób nie powtarza się na podstawie
zaobserwowanego czasu i nie odrzuca się wartości odstających.

## Dane i losowanie ustalone przed pomiarami

Generator to jawnie zaimplementowany SplitMix64. Tasowanie Fishera–Yatesa
używa rejection sampling, więc redukcja do ograniczonego zakresu nie używa
obciążonego prostego modulo bez odrzucania. Oddzielne deterministyczne strumienie
służą lokalnym faktom, payloadowi, zależnemu zbiorowi, obu połowom próbki Q64,
pełnej ścieżce QN i kolejności metod. Żaden strumień nie zależy od wyników
czasowych ani od obserwacji poprawności.

Doc0 występuje na początku zależnego zbioru. Pozostałe identyfikatory są
początkiem jednej neutralnej permutacji identyfikatorów 1..65535 dla danego
seed, dlatego zależne zbiory są zagnieżdżone przy rosnącym K. Kolejność
`dependent_ids.u32le` wyznacza cztery zadeklarowane klasy. Dla każdej nowej
wartości K granice klas są obliczane ponownie według K/2, 3K/4 i 7K/8.

Poza zbiorem zależnym ACL to sześć neutralnych bitów grup1..6. Początkowa
bezpośrednia zgoda ma prawdopodobieństwo 1/8, a lokalny zakaz 1/16, z osobnych
kolejnych losowań. Wartości ACL mogą być puste. Payload ma osiem słów uint64;
ich generator zależy wyłącznie od seed i identyfikatora dokumentu, nigdy od K.
XOR tych słów nie jest funkcją kryptograficzną.

Q64 bierze pierwsze32 dokumenty z osobno przetasowanego całego zbioru zależnego
i pierwsze32 z osobno przetasowanego zbioru pozostałych. Nie bierze pierwszych32
z kolejności klas zależnego zbioru. QN to neutralna permutacja wszystkich N
identyfikatorów. Obie ścieżki są zapisane jawnie i identyczne dla metod.

## Stan i trzy metody

Wszystkie metody współdzielą niezmienne ACL, bezpośrednie zgody i payload.
Każda ma własną maskę członkostw i lokalne zakazy. Liczność danych pozostaje
stała dla wszystkich K. Odczyt dozwolonego dokumentu konsumuje dokładnie
osiem słów payload; odmowa zwraca osobno `allowed=false` oraz `digest=0`.

EAGER_INDEXED ma materializowane N booli oraz odwrotny indeks grupa→dokumenty.
Indeks pomija direct i deny. SHARED_REVOKE odwiedza dokładnie 3K/4 wpisów,
wykonuje 3K/4 ocen i zmienia K/2 booli. LOCAL_DENY ocenia doc0 i zmienia jeden
bool. Konserwatywny wpis doc0 pozostaje w indeksie po LOCAL_DENY: w tej próbie
nie następuje kolejne zdarzenie. Nie jest to implementacja ogólnej obsługi
arbitralnej sekwencji zmian lokalnych i utrzymywania dynamicznego indeksu.

DIRECT_FACTORED zmienia jedynie aktualny fakt. Każde Query oblicza formułę
bezpośrednio, bez cache i indeksu. Przy odmowie również wykonuje i rozlicza
jedną ocenę autoryzacji.

VERSION_LAZY przechowuje N certyfikatów, początkowo ocenionych i sprawdzonych
z niezależnym wynikiem odniesienia. Każdy certyfikat zawiera wynik, wersję
dokumentu, maskę wymaganych grup i osiem miejsc na wersje grup. Gdy obowiązuje
lokalny deny lub direct, maska wymaganych grup wynosi0; w pozostałych przypadkach
wynosi ACL. Początkowe wersje wynoszą1. Query najpierw porównuje wersję
dokumentu. Jeżeli jest niezgodna, od razu odświeża certyfikat. W przeciwnym
razie porównuje potrzebne grupy w kolejności0..7, kończąc na pierwszej
niezgodności. Odświeżenie ponownie oblicza pełną formułę, zmienia przechowywany
bool tylko przy zmianie wartości i aktualizuje wymagane metadane. Zdarzenie
nie skanuje cache. W tej implementacji certyfikat zależy od wszystkich grup
w ACL, nawet jeżeli jedna z nich wystarcza do zgody; dlatego część odświeżeń
nie zmienia decyzji.

NOOP najpierw porównuje maski i nie zapisuje niezmienionego faktu. Każda
próba zaczyna się od równoważnej początkowej migawki. Reset kopiuje lokalne
zakazy i, zależnie od metody, początkowe bool lub certyfikaty; przy lazy zeruje
historię wersji do początkowych jedynek. Indeks jest niezmienny i nie jest
ponownie budowany przy resetach. Koszt resetu raportowany jest oddzielnie.

## Timery, walidacja i instrumentacja

Kod używa specjalizacji szablonów `Count=false` do pomiaru i `Count=true`
do oddzielnego przebiegu licznikowego. `if constexpr` usuwa inkrementacje z
mierzonego wariantu; warianty zachowują tę samą logikę odpowiedzi. Każdemu
wierszowi czasowemu odpowiada osobny reset, to samo zdarzenie i identyczny
Query trace w przebiegu licznikowym. Jego czas nie jest podawany jako czas
metody.

Osobno mierzone są reset, aktualizacja oraz cały blok Q zapytań. Bufory
odpowiedzi są alokowane przed resetem i przed zegarem aktualizacji. Wynik
każdego Query trafia do bufora. Porównanie pojedynczego bool i digest z
referencją odbywa się poza zegarem, zarówno dla wersji mierzonej, jak
licznikowej. Dla Q=0 czas Query wynosi literalnie0; nie mierzy się pustej pętli.

EAGER ma sprawdzane wszystkie N materializowanych booli w każdym z obu
przebiegów. Kontrola wariantu mierzonego następuje dopiero po timerze Query;
Query jest tylko odczytem, więc jest to również kontrola stanu po zdarzeniu.
Takie umieszczenie kontroli nie wstawia dodatkowego pełnego odczytu cache
EAGER pomiędzy zdarzenie i mierzony blok Query. Stan początkowy EAGER i LAZY
jest osobno sprawdzany po konstrukcji.

Referencja ma oddzielny skalarny evaluator: jawne rozgałęzienia i iterację po
grupach. Nie wywołuje funkcji bool używanej przez żadną metodę. Ocenia N
dokumentów przed zdarzeniem i N po każdym zdarzeniu, sprawdzając dokładne
identyfikatory wszystkich zmian. Referencyjny XOR jest wyznaczany osobną
pętlą. Niezależny `validate.py` odtwarza model z wyeksportowanych początkowych
danych; nie uruchamia silnika C++.

Zegar CPU to `CLOCK_PROCESS_CPUTIME_ID`; wall to `CLOCK_MONOTONIC`.
Wrapper pobiera CPU-start, wall-start, wykonuje ciało, pobiera wall-end,
CPU-end. Z tego powodu CPU obejmuje również wywołania zegara wall. Fences
kompilatora ograniczają przenoszenie operacji poza granice mierzonego bloku;
nie wykonują sztucznego obciążenia ani pętli oczekiwania. Przed badaniem jest
512 pustych wrapperów. Ich koszt pozostaje w surowych danych i nie jest
odejmowany od metody. Czas horyzontu to suma oddzielnych czasów aktualizacji
i Query; nie jest jednym ciągłym timerem obejmującym walidację, reset lub I/O.

Każdy profil ma3 rozgrzewające i17 mierzone próby. Kolejność trzech metod
jest neutralnie permutowana w każdej próbie. Warmupy zachowuje się w CSV
z `phase=warmup`; statystyki eksperymentu należy liczyć wyłącznie z
`phase=measured`. Dla konkretnego dataset/event/Q/metody n=17; p50 to mediana,
a p95 i p99 to nearest rank. Nie usuwać maksimów. Dzielenie nanosekundowych
aktualizacji nie daje pomiaru ekonomiki ataku.

## Znaczenie liczników

Liczniki w `counters.csv` mają osobne wiersze `scope=update` i `scope=query`.
Konstrukcja, reset, zapis do bufora odpowiedzi, walidacja i eksport nie
wchodzą do liczników zdarzenia ani Query.

- `source_writes`: rzeczywista zmiana maski członkostw albo lokalnego deny;
  NOOP daje0.
- `revision_writes`: zmiana autorytatywnej wersji grupy albo dokumentu
  w VERSION_LAZY; nie kopie wersji w certyfikacie.
- `dependency_edges_visited`: wpisy odwrotnego indeksu odwiedzone przez
  EAGER przy zdarzeniu. Porównania wersji certyfikatów mają własny licznik.
- `authorization_evaluations`: wykonane oceny pełnej formuły, także oceny
  zwracające odmowę i odświeżenia bez zmiany wyniku.
- `decision_value_writes`: faktycznie zmienione bool w materializacji albo
  certyfikacie. Nie zapis odpowiedzi Query ani bezwarunkowa kopia metadanych.
- `certificate_refreshes`: odświeżone nieaktualne certyfikaty.
- `certificate_checks`: liczba Query sprawdzających certyfikat LAZY.
- `group_version_comparisons`: faktyczne porównania wersji grup; zliczanie
  respektuje wcześniejsze zatrzymanie przy niezgodności. Porównanie lokalnej
  wersji nie jest porównaniem wersji grupy.
- `queries`, `allow`, `deny`: liczby Query i obu rodzajów odpowiedzi.
- `payload_words`: liczba odczytanych słów payload, równa8×allow.

`U` jest liczbą rzeczywiście zmienionych faktów:1 poza NOOP, gdzie0.
`K_event` liczy ACL zawierające zmienioną grupę członkostw: K dla
SHARED_REVOKE i0 dla pozostałych zdarzeń. LOCAL_DENY nie zmienia żadnej
grupy; jego `K_event=0` nie oznacza braku zmienionego dokumentu. `L` liczy
różniące się decyzje całego modelu: K/2,1,0,0. W raporcie można oznaczać
`K_event` jako nie dotyczy dla LOCAL_DENY i NOOP, pod warunkiem zachowania
tej definicji.

R to `authorization_evaluations`, W to `decision_value_writes`; zakres
(aktualizacja, Query albo ich suma) należy podać jawnie. L/U opisuje rozpiętość
zmiany wyniku, R/U liczbę ponownych ocen na zmieniony fakt, R/L liczbę ocen na
zmieniony wynik. Każdy zerowy mianownik oznacza nieokreślony iloraz; nigdy nie
zastępuje się go jedynką.

## Format eksportu

`manifest.json` zawiera `schema_version=1`, suite, stałe modelu, listy metod
i zdarzeń oraz tablicę `datasets`. Jej rekord ma postać
`{"id":"k64_s1729","N":65536,"K":64,"seed":1729,"path":"datasets/k64_s1729"}`.
`selected_dataset_indices` identyfikuje uruchomiony zakres. Każda część zawiera
tylko własne dane i własne CSV; domyślne main zawiera komplet.

W `datasets/<id>/` występują:

- `meta.json`: id,N,K,seed,initial_membership=131, format i rozmiar rekordu.
- `docs.bin`: dokładnie N rekordów po67 bajtów; format Python
  `struct.Struct('<BBB8Q')`, czyli uint8 acl, uint8 direct, uint8 deny, potem
  osiem little-endian uint64 payload. Nie ma nagłówka ani paddingu. Numer
  rekordu jest id dokumentu. C++ zapisuje każde pole jawnie; układ jego
  struktury w pamięci nie jest formatem pliku.
- `dependent_ids.u32le`: K kolejnych little-endian uint32, w kolejności klas.
- `queries_q64.u32le` i `queries_qN.u32le`: odpowiednio64 i65536 identyfikatorów
  little-endian uint32. Q0 ma pustą ścieżkę i nie wymaga pliku.
- `before_expected.u8`: N bajtów0/1 w kolejności id dokumentu.
- `before_expected.digest.u64le`: N little-endian uint64, digest0 przy odmowie.

W `datasets/<id>/events/<EVENT>/` występują `after_expected.u8` oraz
`after_expected.digest.u64le`. Dla każdej z trzech metod są również
`after_<METHOD>.u8` i `after_<METHOD>.digest.u64le`. Mają te same długości
i kolejność według id dokumentu, niezależną od kolejności Query. Faktyczne
wyniki są eksportowane dokładnie raz: z pierwszej ścieżki Q=N danej
metody i zdarzenia, po pełnym sprawdzeniu obu przebiegów. Nie zastępuje się
ich skopiowanym wynikiem referencyjnym. Nie eksportuje się wielomilionowego
CSV pojedynczych Query; oddzielne audyty potwierdzają wszystkie pozostałe próby.

CSV mają nagłówki i separator przecinkowy. Identyfikator każdego wiersza
próby to `dataset_id,K,seed,event,Q,phase,trial,method,method_position`.
`trial` zaczyna się od0 osobno w fazie warmup i measured.

- `measurements.csv`: powyższy identyfikator, `reset_cpu_ns,reset_wall_ns,
  update_cpu_ns,update_wall_ns,query_cpu_ns,query_wall_ns,horizon_cpu_ns,
  horizon_wall_ns,U,K_event,L`. Każdy czas ma jednostkę nanosekundy.
- `counters.csv`: identyfikator, `scope`, następnie12 liczników w kolejności
  podanej w PROTOKOL. Dwa wiersze na wiersz pomiarowy.
- `audit.csv`: identyfikator, `timed_checked,counted_checked,timed_mismatches,
  counted_mismatches,eager_materialized_checked,eager_materialized_mismatches,
  counted_eager_materialized_checked,counted_eager_materialized_mismatches`.
  Pierwsze checked są równe Q, a oba eager checked są równe N tylko dla
  EAGER, inaczej0. Błąd przerywa przed zapisaniem poprawnego wiersza danej
  próby; wcześniejsze wiersze pozostają.
- `init.csv`: `dataset_id,K,seed,method,construction_cpu_ns,construction_wall_ns,
  estimated_owned_capacity_bytes,initial_authorization_evaluations,index_entries,
  certificate_count`. Konstrukcja obejmuje stan początkowy i jego kopię do
  resetu; weryfikacja poprawności jest poza tym timerem.
- `data_init.csv`: `dataset_id,K,seed,generation_cpu_ns,generation_wall_ns,
  export_cpu_ns,export_wall_ns,estimated_capacity_bytes`. Generation obejmuje
  dane i ścieżki. Export obejmuje początkowe dane i początkową referencję.
- `reference.csv`: `dataset_id,K,seed,event,U,K_event,L,before_checked,
  after_checked,changed_set_mismatches,reference_cpu_ns,reference_wall_ns`.
  Timer obejmuje referencję po zdarzeniu i kontrolę dokładnego zbioru zmian.
- `clock_calibration.csv`: `sample,cpu_ns,wall_ns`, dokładnie512 próbek0..511.
- `status.json`: ukończenie procesu, liczby poprawnie zapisanych wierszy,
  całkowity czas ścienny, szczytowy RSS i opis wyniku.

Estimated capacity sumuje pojemności posiadanych wektorów i, dla silników,
rozmiar obiektu. Nie jest kompletnym pomiarem pamięci procesu: nie obejmuje
narzutów alokatora, stosu, bibliotek, buforów I/O i wszystkich przejściowych
obiektów. Współdzielone niezmienne dane raportuje się osobno, bez mnożenia
ich przez liczbę metod. Pełny proces nadal podlega limitowi przestrzeni
adresowej; szczytowy RSS podano oddzielnie.

## Uwagi audytowe i granice interpretacji

Przed właściwym uruchomieniem należy zachować `PROTOKOL.md`, źródło, flagi
kompilacji i wersję kompilatora. `manifest.json` zapisuje wersję kompilatora
z `__VERSION__`; dokładne flagi podano wyżej i w dokumentacji wykonania.

Kod nie optymalizuje dystrybucji wejść na podstawie czasu. Różne metody mają
różne reprezentacje pamięci i rzeczywiste ścieżki odczytów, co stanowi część
porównania. Czas resetu może ogrzewać cache różnych struktur, dlatego nie
jest to pomiar od zimnego cache ani przewidywanie zachowania rozproszonej
usługi. Konfiguracje czasowe podlegają wpływowi środowiska; kod nie przypisuje
przyczyn konkretnym wartościom odstającym.

Silnik nie modeluje logowania, magazynu trwałego, sieci, konkurencji, kolejek,
awarii, wielopoziomowych grup ani kosztu zewnętrznego klienta. Dokumentuje
konkretną zależność między reprezentacją uprawnień, zakresem jednej zmiany
i zadanym późniejszym wykorzystaniem. Ocena wszystkich odpowiedzi i zachowanie
udanych odczytów są częścią kontraktu, a nie opcjonalną pracą usuwaną z pomiaru.
