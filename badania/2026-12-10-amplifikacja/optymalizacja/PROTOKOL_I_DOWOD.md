# Równe wejścia po 100 kB: protokół i dowód przed pomiarem

Data: 10 grudnia 2026. Uzupełnienie istniejącego PoC, ustalone przed wykonaniem nowego benchmarku. Przedmiotem jest koszt lokalnego przetwarzania dwóch rodzajów operacji i optymalizacja poprawnej rewalidacji. Badanie korzysta z istniejących dziewięciu zestawów syntetycznych danych. Nie obejmuje HTTP, sieci ani usługi zewnętrznej.

## Pytanie badawcze

Czy wejścia o identycznej długości, ale różnej treści operacyjnej, powodują różny koszt CPU w tym samym stanie początkowym? Jak wynik zmienia zasobooszczędna reprezentacja decyzji? Odpowiedź wymaga oddzielnego rachunku bajtów, zmian stanu, odczytów, wykonanej pracy i przygotowania danych. Sam współczynnik ocen na zmieniony fakt z pierwotnego PoC nie odpowiada na to pytanie.

Przez 100 kB rozumiemy dokładnie 100 000 bajtów, a nie 102 400 bajtów. W każdym wejściu znajduje się 12 500 rekordów po osiem bajtów. Rekord zawiera jednobajtowy kod operacji, trzy zarezerwowane bajty zerowe i czterobajtowy argument bez znaku little-endian. Dwa obsługiwane rodzaje operacji to odczyt wskazanego dokumentu i cofnięcie członkostwa w grupie 0. Zarezerwowane bajty są częścią wspólnego formatu i są rozliczane jednakowo w każdym wejściu.

Jest to jawne kodowanie eksperymentalne. 100 kB pliku wejściowego nie oznacza 100 kB ruchu HTTP/TLS ani dowodu kosztu aplikacji `test.php`. Nie są mierzone nagłówki, połączenia, obsługa sieci, baza SQL, transfer odpowiedzi ani infrastruktura. Program ma faktycznie zdekodować i obsłużyć zapisany bufor, więc długość wejścia nie jest wyłącznie hipotetycznym przelicznikiem wcześniejszych pomiarów.

## Trzy ustalone ścieżki

READ zawiera 12 500 odczytów. Identyfikatory to pierwsze 12 500 pozycji zapisanej wcześniej permutacji `queries_qN.u32le` danego zestawu. Ich kolejność nie jest dobierana na podstawie uzyskanego czasu.

CHANGE ma tę samą długość i liczbę rekordów. Pierwszy rekord zastępuje odczyt pojedynczym cofnięciem członkostwa w grupie 0. Pozostałe 12 499 odczytów zachowuje identyfikatory i kolejność pozycji 1–12 499 ścieżki READ. Profile różnią się więc semantyką pierwszej operacji, stanem dalszej autoryzacji oraz możliwą liczbą dozwolonych odczytów. Nie są funkcjonalnie identycznymi zadaniami.

REPEAT_REVOKE składa się z 12 500 identycznych cofnięć tego samego członkostwa. Pierwsza operacja zmienia stan, wszystkie następne zastają grupę już usuniętą. Ta ścieżka sprawdza idempotencję i koszt obsługi operacji bez zmiany. Nie ma przywracania członkostwa ani resetu wewnątrz żadnego wejścia.

Każda ścieżka ma dokładnie 100 000 bajtów oraz 12 500 rekordów. Trzeci profil nie wykonuje odczytów dokumentów. Dlatego czasy całych ścieżek opisują koszt ich rzeczywistej treści, a nie izolowany koszt jednego rodzaju operacji. Liczba zgód, odmów i odczytanych słów payload musi być podana wraz z czasem.

## Dowód D1: powtarzanie cofnięcia nie powtarza zmiany stanu

Niech `f(M)=M & ~1` oznacza usunięcie grupy 0 z maski członkostw. Wtedy `f(f(M))=(M & ~1) & ~1=M & ~1=f(M)`. Operacja jest idempotentna. W początkowym stanie bit 0 jest ustawiony; po pierwszym cofnięciu jest wyzerowany i kolejne identyczne cofnięcia nie zmieniają maski.

Oryginalny silnik przed rewalidacją oblicza różnicę masek. Dla zerowej różnicy kończy aktualizację. W całej ścieżce REPEAT_REVOKE zachodzi zatem `ΣU=1`. Dla EAGER_INDEXED suma ocen aktualizacji wynosi `ΣR=3K/4`, a suma zmienionych wartości decyzji `ΣW=K/2`. Nie mnożymy tych wartości przez liczbę rekordów. Pozostaje koszt zdekodowania 12 500 poleceń i sprawdzenia braku zmiany dla 12 499 z nich.

