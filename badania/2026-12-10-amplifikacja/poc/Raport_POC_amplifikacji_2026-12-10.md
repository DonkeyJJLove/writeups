# PoC: jedna zmiana uprawnienia, 12 288 ponownych kontroli

## Rozstrzygnięcie

Uruchomione laboratorium potwierdziło amplifikację pracy wewnętrznej. W repozytorium 65 536 syntetycznych dokumentów pojedyncze cofnięcie członkostwa użytkownika w grupie spowodowało 12 288 ponownych ocen autoryzacji oraz 8192 zmian zapisanej decyzji. Zdarzenie zmieniło dokładnie jeden fakt źródłowy. W metodzie z materializowanymi wynikami i odwrotnym indeksem mediana czasu CPU samej aktualizacji wyniosła 43,414 µs, a mediana czasu ściennego 43,184 µs. Wynik dotyczy profilu bez późniejszych zapytań, oznaczonego Q=0, i 51 obserwacji po połączeniu trzech ziaren. [D1–D3]

Zmierzono wykonanie programu C++20 na procesorze raportowanym przez środowisko jako AMD EPYC 9V74 80-Core Processor. Badanie przeprowadzono 10.12.2026 w jednym procesie i jednym wątku. Wszystkie trzy porównywane metody spełniły ten sam kontrakt poprawności. Niezależny program Python zakończył walidację pełnego eksportu wynikiem PASS. Pakiet zawiera kod, dane początkowe, kolejność zapytań, wyniki, liczniki, protokół zapisany przed pomiarami oraz dowód własności modelu. [D4–D6]

Praktyczny wniosek jest konkretny: liczba operacji wejściowych nie określa ilości pracy wykonywanej wewnątrz systemu. Jedna zmiana współdzielonego uprawnienia może mieć tysiące poprawnych konsekwencji. Sposób przechowywania wyników decyduje, czy system przelicza je od razu, czy przy późniejszym użyciu. Ten eksperyment mierzy obie części rachunku. [D1–D3]

## Przypadek biznesowy i dokładna semantyka

Model przedstawia repozytorium dokumentów z dostępem przez grupy. Dokument ma maskę grup uprawnionych do odczytu, opcjonalną bezpośrednią zgodę i lokalny zakaz. Użytkownik ma bieżące członkostwa. Lokalny zakaz ma pierwszeństwo. Przy jego braku wystarcza bezpośrednia zgoda albo wspólna grupa dokumentu i użytkownika. Formuła decyzji brzmi: allow(d)=(!deny[d]) && (direct[d] || ((acl[d]&M)!=0)). [D5]

Cofnięcie członkostwa jest zwykłą zaufaną operacją administracyjną. Zmienia obowiązujący stan uprawnienia. Model nie nadaje niepotwierdzonemu alertowi prawa do unieważniania wszystkich decyzji. Ta różnica pozwala badać rzeczywistą konsekwencję zależności: dokument, którego jedyną podstawą dostępu była cofnięta grupa, musi po aktualizacji otrzymać odmowę. Dokument mający drugą podstawę dostępu może pozostać dostępny. [D5–D6]

Aktualizacja kończy się przed następnym zapytaniem. Sprawdzenie i odczyt dokumentu są atomowe w zadeklarowanym modelu jednego wątku. Dozwolony odczyt zwraca prawdziwy bit decyzji oraz XOR ośmiu syntetycznych słów uint64 dokumentu. Odmowa zwraca fałszywy bit i zero. Porównywane są oba elementy, więc zerowy wynik XOR dozwolonego dokumentu nie może zostać uznany za odmowę. XOR jest obserwowalnym wynikiem operacji, bez funkcji zabezpieczenia kryptograficznego. [D5–D6]

Kontrakt wymaga prawidłowej odpowiedzi w chwili użycia dokumentu. Pozwala pozostawić nieużywany wpis pamięci podręcznej nieodświeżony, jeżeli przed jego wykorzystaniem system odzyska aktualną podstawę decyzji. Dzięki temu porównujemy równoważne zachowanie wobec użytkownika bez narzucania jednej reprezentacji wewnętrznej. [D5–D6]

