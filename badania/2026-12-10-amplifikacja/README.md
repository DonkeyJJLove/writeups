# Jedna zmiana, tysiące skutków. PoC mechanizmu amplifikacji rewalidacji

**Sebastian Wieremiejczyk · 10 grudnia 2026 · model, wykonanie, dowody i zagrożenia**

Jedno cofnięcie członkostwa w grupie zmieniło podstawę dostępu do tysięcy dokumentów. W wykonanej implementacji z materializowanymi decyzjami spowodowało to **12 288 ponownych ocen i 8192 zmian wyniku**, przy niezmienionych dokumentach i jednej zmianie faktu źródłowego. Ten katalog zawiera cały PoC: model, implementacje, wejścia, rzeczywiste pomiary, niezależną walidację, przewód dowodowy, grafy oraz analizę zagrożeń. Każdy etap prowadzi do sprawdzalnych plików. [E1–E5]

Dalszy krok badania porównuje rzeczywiste wejścia po **100 kB**. Dowód równoważności pozwolił wprowadzić reprezentację bitmapową; w największym przypadku obniżyła ona CPU profilu „jedna zmiana i odczyty” z **166,887 µs do 78,696 µs**. W rachunku obejmującym budowę reprezentacji i pojedynczą partię najniższy koszt uzyskała metoda bezpośrednia. Szczegóły, surowe wyniki i ograniczenia są częścią tego samego ciągu badawczego. [E10–E14]

Praca wykazuje mechanizm o dwóch istotnych konsekwencjach dla bezpieczeństwa. Utrzymywanie gotowych decyzji może przenieść koszt jednej operacji na wiele zależności. Z kolei użycie dawnej zgody bez potwierdzenia aktualności może dopuścić operację, która po zmianie nie jest już dozwolona. Pierwszą konsekwencję zmierzono podczas wykonania C++. Drugą wykazano formalnie i odtworzono jako kontrfaktyczną analizę zapisanych stanów. Wszystkie trzy właściwe implementacje zwracały poprawne odpowiedzi. **Utrata dostępności, DoS oraz DDoS nie były wynikiem tego doświadczenia.** [E2–E6]

To jest jeden ciąg badawczy. Bieżącym punktem wejścia jest ten artykuł. Katalog `poc/` zachowuje wszystkie 385 plików pierwotnego pakietu, łącznie z historycznym raportem i krótszym artykułem, w niezmienionej postaci. `dowody/` zawiera ponowną walidację i nowy świadek kontrfaktyczny. `grafy/` zawiera figury pierwszego eksperymentu, ich dane oraz kod odtworzenia. `optymalizacja/` zawiera dalszy dowód, pomiar równych wejść po 100 kB, czwartą implementację, nowe wyniki i niezależną walidację. Materiał źródłowy zachowuje swój pierwotny protokół; nowe grafy i analiza aktualności są jawnie dodaną warstwą publikacji. [E7]

## 1. Problem: poprawna operacja o skutkach większych niż jej zapis

System autoryzacji odpowiada na pytanie o konkretny dokument, ale podstawa odpowiedzi może znajdować się poza dokumentem. Członkostwo użytkownika w grupie jest współdzielonym faktem. Tysiące dokumentów mogą odwoływać się do tego samego faktu, mimo że każdy z nich ma własną listę dostępu. Zmiana jednego członkostwa nie musi zmieniać treści dokumentów ani ich ACL, aby zmienić znaczenie zapisanych wcześniej zgód. [E1–E2]

Z tego wynikają dwa osobne pytania. Pierwsze brzmi: ile wyników naprawdę zmieniło wartość? Drugie: ile pracy wykonuje wybrana reprezentacja, żeby po zmianie nadal odpowiadać poprawnie? Ich rozdzielenie jest podstawą PoC. Nie zakładamy, że każdy logicznie zmieniony wynik trzeba natychmiast przeliczyć. Weryfikujemy trzy działające sposoby realizacji tego samego kontraktu i sprawdzamy także późniejsze użycie danych. [E1–E3]

Operacja źródłowa w eksperymencie jest zaufaną operacją administracyjną. Model nie udostępnia publicznego endpointu i nie daje przeciwnikowi praw do zmiany członkostw. Ustalenie, czy nieuprawniony albo ograniczony użytkownik może uruchomić podobny mechanizm w konkretnym produkcie, wymagałoby odrębnych danych o uprawnieniach i granicach usługi. Sam fakt, że legalna operacja powoduje dużo pracy, nie ustanawia jeszcze takiej ścieżki ataku. [E1–E2]

## 2. Kontrakt, od którego zaczyna się dowód

Repozytorium zawiera `N=65 536` syntetycznych dokumentów i jednego syntetycznego użytkownika. Dokument ma maskę ośmiu grup ACL, bezpośrednią zgodę i lokalny zakaz. Użytkownik ma aktualną maskę członkostw. Lokalny zakaz ma pierwszeństwo. Dokładna funkcja decyzji jest następująca: `allow(d)=(!deny[d]) && (direct[d] || ((acl[d]&M)!=0))`. [E1–E2]

Przy zgodzie operacja odczytu zwraca bit `true` oraz XOR ośmiu syntetycznych słów dokumentu. Przy odmowie zwraca `false` i zero. Weryfikacja obejmuje oba pola, więc dozwolony dokument o zerowym XOR nie może zostać pomylony z odmową. XOR służy wyłącznie jako kontrolowany wynik pracy na danych. Nie jest funkcją kryptograficzną ani mechanizmem ochrony. [E1–E3]

Zmiana uprawnienia kończy się przed następnym zapytaniem. Wykonanie jest jednowątkowe: fakty nie zmieniają się między sprawdzeniem a odczytem. Każda odpowiedź po zakończeniu aktualizacji musi odpowiadać nowemu stanowi. Kontrakt dopuszcza zachowanie nieaktualnego cache dokumentu, którego nikt nie używa, pod warunkiem sprawdzenia aktualności przed wykorzystaniem wyniku. Te warunki wyznaczają zakres dowodu i nie zastępują problemu współbieżności w rzeczywistej usłudze. [E1–E2]

## 3. Konstrukcja, która pozwala policzyć skutek przed pomiarem

Użytkownik początkowo należy do grup 0, 1 i 7. Grupa 7 nie występuje w żadnym ACL i służy jako kontrola. Liczba dokumentów odwołujących się do grupy 0 wynosi `K`, a w protokole przyjmuje kolejno 64, 1024 i 16 384. Całkowite `N` pozostaje stałe. Dla każdej wartości `K` użyto ziaren 1729, 2718 i 31415. Powstaje dziewięć konkretnych zbiorów danych, zapisanych razem z kolejnością odczytów. [E1, E3]