Dla `K=16 384` przewidywanie wynosi dokładnie jeden zmieniony fakt, 12 288 ponownych ocen i 8192 zmiany decyzji w całym wejściu, a nie tyle na każdy jego rekord. Wcześniejsze niezależne próby po resecie nie są równoważne takiej ciągłej ścieżce.

## Dowód D2: równoważność reprezentacji bitmapowej

Nowa metoda BITSET_EAGER zachowuje tę samą funkcję autoryzacji. Dla każdej grupy g powstaje bitmapa `G_g`, której bit d jest równy jeden wtedy i tylko wtedy, gdy grupa g występuje w ACL dokumentu d. Bitmapy `P` i `D` kodują odpowiednio bezpośrednią zgodę i lokalny zakaz. Maska członkostw wyznacza zbiór aktywnych grup.

Aktualny wektor decyzji jest obliczany wzorem `A=(P ∨ ⋁_{g∈M}G_g) ∧ ¬D`. Dla dowolnego dokumentu d bit `A[d]` jest prawdziwy wtedy i tylko wtedy, gdy nie ma lokalnego zakazu oraz istnieje bezpośrednia zgoda lub grupa wspólna dla ACL i członkostw. Jest to dokładnie pierwotna formuła `(!deny[d]) && (direct[d] || ((acl[d]&M)!=0))`.

Operacje OR, AND i NOT działają niezależnie na poszczególnych bitach słowa. Zastosowanie wzoru do słowa 64-bitowego daje więc jednocześnie poprawne wyniki 64 dokumentów. Ponieważ `N=65 536` jest podzielne przez 64, pełna bitmapa zawiera dokładnie 1024 słowa i nie ma nieużywanych bitów końcowych. Przeliczenie wszystkich słów zapewnia poprawność całego wektora. Odczyt decyzji jest ekstrakcją jednego bitu, a odczyt payloadu zachowuje oryginalną semantykę.

Po rzeczywistej zmianie członkostwa metoda odświeża 1024 pozycje słów. To nie jest twierdzenie o 1024 pojedynczych instrukcjach CPU: każda pozycja wymaga odczytów masek oraz odpowiednich operacji bitowych i zapisu wyniku. Suma różniących się bitów przed i po aktualizacji nadal wynosi `K/2`. Zmienia się sposób wykonania obliczeń, nie liczba logicznie zmienionych uprawnień.

Do liczników bitmapowych należy osobno zapisać przetworzone pozycje słów i zmienione bity. Nie wolno przedstawiać braku wywołań skalarnej funkcji jako braku pracy. Dowód równoważności poprzedza pomiar; ewentualna przewaga czasowa pozostaje pytaniem empirycznym.

## Dowód D3: granica wniosku z równych bajtów

Równość długości wejść ustala tylko jedną zmienną. Koszt zależy także od treści poleceń, stanu początkowego, struktury zależności, reprezentacji i wymaganych odpowiedzi. Dlatego `B_1=B_2` nie implikuje `T_1=T_2`. Nie implikuje też przewagi dowolnego wejścia zmieniającego stan. Profil REPEAT_REVOKE zawiera wiele poleceń, ale tylko jedną rzeczywistą zmianę.

W CHANGE po cofnięciu część późniejszych odczytów może zostać prawidłowo odmówiona. Odmowa nie czyta ośmiu słów payloadu. Różnica całkowitego czasu względem READ łączy koszt aktualizacji ze zmianą kosztu późniejszych odczytów. Podanie liczników pozwala tę różnicę zinterpretować. Nie można automatycznie przypisać całej różnicy czasu amplifikacji aktualizacji.

Żaden z trzech profilów nie wykazuje utraty dostępności. Program jest zamkniętym lokalnym wykonaniem, a nie usługą obsługującą konkurujące żądania. Wynik może wykazać różnicę kosztu na te same 100 kB oraz jej podatność na optymalizację poprawnej implementacji.

## Ustalony zakres pomiaru

Używamy istniejących `K={64,1024,16384}` oraz ziaren `{1729,2718,31415}`, przy stałym `N=65536`. Zachowujemy trzy oryginalne metody i dodajemy BITSET_EAGER. Każdy profil i metoda mają trzy rozgrzewające oraz siedemnaście właściwych prób. Kolejność czterech metod jest neutralnie permutowana. Wszystkie obserwacje pozostają w danych; nie zwiększamy liczby prób ani rozmiaru wejścia na podstawie czasu.

