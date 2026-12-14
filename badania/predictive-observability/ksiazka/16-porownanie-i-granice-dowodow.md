# 16. Porównanie przypadków i granice dowodów

## 16.1. Wspólna metoda bez wspólnego rankingu

Trzy studia prowadzą do wspólnej reguły: **najpierw trzeba wskazać pytanie, dostępny dowód i granicę kosztu, a dopiero później oceniać przewagę konstrukcji**. AOC bada między innymi rozróżnialność wykonań i reprezentację zdarzeń. Obserwatorium logów sprawdza zachowanie określonej funkcji decyzyjnej przy ograniczeniu poboru wpisów. Cyklometr sensorowy dobiera kolejne pomiary do rozstrzygania niespójności fizycznych sygnałów. Ich wyniki nie mają wspólnego mianownika.

Nie można więc ustawić obok siebie 98,39% opisowej prognozy w dwóch strumieniach, 46,31% oszczędzonych odczytów HDFS i 98,57% pełnych diagnoz C16C, a następnie wybrać największej liczby jako najlepszego systemu. Każda liczba dotyczy innego licznika, mianownika i pytania. Wspólna metodologia służy kontrolowaniu tego związku, nie zastępuje protokołów domenowych. [E-AOC-04] [E-LOG-01] [E-SEM-03]

Ten rozdział przedstawia sposób porównywania **rodzajów twierdzeń**. Szczegółowe przypadki i ich źródła znajdują się w [rozdziale 13](13-ai-observability-cyclometer.md), [rozdziale 14](14-obserwatorium-logow.md) i [rozdziale 15](15-cyklometr-sensorowy.md). Punktem wspólnym pozostaje [pełna metodyka](../METODOLOGIA.md): od kontraktu zadania, przez rozróżnialność i pochodzenie, do wyboru obserwacji i kwalifikacji.

Właściwe pytanie porównawcze brzmi: która część metody została sprawdzona, w jakim zakresie i co jeszcze trzeba zmierzyć? Taki opis pozwala przenieść wartościową konstrukcję do nowej domeny bez przenoszenia razem z nią nieuzasadnionej gwarancji.

## 16.2. Migawka źródłowa jest częścią wyniku

| Studium | Publiczne repozytorium | Commit wykorzystany w książce |
| --- | --- | --- |
| Kanały, reprezentacja i pamięć | `DonkeyJJLove/ai-observability-cyclometer` | `3126a7059e9420461f9697f35c01369f6e492d2b` |
| Skracanie obserwacji logów | `DonkeyJJLove/do-t-log-observatory` | `1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a` |
| Diagnoza sensorowa | `DonkeyJJLove/do-t-semantic-cyclometer` | `98762b6fcec335c9ca3340ed5956e42c76e6fe48` |

Link do zmiennej gałęzi nie wystarcza do ustalenia, jaki raport przeczytano. W książce odnośniki do wyników wskazują pełne commity. Podczas analizy sprawdzono również tożsamość pobranych plików według ich identyfikatorów Git. To usuwa niejednoznaczność wersji źródła. Nie ustanawia jednak prawdziwości wszystkich twierdzeń zawartych w pliku.

W jednym commicie mogą współistnieć wyniki różnych historycznych wykonań. Przykładowo raport reprodukcji sensorowej wskazuje wcześniejszy commit `d17c0b8c135792fd0627672f36ed386b016bf8de`, a workflow laboratorium AOC był uruchomiony dla `714aa163a635454c1a1762a7c441ea326d3b04dc`. Późniejszy commit przechowujący te dokumenty nie zmienia automatycznie podmiotu ich testu. Należy zachować oba identyfikatory: wersję czytanego źródła oraz wersję faktycznie wykonaną. [E-SEM-06] [AOC-CI]