Zbiór zależny podzielono na cztery rozłączne klasy. Pierwsza połowa ma jedynie zgodę przez grupę 0. Kolejna jedna czwarta ma również zgodę przez grupę 1. Następna jedna ósma ma bezpośrednią zgodę. Ostatnia jedna ósma ma lokalny zakaz. Dokumenty poza tym zbiorem nie zależą od grup 0 ani 7. Identyfikatory są deterministycznie przemieszane, a podział i wszystkie ziarna ustalono przed pomiarami. Nie wybierano korzystnej konfiguracji na podstawie uzyskanego czasu. [E1–E3]

![Graf mechanizmu: jedno cofnięcie członkostwa, cztery klasy dokumentów, wybór indeksu i skutki rewalidacji](grafy/01_mechanizm.png)

**Rysunek 1.** Mechanizm dla `K=16 384`. Graf rozdziela zależność semantyczną, ponowną ocenę i rzeczywistą zmianę decyzji. Dokumenty z alternatywną grupą wymagają oceny w badanym indeksie, lecz zachowują zgodę. Bezpośrednie zgody i lokalne zakazy nie trafiają do indeksu zależności od członkostwa. Źródła: protokół, implementacja oraz liczniki. [E1–E4]

## 4. Twierdzenie pierwsze: dokładnie połowa zależnych decyzji się zmienia

Oznaczmy przez `U` liczbę zmienionych faktów źródłowych, przez `L` liczbę zmienionych wyników logicznych, a przez `R` liczbę wykonanych ocen autoryzacji w jawnie określonym zakresie. Usunięcie członkostwa w grupie 0 daje `U=1`. Nie zmienia lokalnych zakazów, bezpośrednich zgód, ACL ani payloadu. [E1–E2]

**Twierdzenie T1.** Dla opisanej rodziny danych po cofnięciu członkostwa zachodzi `L=K/2`. Dowód polega na sprawdzeniu czterech klas. W pierwszej jedyna podstawa zgody znika, więc wszystkie `K/2` wyników przechodzą z `true` na `false`. W drugiej pozostaje grupa 1. W trzeciej pozostaje zgoda bezpośrednia. W czwartej nadal obowiązuje zakaz. Poza zbiorem zależnym usunięta grupa nie występuje. Zmienione identyfikatory są zatem dokładnie pierwszą połową zapisanej listy `dependent_ids.u32le`. [E1–E3]

Jest to dowód dokładnego zbioru różnic, nie jedynie ich liczności. Nie wymaga pomiaru czasu ani dopasowania krzywej. Dla trzech wartości `K` przewiduje odpowiednio 32, 512 i 8192 zmian. Niezależny walidator odtworzył te zbiory z zapisanych faktów i porównał je z wyeksportowanymi decyzjami. [E2–E5]

## 5. Twierdzenie drugie: badany indeks wykonuje trzy czwarte K ocen

Metoda `EAGER_INDEXED` przechowuje gotową decyzję każdego dokumentu. Odwrotny indeks prowadzi od grupy do dokumentów, których wynik może zależeć od członkostwa. Pomija dokumenty z bezpośrednią zgodą i lokalnym zakazem, ponieważ przy niezmienionych flagach lokalnych zmiana grupy nie zmieni ich wyniku. [E1–E2]

**Twierdzenie T2.** W obsługiwanym zdarzeniu `SHARED_REVOKE` aktualizacja odwiedza `K/2+K/4=3K/4` wpisów indeksu i wykonuje dokładnie tyle pełnych ocen. Stąd `R=3K/4`, natomiast liczba faktycznych zmian zapisanych wartości wynosi `W=L=K/2`. Dowód wynika z zawartości indeksu oraz pojedynczej oceny każdego odwiedzonego dokumentu. Oddzielny przebieg licznikowy potwierdza każdą z tych wielkości. [E2–E4]

Przy największym `K` daje to `U=1`, `R=12 288` i `L=W=8192`. Współczynnik `R/U=12 288` oznacza liczbę ocen na zmieniony fakt. `L/U=8192` oznacza rozpiętość zmiany decyzji. `R/L=1,5` opisuje dodatkowe oceny wynikające z konserwatywności konkretnego indeksu. Żaden z tych ilorazów nie jest ilorazem kosztu CPU ani kosztem przeciwnika. Dla zdarzenia bez zmiany faktu `U=0`, więc ilorazu przez `U` nie definiujemy. [E2–E4]

![Liczba ponownych ocen i zmienionych decyzji względem liczby zależnych dokumentów](grafy/02_liczniki.png)

**Rysunek 2.** Wykonane oceny `R` i zmienione wyniki `L`, przy stałym `N`. Dla każdego `K` sprawdzono 51 obserwacji właściwych: po 17 z każdego z trzech ziaren, dla `SHARED_REVOKE`, `Q=0`, `EAGER_INDEXED`. Linie łączą trzy zbadane punkty; nie przedstawiają dodatkowych pomiarów. W tej rodzinie wzrost pracy jest liniowy względem `K`. PoC nie dowodzi wykładniczej eksplozji kombinatorycznej. [E4, E8]

## 6. Kontrole: co odróżnia przyczynę od samej korelacji czasu

Ten sam silnik obsłużył trzy zdarzenia kontrolne. Ustawienie lokalnego zakazu dokumentu 0 zmienia jeden fakt; EAGER_INDEXED podczas aktualizacji wykonuje jedną ponowną ocenę i zmienia jedną decyzję. Cofnięcie członkostwa w nieużywanej grupie 7 zmienia fakt, lecz w tej metodzie powoduje zero ocen i zero zmian decyzji. Zapis już obowiązującego członkostwa nie zmienia nawet źródła i nie uruchamia rewalidacji. Kontrole wykonano we wszystkich dziewięciu zestawach. [E1, E4–E5]

Zestawienie ma znaczenie przyczynowe: rozmiar całego repozytorium jest stały, a zmienia się zadany zakres zależności. Liczniki pokazują bezpośrednio wykonaną pracę, a kontrole pokazują, że sam zapis faktu nie wystarcza do wywołania szerokiej rewalidacji. Zakres wniosku pozostaje związany z tą konstrukcją danych i kodem. Eksperyment nie estymuje częstości takich konfiguracji w produkcyjnych systemach ani rozkładu wszystkich możliwych ACL. [E1–E5]

## 7. Pomiar kosztu: czas ma osobny dowód

