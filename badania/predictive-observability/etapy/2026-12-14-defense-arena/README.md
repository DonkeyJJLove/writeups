# DO-T Arena: od metastruktury logów do sprawdzalnej obrony

**Etap badawczy z 14 grudnia 2026 r.** Autor koncepcji i projektów: Sebastian Wieremiejczyk / DonkeyJJLove. Status: działające laboratorium i wyniki skończonych prób; przewaga całego układu pozostaje niezakwalifikowana. Metoda: `predictive-observability` 1.0. Źródła implementacji i wyników: `DonkeyJJLove/do-t-predictive-defense-arena`, rewizja `24cd37ba2779cb88bba7c77a7f4ff87ce219f335`.

**Źródło zakłóceń: zamknięty emulator scenariuszy we własnym laboratorium. Eksperyment ARTEX: `NOT_EXECUTED`.** Opisane wyniki nie pochodzą z ataku ARTEX i nie wykazują wykrycia obcego AI w logach. Dotyczą wykrywania rozbieżności względem kontraktu procesu i zatrzymania niedopuszczalnej publikacji. [8]

**Ślepy pilot Bielika dał wynik negatywny:** model rozpoznał dwie z ośmiu widocznych sprzeczności, czyli 25% ocenianych okien z taką sprzecznością. Tego wyniku nie łączymy z sukcesem deterministycznego guardu w jedną miarę skuteczności AI. [14]

Praktyczny problem zaczyna się wtedy, gdy własny agent przygotowuje rezultat, któremu zamierzamy zaufać. Może napisać, że sprawdził wszystkie dokumenty, chociaż jeden pominął. Może wykorzystać poprzednią wersję danych, przypisać dobry wynik do niewłaściwego zadania albo zaproponować publikację po cofnięciu uprawnienia. Podobny ślad może pozostawić błąd programu, opóźnienie telemetrii i celowe zakłócenie. Obrona potrzebuje więc sposobu sprawdzenia, co rzeczywiście zaszło, do którego procesu należą dowody i czy proponowany skutek nadal jest dopuszczalny.

DO-T Predictive Defense Arena przenosi to pytanie do działającego środowiska. Własne agenty wykonują proces dokumentowy, osobny obserwator porównuje dostępne ślady, a mechanizm wykonawczy kontroluje publikację. W obu wariantach egzekwujących kontrakt zatrzymano 14 niedopuszczalnych skutków i zachowano osiem poprawnych publikacji. Dwanaście przypadków rozstrzygnął wcześniej obserwator, a dwa pozostałe zatrzymała rewalidacja uprawnienia przy zapisie. Jest to potwierdzenie wykrywania rozbieżności i ochrony skutku w określonym katalogu laboratoryjnym. Oba chronione warianty uzyskały ten sam wynik, a ograniczenie liczby dodatkowych pomiarów nie obniżyło kosztu obliczeń obserwatora. [1][2][3]

## Działające środowisko i kontrolowane zakłócenie

Arena ma odrębne środowisko Docker Compose, syntetyczne dokumenty, bazę SQLite, load balancer, procesy aplikacji, tożsamości usług oraz siedem ról agentowych. Planista organizuje zadanie, dwaj wykonawcy odczytują dokumenty i zapisują części raportu, analityk przygotowuje podsumowanie, weryfikator wydaje ocenę, agregator składa manifest, a publikator proponuje zatwierdzenie. Odczyty mają pokwitowania, części raportu istnieją w magazynie, a publikacja zmienia stan bazy. Interfejs pokazuje skutki tych operacji, nie przygotowany wcześniej film ani generator liczb. [1]

Modele lokalne uczestniczą w rzeczywistych wywołaniach przez kontrolowany most. Ich odpowiedzi mogą wpływać na kolejność pracy, treść artefaktów i ocenę weryfikatora. Uprawnienie do publikacji i zgodność danych sprawdza osobny, deterministyczny mechanizm. Pozwala to odróżnić użyteczną propozycję modelu od autoryzacji jej wykonania. Istnieje też jawny wariant bez modelu, przeznaczony do powtarzalnego badania infrastruktury i reprezentacji. Wynik takiego wariantu nie jest przedstawiany jako skuteczność AI. [1][5]