Analogicznie poprawiony opis wyniku nie jest nowym eksperymentem. Nowa redakcja może naprawić zbyt szeroką interpretację bez zmiany danych. Gdy zmieniają się kod, wejścia lub reguły oceny, trzeba z kolei ustalić, czy stary wynik nadal dotyczy nowego podmiotu. Wspólna metodyka powinna prowadzić czytelnika do takiego pytania, zamiast traktować każdy aktualny dokument jako aktualny stan wykonania.

## 16.3. Pięć poziomów dowodu

Pierwszy poziom to **projekt**. Protokół AOC opisuje dwanaście ramion, lecz ma status `DESIGN_NOT_EXECUTED`. Jego planowane wywołania i progi służą przygotowaniu badania. Nie mogą pojawić się w tabeli wykonanych prób. Nawet sensownie zaprojektowana kwalifikacja pozostaje planem do chwili wykonania i zachowania dowodów. [E-AOC-07]

Drugi poziom to **przegląd implementacji lub testu**. Odczyt reguły większości w logach uzasadnia wyjaśnienie, dlaczego dwa zgodne głosy wyznaczają wynik. Odczyt testu żądającego zatrzymania przed dziewiątym zdarzeniem pokazuje, jaka własność jest kontrolowana. Sam odczyt nie jest nowym zaliczeniem zestawu testów. [LOG-OBSERVER] [LOG-TEST]

Trzeci poziom to **opublikowany wynik wykonania**. Raport laboratorium AOC zapisuje rzeczywiste wywołania HTTP i liczby przejść. Można je cytować z przypisaniem do tego przebiegu, zwłaszcza gdy istnieje powiązany wynik workflow. Nie wolno przedstawiać ich jako własnego ponownego uruchomienia tylko dlatego, że pobrano plik. [E-AOC-02] [AOC-CI]

Czwarty poziom to **niezależne przeliczenie zachowanych artefaktów**. W tej książce ponownie zliczono predykcje logów i Teksasu, siatkę metryk AOC oraz zgodność tabel C16C. Taka kontrola wykrywa niespójne sumy, błędne mianowniki i pomyłki redakcyjne. Nie powtarza generowania sygnałów, treningu ani procesu inferencji. Możliwe jest poprawne ponowne zliczenie danych wytworzonych przez wadliwy eksperyment.

Piąty poziom to **nowe wykonanie określonego zakresu**. Zespół książki wykonał 24 istniejące testy modelu czasowego 0n na przypiętych źródłach; wszystkie przeszły. Był to izolowany zestaw siedmiu plików, z weryfikacją tożsamości i niezmienności źródeł. Testy dotyczą czystego modelu. Nie uruchamiają projektowanych zadań, usług ani pomiarów fizycznych zegarów. Nowe wykonanie też wymaga precyzyjnego zakresu. [E-0N-01] [0N-RECEIPT]

## 16.4. Mapa tego, co zostało ustalone

| Dowód | Obserwowany wynik | Uzasadnione twierdzenie | Twierdzenie poza zakresem |
| --- | --- | --- | --- |
| AOC, skończony certyfikat | 3 włókna O0, 1728 włókien O1 i O2 | Dodatkowy kanał rozdziela zadane warianty | Dowolne wykrywanie autorstwa AI |
| AOC, stabilny kontekst | 38 969 → 9471 B; deduplikacja 8679 B | Redukcja względem pełnego zapisu | Przewaga nad najprostszą sprawdzoną kompresją |
| AOC, dwa strumienie | Lepsza prognoza, 0% redukcji bajtów | Opisowy zysk predykcyjny w tej próbie | Oszczędność źródłowych odczytów |
| HDFS L1 | 101 446 wpisów mniej, 0 różnic decyzji | Zachowanie większości na próbie | Spełnienie jakości przy 59 przeoczeniach |
| HDFS L2 | 0 przeoczeń, 0 wpisów mniej | Jakość odniesienia na tej próbie | Dodatnia redukcja kosztu |
| C16C | 0/140 FPR ciśnienia, 413/419 pełnych trafień | Wynik rozwojowy dla trwałych zmian | Populacyjna gwarancja dla nowej maszyny |
| Teksas | 9/40 pełnych trafień | Negatywny wynik badanego transferu | Ogólna niemożliwość potwierdzania pomiarowego |