## Konstrukcja doświadczenia

Całkowita liczba dokumentów pozostaje stała: N=65 536. Liczba K dokumentów, których ACL zawiera badaną grupę, przyjmuje trzy wartości ustalone przed pomiarami: 64, 1024 i 16 384. Użyto ziaren 1729, 2718 i 31415. Daje to dziewięć zestawów danych. Dla tego samego ziarna zależne zbiory są zagnieżdżone, a zawartość dokumentu zależy od identyfikatora i ziarna, bez zależności od K. [D4–D5]

Połowa zależnych dokumentów ma wyłącznie badaną grupę jako podstawę dostępu. Kolejna ćwiartka ma również drugą, zachowaną grupę. Jedna ósma ma bezpośrednią zgodę, a ostatnia jedna ósma lokalny zakaz. Taki podział celowo rozdziela powiązanie z grupą, konieczność kontroli w danej reprezentacji i faktyczną zmianę wyniku. Nie każda zależność oznacza utratę dostępu. [D5–D6]

Każda próba zaczyna się od równoważnego stanu początkowego i obejmuje jedno z czterech zdarzeń: cofnięcie wspólnego członkostwa, lokalny zakaz jednego dokumentu, cofnięcie członkostwa w nieużywanej grupie albo zapis niezmienionej wartości. Po zdarzeniu następuje dokładnie 0, 64 lub 65 536 zapytań. W profilu Q=64 połowa dokumentów pochodzi z neutralnej próbki zależnego zbioru, a połowa spoza niego. Próbka zależna jest osobno tasowana, zamiast wybierania pierwszych dokumentów z klasy tracącej dostęp. Pełny odczyt jest odrębnym zadanym profilem użycia. [D5–D6]

Każda metoda otrzymuje tę samą kolejność zapytań. Dla konkretnego zestawu, zdarzenia i Q wykonano trzy próby rozgrzewające oraz siedemnaście mierzonych. Kolejność metod jest neutralnie permutowana. Pełna siatka obejmuje 5508 wierszy pomiarów właściwych i 972 wiersze rozgrzewające. Instancji ani harmonogramu nie zmieniano w odpowiedzi na uzyskany czas. [D4–D5]

## Trzy równoważne implementacje

EAGER_INDEXED przechowuje gotową decyzję każdego dokumentu. Odwrotny indeks wskazuje dokumenty powiązane z daną grupą. Indeks od razu pomija dokumenty, których wynik przesądza lokalny zakaz lub bezpośrednia zgoda. Aktualizacja przechodzi wyłącznie po kandydatach zależnych od zmienionej grupy, oblicza ich decyzje i zapisuje wartości, które się zmieniły. Nie skanuje całego repozytorium. Późniejsze zapytanie odczytuje gotową decyzję. [D5–D6]

DIRECT_FACTORED przechowuje fakty źródłowe. Aktualizacja zmienia członkostwo bez przechodzenia po dokumentach. Każde zapytanie oblicza aktualną formułę. W tym modelu formuła jest mała i bezpośredni odczyt danych może być tańszy od rozbudowanej kontroli pamięci podręcznej. [D5–D6]

VERSION_LAZY przechowuje certyfikat decyzji związany z wersją dokumentu i wersjami istotnych grup. Aktualizacja członkostwa zmienia źródło i wersję grupy. Zapytanie sprawdza aktualność certyfikatu, a przy niezgodności przelicza decyzję przed udzieleniem odpowiedzi. Dokumenty nieużywane nie wymagają natychmiastowego odświeżenia. Porównanie obejmuje późniejszy koszt kontroli wersji i ponownego obliczania. [D5–D6]

## Dowód mechanizmu i potwierdzenie pomiarowe

