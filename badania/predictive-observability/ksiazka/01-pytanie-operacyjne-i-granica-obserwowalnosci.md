# 01. Pytanie operacyjne i granica obserwowalności

Autor: Sebastian Wieremiejczyk / DonkeyJJLove  
Metoda: predictive-observability, wersja 1.0, 2026-12-14  
Status rozdziału: metodyka projektowa oparta na jawnie wskazanych dowodach; zakres dowodu pozostaje częścią każdego twierdzenia.

## Od jakiej odpowiedzi zaczynamy

Budowę obserwowalności warto rozpocząć od zdania, które ktoś musi umieć uzasadnić. „Chcemy lepiej widzieć system” nie określa jeszcze problemu. „Przed publikacją raportu trzeba ustalić, czy wszystkie użyte wyniki pochodzą ze snapshotu 18” określa obiekt, własność i moment, w którym odpowiedź ma znaczenie. Inne pytanie może dotyczyć tego, które wyniki wymagają ponownego przeliczenia po zmianie źródła, albo jaką obserwację należy pozyskać, aby odróżnić zmianę procesu od zmiany czujnika. Każde z tych pytań wymaga innego dowodu.

To rozróżnienie ustawia kolejność prac. Najpierw ustalamy rozstrzygnięcie, następnie projektujemy wymagane fakty i dopiero potem ich reprezentację. Graf, wielościan, indeks, model językowy i tabela mogą organizować wiedzę. Żadna z tych postaci nie stwarza faktu, którego nie zarejestrowano. Metastruktura jest użyteczna wtedy, gdy skraca drogę od wiarygodnej obserwacji do właściwego rozstrzygnięcia albo wskazuje, czego trzeba jeszcze się dowiedzieć. Sam wzrost liczby opisanych relacji nie stanowi takiego wyniku [1].

Pytanie operacyjne zapisujemy jako kontrakt. Kontrakt identyfikuje przedmiot i jego wersję, dopuszczalne odpowiedzi, graniczny moment obserwacji oraz termin decyzji. Ustala także koszt pomyłki, koszt zwłoki i warunek unieważnienia odpowiedzi. Jeśli odpowiedź brzmi „brak wystarczających danych”, musi być wiadomo, jaka następna czynność z niej wynika. Może to być odczyt jednego receiptu, wyliczenie pełnego wariantu referencyjnego, skierowanie sprawy do analityka albo pozostawienie wyniku jako nierozstrzygniętego. Metoda nie sprowadza wszystkich takich czynności do jednej decyzji dopuszczenia lub blokowania.

W praktyce szczególnie ważna jest jednostka pytania. Zdanie „proces korzysta z nowej wersji” może znaczyć deklarację konfiguracji, rozpoczęcie próby, faktyczny odczyt danych lub wykorzystanie wyniku przy publikacji. Są to cztery różne własności. Jeżeli zespół ich nie rozdzieli, jeden człowiek będzie oczekiwał dowodu wykonania, drugi dostarczy konfigurację, a trzeci oceni zgodność tekstu w panelu. Wszystkie trzy osoby mogą poprawnie wykonywać własne czynności, pozostawiając pierwotne pytanie bez odpowiedzi.

## Granica informacji

Niech H oznacza pełny przebieg, a O(H,t) wszystkie informacje udostępnione obserwatorowi najpóźniej w chwili t. Nie chodzi wyłącznie o logi. Do wejścia należą również konfiguracja, historia rozmowy, pamięć, wyniki wcześniejszych odczytów, metadane plików i informacje uzyskane przez narzędzia. Pytanie Q przypisuje przebiegowi poprawną odpowiedź.

Jeżeli istnieją dwa przebiegi H₁ i H₂, dla których O(H₁,t) = O(H₂,t), lecz Q(H₁) ≠ Q(H₂), ta obserwacja nie wyznacza odpowiedzi. To twierdzenie dotyczy informacji, a nie jakości konkretnego algorytmu. Lepszy algorytm może wykorzystać wcześniejsze prawdopodobieństwa i częściej trafiać w określonym środowisku. Nie uzyska jednak gwarancji odróżnienia tych dwóch przebiegów wyłącznie z identycznego wejścia.