Źródła wierszy: [E-AOC-01], [E-AOC-06], [E-AOC-04], [E-LOG-01], [E-LOG-06], [E-SEM-03], [E-SEM-05].

Tabela nie dzieli projektów na udane i nieudane. Dzieli twierdzenia na wspierane i niewspierane. W jednym projekcie mogą być jednocześnie mocny dowód lokalnej własności i negatywny wynik transferu. Takie połączenie jest bardziej użyteczne niż jednolita etykieta sukcesu, ponieważ wskazuje, co można zachować przy projektowaniu następnej wersji.

## 16.5. Informacja, reprezentacja i model wymagają oddzielnych porównań

Jeżeli jeden obserwator otrzymuje wersje zasobów i jawne powiązania zdarzeń, a drugi tylko tekst komunikatów, różnica wyniku zawiera wpływ informacji. Nie można przypisać jej wyłącznie lepszemu modelowi albo cyklometrowi. Certyfikat AOC, w którym O1 i O2 mają równoważne rozdzielenie, wręcz zachęca do mocnego konwencjonalnego odniesienia o tej samej informacji. [E-AOC-01]

Jeżeli oba ramiona mają te same fakty, ale inny zapis, można badać reprezentację. Należy jednak porównać ją z prostą kompresją. Stabilny przypadek macierzy AOC pokazuje, że rozbudowany mechanizm zmniejsza rozmiar wobec pełnego kontekstu, lecz przegrywa w bajtach z dokładną deduplikacją. Odpowiedź na pytanie o wartość dodatkowej konstrukcji zależy wtedy od innych korzyści, które trzeba osobno zmierzyć. [E-AOC-06]

Jeżeli model pamięta wcześniejsze operacje, trzeba rozliczyć pochodzenie i koszt tej pamięci. Próba AOC pokazuje poprawę prognoz przy niezmienionym rozmiarze reprezentacji oraz większym CPU. Nazywanie tego ogólną „poprawą efektywności” pomijałoby istotny wymiar wyniku. [E-AOC-04]

Jeżeli system dostaje dodatkowe kanały lub późniejsze próbki, zmienia się budżet informacji. C16C kończy część decyzji po 24 sekundach, podczas gdy wcześniejsze warianty korzystają z pierwszego okna. Uczciwa analiza przypisuje poprawę całej zmianie konstrukcji, a następnie izoluje jej składniki kontrolami. Nie wolno uznać dłuższego horyzontu za bezkosztowy. [E-SEM-04]

## 16.6. Sześć granic kosztu

Koszt obserwacji może powstać przy emisji sygnału, jego przechwyceniu, transferze, odczycie przez analizator, reprezentacji i podjęciu decyzji. Oszczędność w jednym miejscu nie przesuwa się automatycznie do pozostałych. Ta prosta zasada rozwiązuje wiele pozornych sprzeczności między studiami.

AOC mierzy w macierzy bajty kontekstu. Zmniejszenie liczby pokazanych rekordów nie oznacza, że nie przeczytano pełnej sekwencji potrzebnej do jej zbudowania. Logi L1 mierzą rzeczywiste żądania iteratora przygotowanej jednostki. Nie wynika z nich zmniejszenie produkcji lub archiwizacji logów. C16C mierzy żądanie późnego okna w interfejsie badania, podczas gdy archiwalne nagranie już istnieje. [E-AOC-06] [LOG-RESULTS] [SEM-PROTOCOL-C]

Również czas ma kilka początków. HDFS p99 około 0,613 ms zaczyna się na przygotowanej jednostce. Średnie 20,105 s C16C określa horyzont potrzebnych sygnałów. Żadna z tych liczb nie zastępuje zmierzonego czasu od zdarzenia w instalacji do zastosowania reakcji. Próba ich bezpośredniego porównania prowadziłaby do pozornego rankingu szybkości. [LOG-TIMING] [E-SEM-04]