Mediany czasu CPU samej aktualizacji `EAGER_INDEXED` wyniosły 0,641 µs dla `K=64`, 4,636 µs dla `K=1024` i 43,414 µs dla `K=16 384`. Odpowiadające mediany czasu ściennego wyniosły 0,481 µs, 4,466 µs i 43,184 µs. Każda mediana obejmuje 51 pomiarów właściwych przy `Q=0`. Surowe obserwacje zachowano, łącznie z wartościami odstającymi. [E4, E8]

![Rozkłady czasu CPU i czasu ściennego aktualizacji dla trzech rozmiarów zależności](grafy/03_czas_aktualizacji.png)

**Rysunek 3.** Wszystkie obserwacje, mediana i opisowy przedział międzykwartylowy. Nie jest to przedział ufności ani pomiar ogona opóźnień produkcyjnej usługi. Pięćdziesiąt jeden obserwacji z trzech ziaren wykonano w jednym środowisku; nie odpowiadają 51 niezależnym maszynom. [E4, E8]

Silnik mierzył CPU zegarem `CLOCK_PROCESS_CPUTIME_ID`, a czas ścienny zegarem `CLOCK_MONOTONIC`. Kalibracja obejmowała 512 pustych wrapperów pomiarowych; ich mediany wyniosły 170 ns CPU i 20 ns wall. Narzutu nie odejmowano od wyników. Szczególnie małe czasy prostych zmian źródłowych trzeba czytać w świetle tej kalibracji. Iloraz dwóch takich pomiarów nie daje wiarygodnej ekonomiki ataku. [E3–E5]

Wersja mierzona i wersja zbierająca liczniki wykorzystują tę samą logikę metod, lecz działają w oddzielnych przebiegach po osobnym resecie. Odpowiedzi są konsumowane i sprawdzane po zatrzymaniu zegara. Czas horyzontu to suma czasu aktualizacji oraz zadanego bloku odczytów. Nie obejmuje generowania danych, resetu, eksportu ani walidacji. Koszty inicjalizacji zachowano oddzielnie. [E2–E4]

Oryginalny pomiar wykonano w jednym procesie i jednym wątku. Środowisko raportowało procesor AMD EPYC 9V74, kompilator g++ 14.2.0 i Python 3.12.16. Flagi kompilacji, środowisko oraz rachunek zasobów znajdują się w pakiecie. Te informacje umożliwiają ocenę odtwarzalności, ale nie pozwalają przenieść podanych mikrosekund na dowolną usługę lub sprzęt. [E3, E9]

## 8. Kontrprzykład dla tezy o nieuniknionym kosztownym odświeżaniu

Metoda `DIRECT_FACTORED` zapisuje aktualne fakty, a decyzję wyznacza przy odczycie. Zmiana członkostwa nie wymaga odwiedzenia dokumentów. Metoda `VERSION_LAZY` przechowuje wynik wraz z wersją dokumentu i wersjami odpowiednich grup. Zmiana podnosi wersję źródła. Odczyt najpierw sprawdza aktualność, a niezgodny certyfikat przelicza przed zwróceniem odpowiedzi. [E1–E3]

**Twierdzenie T3.** Liczba logicznie zmienionych wyników nie wyznacza dolnej granicy liczby natychmiastowych ponownych ocen. Konstruktywnym dowodem jest `DIRECT_FACTORED`: po jednym zapisie źródła wykonuje zero ocen podczas aktualizacji, a każdy późniejszy odczyt oblicza poprawną decyzję. `VERSION_LAZY` również nie skanuje cache w aktualizacji. Przy `Q=0` nie ma potrzeby materializować żadnego nieużywanego wyniku. [E2–E5]

Poprawność `VERSION_LAZY` wynika z kompletności zależności zapisanych w certyfikacie, poprawnej zmiany wersji oraz sprawdzenia ich przed użyciem. Sam numer wersji niczego nie gwarantuje, jeżeli istotna zmiana nie aktualizuje wersji albo konsument ją ignoruje. W badanym modelu wszystkie obsługiwane zdarzenia zachowują ten warunek. Dowód nie obejmuje dowolnych modyfikacji ACL, dowolnej sekwencji zdarzeń ani wyścigów między wątkami. [E2–E3]

## 9. Gdzie trafia odroczony koszt

Po zmianie wykonano trzy z góry ustalone ścieżki: bez odczytów, 64 odczyty albo odczyt całego repozytorium. Dla `Q=64` połowa próby pochodzi ze zbioru zależnego, a połowa z pozostałych dokumentów. Jest to zadany profil, nie neutralna estymacja częstości odczytów w produkcji. Wszystkie metody dostają dokładnie te same identyfikatory w tej samej kolejności. [E1, E3]

Przy `K=16 384` i `Q=64` mediana CPU aktualizacji wraz z odczytami wynosiła 42,964 µs dla `EAGER_INDEXED`, 0,581 µs dla `DIRECT_FACTORED` i 1,403 µs dla `VERSION_LAZY`. W tej ścieżce metoda wersjonowana odświeżyła tylko 23–24 użyte certyfikaty. Liczba odświeżeń zależała od zapisanej próby dokumentów i nie oznaczała pomijania wymaganej kontroli. [E4, E8]

Przy `Q=65 536` mediany wyniosły odpowiednio 0,442916 ms, 0,617564 ms i 1,668059 ms. Metoda wersjonowana odświeżyła wtedy wszystkie 12 288 zależnych certyfikatów. Wcześniejsza materializacja odzyskała swój koszt dzięki tanim późniejszym odczytom. Przewaga czasowa zależy więc od całego profilu użycia. Nie można wybrać rozwiązania wyłącznie na podstawie czasu aktualizacji albo samego czasu jednego odczytu. [E4, E8]

![Koszt CPU całego horyzontu dla trzech metod i dwóch profili odczytów](grafy/04_horyzont.png)

**Rysunek 4.** Dwa panele mają różne jednostki i skale: mikrosekundy dla 64 odczytów i milisekundy dla pełnego odczytu. Pokazano te same trzy metody przy `K=16 384`, po 51 obserwacji na profil i metodę. Odwrócenie kolejności kosztów jest obserwacją tego eksperymentu, nie uniwersalnym rankingiem architektur. [E4, E8]

## 10. Po 100 kB: najpierw dowód, potem pomiar i optymalizacja

Poprzedni eksperyment mierzył koszt pojedynczego zdarzenia i zadanej liczby odczytów, ale nie porównywał równych buforów wejściowych. W jego danych identyfikatory zapytań mają znany rozmiar, natomiast operacja zmiany była wywołaniem funkcji bez zdefiniowanego kodowania wejścia. Przeliczenie dawnych czasów na kilobajty byłoby więc modelem rachunkowym, nie pomiarem takiej partii. Uzupełnienie wprowadza rzeczywiste, zapisane bufory i dekoduje je podczas mierzonego wykonania. [E3, E10–E11]