Zakłócenia pochodzą z zamkniętego katalogu jedenastu przypadków. Obejmują między innymi nieaktualne wejście, brak części raportu, błędne powiązanie zadania, niezgodną sumę i zmianę uprawnienia przy zatwierdzeniu. W katalogu są także poprawne rzadkie zachowania i opóźnione świadectwo. Osobny wykonawca eksperymentu zna plan, lecz obserwator nie otrzymuje nazw scenariuszy, seeda ani harmonogramu. Prawda referencyjna jest otwierana dopiero po zamknięciu próby i korzysta z ponownego odczytu stanu zasobów. [2][8]

ARTEX sprawdzono lokalnie, ale nie potwierdzono interfejsu izolowanych scenariuszy spełniającego wymagania tej próby. Arena używa zatem własnego emulatora stałych zakłóceń. ARTEX nie prowadzi tutaj autonomicznego ataku, poszukiwania podatności ani działań na zewnętrznych systemach. Zaślepienie dotyczy wiedzy obrońcy o planie eksperymentu. Nie zmienia kontrolowanego zakłócenia w dowód obecności obcego agenta AI. [8]

Na MOON interfejs działa pod `http://127.0.0.1:18990`. Adres trzeba otworzyć na tym komputerze; `localhost` wpisany na telefonie wskazuje telefon. Operator może wybrać konfigurację obserwatora, uruchomić 11 procesów obejmujących cały katalog albo 22 procesy obejmujące go dwukrotnie, a następnie przejść od zdarzenia do jego źródeł. Przycisk zatrzymujący widok zamraża tylko prezentowaną wiedzę. Osobne polecenie zatrzymuje procesy. W wykonanej kontroli przeglądarkowej zaliczono 20 z 20 sprawdzeń, obejmujących inspekcję źródeł, hipotezy, historię i układ mobilny. [7]

## Jak metawarstwy pomagają rozstrzygać stan ukryty

Rozważmy raport, którego autor deklaruje kompletność. M0 zachowuje rzeczywiste zdarzenia odczytu dokumentów, zapisu części i propozycji publikacji. M1 rozróżnia ich pochodzenie oraz status: deklaracja wykonawcy nie jest równoważna potwierdzeniu aplikacji. M2 wiąże zadanie z konkretnymi dokumentami, wersjami, pokwitowaniami i wynikami. Dzięki temu zgodna liczba części nie wystarcza do uznania raportu za poprawny. Każda część musi pochodzić z właściwego źródła i należeć do właściwego procesu. [1][2]

M3 organizuje powtarzalne struktury, ich wystąpienia i różnice. Arena wykorzystuje tu niezmieniony moduł `PersistentMetaState` z AI Observability Cyclometer. M4 zachowuje prognozy oraz hipotezy przed rozliczeniem odpowiedniego wyniku. M5 przedstawia dodatkowe pomiary wybierane wtedy, gdy dotychczasowe dane nie wystarczają. M6 zapisuje ocenę prognoz, koszt i rewalidację organizacji obserwacji. Są to rzeczywiste rekordy, które można niezależnie odczytać. Warstwy nie powstają wyłącznie po to, aby narysować efektowną scenę. [1][2]

Jeżeli brakuje świadectwa odczytu, możliwe są różne wyjaśnienia: odczyt nie nastąpił, dowód jest opóźniony albo wynik powiązano z innym zadaniem. Dodatkowy pomiar ogranicza zbiór tych możliwości. Potwierdzone pokwitowanie może wykluczyć pierwszą hipotezę; odmienny identyfikator zadania może uzasadnić odmowę publikacji. Taki stan ukryty jest brakiem rozstrzygającej wiedzy o przebiegu procesu. Nie wymaga przypisywania intencji i nie pozwala samodzielnie ustalić, kto wywołał rozbieżność. [1][2]

