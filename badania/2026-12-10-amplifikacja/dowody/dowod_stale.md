# Dlaczego historyczna zgoda nie wystarcza: dowód i świadek na zapisanych danych

## Zakres tej analizy

To nowa analiza kontrfaktyczna wykonana 10 grudnia 2026 r. na zapisanych danych pierwotnego PoC. Nie zmienia kodu silnika, wejść ani wyników eksperymentu. Odtwarza decyzje z faktów i sprawdza skutki precyzyjnie zdefiniowanego założenia: konsument używa po zmianie dokładnie tej samej decyzji, którą uzyskał przed zmianą, bez sprawdzenia aktualności jej podstawy. Nie uruchomiono dodatkowego wariantu usługi ani podatnego mechanizmu pamięci podręcznej. [S1–S3]

W największym przypadku taka reguła zachowałaby **8192 zgody, które po cofnięciu członkostwa są już nieprawidłowe**. Każda z trzech rzeczywiście zaimplementowanych metod zwraca dla tych dokumentów prawidłową odmowę. Rozbieżność pokazuje konkretną konsekwencję pominięcia aktualności, a zarazem potwierdza, że problemu nie należy przypisywać poprawnym metodom badanego PoC. [S1–S2]

## Inwariant i twierdzenie

Niech F(d,s) oznacza prawidłową decyzję dla dokumentu d w bieżącym stanie s, a C(d) decyzję zachowaną z wcześniejszego stanu. Inwariant wymaga, aby decyzja użyta do operacji była równa F(d,s) w zadeklarowanym modelu atomowej kontroli i odczytu. Sam fakt, że C(d) kiedyś było prawdziwe, nie dowodzi F(d,s)=1. [S3–S4]

Rozważmy dokument, którego jedyną podstawą dostępu jest grupa g. Przed rozgałęzieniem użytkownik należy do g i powstaje certyfikat C(d)=1. Następnie możliwe są dwa stany: s₀, w którym członkostwo pozostaje ważne, oraz s₁, w którym je cofnięto. Dokument, bezpośrednia zgoda i lokalny zakaz pozostają bez zmian. Wtedy F(d,s₀)=1 oraz F(d,s₁)=0, chociaż historyczny certyfikat C(d) jest w obu stanach identyczny. [S3–S4]

Konsument widzący wyłącznie C(d) otrzymuje identyczną informację w dwóch przypadkach wymagających różnych odpowiedzi. Każda deterministyczna reguła oparta wyłącznie na tym certyfikacie musi więc pomylić się w przynajmniej jednym przypadku. Losowość również nie zapewnia poprawności z pewnością jeden w obu stanach. Rozróżnienie wymaga dodatkowej aktualnej informacji: faktu członkostwa, wiarygodnej wersji zależności, skutecznego unieważnienia albo równoważnego dowodu. To konieczność informacyjna, a nie nakaz natychmiastowego przeliczania wszystkich dokumentów. [S3–S4]

```mermaid
flowchart TD
    H["Wspólna historia: poprawna zgoda C(d)=1"] --> A["Stan s₀: członkostwo zachowane"]
    H --> B["Stan s₁: członkostwo cofnięte"]
    A --> P["Aktualna decyzja: allow"]
    B --> N["Aktualna decyzja: deny"]
    H --> C["Konsument zna tylko dawną zgodę"]
    C --> X["Nie odróżnia stanów s₀ i s₁"]
    P --> X
    N --> X
```

Graf przedstawia dowód nierozróżnialności stanów przy niepełnej informacji. Nie przedstawia przeprowadzonego ataku ani sekwencji wykonania badanych trzech implementacji.

## Świadek z istniejących danych

Skrypt `analyze_stale.py` odczytuje rekordy dokumentów z `docs.bin`, a następnie samodzielnie oblicza decyzje przed zdarzeniem i po nim. Używa jawnej kolejności reguł: lokalny zakaz, bezpośrednia zgoda, przecięcie zbioru grup ACL z bieżącymi członkostwami. Przy `SHARED_REVOKE` usuwa członkostwo w grupie 0, przy `UNUSED_REVOKE` w grupie 7, przy `LOCAL_DENY` ustawia zakaz dokumentu 0, a `NOOP` zachowuje stan. Wartość K jest etykietą scenariusza; liczby rozbieżności powstają z porównania decyzji i nie są przepisywane z formuły K/2. [S3]