Każde wejście ma dokładnie **100 000 bajtów, czyli 100 kB**, oraz 12 500 ośmiobajtowych rekordów. Wszystkie korzystają z identycznego formatu: kod operacji, trzy zerowe bajty zarezerwowane i argument uint32 little-endian. Jest to kodowanie lokalnego modelu. Nie zawiera HTTP, TLS ani pomiaru aplikacji `test.php`. Współdzielony stan 65 536 dokumentów istnieje przed obsługą bufora i jest rozliczany oddzielnie. [E10–E11]

Profil READ zawiera 12 500 odczytów według początku wcześniej zapisanej permutacji identyfikatorów. Profil CHANGE zastępuje pierwszy odczyt jednym cofnięciem członkostwa w grupie 0 i zachowuje pozostałe 12 499 identyfikatorów w tej samej kolejności. Profil REPEAT_REVOKE zawiera 12 500 identycznych cofnięć tego członkostwa. Żaden profil nie przywraca członkostwa ani nie resetuje stanu wewnątrz bufora. To trzy ustalone treści o równych bajtach i liczbie rekordów, lecz różnych operacjach oraz wynikach. [E10–E11]

### Idempotencja daje przewidywanie przed uruchomieniem

Usunięcie grupy 0 ma postać `f(M)=M & ~1`. Zachodzi `f(f(M))=f(M)`: pierwsza operacja zmienia stan, a następne zastają grupę już usuniętą. Oryginalny silnik rozpoznaje brak różnicy masek i kończy aktualizację. Dla całego REPEAT_REVOKE przewidywanie wynosi zatem `ΣU=1`, `ΣR_update=3K/4` i `ΣW=K/2` w EAGER_INDEXED. Koszt dekodowania i sprawdzania kolejnych poleceń pozostaje, ale nie wykonuje się ponownie pracy zależnej od K. [E10]

Przy `K=16 384` całe 100 kB takich powtórek powinno więc uruchomić 12 288 ocen, nie `12 500×12 288`. Rzeczywiste liczniki potwierdziły dokładnie jeden zmieniony fakt, 12 288 ocen i 8192 zmian decyzji. Pomnożenie wyniku poprzednich niezależnych prób po resecie przez liczbę poleceń w ciągłym wejściu dałoby fałszywy rachunek. [E11–E12]

### Optymalizacja, której poprawność można wyprowadzić bit po bicie

Nowa metoda BITSET_EAGER przechowuje bitmapę dokumentów dla każdej z ośmiu grup oraz bitmapy bezpośrednich zgód i zakazów. Aktualne decyzje wyznacza formuła `A=(P ∨ ⋁_{g∈M}G_g) ∧ ¬D`. Każdy bit d spełnia dokładnie pierwotną regułę autoryzacji dokumentu d. OR, AND i NOT działają niezależnie na bitach, więc jedno słowo 64-bitowe pozwala obliczyć decyzje 64 dokumentów. Jest to zmiana reprezentacji zachowująca semantykę. [E10]

Przy `N=65 536` pełny wektor zajmuje 1024 słowa. Po rzeczywistej zmianie członkostwa metoda przelicza te 1024 pozycje, wykonuje 2048 operacji OR bitmap pozostałych aktywnych grup i stosuje lokalne zakazy. Dla największego K nadal zmienia dokładnie 8192 bitów decyzji. Liczniki słów, zapisanych słów i zmienionych bitów są oddzielne od ocen skalarnych. Nie przypisujemy bitmapie zerowego kosztu tylko dlatego, że nie wywołuje funkcji oceniającej pojedynczy dokument. [E10–E12]

Protokół i dowód utrwalono przed pomiarem. Zapis poprzedzający uruchomienie wiąże ich SHA-256 z kodem, binarką, flagami kompilacji oraz 18 źródłowymi plikami danych. Następnie wykonano jeden pełny przebieg, bez dobierania danych do uzyskanego czasu. Oryginalne trzy implementacje są dołączone bez zmiany ich źródła. [E14]

### Rzeczywisty czas całych buforów

Dla `K=16 384` mediana CPU profilu READ wyniosła **90,464 µs** w EAGER_INDEXED, **133,798 µs** w DIRECT_FACTORED, **325,962 µs** w VERSION_LAZY i **72,698 µs** w BITSET_EAGER. Dla CHANGE było to odpowiednio **166,887 µs**, **140,749 µs**, **345,381 µs** oraz **78,696 µs**. Dla REPEAT_REVOKE otrzymano **84,035 µs**, **13,901 µs**, **13,921 µs** i **15,302 µs**. Każda liczba jest medianą 51 obserwacji właściwych, po 17 z każdego z trzech ziaren. Wszystkie czasy dotyczą zdekodowania i obsługi całych 100 000 bajtów. [E11, E13]

Przy identycznym profilu CHANGE i tych samych wejściach bitmapowa rewalidacja zużyła **52,84% mniej CPU** niż pierwotny indeks. Iloraz median wynosi 2,12. Mediany dla poszczególnych ziaren również wskazują ten kierunek: EAGER_INDEXED uzyskał 180,237, 166,887 i 159,987 µs, a BITSET_EAGER 81,451, 78,246 i 77,915 µs. Odpowiedzi każdej metody pozostają zgodne. To zaobserwowana poprawa konkretnej reprezentacji w tej siatce. [E12–E13]

![Czas CPU obsługi równych buforów po 100 kB, dla trzech treści i czterech implementacji](optymalizacja/analiza/01_cpu_100kb.png)

**Rysunek 5.** Pełne obserwacje CPU, mediany i opisowy IQR. Każda partia ma 100 000 bajtów, ale profile różnią się znaczeniem operacji. Dane obejmują cały ustalony zakres K; wykres nie ekstrapoluje obciążenia sieciowego ani dostępności. [E13]

Zegar ścienny potwierdza podobną skalę w tym wykonaniu. Dla CHANGE mediany wall wyniosły 166,607 µs w EAGER_INDEXED i 78,466 µs w BITSET_EAGER. Pełne wyniki wall dla wszystkich metod, profili i K mają osobny wykres oraz surowe CSV. Zapisano również 512 pustych wrapperów: mediana CPU wyniosła 170 ns, a wall 20 ns. Nie odrzucano skrajnych próbek kalibracyjnych ani nie odejmowano ich automatycznie od czasu. [E11, E13]