Granica obserwowalności jest więc granicą zbioru twierdzeń, które określone źródła pozwalają uzasadnić. Zmienia się po dodaniu instrumentacji, przesunięciu terminu decyzji albo zawężeniu pytania. Można na przykład nie umieć ustalić dokładnego źródła wyniku, ale poprawnie stwierdzić, że co najmniej jeden wymagany dowód jest nieobecny. Węższa odpowiedź bywa operacyjnie wystarczająca. Trzeba jednak nazwać ją wprost, zamiast przedstawiać jako pełną rekonstrukcję.

## Przypadek potwierdzony: skończona rozróżnialność AOC

Publiczny raport E-AOC-01 pochodzi z repozytorium ai-observability-cyclometer, z pliku validation/evidence/current/structural-proof.json przypiętego do commitu 3126a7059e9420461f9697f35c01369f6e492d2b [2]. Odczytany raport opisuje zakończoną kontrolę skończonego uniwersum 1728 wariantów. Kanał O0 dzieli je na trzy klasy nierozróżnialności, a kanały O1 i O2 na 1728 klas. W każdej klasie O1 odpowiedź na zadeklarowane pytanie jest stała. Raport ma status PASS dla tego zakresu.

Znaczenie tych liczb jest konkretne. O0 zachowuje za mało rozróżnień, aby odtworzyć wszystkie badane odpowiedzi. O1 dostarcza fakty, dzięki którym zadeklarowany skończony problem staje się rozstrzygalny. Raport sprawdza też 1224 grupy wspólnego prefiksu przyczynowego oraz oddzielenie rejestru prawdy od wejścia projekcji. Są to kontrole sposobu budowy dowodu, a nie pomiar inteligencji modelu.

Podane w raporcie 0,001736111111111111 dla najlepszej łącznej trafności O0 przy rozkładzie jednostajnym jest własnością tego uniwersum i tego rozkładu. Pomnożenie przez sto daje około 0,1736%; jest to arytmetyka wynikająca z raportu. Nie jest to prognoza skuteczności zwykłych logów w dowolnej organizacji. Raport jawnie nie autoryzuje wydania i nie ocenia przewagi modelu. Poprawny wniosek brzmi: dodatkowy kanał rozdziela wskazane klasy historii pod zadeklarowanymi założeniami.

Ten przypadek daje pierwszy praktyczny produkt projektu: listę pytań wraz z dowodem, które kanały rzeczywiście zmieniają ich rozstrzygalność. Dzięki temu wybór instrumentacji może wynikać z brakującego rozróżnienia. Nie trzeba zaczynać od gromadzenia wszystkiego ani od przekonania, że każda kolejna warstwa opisu przyniesie nową wiedzę.

## Cztery statusy, których nie wolno utożsamiać

W pracy operacyjnej odróżniamy fakt zadeklarowany, zmierzony, potwierdzony i prognozowany. Deklaracja mówi, co określony podmiot twierdzi albo zamierza. Pomiar opisuje wynik konkretnego instrumentu. Potwierdzenie oznacza przejście jawnej kontroli względem określonego warunku. Prognoza dotyczy wyniku, którego obserwator jeszcze nie posiada. Oprócz nich przydatny jest status wniosku deterministycznego: odpowiedzi obliczonej z przesłanek przy jawnej regule.

Te statusy nie tworzą prostej drabiny nieomylności. Potwierdzony podpis potwierdza pochodzenie zapisanych bajtów w granicach modelu zaufania. Nie potwierdza automatycznie, że producent opisał cały proces. Zmierzona temperatura może pochodzić z rozkalibrowanego przyrządu. Deterministyczne przeliczenie błędnej deklaracji nadal daje wynik warunkowy. Dlatego status powinien obejmować źródło, zakres i test, a nie jedynie kolor na ekranie.