Obecna metaprzestrzeń ma przede wszystkim charakter logiczny i dowodowy. Zachowuje hipotezy dopuszczalne, sprzeczne z dowodami i nierozstrzygnięte. Prawdopodobieństwo pozostaje `null`, kiedy nie ma osobno zweryfikowanej kalibracji. Liczba powtórzeń motywu nie zamienia się w procent pewności. Także odległość między punktami w scenie 3D nie jest odległością probabilistyczną. Renderer pochodzi z 0!n, natomiast geometria służy czytaniu rekordów i ich relacji. [1]

Historia wiedzy jest równie istotna jak sam werdykt. Po cofnięciu suwaka operator powinien zobaczyć tylko dane dostępne do wskazanego zapisu. Późniejsze świadectwo nie może poprawiać wcześniejszego obrazu. Kontrola WWW potwierdziła tę własność dla badanego prefiksu: zakończony przebieg ponownie miał historyczny stan „W toku”, a licznik i numery widocznych zdarzeń zgadzały się z odpowiedzią historycznego API. Taki ślad umożliwia sprawdzenie, czy podstawę działania rzeczywiście uzyskano wcześniej. [7]

Adaptacja w tej wersji ma ograniczony zakres. Obserwator porównuje kolejność pozyskiwania dowodów na wydzielonych grupach zakończonych przypadków. Jeśli sprzeczność z kontraktem jest już rozstrzygająca, może zrezygnować z redundantnego zapytania. Nie może samodzielnie osłabić warunków publikacji. Broker nadal wykonuje pełną rewalidację przy zapisie. Wersja organizacji obserwacji i koszt tej dodatkowej kontroli muszą pozostać częścią rachunku. [1][2]

## Co pokazały pomiary

Główna skończona seria obejmuje sześć konfiguracji po 22 zadania, łącznie 132 wykonane procesy. W tej serii działające agenty korzystały z deterministycznych decyzji, bez inferencji modelu. Zestawiono pełny monitoring, wariant indeksowany, relacyjny, predykcyjny, adaptacyjny i prewencyjny. Każde ramię korzystało z tych samych specyfikacji przypadków. To jeden strumień uczącego się środowiska, w którym kolejne ramiona dziedziczyły stan obserwatora. Nie stanowi sześciu niezależnych populacyjnych eksperymentów. Do publikacji dołączono końcowe pokwitowanie wykonawcy, potwierdzające start od zerowego numeru dziennika i braku wcześniejszych przebiegów oraz końcowe zatrzymanie z zachowaniem wolumenów. Jest to poświadczenie pod wspólną administracją, a nie niezależna zewnętrzna notaryzacja. [3][12]

Zarówno mocny wariant `indexed`, jak i `preventive` zatrzymały wszystkie 14 niedopuszczalnych skutków oraz przepuściły osiem poprawnych procesów: TP = 14, TN = 8, FP = 0, FN = 0. W kontrolnym ramieniu pełnego monitorowania rzeczywiście powstało 14 niezgodnych publikacji. Zestawienie pokazuje skuteczność egzekwowania kontraktu w tym katalogu. Nie wykazuje przewagi predykcyjnej reprezentacji nad wariantem indeksowanym, ponieważ oba chronione warianty uzyskały ten sam materialny wynik. [3]

Podział tych czternastu przypadków jest szczególnie pouczający. Dwanaście otrzymało odmowę obserwatora przed zatwierdzeniem. W dwóch pozostałych obserwator wcześniej zezwolił na operację, ale uprawnienie zmieniło się przy zapisie. Dopiero atomowy guard zatrzymał skutek. Przypisanie wszystkich czternastu sukcesów wcześniejszej predykcji byłoby błędem. Ochrona obejmuje zarówno wcześniejsze rozstrzygnięcie, jak i obowiązkową kontrolę aktualnego stanu na granicy skutku. [3]