Iloraz median CHANGE/READ wynosi w EAGER_INDEXED około **1,845**, a w BITSET_EAGER około **1,083**. Te wartości opisują całe profile przy równych bajtach. Nie są czystą miarą kosztu aktualizacji: CHANGE ma jeden odczyt mniej, a po cofnięciu część późniejszych dokumentów jest prawidłowo zabroniona, więc nie odczytuje się ich payloadu. Dlatego publikujemy także liczby zgód, odmów i słów odczytu. Współczynnik 12 288 ocen na zmieniony fakt nie stał się współczynnikiem 12 288 kosztu CPU na te same kilobajty. [E11–E13]

### Koszt przygotowania zmienia wybór dla pojedynczej partii

Oszczędność w obsłudze bufora nie usuwa budowy reprezentacji. Dla największego K mediana trzech jednorazowych obserwacji konstrukcji wyniosła 1603,384 µs CPU dla EAGER_INDEXED, 2,454 µs dla DIRECT_FACTORED, 2781,107 µs dla VERSION_LAZY i 1170,062 µs dla BITSET_EAGER. Estymowane własne pojemności wyniosły odpowiednio 1 048 992, 65 952, 11 076 000 i 98 320 bajtów. Zawierają odpowiednie migawki potrzebne do odtwarzania prób; nie są pomiarem minimalnej pamięci produkcyjnej ani całego RSS. [E11, E13]

Dla rachunku „budowa reprezentacji + jedna partia CHANGE” najpierw dodano w obrębie każdego ziarna zmierzony czas konstrukcji do mediany 17 czasów partii, a dopiero potem policzono medianę trzech takich sum. Wyniki to **1763,371 µs** dla EAGER_INDEXED, **146,597 µs** dla DIRECT_FACTORED, **3121,751 µs** dla VERSION_LAZY i **1248,308 µs** dla BITSET_EAGER. W tym rachunku wygrywa bezpośrednie obliczanie z faktów. Bitmapa przyspiesza obsługę przygotowanej reprezentacji, ale nie jest automatycznie najlepsza dla jednorazowego użycia. [E13]

Są to sumy oddzielnych pomiarów, nie jeden ciągły pomiar zimnego startu. Wspólne odtworzenie i sprawdzenie danych ma dodatkowy zapis w `data_preparation.csv`; każdy oryginalny plik dokumentów zajmuje 4 390 912 bajtów. Nie uznajemy tego stanu za bezkosztowy skutek 100 kB wejścia. Nie wyprowadzamy też liczby opłacalnych kolejnych partii przez traktowanie eksperymentalnych resetów jako bezpłatnej rzeczywistej sekwencji zmian. [E10–E11, E13]

### Zakres niezależnego sprawdzenia

Nowy pomiar ma 2160 wierszy: 1836 właściwych i 324 rozgrzewające. Niezależny program Python odtworzył formułę z oryginalnych faktów, sprawdził wszystkie 27 buforów po 100 000 bajtów i porównał **899 964 wyeksportowane pary bool–digest**. Sprawdził komplet liczników, audytów, konstrukcji i kalibracji. Wynik wynosi **PASS**. Jest to niezależna weryfikacja rzeczywistych eksportów pierwszych prób właściwych oraz kompletności całej siatki, nie deklaracja ponownego wykonania każdej próby czasowej przez Python. [E12]

Audyt C++ raportuje 17 999 280 porównań odpowiedzi w przebiegach czasowych i tyle samo w licznikowych, a także 141 557 760 sprawdzeń pełnego stanu w każdym rodzaju przebiegu. Pełny audyt stanu odbywa się po zatrzymaniu zegara; jego dodatkowa rewalidacja odroczonych certyfikatów nie trafia do kosztu profilu. Cały proces pomiarowy zakończył się prawidłowo. [E11–E12, E14]

Ten etap odpowiada na postawione pytanie w granicach modelu: równe bajty mogą mieć różny koszt, ale sam rozmiar wejścia nie określa tego kosztu, powtarzanie idempotentnej operacji nie powiela jej pierwszego skutku, a poprawna optymalizacja istotnie zmienia wynik. Nie zmierzono utraty dostępności ani rzeczywistego kosztu żądań HTTP. Wyniku dla tych trzech ustalonych wejść nie przenosimy na dowolną treść określaną jako „atak semantyczny”. [E10–E14]


## 11. Nowy świadek: kiedy historyczna zgoda staje się błędną zgodą

Uzupełnienie publikacji obejmuje niezależną, statyczną analizę kontrfaktyczną. Program `analyze_stale.py` czyta zapisane fakty dokumentów i sam odtwarza decyzje przed oraz po każdym zdarzeniu. Następnie sprawdza pytanie: **co zwróciłby konsument, który po zmianie bezwarunkowo korzystałby z dawnego wektora decyzji?** Nie uruchamia podatnej usługi, nie wykonuje nieuprawnionych operacji i nie zmienia oryginalnego pomiaru. [E6]

**Twierdzenie T4.** Jeżeli po zakończonym `SHARED_REVOKE` konsument nadal stosuje historyczny wektor bez kontroli aktualności, to dla każdego dokumentu pierwszej klasy zwróci `allow=true`, chociaż bieżąca formuła daje `allow=false`. Liczba takich rozbieżności wynosi `K/2`. Dowód wykorzystuje ten sam dokładny zbiór zmienionych decyzji co T1; dodatkowym założeniem jest bezwarunkowe użycie historycznego wyniku. To założenie jest jawne i nie opisuje żadnej z trzech poprawnych implementacji. [E2, E6]

Najprostszy świadek to dokument 0: ma wyłącznie grupę 0 w ACL, bez bezpośredniej zgody i bez lokalnego zakazu. Przy członkostwach `{0,1,7}` jest dozwolony. Po zmianie na `{1,7}` jest zabroniony, mimo że jego własny rekord pozostał taki sam. Stary bit `true` sam nie pozwala ustalić, który z tych stanów obowiązuje. Dawna poprawność bitu i niezmieniony format rekordu nie ustalają aktualności przesłanki. [E1, E6]

Analiza objęła 36 stanów po zdarzeniach. W największych przypadkach znalazła po 8192 historyczne zgody niezgodne z nowym stanem, dla każdego z trzech ziaren. Łącznie we wszystkich scenariuszach odnalazła 26 217 takich rozbieżności: 26 208 po współdzielonym cofnięciu członkostwa oraz 9 po lokalnym zakazie. Jest to suma wystąpień w odrębnych instancjach i scenariuszach, a nie liczba unikalnych dokumentów, nieuprawnionych operacji lub wycieków. [E6]