Odpowiedź o raportach może mieć postać: „Deklaracja wskazuje snapshot 18; pomiar odczytu próby 43/2 wskazuje snapshot 17; potwierdzony manifest agregatu nie obejmuje tej próby; opublikowany wynik korzysta z próby 43/3 ze snapshotu 18”. Taka odpowiedź zachowuje pozornie sprzeczne informacje, ponieważ dotyczą innych zdarzeń. Zastąpienie ich jednym polem „wersja: 18” usuwałoby historię potrzebną przy kolejnym pytaniu.

## Kontrprzykład: integralny dziennik bez dowodu kompletności

W publicznym 0n klasa EvidenceArchive w src/lion_polyhedral/evidence.py sprawdza indeksy rekordów, powiązania skrótami i zgodność treści. Jej kontrakt rozróżnia kontrolę lokalnego łańcucha od kontroli z zewnętrznie zachowaną głową. Test test_truncation_detection_requires_external_head w tests/test_candidate.py konstruuje dwurekordowy dziennik, pozostawia poprawny prefiks i pokazuje, czego wymaga wykrycie brakującego końca [3][4].

Opisujemy tutaj kontrakt źródłowy, nie nowe wykonanie tego testu. Wynik analizy jest jednak jednoznaczny: poprawny lokalny łańcuch nie wystarcza do odpowiedzi „czy mam wszystkie wymagane rekordy?”. Jednorekordowa historia oraz dłuższa historia widoczna wyłącznie jako jednorekordowy prefiks mogą być zgodne z tym samym lokalnym widokiem. Dopiero wiarygodna, niezależnie zachowana oczekiwana głowa dostarcza brakującego rozróżnienia.

Równie istotny jest zakres oczekiwania. Głowa potwierdza koniec konkretnego łańcucha. Nie dowodzi, że każdy producent emitował wymagane zdarzenia ani że znano wszystkie istotne źródła. Manifest kompletności musi więc wskazywać znany oczekiwany zbiór, sposób jego ustalenia i warunek zamknięcia. Licznik „odebrano 128” nie dowodzi pokrycia partycji 0–127, jeżeli jeden rekord mógł zostać powtórzony.

## Przypadek potwierdzony: zachowanie decyzji i prawda to inne pytania

E-LOG-01, czyli evidence/hdfs-scores.json w do-t-log-observatory przy commicie 1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a, pozwala prześledzić drugi rodzaj granicy [5]. Raport obejmuje 14 312 jednostek. Kandydat oszczędza 101 446 spośród 219 037 referencyjnych odczytów i wykazuje zero rozbieżności z pełnym wariantem w obu klasach. Jednocześnie względem etykiet ma 59 wyników fałszywie ujemnych oraz 25 fałszywie dodatnich.

Obie informacje są prawdziwe w swoim zakresie. Zachowanie odpowiedzi wariantu referencyjnego jest dowodem własności redukcji. Trafność względem etykiet jest własnością decyzji referencyjnej i kandydata. Z rachunku 59/(59+162) otrzymujemy około 26,70% przeoczeń w klasie dodatniej. Z rachunku 101446/219037 otrzymujemy około 46,31% oszczędzonych odczytów. Żaden z tych ilorazów nie opisuje automatycznie oszczędności emisji logów ani kosztu całej produkcyjnej infrastruktury.

Projekt wymaga zatem dwóch osobnych pytań: „czy odpowiedź jest taka sama?” oraz „czy odpowiedź jest prawidłowa względem przyjętej prawdy odniesienia?”. Łączenie ich w jeden wskaźnik ukryłoby, że można taniej odtwarzać niewystarczająco dobry klasyfikator. Operacyjny cel musi powiedzieć, która własność jest potrzebna i jakie ograniczenia drugiej są akceptowalne.