Zapisane wektory `before_expected.u8` oraz `after_expected.u8` służą wyłącznie do sprawdzenia zgodności z nową rekonstrukcją. Nie są źródłem odpowiedzi niezależnego orakla. Każdy zapisany wektor rzeczywistej metody jest porównywany z nowo obliczoną decyzją po zdarzeniu. Osobno oceniana jest hipotetyczna reguła „użyj decyzji początkowej”, zdefiniowana jako transformacja istniejących danych. [S3]

Zbiór błędnych hipotetycznych zgód ma dokładną definicję B={d : F(d,s_przed)=1 ∧ F(d,s_po)=0}. Dla każdego stanu raport zapisuje jego liczność, trzy pierwsze identyfikatory oraz SHA-256 całego uporządkowanego zbioru. Kodowanie haszowanego zbioru jest jednoznaczne: rosnące, unikatowe identyfikatory dokumentów, każdy jako czterobajtowa liczba bez znaku little-endian. Raport zawiera także hashe wszystkich 181 odczytanych plików wejściowych i hasz samego analizatora. [S1, S3]

W instancji `k16384_s1729` dokument 0 ma ACL równy 1, czyli grupę 0, bez bezpośredniej zgody i bez lokalnego zakazu. Początkowa maska członkostw 131 oznacza grupy 0, 1 i 7. Po zdarzeniu maska 130 oznacza grupy 1 i 7. Historyczna decyzja wynosi 1, decyzja bieżąca 0. Bezwarunkowe użycie historii zachowałoby 1, natomiast EAGER_INDEXED, DIRECT_FACTORED i VERSION_LAZY wyeksportowały 0. [S1]

W tej samej instancji pierwsze identyfikatory nieaktualnych zgód to 0, 7 i 37; pełny zbiór obejmuje 8192 dokumenty. Jego SHA-256 w opisanym kodowaniu wynosi `6331c5cdd05db43d8b2da5099bdc6ea1242ebc8a737594f4fa88d765760f22f5`. Hasz wiąże wynik z konkretnym zbiorem świadków i ułatwia porównanie odtworzeń; sam w sobie nie jest dowodem poprawności semantyki. [S1]

## Wyniki i kontrole

Analiza objęła dziewięć zestawów oraz 36 stanów po zdarzeniach. Przeprowadzono 2 359 296 porównań hipotetycznego historycznego wyniku z bieżącym oraklem, a osobno 7 077 888 porównań wyeksportowanych decyzji trzech rzeczywistych metod. Wszystkie zapisane referencje oraz decyzje rzeczywistych metod były zgodne z nową rekonstrukcją. [S1–S2]

Dla `SHARED_REVOKE` hipotetyczny konsument historii zachowałby odpowiednio 32, 512 lub 8192 nieprawidłowe zgody, zależnie od K, dla każdego z trzech ziaren. `LOCAL_DENY` daje jedną taką zgodę w każdym zestawie. Cofnięcie nieużywanego członkostwa oraz zapis bez zmiany stanu dają zero. W całej siatce suma wynosi 26 217 nieprawidłowych hipotetycznych zgód: 26 208 po cofnięciu wspólnego członkostwa i dziewięć po lokalnym zakazie. To suma instancji i scenariuszy, nie liczba unikatowych rzeczywistych dokumentów, użytkowników czy incydentów. Nie wystąpiła hipotetyczna błędna odmowa, ponieważ analizowane zdarzenia nie zwiększają uprawnień. [S1–S2]