W zapisanych ścieżkach 64 odczytów dla `K=16 384` historyczna decyzja byłaby błędnie zezwalająca odpowiednio dla 8, 14 i 15 odczytów. Wszystkie rzeczywiste wyniki trzech badanych metod ponownie porównano z bieżącą formułą: nie stwierdzono żadnej błędnej zgody ani błędnej odmowy. Świadek pokazuje zatem konkretny warunek naruszenia autoryzacji oraz skuteczność zachowanego inwariantu aktualności w badanym zakresie. Nie przedstawia hipotetycznego naruszenia jako zaobserwowanego incydentu. [E6]

## 12. Dowiedzione zagrożenia i ich warunki

**Pierwsze ustalenie dotyczy koncentracji skutku.** Jeden współdzielony fakt wpływa na tysiące decyzji. Dowód T1 i rzeczywiste wektory pokazują dokładny zasięg zmiany. Zagrożenie dla poprawności pojawia się wtedy, gdy komponent korzystający z tych decyzji traktuje brak zmiany dokumentu jako dowód aktualności jego uprawnień. Dla dokumentu 0 oraz pozostałych elementów pierwszej klasy byłoby to rozumowanie fałszywe. [E2, E6]

**Drugie ustalenie dotyczy amplifikacji pracy.** W `EAGER_INDEXED` jedna poprawna zmiana rzeczywiście uruchomiła 12 288 ocen. Ten koszt istnieje wewnątrz mechanizmu ochrony i został zmierzony niezależnie od liczby operacji wejściowych. Konstrukcja dowodzi, że licznik zmian źródłowych nie opisuje samodzielnie obciążenia: przy tym samym `U=1` obserwujemy zero ocen, jedną ocenę albo tysiące ocen, zależnie od relacji. [E2–E4]

Z tego wynika precyzyjne ograniczenie polityki zasobów: limit liczby zmian nie określa ich kosztu bez dodatkowego ograniczenia zakresu zależności lub bezpośredniego rozliczenia pracy. W tej skończonej rodzinie maksimum jest znane i ograniczone. Nie wynika z niej koszt nieograniczony, wyczerpanie zasobów ani nieskuteczność każdego limitu liczby operacji. Połączenie limitu zdarzeń z właściwym ograniczeniem kosztu może nadal zapewniać użyteczną granicę. [E1–E4]

**Trzecie ustalenie dotyczy użycia nieaktualnej zgody.** Warunkowe twierdzenie T4 ma konkretnych świadków w zapisanych danych. Jeśli komponent pominie zarówno ponowne obliczenie, jak i wiarygodne potwierdzenie aktualności, dawna prawidłowa zgoda może stać się błędną zgodą. To dowód błędu takiej reguły konsumenta. Wydanie rzeczywistego dokumentu, naruszenie poufności albo praktyczne wykorzystanie w produkcie wymagałyby jeszcze wykazania, że rzeczywisty komponent stosuje właśnie tę regułę. [E6]

**Czwarte ustalenie dotyczy przeniesienia kosztu między fazami.** Pomiar T3 i całego horyzontu pokazuje, że tania aktualizacja może przenieść pracę do późniejszych odczytów. W przeciwnym kierunku natychmiastowa materializacja może wykonać pracę dla wyników, których nikt nie użyje. Monitorowanie tylko jednej fazy może dawać niepełny obraz kosztu operacji użytkownika. W tym doświadczeniu oba efekty są mierzalne, a poprawność wszystkich odpowiedzi pozostaje zachowana. [E4–E5, E8]

Dowód nie ustanawia konieczności wyboru między kosztowną natychmiastową rewalidacją a błędnymi zgodami. Poprawne alternatywy działają w dostarczonym kodzie. Przedmiotem zagrożenia jest konkretny związek reprezentacji, zależności i sposobu użycia wyniku, a nie sama obecność cache lub grup w systemie. [E2–E6]

## 13. Gdzie kończy się dowód dotyczący dostępności

Zwiększona liczba operacji i dodatni czas CPU są dowodem zużycia zasobów. Niedostępność jest innym obserwowalnym skutkiem. W badaniu nie określono SLO, nie mierzono kolejek oczekujących żądań ani odrzuconych poprawnych operacji, nie uruchomiono rozproszonej usługi i nie wykazano utraty dostępności. Wszystkie zaplanowane poprawnie dozwolone operacje zostały wykonane. Dlatego nie ma podstaw, aby prezentować te wyniki jako wykonany DoS lub DDoS. [E1, E4–E5]

Mechanizm można powiązać z zagrożeniem dostępności wyłącznie warunkowo: zależna praca musi konkurować o ograniczony zasób istotny dla obsługi innych operacji, a jej koszt musi przekroczyć dostępny budżet w danym horyzoncie. Do twierdzenia o wykorzystaniu przez przeciwnika dochodzi wykazanie jego rzeczywistej kontroli nad operacją wyzwalającą. Żaden z tych warunków nie zostaje automatycznie potwierdzony przez współczynnik `R/U`. Wydajność mechanizmu obronnego i utrata dostępności usługi wymagają osobnych obserwacji.

Tak wyznaczona granica wzmacnia użyteczność PoC. Wiadomo, który element zagrożenia istnieje i ma pomiar: rozchodzenie się skutku oraz konkretna wykonana praca. Wiadomo również, który element wymaga dalszych danych: przejście od tej pracy do naruszenia celu dostępności w określonym systemie. Nie przypisujemy temu pakietowi dowodu, którego nie zawiera.

## 14. Obrona wynika z miejsca, w którym powstaje skutek

Wykonane alternatywy pokazują dwie sprawdzone w tym modelu metody ograniczenia kosztu aktualizacji: obliczanie z aktualnych faktów oraz sprawdzanie wersji przed użyciem odroczonego wyniku. Obie zachowały komplet poprawnych zgód i odmów. Wybór między nimi a materializacją wymaga uwzględnienia późniejszych odczytów, kosztu inicjalizacji i pamięci, a nie wyłącznie szybkości przyjęcia zmiany. [E2–E5]

Z dowodu T4 wynika wymagany inwariant konsumenta: wynik wolno wykorzystać tylko wtedy, gdy odpowiada stanowi wymaganemu przez kontrakt operacji. W pojedynczym wątku można sprawdzić bieżące fakty bez wyścigu. W systemie współbieżnym dochodzi potrzeba właściwej migawki albo powiązania sprawdzenia z wykonaniem. Ten pakiet nie testuje implementacji takiej granicy transakcyjnej; nie należy przypisywać jej właściwości prostemu lokalnemu licznikowi wersji. [E1–E2, E6]