## Termin jest częścią znaczenia odpowiedzi

Rozważmy konstrukcyjny proces 128 partycji. W chwili publikacji wiadomo, że wszystkie próby zakończyły się powodzeniem. Dopiero później dociera receipt mówiący, którą wersję odczytała partycja 43. W analizie po zdarzeniu można poprawnie zrekonstruować pochodzenie wyniku. Nie wolno jednak twierdzić, że system posiadał tę wiedzę przed publikacją. Późniejsze potwierdzenie nie przenosi się wstecz przez granicę decyzji.

Dlatego warto rozdzielić dwa pytania: Q₁ dotyczy faktycznego pochodzenia raportu, Q₂ dotyczy wystarczalności dowodów dostępnych przed jego zatwierdzeniem. Możliwa jest sytuacja, w której raport faktycznie korzysta z właściwego snapshotu, ale system podjął decyzję bez wymaganej wiedzy. Możliwa jest również błędna publikacja przy poprawnym ostrzeżeniu obserwatora. Rozdzielenie tych przypadków pozwala naprawić właściwą część procesu.

Warunek rozstrzygnięcia należy zapisać przed implementacją. Dla Q₁ wymagamy identyfikatora opublikowanego agregatu, jego rzeczywistego manifestu wejść oraz receiptów odczytu wszystkich użytych prób. Dla Q₂ dodatkowo wymagamy dowodu, że odpowiednie receipty zostały odebrane i zweryfikowane przed decyzją. Jeżeli między decyzją a publikacją możliwa jest zmiana wejść, konieczne jest także atomowe związanie sprawdzonej wersji z faktycznym skutkiem.

## Jakość odpowiedzi obejmuje również użyteczność

Wynik nierozstrzygnięty chroni przed nieuzasadnioną pewnością, ale ma własny koszt. Obserwator, który nigdy nie odpowiada, może nie popełniać błędnych rozstrzygnięć i jednocześnie nie wykonywać zadania. Dlatego ocena powinna podawać poprawność, pokrycie odpowiedzi i terminowość osobno. Nie należy usuwać nierozstrzygniętych przypadków z mianownika głównego celu tylko po to, aby poprawić procent trafności.

Przy pytaniu o pochodzenie można rozdzielić odpowiedzi na potwierdzone pochodzenie, potwierdzoną niezgodność, konflikt dowodów i brak wystarczającego pokrycia. Dwie ostatnie odpowiedzi prowadzą do innych czynności. Konflikt wymaga wyjaśnienia sprzecznych twierdzeń; brak pokrycia wymaga pozyskania danych lub ograniczenia zakresu. Taka taksonomia pozwala planować pracę analityka dokładniej niż jeden zbiorczy alarm.

Koszt błędnej odpowiedzi zależy od decyzji, którą ona wspiera. Nieaktualna wersja w roboczym podglądzie może skutkować dodatkowym przeliczeniem. Ta sama nieaktualność w zatwierdzonym wyniku może wymagać odtworzenia całego łańcucha publikacji. Są to przykłady projektowe; rzeczywiste wartości kosztów trzeba uzyskać od właściciela procesu. Metoda nie powinna samodzielnie nadawać im arbitralnych kwot.

W karcie pytania zapisujemy więc również odbiorcę, dopuszczalne działania i sposób oceny odpowiedzi częściowej. Dzięki temu wybór dodatkowego faktu można uzasadnić: jest wart pozyskania, ponieważ rozdziela dwa stany prowadzące do różnych potrzebnych czynności. Fakt, który nie zmienia żadnego istotnego rozstrzygnięcia, może być pomocny badawczo, lecz nie należy automatycznie przypisywać mu takiej samej wartości operacyjnej.

## Jak zamknąć pierwszy etap projektu