W praktycznej karcie kosztowej należy wskazać licznik fizyczny i miejsce pomiaru: bajty przekazane przez określony interfejs, wywołania dostawcy, czas CPU danego etapu, zajętość stanu albo czas oczekiwania na kanał. Dopiero potem można wyliczać różnicę względem odniesienia. Gdy brakuje pomiaru któregoś etapu, pole powinno pozostać oznaczone jako niezmierzone.

## 16.7. Dowód pochodzenia nie usuwa problemu semantyki

Struktura pochodzenia pomaga ustalić, skąd powstał wynik. W3C PROV rozróżnia między innymi encje, aktywności, agentów i relacje wyprowadzenia. Taki opis nadaje się do powiązania wejścia, transformacji i raportu. Nie rozstrzyga samodzielnie, czy etykieta eksperymentu odpowiada rzeczywistej potrzebie użytkownika. [W3C-PROV]

W logach etykietą może być scenariusz aplikacji albo jawny werdykt demona. W sensorach prawda o przecieku pochodzi z oznaczenia źródła, a prawda o dodatkowej zmianie wskazania z kontrolowanego przekształcenia. W AOC część prawdy definiuje generator własnej aplikacji. Każde źródło może być poprawnie zarejestrowane, a mimo to odpowiadać na inne pytanie niż oczekiwana decyzja operacyjna. [LOG-RESULTS] [SEM-REPORT] [E-AOC-02]

Dlatego przy każdym polu `truth` potrzebny jest opis procedury uzyskania prawdy. Przy każdym polu `verified` trzeba wskazać przedmiot weryfikacji. Czy sprawdzono podpis producenta, zgodność pliku z sumą, poprawność etykiety, czy rzeczywisty skutek? Ogólny status „zweryfikowane” bez tego dopełnienia sprzyja nieuprawnionemu przejściu między poziomami.

Podobnie uporządkowanie zdarzeń nie ustanawia przyczynowości. Jawne zależności wykonania i relacje komunikacji mają inne znaczenie niż bliskość znaczników czasu. Porządek częściowy opisany przez Lamporta pomaga wyrazić tę różnicę, ale sam diagram zależności nadal wymaga wiarygodnych źródeł krawędzi. [LAMPORT]

## 16.8. Wynik negatywny wskazuje, co trzeba zmienić

Niepowodzenia w tych studiach mają różne przyczyny metodologiczne. BGL pokazuje słabe odniesienie jakościowe mimo oszczędnego wykonania. Hadoop pokazuje nieudany transfer dający stałe odpowiedzi. Małe i krótkie zaburzenia C16C pokazują ograniczenie zakresu reguły. Zmienna wersja w AOC pokazuje odmowę redukcji, kiedy nie ma certyfikowanego powtórzenia. Te sytuacje wymagają różnych następnych działań. [E-LOG-02] [E-LOG-03] [E-SEM-07] [E-AOC-06]

W pierwszej sytuacji należy poprawić albo zastąpić odniesienie, zachowując oddzielny dowód poprawności skrócenia. W drugiej trzeba sprawdzić semantykę jednostek i reprezentację nowej domeny. W trzeciej należy zmienić wymaganie, sposób pozyskania danych lub regułę potwierdzenia. W czwartej brak oszczędności może być poprawnym zachowaniem zachowawczym, a nie usterką.

Analiza powinna zatem przypisać błąd do warstwy: źródła, dostępności, reprezentacji, predykcji, decyzji lub skutku. Nie należy naprawiać każdej porażki zmianą modelu. Większy model nie odzyska informacji, która nie została dostarczona. Mniejszy próg nie naprawi niejednoznacznego znaczenia etykiety. Większa liczba powtórzeń tego samego przypadku nie zastąpi nowego środowiska.

Wyniki negatywne powinny pozostać w indeksie dowodów także po poprawie systemu. Dzięki temu późniejszy użytkownik może zobaczyć, jaka hipoteza została odrzucona i dlaczego następny wariant otrzymał dodatkowy kanał, inny horyzont albo węższy zakres zastosowania.