Siatka obejmuje `9×3×4×17=1836` wierszy właściwych i `9×3×4×3=324` rozgrzewających, razem 2160 wierszy pomiaru. Każda próba zaczyna się od równoważnej początkowej migawki. Ten reset jest kosztem eksperymentalnego odtworzenia stanu i ma oddzielny pomiar. Nie zachodzi wewnątrz 100-kilobajtowej ścieżki.

Zegar całej ścieżki obejmuje dekodowanie i obsługę wszystkich rekordów, zapis wyników do przygotowanych buforów oraz odczyt payloadu przy zgodzie. Alokacje, konstrukcja reprezentacji, reset, kontrola poprawności i eksport mają odrębne granice. Zegary CPU i wall są kalibrowane 512 pustymi wrapperami. Narzutu nie odejmujemy automatycznie.

Oddzielne wykonanie po osobnym resecie zbiera liczniki. Mierzony przebieg nie inkrementuje tych liczników. Każda odpowiedź bool i digest jest weryfikowana poza timerem. Po ścieżce sprawdzany jest również cały stan 65 536 decyzji względem niezależnej referencji, także dla metody odroczonej. Ewentualna praca wymuszona przez pełny audyt nie należy do profilu wejściowego i nie może trafić do jego czasu lub liczników.

Surowe pliki mają zachować identyfikator zestawu, profil, metodę, fazę, numer próby, pozycję metody w kolejności, CPU, wall, czas resetu oraz liczniki. Pierwsza próba właściwa eksportuje rzeczywiste odpowiedzi do niezależnego sprawdzenia. Binarne wejścia zostają zapisane wraz z długością i SHA-256. Błąd dowolnej decyzji, wartości digest, liczby rekordów albo spodziewanego zakresu zmian unieważnia wynik.

## Przygotowanie i zakres optymalizacji

Współdzielony stan nie jest bezkosztowym elementem rachunku. Jeden oryginalny plik dokumentów ma `65536×67=4 390 912` bajtów. To istniejący stan, wspólny dla porównywanych profilów, odrębny od 100 000 bajtów wejścia. Generowanie lub odczyt i sprawdzenie danych, budowa indeksu i bitmap oraz przechowywanie migawek muszą otrzymać osobne pomiary lub jawny opis.

Nowa metoda optymalizuje sposób obliczenia poprawnych decyzji. Nie dobiera topologii zależności, ziaren, kolejności odczytów ani operacji tak, aby maksymalizować koszt. ACL i trzy wartości K pozostają dokładnie takie jak w opublikowanym pakiecie. Nie przypisujemy kosztu przygotowania grafu zewnętrznemu sprawcy bez modelu jego uprawnień i faktycznych działań.

Podstawowe wyniki to mediana CPU i wall na cały rzeczywisty bufor 100 000 bajtów oraz pełne liczniki. Wyniki na kB są wtórnym przeliczeniem tego samego pomiaru. Pokazujemy mediany w obrębie ziaren i medianę 51 obserwacji po ich połączeniu, z zaznaczeniem jednego środowiska pomiarowego. Koszt przygotowania reprezentacji pozostaje obok kosztu obsługi wejścia; pojedyncza obserwacja konstrukcji dla zestawu nie jest rozkładem kosztu budowy.

## Kryterium rozstrzygnięcia

Wniosek o różnicy kosztu dwóch treści wejścia wymaga ich identycznej długości, poprawnego dekodowania, zachowania wszystkich wymaganych odpowiedzi i porównania w tym samym środowisku. Wniosek o optymalizacji wymaga identycznego profilu, danych i odpowiedzi obu implementacji oraz osobnego pokazania kosztu ich budowy. Sama zmiana liczby liczników albo jednostek nie jest przyspieszeniem.

Jeśli po poprawnej optymalizacji różnica czasu znika, maleje albo zmienia znak, wynik należy pokazać. Jeżeli powtórne cofnięcia są idempotentne, nie wolno dopisywać im ponownej rewalidacji. Dowiedzione równania ustalają oczekiwaną logikę; czas pozostaje obserwacją nowego wykonania.

## Źródła i powiązanie z głównym badaniem

[Główne opracowanie](../README.md), [pierwotny protokół](../poc/PROTOKOL.md), [kod źródłowy](../poc/poc.cpp), [dowód modelu](../poc/DOWOD_I_AUDYT.md) oraz [format wejściowych danych i liczników](../poc/README_ENGINE.md).