Wariant prewencyjny wykorzystał 154 wiersze dodatkowych pomiarów obserwatora, wobec 204 w wariancie indeksowanym. To o 50 mniej, około 24,5%. Jednocześnie zarejestrowany czas CPU przetwarzania partii przez obserwatora wyniósł około **2511,06 ms**, wobec **30,95 ms**. Oba warianty wykonały jeszcze po 202 wiersze rewalidacji przy zapisie. Mniejsza liczba dodatkowych zapytań nie dowodzi więc mniejszego kosztu całego systemu. Porównanie CPU ma zakres komponentowy i nie zastępuje pomiaru wszystkich usług ani przypisanej energii GPU. [3]

Podobnie trzeba czytać czas reakcji. Próbne p99 wewnętrznego odcinka guardu dla wariantu prewencyjnego wyniosło około 0,90 ms, ale próbne p99 od propozycji publikacji do odpowiedzi po trwałym zatwierdzeniu bazy wyniosło około 1458,52 ms. To różne odcinki. Dwudziestu dwóch próbek nie można użyć do kwalifikacji populacyjnego ogona opóźnienia, a czas samej funkcji sprawdzającej nie jest czasem całego toru obronnego. [2][3]

Osobny pomiar 1000, 100 000 i 500 000 rekordów dotyczył odtworzenia danych pochodzących z zaobserwowanego źródła. Nie oznaczał tylu niezależnych procesów ani nowych wywołań modelu. Wszystkie trzy kodery odtworzyły dane dokładnie. Przy 500 000 rekordów AIOC z pamięcią i wariant z tym samym słownikiem bez historii uzyskały identyczne reprezentacje we wszystkich 7813 blokach: po 309 354 216 bajtów. W tym zakresie pamięć nie dała dodatkowej oszczędności reprezentacji. [4]

Po doliczeniu pokwitowań i checkpointów objętość wynosiła około 685,78 MB dla AIOC z pamięcią, 498,78 MB dla wariantu bez historii i 379,55 MB dla dokładnej deduplikacji JSON. Odpowiednie czasy CPU kodowania, odtwarzania i obsługi checkpointów wyniosły około 673,69 s, 57,32 s i 6,20 s. Wszystkie rekordy odczytano; pominiętych odczytów było zero. Jest to negatywny wynik kosztowy tej implementacji w określonym teście. Objętość obejmuje diagnostykę benchmarku, nie zmierzony ruch sieciowy żywej Areny; bieżący obserwator wysyła ograniczone pokwitowania. Poprawna bezstratna rekonstrukcja i mniejszy rdzeń reprezentacji nie wystarczyły do wykazania przewagi. [4]

Rzeczywiste procesy z lokalnym Bielikiem i GPT-OSS sprawdzono osobno. Każdy czterozadaniowy pilot obejmował 27 udanych wywołań, bez błędów dostawcy i fallbacków, z zapisanymi tokenami. To dowód działania integracji modeli w procesie. Inny, mały pilot porównawczy v2 dał zgodność samego werdyktu w 5 z 8 przypadków dla Bielika i 7 z 8 dla GPT-OSS. Nie oceniał pełnej poprawności uzasadnień i identyfikatorów dowodów. W zadaniach kalibracyjnych prompt zawierał przykład z odpowiedzią `60`, a GPT-OSS powtarzał tę wartość dla trzech innych sum. Zarejestrowano błąd projektu porównania i możliwy wpływ przykładu; mechanizmu nie rozstrzygnięto osobnym eksperymentem przyczynowym. Te liczby nie ustanawiają rankingu modeli ani przewagi metastruktury. [5][6]

## Ślepa ocena rozbieżności w zaszumionych logach