Pierwszy etap kończy karta pytania, a nie wybór bazy grafowej. Karta powinna umożliwiać niezależnemu analitykowi sprawdzenie, czy dwie proponowane odpowiedzi znaczą to samo. Zawiera identyfikator pytania, zakres danych, graniczny czas, możliwe wyniki, dowód wymagany dla każdego wyniku oraz znane powody pozostawienia sprawy otwartej. Dołączamy przynajmniej jedną parę przebiegów, która ujawnia brakujący fakt.

Warto od razu zapisać budżet. Jeżeli pełne odczytanie stu dokumentów kosztuje mniej niż utrzymanie aktualnej metastruktury, projekt potrzebuje innego uzasadnienia albo innego zakresu. Jeżeli pytanie powtarza się milion razy na stabilnym schemacie, indeks relacji może być bardzo użyteczny. Koszt oszacowania tego rozstrzygnięcia trzeba później zmierzyć; na początku pozostaje hipotezą. Dzięki temu oczekiwana korzyść ma mierzalne znaczenie.

Nie każda niepewność wymaga nowego sensora. Czasem wystarczy zachować identyfikatory już obecne w danych albo przestać odrzucać informacje o próbie. W innych przypadkach żaden indeks nie pomoże i należy dodać obserwację przy źródle. Pierwszy etap ma rozstrzygnąć właśnie to: czy brakuje faktu, relacji między faktami, czy zdolności szybkiego wyszukania istniejącego dowodu.

## Ćwiczenie z rozwiązaniem

**Zadanie.** System raportuje „128 zakończonych zadań, snapshot 18, publikacja zakończona”. Operator pyta, czy opublikowany raport wykorzystał dane snapshotu 18 we wszystkich partycjach. Zaproponuj dwie zgodne z tym komunikatem historie, określ brakującą obserwację i wyjaśnij, czy późniejszy odczyt receiptu rozstrzyga także poprawność wcześniejszej decyzji.

**Rozwiązanie.** W pierwszej historii każda użyta próba odczytała snapshot 18. W drugiej partycja 43 odczytała snapshot 17, mimo że konfiguracja zadania deklarowała 18; jej wynik został użyty w agregacie. Ten sam komunikat końcowy jest zgodny z obiema historiami. Potrzebne są receipty rzeczywistego odczytu oraz manifest faktycznie użytych wyników, połączone przez identyfikatory prób. Sama informacja o błędnym odczycie nie wystarcza, jeśli wynik tej próby mógł zostać zastąpiony.

Późniejszy receipt może rozstrzygnąć pochodzenie historycznego wyniku, o ile jego wiarygodność i powiązanie są wystarczające. Nie dowodzi dostępności przed wcześniejszą decyzją. Do oceny tej decyzji potrzebny jest odrębny zapis odbioru i weryfikacji. Jeśli którykolwiek z wymaganych elementów nie istnieje, poprawna odpowiedź wskazuje dokładny brak, zamiast dopowiadać najbardziej prawdopodobny przebieg. Całe ćwiczenie jest konstrukcją projektową, nie raportem wykonanego eksperymentu.

## Źródła przypięte do wersji

1. [Wspólna metodologia: METODOLOGIA.md, writeups@ab941df73e24e2d5a82d91eda17126e28b8cab48](https://github.com/DonkeyJJLove/writeups/blob/ab941df73e24e2d5a82d91eda17126e28b8cab48/badania/predictive-observability/METODOLOGIA.md).
2. [E-AOC-01: structural-proof.json, ai-observability-cyclometer@3126a7059e9420461f9697f35c01369f6e492d2b](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/current/structural-proof.json).
3. [EvidenceArchive: src/lion_polyhedral/evidence.py, 0n@09e12648928c26bdfd46d57862b8f630b7c89d5d](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/src/lion_polyhedral/evidence.py).
4. [Kontrakty archiwum: tests/test_candidate.py, ten sam commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/tests/test_candidate.py).
5. [E-LOG-01: evidence/hdfs-scores.json, do-t-log-observatory@1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-scores.json).