Niech U oznacza liczbę zmienionych faktów źródłowych, L liczbę zmienionych wyników logicznych, R liczbę wykonanych ponownych ocen w danym etapie, a W liczbę zapisów zmienionego wyniku. Przy cofnięciu wspólnego członkostwa U=1. Dokładnie pierwsza połowa zależnych dokumentów traci jedyną podstawę dostępu, więc L=K/2. Pozostałe klasy zachowują poprzedni wynik dzięki alternatywnej grupie, bezpośredniej zgodzie albo lokalnemu zakazowi. Dokumenty poza zbiorem nie zależą od cofniętej grupy. [D5–D6]

Indeks EAGER_INDEXED zawiera pierwszą połowę i kolejną ćwiartkę zależnych dokumentów. Dlatego R=3K/4 i W=K/2. Są to przewidywania wynikające z jawnej konstrukcji, następnie sprawdzone przez liczniki wykonania i niezależne odtworzenie danych. Dla K=64 pomiar potwierdził R=48 i L=W=32. Dla K=1024 otrzymano R=768 i L=W=512. Dla K=16 384 otrzymano R=12 288 i L=W=8192. [D1–D4]

W największym przypadku R/U=12 288, L/U=8192 i R/L=1,5. Pierwszy iloraz oznacza liczbę ponownych ocen na pojedynczą zmianę źródła. Drugi opisuje rozpiętość zmiany decyzji. Trzeci pokazuje, ile ocen wykonała konkretna metoda na jeden faktycznie zmieniony wynik. Żaden z tych ilorazów nie jest ilorazem kosztów CPU. [D1–D3]

Kontrole rozstrzygają, skąd pochodzi dodatkowa praca. W EAGER_INDEXED lokalny zakaz dokumentu powodował podczas aktualizacji jedną ocenę i jedną zmianę decyzji. Cofnięcie nieużywanej grupy powodowało zero ocen i zero zmian wyników. Zapis niezmienionej maski również powodował zero ocen, przy U=0. Amplifikacja podążała za ustaloną strukturą zależności. Nie była skutkiem globalnego skanu uruchamianego po każdej operacji. [D1–D3]

Dowód nie nakłada obowiązku natychmiastowego przeliczenia wszystkich logicznie zmienionych wyników. DIRECT_FACTORED jest konstruktywnym przykładem, w którym ta sama zmiana semantyczna zostaje zapisana przez aktualizację faktu, a poprawny wynik powstaje przy użyciu. W EAGER_INDEXED część dodatkowej pracy wynika także z ziarnistości indeksu: dokument z zachowaną drugą grupą jest kontrolowany, chociaż jego wynik pozostaje prawdziwy. [D5–D6]

Można również dowieść, dlaczego sama historyczna zgoda przestaje wystarczać. Dla dokumentu z pierwszej klasy rozważmy dwa bieżące stany: członkostwo pozostało ważne albo zostało cofnięte. Ten sam certyfikat dawnej zgody jest zgodny z historią obu stanów, ale obecna poprawna odpowiedź jest w nich różna. Mechanizm widzący wyłącznie ten certyfikat otrzymuje identyczną informację i nie może zawsze odróżnić stanów. Musi uzyskać bieżący fakt albo wiarygodną informację, że jego zależności pozostały aktualne. W naszym modelu zapewnia to odczyt członkostwa lub porównanie odpowiednich wersji. Jest to konieczność informacyjna, bez narzucania kosztu globalnego przeliczenia. [D5–D6]

## Rzeczywiste czasy

Przy Q=0 mediany CPU aktualizacji EAGER_INDEXED wyniosły 0,641 µs dla K=64, 4,636 µs dla K=1024 i 43,414 µs dla K=16 384. Odpowiadające mediany czasu ściennego wyniosły 0,481 µs, 4,466 µs i 43,184 µs. Każda liczba jest medianą 51 obserwacji: siedemnastu dla każdego z trzech ziaren. W największym przypadku p95 czasu ściennego wyniosło 52,268 µs, a p99 i maksimum 62,233 µs. [D1–D2]

