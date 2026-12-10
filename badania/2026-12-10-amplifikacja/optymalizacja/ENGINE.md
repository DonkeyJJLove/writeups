# Silnik porównania równych wejść po 100 kB

To rozszerzenie korzysta z protokołu i dowodu zapisanych w `PROTOKOL_I_DOWOD.md`. Oryginalny `poc/poc.cpp` jest dołączony do jednostki kompilacji ze zmienioną wyłącznie nazwą jego funkcji `main`; plik źródłowy pozostaje niezmieniony. Trzy oryginalne klasy silnika są używane bez przepisania ich algorytmów. Nowy kod dodaje dekoder ustalonego formatu, metodę BITSET_EAGER oraz osobny pomiar całych buforów. Nie jest programem sieciowym.

## Uruchomienie ustalonego zakresu

Z głównego katalogu publikacji, na Linuksie z Pythonem 3.10+ oraz g++ obsługującym C++20:

```bash
python3 optymalizacja/run_byte_benchmark.py --out ../nowy_pomiar_100kB
```

Katalog wynikowy musi być nowy. `--source` może wskazać inny egzemplarz oryginalnego `poc/results`, ale źródła muszą być dokładnie zgodne z zamrożonym generatorem dziewięciu zestawów. Program nie pozwala zwiększyć N, K, liczby rekordów, ziaren, prób ani rodzajów operacji. Po kompilacji runner zapisuje `pre_run_receipt.json` z hashami dowodu, kodu, binarki i wszystkich 18 użytych źródłowych plików danych. Dopiero potem uruchamia pomiar.

Runner zapisuje ponadto środowisko, dziennik kompilacji, dziennik wykonania, `execution_receipt.json` i manifest 27 rzeczywistych buforów z długościami i SHA-256. Kompilowana binarka jest artefaktem odtworzenia; jej hash pozwala powiązać wykonanie z konkretnym buildem. C++ egzekwuje 256 MiB przestrzeni adresowej i sprawdza 180-sekundowy budżet na granicach skończonych prób. Runner ma dodatkowy limit 210 sekund dla procesu pomiarowego. Żaden wynik nie zwiększa limitów ani rozmiaru próby.

## Dane i przygotowanie

Oryginalna klasa Data ma konstruktor odtwarzający zamrożone dane. Rozszerzenie korzysta z tego konstruktora, a następnie porównuje każdy z 65 536 rekordów z istniejącym `docs.bin`, włącznie ze wszystkimi słowami payloadu. Porównuje również całą permutację `queries_qN.u32le`. Źródła służą więc do pełnego sprawdzenia równoważności, a nie tylko do etykietowania wygenerowanych danych.

Ten wspólny koszt obejmuje regenerację, odczyt i sprawdzenie plików. Jest zapisany w `data_preparation.csv` jako `reconstruction_and_source_verification_*`. Nie należy nazywać go czystym czasem odczytu dysku. Konstrukcja każdej reprezentacji ma oddzielny pomiar w `construction.csv`. Estymowana pojemność obejmuje przechowywaną migawkę potrzebną do resetu, lecz nie jest całkowitym RSS procesu ani minimalną pamięcią produkcyjnego rozwiązania.

Pierwsze 12 500 identyfikatorów nie jest wybierane na podstawie czasów. To początek wcześniej ustalonej permutacji całego zbioru. READ i CHANGE mają identyczne odczyty na pozycjach 1–12 499. Pozycja 0 ma różną operację. REPEAT_REVOKE ma tylko identyczne cofnięcia. Wszystkie trzy pliki mają po 100 000 bajtów.

## Reprezentacja bitmapowa i rachunek pracy

BITSET_EAGER buduje osiem bitmap grup oraz bitmapy bezpośrednich zgód i lokalnych zakazów. Wektor aktualnych decyzji i jego początkowa migawka zajmują po 1024 słowa 64-bitowe. Pierwsze cofnięcie grupy 0 zmienia maskę 131 na 130, a następnie przelicza cały wektor według dowiedzionej formuły. Kolejne identyczne cofnięcia kończą się po rozpoznaniu niezmienionej maski.

Właściwa aktualizacja przechodzi przez 1024 pozycje słów. Dla każdej pobiera słowo bitmapy bezpośrednich zgód, dołącza dwiema operacjami OR bitmapy pozostałych aktywnych grup i stosuje AND z dopełnieniem zakazu. Pusta grupa 7 pozostaje elementem tego ustalonego rachunku; nie dobierano skrótu specyficznego dla jej pustej bitmapy. Słowo jest zapisywane, jeśli jego wartość się zmieniła. Oddzielny przebieg liczący sumuje różniące się bity za pomocą popcount. Nie ma tego popcount w przebiegu czasowym.