## 16.9. Projekt praktyczny: partia stu kroków

Poniższy profil jest propozycją warsztatową, nie dodatkowym wykonanym eksperymentem. Rozpatrujemy proces składający się ze stu kroków, a obserwator ma na określonych granicach odpowiedzieć na ustalone pytanie o stan. Celem jest zaprojektowanie informacyjnego śladu oraz wyboru następnej obserwacji.

Najpierw definiujemy wynik, którego potrzebuje odbiorca: na przykład poprawne wskazanie wersji zasobu i kompletności wymaganych zależności. Następnie ustalamy, jakie pary historii dają tę samą podstawową obserwację, lecz różne odpowiedzi. Dla każdej takiej pary proponujemy dodatkowy świadek, którego źródło i czas dostępności można zarejestrować. Nie zaczynamy od rankingu modeli.

Kolejnym krokiem jest pełne odniesienie. Zachowuje ono wszystkie dopuszczone fakty i odpowiada na to samo pytanie. Kandydat otrzymuje dokładnie ten sam prefiks, a jego prognoza zostaje utrwalona przed odsłonięciem następnego kroku. Jeśli ma pamięć, stan początkowy i reguły aktualizacji są częścią protokołu. Etykieta oceny nie wraca do obserwatora poza jawnie dozwoloną informacją zwrotną.

Dopiero teraz można wprowadzić selekcję. Dla każdego pominięcia trzeba określić, czy chodzi o zapis w kontekście, pobór przez dostawcę, czy fizyczny pomiar. Rejestr zachowuje przyczynę decyzji, koszt oraz możliwość późniejszego audytu. Nowa wersja, brak rodzica i zmiana reżimu powinny uruchamiać zaplanowany mechanizm rozszerzenia obserwacji, a nie ciche uzupełnianie braków.

Ocena obejmuje osobno informację, jakość odpowiedzi, pokrycie, koszt i termin. Jeśli kandydat daje tę samą błędną odpowiedź co odniesienie, odnotowujemy poprawność zachowania oraz błąd zadania. Jeśli odpowiada lepiej, lecz drożej, odnotowujemy ten kompromis. Taki zapis umożliwia przejście od idei do sprawdzalnej konstrukcji bez przeskoku od atrakcyjnego przykładu do deklaracji ogólnej przewagi.

## 16.10. Rejestr twierdzeń i reguła aktualizacji

Każde twierdzenie powinno mieć identyfikator, podmiot, zakres, źródło i status. Podmiot obejmuje wersję implementacji, danych i konfiguracji. Zakres określa zadanie, warunki wejścia i granicę kosztu. Źródło wskazuje konkretny raport lub wykonanie. Status rozróżnia projekt, wynik opisowy, kontrolę spójności, reprodukcję i kwalifikację w zadanej domenie.

Zmiana któregoś składnika nie musi unieważniać wszystkiego. Poprawka redakcyjna może zachować wynik. Zmiana progu zmienia funkcję decyzyjną. Zmiana interfejsu dostawcy może zmienić granicę kosztu. Zmiana grupowania danych może zmienić mianownik i jednostkę niezależności. Rejestr powinien wskazywać, które twierdzenia wymagają ponownego pomiaru, zamiast mechanicznie zachowywać wszystkie dawne etykiety `PASS`.

Historyczne wyniki należy zachować obok następców. AOC może równocześnie mieć zaliczone lokalne kontrole inżynierskie i niewykonaną kwalifikację modeli. C16A może pozostać poprawnie opisanym etapem z przeoczeniami po powstaniu C16C. HDFS L1 pozostaje świadectwem oszczędności względem większości po opublikowaniu lepszego jakościowo L2. Wspólna metoda porządkuje te relacje, nie nadaje żadnemu dokumentowi uprawnienia do uruchamiania działania. [E-AOC-07] [E-SEM-01] [E-LOG-06]

## 16.11. Przekazanie wyniku kolejnemu zespołowi