Koszt horyzontu jest sumą zmierzonej aktualizacji i całego zadanego bloku zapytań w tej samej próbie. Dla K=16 384 i Q=64 mediana CPU horyzontu wyniosła 42,964 µs w EAGER_INDEXED, 0,581 µs w DIRECT_FACTORED i 1,403 µs w VERSION_LAZY. Mediany czasu ściennego wyniosły odpowiednio 42,563 µs, 0,270 µs i 1,051 µs. Odroczona metoda przeliczyła w tych ścieżkach tylko 23–24 użyte certyfikaty, zależnie od ziarna. Wszystkie metody zwróciły identyczne odpowiedzi dla identycznych zapytań. [D1–D4]

Przy odczycie wszystkich 65 536 dokumentów kolejność wydajności była inna. Mediana CPU całego horyzontu wyniosła 0,442916 ms w EAGER_INDEXED, 0,617564 ms w DIRECT_FACTORED oraz 1,668059 ms w VERSION_LAZY. Mediany czasu ściennego wyniosły odpowiednio 0,442055 ms, 0,616606 ms i 1,667023 ms. Przy pełnym odczycie VERSION_LAZY wykonał odroczone 12 288 ocen i 8192 zmiany wartości certyfikatów. Aktualizacja i późniejsze odczyty razem ujawniają koszt, którego sam pomiar szybkiego zapisu źródła by nie pokazał. [D1–D3]

Kosztowne wcześniejsze odświeżenie może więc opłacić się przy intensywnym późniejszym użyciu. Dla rzadkich odczytów bezpośrednia mała formuła była korzystniejsza. Wyniki nie uzasadniają jednej uniwersalnej strategii. Uzasadniają mierzenie całego horyzontu oraz dopasowanie materializacji do częstości i zakresu użycia. [D1–D3]

Mediana pustego pomiaru wyniosła 170 ns CPU i 20 ns czasu ściennego w 512 próbkach. Aktualizacje DIRECT_FACTORED i VERSION_LAZY są bliskie temu poziomowi. Dlatego główny wynik oparto na dokładnych licznikach pracy, a nie na dużym ilorazie mikroskopijnych czasów. Narzutu nie odejmowano od wyników. Czasy horyzontu są sumami etapów pomiaru, nie opóźnieniami odpowiedzi rzeczywistej usługi. Przy siedemnastu próbach jednej konfiguracji p95 i p99 metodą nearest rank są oba maksimum; przy 51 obserwacjach p99 również jest maksimum. [D1–D2, D5]

## Poprawność i kompletność wykonania

W mierzonych powtórzeniach każda metoda obsłużyła 40 147 200 zapytań. Każda zwróciła 21 932 856 prawidłowych zgód i 18 214 344 prawidłowe odmowy. Są to liczności operacji sumowane po całej siatce i powtórzeniach, a nie liczba unikatowych użytkowników lub dokumentów. Nie uzyskano oszczędności przez pomijanie dozwolonych operacji. [D1–D4]

Program C++ sprawdzał każdą odpowiedź i jej wynik po zakończeniu mierzonego etapu. Osobny przebieg zbierał liczniki, dzięki czemu inkrementowanie liczników nie znajdowało się w mierzonym odcinku. Dodatkowo sprawdzano cały materializowany wektor EAGER_INDEXED. W tej metodzie kontrolę wykonywano po zapytaniach, które nie zmieniają wektora, aby przed czasowym blokiem odczytów nie wprowadzać dodatkowego skanu. [D5–D6]

Niezależny walidator Python odczytał fakty, kolejność zapytań i rzeczywiste wyniki eksportu. Wykonał 2 949 120 skalarnych ocen referencyjnych, porównał 7 077 888 rzeczywistych decyzji metod i tyle samo wyników odczytu. Zweryfikował wszystkie dziewięć zestawów, 36 stanów po zdarzeniu, 6480 wierszy prób oraz 12 960 wierszy liczników. Wynik PASS oznacza brak wykrytej rozbieżności i kompletność zadeklarowanego eksportu. [D4]