`bitmap_word_evaluations` oznacza przeliczone pozycje słów. `bitmap_group_or_operations` liczy OR bitmap grup. `bitmap_word_writes` oznacza faktycznie zapisane zmienione słowa, a `bitmap_changed_bits` liczy zmienione decyzje. `bitmap_query_bit_tests` liczy ekstrakcje bitu przy odczytach. Nie są to liczniki instrukcji maszynowych ani fizycznych transakcji pamięci. Skalarne oceny oryginalnych metod mają osobne pola z nazwą `scalar_authorization_evaluations`.

## Granice zegara i kontrola poprawności

Każda próba alokuje bufory odpowiedzi przed resetem i przed zegarem. Osobny timer mierzy reset. Timer horyzontu obejmuje dekodowanie 12 500 rekordów, weryfikację ich formatu, wywołania operacji, zapis odpowiedzi do gotowego bufora i odczyt payloadu przy zgodzie. Nie obejmuje eksportu, pełnego audytu stanu ani generowania referencji. Zegary i wrapper są identyczne z pierwotnym silnikiem; zapisano 512 kalibracyjnych obserwacji.

Po zatrzymaniu zegara każda odpowiedź bool i digest jest porównywana z niezależnym skalarnym referentem. Następnie zapytano o wszystkie 65 536 dokumentów, aby sprawdzić pełny końcowy stan oraz payload. Ta kontrola może odświeżyć pozostałe certyfikaty VERSION_LAZY, dlatego jest wykonana poza timerem i poza licznikami profilu. Następny przebieg zaczyna się zawsze od pełnego resetu.

Oddzielny przebieg licznikowy powtarza ten sam bufor po osobnym resecie. Ponownie sprawdzana jest każda odpowiedź i cały końcowy stan. Oryginalny skalarny referent używa jawnej analizy grup i nie korzysta z funkcji bool mierzonego silnika ani z bitmapowej formuły zbiorczej. Niezależność ta dotyczy algorytmu referencyjnego wewnątrz C++; dalszy walidator Python może odtworzyć odpowiedzi z zapisanych źródeł i eksportów.

Źródłowe wejście jest dekodowane w każdej próbie, również dla REPEAT_REVOKE. Brak kolejnej zmiany stanu nie jest brakiem kosztu obsługi polecenia. Nie ma resetu ani przywracania grupy wewnątrz bufora. Każda próbka odpowiada całemu wejściu 100 000 bajtów.

## Eksport i znaczenie plików

`measurements.csv` zawiera 2160 wierszy: 1836 właściwych oraz 324 rozgrzewających. Klucz to dataset, K, seed, profil, faza, numer próby, metoda i pozycja metody w neutralnej permutacji. Czasy są w nanosekundach. `horizon_*` jest jednym ciągłym timerem całego bufora, a `reset_*` odrębnym timerem resetu.

`counters.csv` ma jeden wiersz na próbę. Rozróżnia zdekodowane bajty i rekordy, liczbę wywołań aktualizacji, faktyczne zapisy źródła, ocenę w aktualizacji i odczytach, wersje, certyfikaty, bitmapy, zgody, odmowy i słowa payloadu. `audit.csv` dokumentuje sprawdzenie wszystkich odpowiedzi oraz obu pełnych stanów po przebiegach czasowym i licznikowym. Każda niezgodność przerywa program.

Katalog `traces/` zawiera po trzy binarne wejścia dla każdego zestawu. Katalog `answers/` zawiera rzeczywiste odpowiedzi z pierwszego prawidłowo zweryfikowanego mierzonego przebiegu każdej metody i profilu. Każda odpowiedź zajmuje dziewięć bajtów: jednobajtowy bool, potem uint64 little-endian. Kolejność odpowiada operacjom odczytu w ścieżce. READ ma 12 500 odpowiedzi, CHANGE 12 499, a REPEAT_REVOKE ma pusty plik odpowiedzi, ponieważ nie ma odczytów.

Skończone wykonanie nie odwzorowuje HTTP, infrastruktury ani kosztu zewnętrznego sprawcy. Równe wejścia mają różne znaczenie operacyjne. Szczególnie CHANGE po cofnięciu może wykonać mniej dozwolonych odczytów payloadu niż READ. Wnioski czasowe muszą uwzględniać te liczniki oraz koszt przygotowania reprezentacji.