W największych instancjach zadany profil Q=64 zawierał odpowiednio 8, 14 i 15 dokumentów, dla których historyczna zgoda stała się nieprawidłowa. Jest to liczność przecięcia istniejącej ścieżki zapytań ze zbiorem B. Nie jest to liczba wykonanych nieuprawnionych odczytów. Różni się od 23–24 odświeżeń certyfikatów VERSION_LAZY, ponieważ ta metoda odświeża także zależne certyfikaty, których decyzja ostatecznie pozostaje zgodą dzięki drugiej grupie. [S1–S2, S4]

Wynik `PASS` analizatora oznacza zgodność sprawdzonych referencji i rzeczywistych metod z niezależnym oraklem. Nie oznacza akceptacji hipotetycznej reguły historycznej. Jej rozbieżności są właśnie przedmiotem raportu. [S1, S3]

## Co wynika z dowodu zagrożenia

Wykazano warunkową możliwość naruszenia poprawności autoryzacji: jeżeli konsument uznaje historyczną zgodę za wystarczającą po cofnięciu jej jedynej podstawy, jego decyzja jest błędna dla wskazanego, odtwarzalnego zbioru dokumentów. Świadek nie opiera się wyłącznie na opisie słownym; ma konkretne fakty początkowe, zdarzenie, niezależnie odtworzoną decyzję końcową i identyfikowalny zbiór rozbieżności. [S1–S3]

Wszystkie trzy rzeczywiste implementacje chronią ten inwariant różnymi metodami. EAGER_INDEXED aktualizuje gotowe decyzje, DIRECT_FACTORED korzysta z bieżących faktów, a VERSION_LAZY sprawdza aktualność podstawy przed użyciem wyniku. Analiza pokazuje, dlaczego poprawna alternatywa dla globalnego odświeżenia musi zachować wiedzę o aktualności. Nie uzasadnia rezygnacji z tej wiedzy. [S1, S4]

Nie wykazano przełamania tych implementacji, utraty poufności rzeczywistych danych ani dostępności usługi. Badanie nie obejmuje sieci, współbieżności, kolejek, kosztu działań zewnętrznego sprawcy ani rozproszonych źródeł. Dlatego nie dowodzi wykonanego DoS lub DDoS. Zakres nowego wyniku to konkretny, warunkowy błąd semantyczny polityki używającej wyłącznie historii, sprawdzony na komplecie istniejących stanów. [S1–S4]

## Odtworzenie

Z głównego katalogu publikacji można odtworzyć tę analizę poleceniem:

```bash
python3 dowody/analyze_stale.py --out /tmp/poc-stale-analysis
```

Skrypt używa wyłącznie biblioteki standardowej Pythona 3.10 lub nowszego, odczytuje `poc/results` i zapisuje dwa nowe raporty we wskazanym katalogu. Nie pobiera zależności, nie uruchamia silnika pomiarowego i nie zapisuje niczego w katalogu wejściowym. Domyślne wywołanie bez `--out` odświeża wyłącznie raporty tej analizy w `dowody`. [S3]

Pełną poprawność eksportów wyników odczytu, liczników i pokrycia pierwotnego eksperymentu sprawdza odrębny oryginalny `poc/validate.py`. Nowy świadek uzupełnia ten walidator o analizę kontrfaktyczną; nie zastępuje jego zakresu. [S3–S5]

## Źródła i artefakty

[S1] [stale_analysis.json](stale_analysis.json) — raport 36 stanów, dokładne hashe zbiorów różnic, przykłady rekordów, wyniki każdej metody i sumy kontrolne wejść.

[S2] [stale_summary.csv](stale_summary.csv) — zestawienie 36 stanów; dane do wykresów i porównania kontroli.

[S3] [analyze_stale.py](analyze_stale.py) — kod analizy offline, definicja niezależnego orakla, porównań i kodowania zbiorów świadków.

[S4] [Pierwotny dowód i audyt](../poc/DOWOD_I_AUDYT.md), [protokół](../poc/PROTOKOL.md), [kod badanych metod](../poc/poc.cpp) oraz [pełny raport pierwotny](../poc/Raport_POC_amplifikacji_2026-12-10.md).

[S5] [Oryginalny walidator](../poc/validate.py) i [wynik pierwotnej pełnej walidacji](../poc/validation_main.json).