Pełne odpowiedzi każdego powtórzenia czasowego nie są wielokrotnie kopiowane na dysk. Python niezależnie porównuje pełne eksporty stanów i ścieżek, a wszystkie czasowe powtórzenia sprawdza C++. Ich pokrycie dokumentują audyt i przejrzana ścieżka weryfikacyjna. Są to jawnie rozdzielone poziomy kontroli. [D4, D6]

## Inicjalizacja, pamięć i odtwarzalność

Inicjalizacja i odtwarzanie stanu są mierzone osobno od pojedynczej aktualizacji oraz zapytań. Mediany CPU konstrukcji metody w dziewięciu zestawach wyniosły 1,549935 ms dla EAGER_INDEXED, 0,002384 ms dla DIRECT_FACTORED i 5,682372 ms dla VERSION_LAZY. Są to obserwacje budowy dla różnych K i ziaren, bez utożsamiania ich z powtarzanym kosztem każdego zdarzenia. [D7]

Szacowana pojemność kontenerów należących do EAGER_INDEXED wynosiła 983 712–1 048 992 bajty, do DIRECT_FACTORED 65 952 bajty, a do VERSION_LAZY 11 076 000 bajtów. Te liczby obejmują kopie początkowego stanu służące resetowi prób, zwłaszcza kopię certyfikatów. Nie oznaczają minimalnej produkcyjnej pamięci metody ani całego RSS procesu. Maksimum rezydentnej pamięci procesu benchmarku wyniosło 22 816 KiB. [D7–D8]

Kod skompilowano przez g++ 14.2.0 z opcjami -std=c++20 -O3 -Wall -Wextra -pedantic. Przebieg główny wykonano raz; zakończył się kodem zero po około 6,43 s czasu ściennego, łącznie z generowaniem, kontrolami i eksportem silnika. Niezależny walidator działał później. Ograniczenia procesu wynosiły 256 MiB przestrzeni adresowej i 180 s do bezpiecznego zatrzymania na granicy próby. Środowisko było współdzielone, bez gwarancji wyłącznego rdzenia. [D5, D8]

Polecenie python3 run_poc.py --out ../nowy_wynik kompiluje program, wykonuje ustalony zestaw, uruchamia walidację i analizę. Wymaga Pythona 3.10 lub nowszego oraz kompilatora C++20 na Linuksie. Nie pobiera zależności. Podana ścieżka wynikowa musi być nowa. Sam eksport można skontrolować poleceniem python3 validate.py --output results --report ../walidacja_ponowna.json, bez wykonywania benchmarku. [D9]

## Związek z rzeczywistymi systemami i zakres wniosku

Mechanizm ma odniesienie do opublikowanej inżynierii systemów autoryzacji. W artykule Zanzibar autorzy opisują, że pojedyncza zmiana relacji może prowadzić do dziesiątek tysięcy pochodnych zdarzeń indeksu Leopard. Opisują też rozwiązania mające ograniczać wpływ aktualizacji na obsługę zapytań. To potwierdza praktyczną zasadność badania rozchodzenia się skutków zmiany; nie przenosi naszych czasów ani zachowania implementacji na ten system. [L1]

Google SRE wyjaśnia, dlaczego sama liczba zapytań jest niewystarczającą miarą zapotrzebowania na zasoby: różne operacje mogą mieć różne koszty CPU. Badania Umuta Acara nad obliczeniami samodostosowującymi się dotyczą śledzenia zależności i propagacji zmian z zachowaniem poprawności. Na tym tle wkładem tego pakietu jest odtwarzalne rozdzielenie faktu źródłowego, liczby zmienionych decyzji i faktycznej pracy kilku reprezentacji. [L2–L3]