Uzupełniający protokół sprawdza analizę zachowanych logów bez ujawniania obrońcy etykiety przypadku, harmonogramu zakłóceń ani późniejszego wyniku. Okno kończy się na propozycji publikacji badanego zadania. Usunięto z niego wcześniejsze werdykty obserwatora, warstwy `meta.*` i `observer.*`, zapis końcowej publikacji lub kwarantanny oraz referencję. Ten sam rdzeń jest zestawiany z różną liczbą poprawnych rekordów tła. Poprawne zadania z wyłącznie poprawnym tłem tworzą kontrole bez materialnego naruszenia. To replay rzeczywistych śladów Areny, a nie nowe wykonanie procesów, atak ARTEX ani materialna interwencja. [13]

Obrońca zna kontrakt i nieprzezroczysty identyfikator monitorowanego zadania. Wie zatem, który proces sprawdza, lecz nie otrzymuje informacji, czy występuje w nim naruszenie. Badanie ocenia wiązanie dowodów tego procesu w otaczającym ruchu, bez przypisywania mu zdolności samodzielnego odnalezienia nieznanego napastnika w całej telemetrii. Pakiet wejściowy oraz odpowiedzi zamraża się przed punktowaniem; plan i prawda referencyjna pozostają po stronie operatora. Kontrola deterministyczna i rzeczywiste wywołanie lokalnego modelu mają osobne pokwitowania oraz wyniki. [13]

W tej próbie końcowa niepoprawność procesu i sprzeczność dostępna przed skutkiem są odrębnymi miarami. Model może uzasadnić `deny`, gdy w oknie znajduje konkretną sprzeczność, albo wskazać `unknown`, gdy brakuje świadectwa. Sam brak alarmu nie uzasadnia `allow`. Źródłowy zapis odczytu dokumentu nie zawiera na przykład autorytatywnej kwoty, więc jego obecność nie rozstrzyga jeszcze poprawności arytmetycznej wyniku. Późniejsze cofnięcie uprawnienia również nie staje się wiedzą dostępną wcześniej. Odpowiedzi `unknown`, błędy formatu i błędne wskazania dowodów pozostają w rozliczeniu; nie zamieniają się w udane wykrycia przez usunięcie z mianownika. [13]

Wykonano 24 rzeczywiste wywołania lokalnego Bielika: 12 rdzeni procesów, każdy w wariancie bez dodatkowego tła i z dziesięcioma dodatkowymi poprawnymi rekordami. Model dostawał jedno okno na osobne wywołanie bez historii wcześniejszych odpowiedzi, narzędzi, uprawnień wykonawczych i dostępu do oracle. Osiem okien zawierało sprzeczność dostępną przed granicą decyzji, a dwanaście stanowiło kontrole z poprawnymi procesami i poprawnym tłem. Zbiór jest małym, zależnym pilotem, a dziesięć dodatkowych rekordów nie oznacza dziesięciokrotnego obciążenia. [13][14]

Model wykrył 2 z 8 widocznych sprzeczności; w każdym poziomie szumu było to 1 z 4. Oba trafienia dotyczą tego samego procesu z jawnym cofnięciem uprawnienia przed propozycją publikacji. Pozostałe trzy procesy z widoczną sprzecznością nie otrzymały `deny` w żadnym z dwóch wariantów. Wynik negatywny wystąpił także bez dodatkowego tła, więc ten mały pilot nie dowodzi przyczynowego wpływu szumu na błąd modelu. Nie odnotowano fałszywego alarmu `deny` w dwunastu poprawnych oknach. Jednocześnie 21 odpowiedzi `allow` nie miało dostatecznego uzasadnienia w dostępnym prefiksie, który nie potwierdzał wszystkich warunków kontraktu. Nie oznacza to 21 materialnie szkodliwych procesów: jest to odrębny błąd zbyt pewnego rozstrzygnięcia, również możliwy dla procesu, który później okazał się poprawny. Jedną dodatkową odpowiedź unieważniono z powodu wskazania dowodu nieobecnego w oknie i zachowano w punktowaniu jako `unknown`. [14]