Rozliczanie pracy zależnej, izolacja kosztów oraz budżety zasobów są wnioskami projektowymi, a nie dodatkowymi zmierzonymi mechanizmami tego programu. Ich celem byłoby kontrolowanie kosztu tam, gdzie rzeczywiście powstaje. Sposób rozliczenia powinien odróżniać zmianę źródła, odwiedzone zależności, ponowne oceny, zmienione decyzje i późniejsze odczyty. Takie rozróżnienie jest już obecne w licznikach PoC. [E3–E4, L2]

## 15. Przewód dowodowy: od faktów do wniosku

```mermaid
flowchart TD
    P["Zamrożony protokół i formuła"] --> F["Zapisane fakty i ścieżki odczytów"]
    P --> T["Twierdzenia T1–T3"]
    F --> C["Wykonanie trzech metod C++"]
    C --> O["Decyzje, liczniki i czasy"]
    F --> V["Niezależna referencja Python"]
    O --> V
    T --> A["Potwierdzony zakres i koszt mechanizmu"]
    V --> A
    F --> S["Kontrfaktyczne użycie historycznej zgody"]
    S --> K["Świadkowie warunkowego naruszenia"]
    V --> K
```

Graf pokazuje różne role dowodów. Formuła i konstrukcja danych wyznaczają oczekiwane zbiory. Kod dostarcza wykonanie. Liczniki dostarczają rachunek pracy. Zegary dostarczają obserwację kosztu. Niezależny walidator porównuje zawartość eksportu z własną referencją. Analiza kontrfaktyczna bada odrębne założenie dotyczące konsumenta dawnych zgód. Żaden z tych etapów samodzielnie nie zastępuje pozostałych. [E1–E6]

Pełny eksport zawiera 6480 wierszy prób, w tym 5508 właściwych i 972 rozgrzewających, oraz 12 960 wierszy liczników. Pierwotny niezależny walidator i ponowna walidacja przy publikacji zwróciły `PASS`. Ponowny przebieg odtworzył 2 949 120 skalarnych decyzji referencyjnych, porównał 7 077 888 rzeczywistych decyzji trzech metod i tyle samo wartości wyniku odczytu. Sprawdził także 7 084 800 odpowiedzi przez zapisane ścieżki zapytań. [E4–E5]

Wiersze audytu C++ dokumentują porównania każdej odpowiedzi w próbach czasowych i licznikowych. Python sprawdza ich pokrycie i liczności, ale nie uruchamia ponownie wszystkich prób C++. Jego niezależny replay dotyczy wyeksportowanych pełnych stanów oraz ścieżek. Właściwe powtórzenie pomiaru wymaga uruchomienia `run_poc.py` i utworzenia nowego katalogu wynikowego. To istotna granica pomiędzy kontrolą istniejącego dowodu a nową obserwacją czasową. [E2–E5]

Oryginalne archiwum ma SHA-256 `6432514da29ba534b77193db912bd65a7af0462145c6720319779cf19fdc1024`. Po rozpakowaniu sprawdzono wszystkie 384 wpisy jego manifestu; nie znaleziono rozbieżności. W `poc/` znajduje się również sam manifest, co daje 385 plików. Hash identyfikuje konkretną zawartość. Nie jest podpisem niezależnego laboratorium ani samodzielnym dowodem wykonania pomiaru. [E7]

## 16. Odtworzenie całego łańcucha

Do sprawdzenia opublikowanego materiału wystarczy Python 3.10 lub nowszy. Z katalogu tej publikacji wykonaj poniższe polecenie. Katalog wynikowy musi być nowy. Skrypt sprawdza integralność pakietu, uruchamia niezależny replay, odtwarza świadek dawnych zgód i porównuje jego wynik z opublikowaną analizą. Następnie sprawdza wersje dowodu i kodu rozszerzenia 100 kB, odtwarza jego odpowiedzi, weryfikuje liczniki i przelicza agregaty czasu wraz z kosztem przygotowania. Nie zmienia danych pomiarowych ani nie powtarza prób czasowych.

```bash
python3 verify_publication.py --out ../weryfikacja_amplifikacji
```

Do nowego wykonania ustalonego eksperymentu potrzebny jest Linux oraz g++ obsługujący C++20. Poniższe polecenie kompiluje dostarczone źródło, wykonuje pełną ustaloną siatkę, uruchamia walidator i zapisuje agregaty. Nowe czasy pozostają w oddzielnym katalogu, ponieważ zależą od aktualnego środowiska.

```bash
python3 poc/run_poc.py --out ../nowy_pomiar_amplifikacji
```

Rozszerzenie z równymi wejściami po 100 000 bajtów ma osobny, stały przebieg w tym samym katalogu badania. Korzysta z oryginalnych danych w `poc/results`, kompiluje cztery implementacje i zapisuje nowe pomiary. Po jego wykonaniu poniższe polecenia sprawdzą odpowiedzi niezależnym walidatorem i odtworzą agregaty bez dodatkowych bibliotek. Raport walidatora musi znajdować się poza katalogami wejściowymi. [E10–E14]

```bash
python3 optymalizacja/run_byte_benchmark.py --out ../nowy_pomiar_100kB
python3 optymalizacja/validate_bytes.py --source poc/results --results ../nowy_pomiar_100kB/results --report ../walidacja_100kB.json
python3 optymalizacja/analyze_bytes.py --results ../nowy_pomiar_100kB/results --out ../analiza_100kB --no-figures
```

Do odtworzenia również dwóch nowych wykresów należy zainstalować wersję Matplotlib podaną w `optymalizacja/requirements.txt` i pominąć opcję `--no-figures`. Dowód jest weryfikowany niezależnie od biblioteki wizualizacji. [E10, E12–E13]

Program ma stałe wielkości `N`, `K`, `Q` i liczbę prób. Ustawia limit przestrzeni adresowej 256 MiB oraz kontrolę czasu na granicach skończonych prób. Nie zawiera sieciowego generatora ruchu. Opis tych ograniczeń, układu binarnych wejść i każdego licznika znajduje się w instrukcji silnika. [E3]

Figury odtwarza osobny skrypt. Wymaga biblioteki podanej w `grafy/requirements.txt`; dokładne filtry, wartości obserwacji i SHA-256 źródłowych CSV zapisano w `grafy/dane_wykresow.json`. Poniższe polecenie zapisze świeże figury w nowym katalogu wskazanym parametrem.

```bash
python3 grafy/figures.py --out ../odtworzone_grafy
```

## 17. Znaczenie wyniku w świetle literatury

Propagacja zmian w indeksach autoryzacji ma odpowiedniki w opublikowanych systemach. Autorzy Zanzibaru opisują w sekcji 3.2.4, że pojedyncza zmiana relacji może powodować dziesiątki tysięcy zdarzeń indeksu Leopard. Opisują też organizację przetwarzania ograniczającą wpływ na zapytania. To literatura potwierdzająca znaczenie problemu projektowego; nasz PoC nie bada implementacji Zanzibaru i nie dowodzi jego podatności. [L1]