Pakiet badawczy powinien pozwolić odbiorcy wykonać kontrolę o mniejszym koszcie niż pełna reprodukcja. Najpierw może on sprawdzić tożsamość plików i zgodność liczników. Potem przeczytać protokół oraz sposób budowy jednostek. Dopiero na końcu zdecydować o ponownym treningu albo nowym pomiarze. Każdy etap powinien pozostawiać osobny ślad, aby odróżnić brak dostępu do danych od wykrytej sprzeczności.

W tym celu warto publikować osobno predykcje i klucz, pełne liczniki oraz listę przekształceń. Czytelnik powinien móc ustalić, które rekordy pominięto przed oceną i dlaczego. Jeśli opublikowano tylko średnią, nie sprawdzi lokalnych porażek ani brakujących odpowiedzi. Jeśli opublikowano wyłącznie ogromny surowy zapis, koszt pierwszej kontroli może być niepotrzebnie wysoki. Potrzebne są oba poziomy, powiązane identyfikatorami i wersją reguły oceny.

Przy przekazaniu trzeba również zapisać pytania otwarte. W AOC jest to między innymi wykonanie kwalifikacji modeli. W logach pozostaje połączenie jakości mocnego odniesienia z dodatnią redukcją. W sensorach są to nowe instalacje oraz klasy zaburzeń wykraczające poza trwałe zmiany głównej próby. Taka lista zapobiega sytuacji, w której następny zespół traktuje brak komentarza jako zakończone sprawdzenie. [E-AOC-07] [E-LOG-06] [E-SEM-07]

Katalog powinien zachować wynik ujemny tak samo starannie jak dodatni: ten sam poziom przypięcia źródła, te same definicje mianowników i widoczną granicę interpretacji. Odbiorca może wtedy wykorzystać niepowodzenie jako kryterium projektu następnej próby. Nie musi ponownie odkrywać, że krótkie zaburzenie wymaga innego kontraktu niż trwałe albo że zgodność z pełnym modelem nie wystarcza do dobrej diagnozy.

Przekazany pakiet pozostaje dokumentacją badawczą. Jego wyniki mogą uzasadniać decyzję człowieka o kolejnym eksperymencie, ale nie są automatycznym zezwoleniem na uruchomienie systemu w nowym środowisku. Przejście od źródeł i testów do rzeczywistego wykonania wymaga aktualnego kontekstu, właściwej odpowiedzialności i lokalnego kontraktu działania. Ta granica powinna pozostać czytelna także wtedy, gdy wszystkie sprawdzone artefakty mają poprawne sumy i zielone wyniki.

## 16.12. Ćwiczenie z rozwiązaniem

**Zadanie.** Przygotuj trzy krótkie decyzje recenzenckie. Pierwsza dotyczy zdania „AOC udowodnił przewagę słabszego modelu”. Druga: „HDFS L1 jest gotowy, ponieważ bezbłędnie skraca obserwację”. Trzecia: „C16C gwarantuje FPR poniżej 3% dla każdej nastawy”. Dla każdej podaj dozwolone twierdzenie, brakujący dowód i następny eksperyment.

**Rozwiązanie pierwsze.** Dozwolone są lokalne twierdzenia o rozróżnialności, raportach inżynierskich i opisowej poprawie prognoz. Kalibracja modeli obejmuje cztery wywołania, trzy odpowiedzi `ok` i jedno ucięcie; ranking jest nieustalony. Brakuje wykonanej, zamrożonej kwalifikacji porównawczej. Następny eksperyment musi najpierw skalibrować modele na tym samym zadaniu i informacji, a potem rozliczyć koszt, termin i wynik. [E-AOC-05] [E-AOC-07]

**Rozwiązanie drugie.** Dozwolone jest twierdzenie o zachowaniu większości i oszczędzeniu 101 446 odczytów na wskazanej próbie. Brakuje spełnienia warunku jakości: 59 z 221 anomalii przeoczono. Następny eksperyment powinien ocenić mocne odniesienie i regułę skrócenia, która zachowuje jego wynik. Istniejący L2 pokazuje, że lepsze odniesienie może pozostawić zerową oszczędność. [E-LOG-01] [E-LOG-06]