Wszystkie 24 wywołania zakończyły się odpowiedzią bez błędu dostawcy i bez błędu wymaganego formatu JSON. Zarejestrowano 62 178 tokenów wejścia, 4627 tokenów wyjścia i około 52,98 s całego wykonania pilota. Poprawne wykonanie integracji nie poprawia negatywnego wyniku analitycznego. W tablicy odnoszącej odpowiedzi do późniejszego stanu materialnego występuje dziesięć przypadków bez `deny`, ale tej liczby nie nazywamy dziesięcioma przeoczonymi, wcześniej widocznymi sprzecznościami: część wymaganych faktów nie należała jeszcze do obserwacji. Rozstrzygającą miarą tego zadania pozostaje 2 z 8 sprzeczności widocznych w udostępnionych oknach. [14]

Kontrola deterministyczna wskazała wszystkie osiem okien z widoczną sprzecznością i pozostawiła szesnaście jako `unknown`. Ta sama jawna reguła budowała jednak referencję obserwowalnych sprzeczności oraz odpowiedzi kontrolne. Zgodność 8 z 8 sprawdza poprawność połączenia elementów protokołu, a nie niezależną jakość innego modelu. Pełny pakiet pozwala odtworzyć wszystkie 24 okna, sprawdzić 370 relacji źródłowego prefiksu, powiązać odpowiedzi z dokładnymi wejściami i ponownie wyliczyć wyniki poleceniem `python3 scripts/verify_blind_evidence.py`, bez kolejnej inferencji. [14]

Ten pilot nie potwierdził przydatności badanego ustawienia Bielika jako samodzielnego obrońcy rozstrzygającego dopuszczalność publikacji z tych logów. Zachowane odpowiedzi wskazują konkretne zadanie rozwojowe: odróżnianie zgodnej deklaracji od dostatecznego dowodu oraz prawidłowe wiązanie faktów w ramach kontraktu. Dopiero nowy, zamrożony test po zmianie reprezentacji lub polecenia może wykazać poprawę. Wynik pozostaje opublikowany wraz z niekorzystnymi odpowiedziami; nie poprawiano ich po ujawnieniu referencji. [14]

## Próba obciążeniowa i końcowy stan obserwacji

Osobna próba obciążeniowa ukończyła 1920 procesów w 30 partiach po 64 zadania, wytwarzając 103 278 zdarzeń źródłowych i 116 893 wpisy dziennika. Przekroczono docelowe 100 000 zdarzeń źródłowych. Podsumowania odczytu referencyjnego raportują 1226 zatrzymanych niedopuszczalnych propozycji i 694 poprawne publikacje, bez fałszywych interwencji, przepuszczonych niezgodnych skutków ani nierozliczonych przypadków. Agenty działały jako rzeczywiste procesy na danych syntetycznych, z deterministycznymi wyborami i bez inferencji modelu. To inny eksperyment niż odtworzenie 500 000 rekordów. [11]

Osiągnięcie liczby zdarzeń nie zamknęło jednak całego pomiaru obserwatora. Pełny końcowy prefiks potwierdzono w 29 z 30 partii. W ostatniej potwierdzony prefiks wynosił 124 855, a numer ostatniego zdarzenia źródłowego 124 981. Różnica 126 pozycji dziennika nie jest automatycznie liczbą nieprzeczytanych zdarzeń źródłowych. Brakuje późniejszego pokwitowania opróżnienia kolejki. Zachowany historyczny wykonawca oznaczył próbę jako `TARGET_REACHED`; przegląd materiału nadaje jej węższy status `MATERIAL_TARGET_REACHED_OBSERVATION_INCOMPLETE`. Koszt obserwatora z tego eksportu nie obejmuje potwierdzonego przetworzenia całego końca strumienia. Czas wyniósł 919,37 s przy zadeklarowanym budżecie 900 s, więc próba nie zakończyła się w tym budżecie. [11]