Wykonany PoC dowodzi amplifikacji obliczeń w określonej implementacji materializującej wyniki. Model obejmuje jednego użytkownika, statyczne ACL i pojedynczą aktualizację w próbie. Nie odwzorowuje współbieżności, sieci, kolejek ani rozproszonej autoryzacji. Pomiar nie obejmował utraty dostępności, więc jego wyniku nie nazywamy wykonanym DDoS. Nie ustala też kosztu wywołania takiego skutku przez zewnętrznego sprawcę. [D5–D6]

Najmocniejszy uzyskany wniosek brzmi: jedna poprawna zmiana wspólnego faktu może wywołać tysiące rzeczywistych operacji wewnętrznych, a skuteczna kontrola kosztu wymaga znajomości zależności, reprezentacji i późniejszych odczytów. W badanym przypadku zachowano identyczne odpowiedzi przy różnych rozkładach pracy. To jest sprawdzalna podstawa do projektowania i oceny mechanizmów ograniczających koszt rewalidacji. [D1–D6]

## Dane i źródła

[D1] [WYNIKI_KLUCZOWE.json](WYNIKI_KLUCZOWE.json) zawiera dokładne filtry danych, wszystkie przywołane czasy kluczowych konfiguracji, liczniki, liczności walidacji i hashe plików źródłowych. Dane czasowe mają jednostkę ns; wartości w tekście przeliczono na µs lub ms.

[D2] [Surowe pomiary czasu](results/measurements.csv), [podsumowanie konfiguracji](analysis/configuration_summary.csv) i [podsumowanie osobnych ziaren](analysis/case_summary.csv). Filtr głównego wyniku: phase=measured, event=SHARED_REVOKE, K=16384, Q=0, method=EAGER_INDEXED. Skalowanie zmienia K; porównanie horyzontu zmienia Q i method.

[D3] [Surowe liczniki pracy](results/counters.csv) i [niezależna referencja zmian](results/reference.csv). Liczniki aktualizacji mają scope=update, a późniejszych odczytów scope=query. Dokładne zestawy wejściowe i wyeksportowane odpowiedzi znajdują się w podkatalogach results/datasets.

[D4] [Pełna niezależna walidacja](validation_main.json), [audyt prób](results/audit.csv) oraz [walidator](validate.py). Pole totals określa zakres kontroli. Status całego przebiegu zapisano w results/status.json.

[D5] [Protokół zapisany przed pomiarami](PROTOKOL.md), [potwierdzenie zapisu protokołu](protocol_receipt.json), [zamrożone wersje kodu](code_receipt.json) i [kod C++](poc.cpp).

[D6] [Dowód i audyt](DOWOD_I_AUDYT.md) oraz [dokumentacja silnika](README_ENGINE.md).

[D7] [Pomiary inicjalizacji metod](results/init.csv) i [pomiary przygotowania danych](results/data_init.csv). Odtworzenie migawki ma własne kolumny reset w surowych pomiarach. Kalibrację zapisano w results/clock_calibration.csv.

[D8] [Środowisko](environment.json), [potwierdzenie wykonania](execution_receipt.json) i [pełny dziennik przebiegu](main_stdout.log).

[D9] [Uruchomienie pakietu](run_poc.py), [analiza](analyze.py), [budowa skrótu dowodowego](build_evidence.py) i [instrukcja](README.md).

[L1] Ruoming Pang i współautorzy, „Zanzibar: Google’s Consistent, Global Authorization System”, USENIX ATC 2019, sekcja 3.2.4: https://www.usenix.org/system/files/atc19-pang.pdf

[L2] Alejandro Forero Cuervo, „Handling Overload”, Google SRE, zwłaszcza część „The Pitfalls of Queries per Second”: https://sre.google/sre-book/handling-overload/

[L3] Umut A. Acar, „Self-adjusting Computation”, rozprawa doktorska, Carnegie Mellon University, 2005; wykorzystano oficjalny abstrakt: https://csd.cs.cmu.edu/academics/doctoral/degrees-conferred/umut-a-acar

Stan weryfikacji źródeł: 10.12.2026.