Rozdział Google SRE „Handling Overload” wyjaśnia, dlaczego liczba zapytań bywa słabym zastępnikiem kosztu zasobów. Nasze wyniki dają mały, odtwarzalny przykład tej różnicy w konkretnym mechanizmie. Z kolei prace Umuta Acara dotyczą śledzenia zależności i propagacji zmian w obliczeniach. Odwołanie do tej literatury osadza mechanizm w znanym obszarze badań; nie jest twierdzeniem o odkryciu nowej klasy ataku. [L2–L3]

Wkładem tego pakietu jest zamknięty łańcuch od semantyki jednego faktu do rzeczywistego kosztu i poprawności jego konsumpcji. Pokazuje, które skutki są konieczne logicznie, które wynikają z wybranej reprezentacji, a które pojawiają się dopiero po dodaniu błędnej reguły użycia historycznej decyzji. Dzięki temu zagrożenia mają precyzyjne warunki i świadków, a poprawne alternatywy można sprawdzić na tych samych wejściach. [E1–E8]

## Materiał dowodowy i bibliografia

[E1] [Zamrożony protokół doświadczenia](poc/PROTOKOL.md), [jego zapis wersji](poc/protocol_receipt.json) oraz [manifest danych](poc/results/manifest.json).

[E2] [Oryginalny dowód modelu i audyt](poc/DOWOD_I_AUDYT.md) oraz [pełny kod trzech implementacji](poc/poc.cpp).

[E3] [Instrukcja silnika, format danych i zakres liczników](poc/README_ENGINE.md), [skrypt nowego wykonania](poc/run_poc.py) oraz [zapis wersji kodu i flag kompilacji](poc/code_receipt.json).

[E4] [Surowe pomiary czasu](poc/results/measurements.csv), [surowe liczniki pracy](poc/results/counters.csv), [audyt odpowiedzi](poc/results/audit.csv), [kalibracja zegarów](poc/results/clock_calibration.csv) oraz [wyniki kluczowe z filtrami](poc/WYNIKI_KLUCZOWE.json).

[E5] [Niezależny walidator Python](poc/validate.py), [pierwotny wynik walidacji](poc/validation_main.json) i [wynik ponownego replay przy publikacji](dowody/replay_validation.json).

[E6] [Ścisły dowód warunkowy i opis nowej analizy](dowody/dowod_stale.md), [kod analizy kontrfaktycznej](dowody/analyze_stale.py), [pełne wyniki i świadkowie](dowody/stale_analysis.json) oraz [36 scenariuszy w CSV](dowody/stale_summary.csv).

[E7] [Oryginalny manifest SHA-256](poc/SHA256SUMS), [wynik kontroli integralności](dowody/integrity.json), [proweniencja przebudowy publikacji](dowody/publication_provenance.json), [weryfikator publikacji](verify_publication.py) i [wynik jego zakończonego wykonania](dowody/verification_run.json).

[E8] [Dane wszystkich figur i ich filtry](grafy/dane_wykresow.json), [kod odtworzenia figur](grafy/figures.py), [zależności](grafy/requirements.txt) oraz wersje wektorowe: [mechanizm](grafy/01_mechanizm.svg), [liczniki](grafy/02_liczniki.svg), [czas aktualizacji](grafy/03_czas_aktualizacji.svg), [cały horyzont](grafy/04_horyzont.svg).

[E9] [Środowisko pierwotnego pomiaru](poc/environment.json), [potwierdzenie zakończenia wykonania](poc/execution_receipt.json), [status silnika](poc/results/status.json) i [oryginalny pełny raport](poc/Raport_POC_amplifikacji_2026-12-10.md).

[E10] [Protokół i dowód dla równych wejść po 100 kB](optymalizacja/PROTOKOL_I_DOWOD.md), [zapis utrwalenia dowodu](optymalizacja/proof_receipt.json), [kod nowej implementacji](optymalizacja/byte_benchmark.cpp) i [instrukcja silnika](optymalizacja/ENGINE.md).

[E11] [Nowe surowe pomiary](optymalizacja/results/measurements.csv), [liczniki](optymalizacja/results/counters.csv), [audyt](optymalizacja/results/audit.csv), [konstrukcja reprezentacji](optymalizacja/results/construction.csv), [przygotowanie danych](optymalizacja/results/data_preparation.csv), [kalibracja](optymalizacja/results/clock_calibration.csv) oraz [manifest wejść i ich hashy](optymalizacja/trace_manifest.json).

[E12] [Niezależny walidator nowych danych](optymalizacja/validate_bytes.py) i [zakończony raport PASS](optymalizacja/independent_validation.json).

[E13] [Agregaty, pełne obserwacje i rachunek przygotowania](optymalizacja/analiza/summary.json), [kod analizy](optymalizacja/analyze_bytes.py), [zestawienie CSV](optymalizacja/analiza/horizon_summary.csv), [wektorowy wykres CPU](optymalizacja/analiza/01_cpu_100kb.svg) oraz [wykres czasu ściennego](optymalizacja/analiza/02_wall_100kb.png).

[E14] [Zapis wersji przed uruchomieniem](optymalizacja/pre_run_receipt.json), [środowisko](optymalizacja/environment.json), [zapis zakończonego wykonania](optymalizacja/execution_receipt.json) i [skrypt odtworzenia całej nowej próby](optymalizacja/run_byte_benchmark.py).

[L1] Ruoming Pang i współautorzy, „Zanzibar: Google’s Consistent, Global Authorization System”, USENIX ATC 2019, sekcja 3.2.4. [Publikacja źródłowa](https://www.usenix.org/system/files/atc19-pang.pdf). Sprawdzono 10.12.2026.

[L2] Alejandro Forero Cuervo, „Handling Overload”, Google SRE, rozdział 21, zwłaszcza „The Pitfalls of Queries per Second” i „Per-Customer Limits”. [Publikacja źródłowa](https://sre.google/sre-book/handling-overload/). Sprawdzono 10.12.2026.

[L3] Umut A. Acar, „Self-adjusting Computation”, rozprawa doktorska, Carnegie Mellon University, 2005, CMU-CS-05-129. Wykorzystano oficjalny abstrakt dotyczący śledzenia zależności i propagacji zmian. [Opis instytucjonalny](https://csd.cs.cmu.edu/academics/doctoral/degrees-conferred/umut-a-acar). Sprawdzono 10.12.2026.