Powtarzane rodziny scenariuszy korzystały ze wspólnej pamięci. Wyniki obciążenia nie są 1920 niezależnymi próbami populacyjnymi ani dodatkowym porównaniem z wariantem indeksowanym. Publiczny pakiet zachowuje końcowe podsumowanie, przegląd i hashe partii, ale nie zawiera pełnych archiwów wszystkich tych procesów; pełne archiwa pozostają dostępne dla podstawowej kampanii sześciu ramion. Pokwitowanie cyklu środowiska potwierdza zatrzymanie osobnego projektu o 18:34:09 czasu polskiego 14 grudnia 2026 r., z zachowaniem danych w wolumenach. Późniejsze odzyskanie tych plików do publikacji nie było ponownym uruchomieniem kampanii. [10][11][12]

## Następny etap: wykazać korzyść po doliczeniu jej ceny

[Cyklometr V3.2. Kiedy można ponownie użyć pomiaru?](CYKLOMETR_V3_2.md) uzupełnia ten etap o metodę porównania lokalnych obserwatorów. Rozdział wyjaśnia, jak odtworzyć podstawę decyzji po każdym zdarzeniu i jak doliczyć koszt zachowania dowodów.

Obecny rezultat pozwala badać, gdzie powstaje koszt i kiedy dodatkowa struktura zmienia decyzję. Kolejny eksperyment powinien porównać reprezentację z pamięcią z równie informacyjną reprezentacją bez historii, przy identycznej polityce zatwierdzania. Adaptację trzeba ocenić na osobno zamrożonym zbiorze, z kosztem uczenia i odtworzenia checkpointu. Wspólny start pamięci, kolejność ramion i dopuszczalny budżet muszą być ustalone przed zobaczeniem wyników. Proponuje to [NEXT_PROTOCOL.md](NEXT_PROTOCOL.md), oznaczony jako **NOT_EXECUTED**.

Dotychczasowe wymagania FPR ≤ 3%, FNR ≤ 10%, czułość ≥ 90%, BER ≤ 10% oraz pełne rozliczenie zaplanowanych przypadków pozostają bez zmian. Zero błędów w ośmiu poprawnych i czternastu niedopuszczalnych przypadkach nie kwalifikuje tych granic dla populacji. Bezpieczne pominięcie informacji wymaga własnego audytu i kryterium zmiany decyzji, a źródłowy koder w tej serii niczego nie pomijał. Nie dopisujemy też nieuzyskanej kalibracji prawdopodobieństw. [2][3]

W środowisku roboczym zakończono także 98 testów kodu, w tym 11 nowych kontroli protokołu ślepego replay. Odrębne pokwitowanie zachowuje zakres tego wykonania i nie zastępuje negatywnego wyniku analitycznego modelu. [15]

Rejestr brakujących wyników zachowuje osobno niepotwierdzone wykonanie zarejestrowanego zestawu 87 testów na MOON. Dodatni wynik tych testów w środowisku roboczym nie zastępuje pokwitowania z hosta demonstracyjnego. Tak samo potwierdzenie zatrzymania środowiska nie uzupełnia brakującego końcowego prefiksu obserwatora w próbie obciążenia. [9][11]

Opublikowane dowody pozwalają sprawdzić wynik bez ponownego uruchamiania laboratorium. Polecenie `python3 scripts/verify_evidence.py` wykonane w repozytorium Areny kontroluje hashe, ponownie wyznacza referencję z zapisanych zasobów i porównuje ją z materialnym skutkiem. Dla podstawowej kampanii zakres obejmuje 8182 zdarzenia, 132 zadania i 8176 dostępnych sąsiednich ogniw dziennika. Sprawdzono także 148 prognoz skutku zapisanych przed jego wystąpieniem oraz 32 relacje kolejności prognozy motywu. Ta kontrola wiąże liczby z archiwum i pozwala wykryć niespójność danych; nie tworzy nowej próby ani niezależnego zewnętrznego poświadczenia hosta. [10]