**Rozwiązanie trzecie.** Dozwolony jest opis zera fałszywych alarmów w głównej próbie rozwojowej i osiągnięcia kryteriów punktowych. Mniejsza kohorta ma tylko 30 nominalnych cykli; jej warunkowa górna granica 95% wynosi około 9,50%. Brakuje odpowiednio licznej i uzasadnionej próby dla każdej nastawy oraz sprawdzenia nowej instalacji. Następny eksperyment powinien odpowiadać właśnie temu zakresowi deklaracji. [E-SEM-08]

W każdym przypadku korekta zachowuje wartość już wykonanego badania. Ogranicza jedynie twierdzenie do tego, co wynika z jego wejść, metody i zapisanych rezultatów. To podstawowa praktyka budowania obserwowalności predykcyjnej opartej na dowodach.

## Bibliografia i źródła

- [E-AOC-01], [E-AOC-02], [E-AOC-04], [E-AOC-05], [E-AOC-06], [E-AOC-07] — odpowiednio: certyfikat kanału, laboratorium, pamięć, kalibracja, percepcja i projekt kwalifikacji AOC.
- [AOC-CI] — historyczne wykonanie laboratorium AOC.
- [E-LOG-01], [E-LOG-02], [E-LOG-03], [E-LOG-06] — HDFS, BGL, Hadoop i L2; [LOG-RESULTS] — zakres dowodów.
- [LOG-OBSERVER], [LOG-TEST], [LOG-TIMING] — implementacja, asercje granicy odczytu i zakres zegara.
- [E-SEM-01], [E-SEM-03], [E-SEM-04], [E-SEM-05], [E-SEM-06], [E-SEM-07], [E-SEM-08] — etapy i granice dowodu sensorowego.
- [SEM-REPORT], [SEM-PROTOCOL-C] — znaczenie etykiet i selekcja późnego okna.
- [E-0N-01], [0N-RECEIPT] — źródła i nowe wykonanie czystych testów modelu czasowego 0n.
- [W3C-PROV] — W3C, *PROV-DM: The PROV Data Model*, Recommendation, 30 kwietnia 2013.
- [LAMPORT] — Leslie Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System*, 1978.

[E-AOC-01]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/current/structural-proof.json
[E-AOC-02]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/summary.json
[E-AOC-04]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/summary.json
[E-AOC-05]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/model-calibration-2/summary.json
[E-AOC-06]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json
[E-AOC-07]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/labs/adaptive_observability/protocols/operational-duel-v1.json
[AOC-CI]: https://github.com/DonkeyJJLove/ai-observability-cyclometer/actions/runs/49176246871
[E-LOG-01]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-scores.json
[E-LOG-02]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/bgl-scores.json
[E-LOG-03]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hadoop-scores.json
[E-LOG-06]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/certificate/hdfs.json
[LOG-RESULTS]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/docs/wyniki.md
[LOG-OBSERVER]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/observer.py
[LOG-TEST]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/test_observer.py
[LOG-TIMING]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-timing.json
[E-SEM-01]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results/scores.json
[E-SEM-03]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/scores.json
[E-SEM-04]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/timing_and_audit.json
[E-SEM-05]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence/texas/scores.json
[E-SEM-06]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence/reprodukcja-publiczna.json
[E-SEM-07]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/panels.csv
[E-SEM-08]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/groups.csv
[SEM-REPORT]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/RAPORT.md
[SEM-PROTOCOL-C]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/PROTOKOL_C.md
[E-0N-01]: https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/tests/test_studio_temporal.py
[0N-RECEIPT]: ../evidence/0n-temporal/receipt.json
[W3C-PROV]: https://www.w3.org/TR/2013/REC-prov-dm-20130430/
[LAMPORT]: https://lamport.azurewebsites.net/pubs/time-clocks.pdf