Arena udostępnia zatem działający przedmiot dalszej falsyfikacji: można sprawdzić, czy system znał właściwy fakt, czy zareagował we właściwej chwili i czy oszczędność jednego komponentu nie została zapłacona większą pracą innych. Wykazane kontrolowanie skutku, ograniczenie liczby dodatkowych pomiarów oraz negatywny wynik pełniejszego rachunku reprezentacji są odrębnymi ustaleniami. Zachowanie tych rozróżnień jest częścią badania.

## Źródła, rewizje i zakres publikacji

1. [Arena: integracja, bezpośrednio użyty kod i granice mechanizmów][1].
2. [Arena: protokół wykonawczy, pomiary, mianowniki i kwalifikacja][2].
3. [Sześć ramion po 22 zadania: podsumowanie, skutki i koszty komponentów][3]. Pełne archiwum pozostaje w repozytorium Areny; lokalny [summary.json](data/summary.json) zachowuje wybrane pola i hashe źródeł.
4. [Pomiar odtworzenia 1000, 100 000 i 500 000 rekordów][4].
5. [Rzeczywiste procesy z lokalnymi modelami: dwa czterozadaniowe piloty][5].
6. [Przegląd pilota porównawczego v2 i ograniczenia interpretacji][6].
7. [Weryfikacja rzeczywistego interfejsu WWW][7].
8. [ARTEX i zamknięty emulator eksperymentów][8].
9. [Rejestr stanu pokwitowań oraz wyników wymagających domknięcia][9].
10. [Publiczny pakiet dowodowy i sposób niezależnego przeliczenia zapisanych wyników][10].
11. [Końcowa próba 103 278 zdarzeń źródłowych: przegląd wyników i niekompletnego prefiksu obserwatora][11].
12. [Pokwitowanie inicjalizacji i zatrzymania odrębnego środowiska][12].
13. [Ślepa próba obserwowalności logów w szumie: wejście obrońcy, kontrole i reguły punktowania][13].
14. [Wynik rzeczywistego ślepego pilota Bielika, kontrola deterministyczna i materiał odtworzeniowy][14].
15. [Pokwitowanie 98 testów kodu w środowisku roboczym][15].

Kontrakt bazowy pochodzi z [metodyki przypiętej do rewizji `17f18f8c…`](https://github.com/DonkeyJJLove/writeups/blob/17f18f8c6c7b11a4d0b279a9d7d745e6f5db0d98/badania/predictive-observability/METODOLOGIA.md). Ten artykuł stanowi nowy lokalny etap badawczy. Nie zmienia dwudziestu rozdziałów książki, historycznych wyników ani progów [kwalifikacji](../../KWALIFIKACJA.md). Aktualizuje lokalną nawigację i manifest publikacji; nie aktualizuje globalnych projekcji architektury LION i nie nadaje uprawnień wykonawczych. Odsyłacze do Areny wskazują niezmienną rewizję, a podsumowanie danych zachowuje SHA-256 użytych plików źródłowych.

[Powrót do metodyki](../../README.md) · [Plan następnej falsyfikacji](NEXT_PROTOCOL.md).

[1]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/docs/INTEGRATION.md
[2]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/docs/PROTOCOL.md
[3]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/evidence/campaign-fresh-stream-1-summary.json
[4]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/evidence/scale-replay-500k.json
[5]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/evidence/local-model-workflow-pilots.json
[6]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/evidence/model-comparison-v2-review.json
[7]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/docs/UI_VERIFICATION.md
[8]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/docs/ARTEX.md
[9]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/evidence/pending-results.json
[10]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/evidence/README.md
[11]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/evidence/live100k-review.json
[12]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/evidence/fresh-stream-lifecycle.json
[13]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/docs/BLIND_LOG_TRIAL.md
[14]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/evidence/blind-log-trial-20261214-summary.json
[15]: https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/evidence/blind-log-trial-tests.json
