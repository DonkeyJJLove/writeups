# 11. Dryf i rewalidacja

Obserwator działa na podstawie określonych zależności między procesem, danymi i odpowiedzią. Zależności te mogą przestać obowiązywać, choć program nadal zwraca poprawny format i pewną diagnozę. Rewalidacja służy sprawdzeniu, czy wcześniejsze uzasadnienie pasuje do obecnego zakresu. Nie jest samym ponownym uruchomieniem dowolnego zestawu testów.

Rozdział rozróżnia zmianę procesu, zmianę rozkładu przypadków oraz zmianę sposobu obserwacji. Przedstawione niżej wyniki pochodzą z publicznych artefaktów. Odczyt i przeliczenie raportu nie oznaczają wykonania nowego eksperymentu. Procedury zarządzania zmianą są propozycją metodyczną, którą trzeba sprawdzić we własnym, uprawnionym środowisku.

## 1. Co dokładnie mogło się zmienić

Dryf danych może oznaczać, że obserwujemy inne proporcje znanych przypadków. Dryf zależności oznacza, że ta sama obserwacja wymaga innej odpowiedzi. Zmiana procesu może wprowadzić nowe role, kolejność albo sposób wiązania wyniku z wejściem. Rozdzielenie tych możliwości jest potrzebne, ponieważ wymagają innych kontroli i innych działań naprawczych.

Zmienia się również sam obserwator. Nowy parser może inaczej grupować rekordy, czujnik może mieć inną skalę, a transport dostarczać dane z większym opóźnieniem. Wtedy pozorna zmiana zachowania procesu może wynikać z instrumentacji. Zapis wersji i czasu dostępności danych pozwala postawić tę hipotezę, lecz sam jej nie rozstrzyga.

Istotny jest też dryf pytania. System przygotowany do wykrywania braku kompletności może zostać użyty do wskazywania przyczyny. Zachowanie wcześniejszego wyniku dla pierwszego zadania nie uprawnia do odpowiedzi na drugie. Zmiana wymaganego terminu również tworzy nowy warunek: informacja dostępna po godzinie nie spełnia pytania wymagającego decyzji po minucie.

Każdy sygnał zmiany przypisujemy więc do możliwej zależności: treści, tożsamości, czasu, źródła, relacji, populacji lub celu. Taki opis jest użyteczniejszy od pojedynczej flagi „wykryto dryf”. Umożliwia wybór danych, które mogą potwierdzić lub odrzucić podejrzenie.

## 2. Ważność wiedzy jest lokalna

Wzorzec obserwacji powinien mieć określony zakres: rodzinę procesów, wersję schematu, reguły wiązania obiektów i pytania, które wspiera. Do tego dochodzą założenia o dostępności źródła oraz terminie odpowiedzi. Wzorzec bez tych informacji trudno odróżnić od przypadkowej korelacji zachowanej w pamięci.

**Konstrukcja projektowa.** Obserwator nauczył się, że komunikat zakończenia i potwierdzony wpis w manifeście oznaczają kompletność jednego rodzaju zadania. Nowa wersja procesu zmienia manifest z listy wyników przyjętych na listę wyników oczekiwanych. Nazwy pól mogą pozostać podobne, ale poprzedni warunek rozstrzygnięcia staje się błędny. Sam brak wzrostu błędów parsera nie wykrywa tej zmiany znaczenia.

Nie każda aktualizacja unieważnia całą wiedzę. Zmiana etykiety prezentacyjnej może pozostawić relacje nietknięte, a zmiana formatu czasu dotyczyć tylko kontroli terminowości. Żeby zachować część dowodów, potrzebny jest jawny graf zależności między źródłem, transformacją i tezą. Bez takiego grafu bezpieczniejszy zakres rewalidacji będzie szerszy.

Rewalidacja powinna podać także granicę czasu: od którego wystąpienia stosuje się nowy zakres oraz co zrobić z danymi na styku. Wynik ze starej wersji pozostaje historycznym faktem. Nie staje się automatycznie świadectwem nowej wersji, nawet jeżeli oba pliki mają tę samą nazwę.

## 3. Zmierzona reakcja na zmianę wewnątrz okna

E-AOC-06 zawiera przypadek abrupt_change w publicznym raporcie perception-matrix/report.json [1]. Ma on 120 zdarzeń. Raport zapisuje zachowanie zmienionego zdarzenia oraz przebieg prognoz w kolejnych grupach po dziesięć zdarzeń. Odczyt artefaktu pozwala zobaczyć reakcję zamiast ograniczać się do końcowej średniej.

W grupie zaczynającej się od zdarzenia 60 wykonano sześć prognoz, z których pięć było poprawnych, oraz cztery razy wstrzymano prognozę. W następnej grupie, zaczynającej się od 70, zapisano dziesięć prognoz i dziesięć dopasowań. To opis tej konkretnej trajektorii i sposobu grupowania zdarzeń.

Mianownik ma znaczenie. Pięć poprawnych odpowiedzi na sześć wykonanych prognoz to inna miara niż pięć na dziesięć możliwości. Druga obejmuje koszt nieudzielenia prognozy. Podanie wyłącznie pierwszej może ukryć spadek pokrycia po zmianie; podanie wyłącznie drugiej zaciera różnicę między błędem a jawnym wstrzymaniem się.

Kod historycznie badanego selektora buduje historię lokalnie podczas wywołania funkcji encode_frames i zapisuje prognozę przed nauczeniem się bieżącej ramki [2]. Kontrola między wywołaniami w raporcie potwierdza identyczne prognozy przed i po ekspozycji na osobny strumień. Ten przykład dotyczy adaptacji wewnątrz okna, a nie wykazanej pamięci uczącej się przez kolejne dni.

Run 49176246871 i job 151278332487 zostały odczytane jako completed/success dla commita 714aa163a635454c1a1762a7c441ea326d3b04dc [3]. Commit archiwum 3126a7059e9420461f9697f35c01369f6e492d2b przechowuje raport. Rozdzielenie wykonanej wersji i późniejszego archiwum jest częścią kontroli aktualności dowodu.

## 4. Powrót do pełnych danych może być poprawny

W trzech innych warunkach tej samej macierzy — zmianie wersji, zmianie śladu i zmiennych odstępach czasu — zachowano wszystkie 120 zdarzeń. Nie wykonano pominięć, a raport wskazuje brak certyfikowanego powtórzenia [1]. Oszczędność kontekstu znika, ale selektor nie ukrywa różnic tylko po to, aby utrzymać dobry wskaźnik kompresji.

Tego wyniku nie należy interpretować jako dowodu, że każda różnica czasowa zawsze jest ważna. Znaczy on, że badany kontrakt nie uprawniał do pominięcia tych różnic. Rozszerzenie dopuszczalnej klasy wymagałoby nowego pytania, reguł równoważności i sprawdzeń. Historyczny sukces bardziej zachowawczej konfiguracji nie przechodzi automatycznie na agresywniejszą.

W projektowym obserwatorze taki powrót powinien być widoczny jako osobna trasa: pełna obserwacja z powodu nieważności wzorca. Raportujemy jej częstość i koszt. Nierozstrzygnięcie lub pełny odczyt nie jest błędem bezpieczeństwa, jeśli wynika z uzgodnionego warunku ochronnego. Może natomiast oznaczać niespełnienie celu ekonomicznego.

Kontrprzykładem byłby system, który po zmianie wersji nadal pomija dane według starej historii, a brak zapisanych błędów uznaje za potwierdzenie poprawności. Jeżeli nie odczytuje ani nie audytuje pominiętych przypadków, nie ma podstawy do takiego wniosku. Brak wykrycia różnicy może wynikać właśnie z usunięcia możliwości jej wykrycia.

## 5. Zmiana dostępności danych: wykonany test HDFS

E-LOG-04 znajduje się w publicznym pliku evidence/hdfs-scores.json, commit 1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a [4]. Raport obejmuje 14 312 jednostek. Dla bazowej decyzji zapisano 25 fałszywych alarmów i 59 przeoczeń. W kontrolowanym wariancie usuwającym co piąty rekord wartości wzrastają odpowiednio do 298 i 71.

Różnice 273 dodatkowych fałszywych alarmów oraz 12 dodatkowych przeoczeń są przeliczeniem tych opublikowanych liczb. Wniosek dotyczy konkretnego testu utraty danych. Nie opisuje częstości takiej utraty w produkcji ani odporności na każdą możliwą awarię transportu.

To przykład dryfu obserwacji, który nie wymaga zmiany samego procesu źródłowego. Obserwator otrzymuje inne świadectwa i może inaczej ocenić ten sam rodzaj przypadku. Dlatego kontrola zdrowia instrumentacji powinna towarzyszyć kontroli jakości diagnoz. Sygnały braków, opóźnień i zmiany kompletności pomagają rozdzielić hipotezy o procesie i o kanale pomiarowym.

Praktyczny protokół powinien zawierać przypadki utraty różnych klas danych, a nie tylko równomierne usunięcie rekordów. Usunięcie świadka końcowego może mieć inne znaczenie niż utrata powtarzalnej informacji pomocniczej. Jest to propozycja rozszerzenia badania, nie wynik wykonany przez omawiany raport.

## 6. Przeniesienie domeny sprawdza mocniejszą tezę

E-SEM-05 opisuje publiczną ocenę transferu do danych Texas w repozytorium do-t-semantic-cyclometer, commit 98762b6fcec335c9ca3340ed5956e42c76e6fe48 [5]. Główna ocena obejmuje 40 konfiguracji fizycznych. Dokładna odpowiedź występuje w 9/40, fałszywy alarm dotyczący ciśnienia w 6/16 odpowiednich przypadków, a wykrycie w 9/24.

Raport pokazuje także 360 prezentacji pochodnych. Nie wolno zamienić tej liczby w 360 niezależnych konfiguracji fizycznych. Transformacje tego samego przypadku dostarczają informacji o określonej odporności, ale zachowują wspólne pochodzenie. Jednostka przenoszenia wniosków musi odpowiadać rzeczywistemu źródłu zmienności.

Negatywny wynik nie wskazuje samodzielnie jednej przyczyny. Mogły zmienić się zależności fizyczne, skale, dostępne sygnały, sposób zbudowania zadania lub zakres etykiet. Uczciwa rewalidacja najpierw potwierdza zgodność definicji, a następnie bada konkretne hipotezy. Nie poprawia wyniku przez ciche dostrojenie na całej próbie transferowej i ponowne nazwanie jej testem.

Przydatny jest tu podział na trzy decyzje: czy wcześniejsza metoda zachowuje ważność, czy można ją skalibrować dla nowego zakresu, oraz czy nowa wersja przechodzi niezależne sprawdzenie. Wynik negatywny pierwszej oceny pozostaje w historii, nawet jeśli późniejsza kalibracja okaże się skuteczna.

## 7. Procedura rewalidacji bez zacierania historii

Pierwszym krokiem jest zamrożenie identyfikacji starej i nowej konfiguracji. Zapisujemy źródła, parser, reguły wiązania, parametry, stan pamięci i kontrakt pytań. Następnie tworzymy mapę zmian oraz tez, których one dotyczą. Zmiana schematu czasu kieruje do kontroli terminów; zmiana tożsamości do kontroli przypisania obiektów.

Drugi krok to odtworzenie falsyfikatorów wcześniejszego kontraktu. Zachowujemy przypadki, na których poprzednie wersje popełniały błędy, i dodajemy nowe przypadki wynikające ze zmiany. Samo odtworzenie łatwej ścieżki poprawnej nie sprawdza, czy stary problem powrócił. Przywracamy również przypadki, w których poprawną odpowiedzią było nierozstrzygnięcie.

Trzeci krok oddziela dane użyte do korekty od danych oceny. Przesunięcie progu po obejrzeniu wyników jest etapem rozwojowym. Do tezy o skuteczności poprawionej wersji potrzebna jest odpowiednio odseparowana ocena. Rozdział 12 pokazuje, jak zaplanować ten podział przed rozpoczęciem kampanii.

Czwarty krok to decyzja o zakresie powrotu do użycia. Można dopuścić tylko podzbiór źródeł lub pytań, dla których istnieje aktualny dowód. Pozostałe pozostają na pełnej obserwacji albo w stanie nierozstrzygnięcia. Rewalidacja nie musi kończyć się jednym wynikiem dla całej architektury, jeżeli jej zależności pozwalają na węższy zakres.

## 8. Czego obserwator musi dowiedzieć się o sobie

Wczesnym sygnałem zmiany może być wzrost odsetka nieznanych typów, niepowiązanych obiektów, niepoprawnych manifestów, wstrzymanych prognoz lub żądań dodatkowego odczytu. Żaden z tych sygnałów sam nie dowodzi pogorszenia końcowej diagnozy. Stanowi powód do sprawdzenia konkretnej zależności oraz do ograniczenia stosowania niepewnego wzorca.

Opóźniona prawda referencyjna wymaga dwóch osi czasu: czasu decyzji i czasu jej późniejszej oceny. Wiedza uzyskana po zakończeniu sprawy służy audytowi, ale nie może zostać dopisana do wcześniejszego wejścia podczas obliczania jakości prognoz. Inaczej rewalidacja wykorzysta przyszłość, której obserwator w rzeczywistości nie miał.

Istotne jest monitorowanie pominięć uznanych za oczywiste. Jeżeli kontrolujemy wyłącznie przypadki trudne, nie sprawdzamy, czy pewność obserwatora pozostaje uzasadniona. Projekt audytu obejmuje więc wcześniej wybraną próbę także z łatwej trasy. Wynik z tej próby może obalić warunek pomijania i uruchomić rewalidację zależnego zakresu.

Powrót do dawnego wzorca także wymaga ostrożności. Podobny rozkład widocznych zdarzeń nie dowodzi powrotu tego samego znaczenia identyfikatorów i relacji. Można ponownie wykorzystać historyczną wiedzę jako hipotezę. Przywrócenie jej jako podstawy pomijania wymaga potwierdzenia aktualnych warunków.

## 9. Rejestr aktualności i porównanie obok siebie

Rejestr aktualności łączy każdą tezę z wersją jej przesłanek oraz ostatnią oceną. Może zawierać stany: aktualne w podanym zakresie, wymagające sprawdzenia, obalone i nierozstrzygnięte. Powód zmiany stanu powinien być konkretny, na przykład nowa semantyka pola albo brak oczekiwanego źródła. Ogólna data „ostatniego testu” nie informuje, czy test obejmował właśnie zmienioną zależność.

Wersję pamięci obserwatora traktujemy jak część badanego układu. Dwa uruchomienia tego samego kodu mogą korzystać z innych historii i przez to podejmować odmienne decyzje. Pakiet odtworzeniowy zapisuje stan początkowy lub sposób jego deterministycznego zbudowania. Bez tego nie da się ustalić, czy poprawa wynikała z nowej reguły, z dostrojenia, czy z wcześniejszego zobaczenia ocenianych przypadków.

Praktycznym etapem przed zmianą reguły jest porównanie obok siebie na tym samym, utrwalonym materiale. Stara i nowa konfiguracja działają z odrębnymi pamięciami. Zestawienie obejmuje różnice odpowiedzi, wskazanych obiektów, żądań dodatkowego pomiaru i terminów. Taki etap diagnostyczny pomaga zlokalizować zmianę, lecz sam nie zastępuje niezależnej próby sprawdzającej.

Jeżeli oba warianty zgadzają się na wszystkich dostępnych danych, nadal pytamy, czy próbka zawiera przypadki rozdzielające ich założenia. Brak różnicy na łatwych przebiegach nie sprawdza poprawki dotyczącej rzadkiego braku rodzica. Do rewalidacji potrzebny jest odpowiedni falsyfikator, nawet jeżeli jego pierwsza wersja pozostaje jawną konstrukcją laboratoryjną.

Po zatwierdzeniu zakresu nie nadpisujemy poprzedniej karty. Nowy wpis wskazuje, które tezy zastępuje, na jakich danych został oceniony i jakie ograniczenia pozostają. Dzięki temu późniejsza analiza nie przypisze dzisiejszej wiedzy wczorajszej decyzji. Dokumentacja staje się historią sprawdzonych warunków, a nie listą kolejnych deklaracji sukcesu.

## 10. Warunki rozstrzygnięcia i ćwiczenie

PASS oznacza, że po określonej zmianie ponownie sprawdzono właściwe tezy w zadeklarowanym zakresie, z zachowaniem pytań, jakości i terminów. FAIL oznacza wykazane naruszenie wymagania, takie jak utrata istotnej relacji lub przekroczenie ustalonego limitu błędów. INCONCLUSIVE oznacza brak aktualnej prawdy referencyjnej, niewystarczający zakres danych albo nierozdzielone źródła zmiany.

**Ćwiczenie konstrukcyjne.** Obserwator używa trzech elementów: mapowania identyfikatorów wejścia, reguły kompletności manifestu oraz prognozy czasu zakończenia. Nowa wersja zmienia wyłącznie znaczenie znacznika czasu: poprzednio oznaczał czas zdarzenia, teraz czas jego dostarczenia. Które dowody trzeba odświeżyć?

Najpierw kontrolujemy prognozę i wszystkie pytania o termin. Sprawdzamy także, czy reguła kompletności lub mapowanie korzystają z czasu do łączenia obiektów. Jeżeli tak, są pośrednio zależne i również wymagają sprawdzenia. Jeżeli opierają się na niezmienionych, jawnych identyfikatorach oraz relacjach, można uzasadnić zachowanie ich dotychczasowych dowodów. Sam opis „zmienił się tylko czas” nie wystarcza do wyznaczenia zakresu.

Druga część dotyczy E-AOC-06. Czy pięć trafnych prognoz na sześć wykonanych po zmianie oznacza pełne pokrycie dziesięciu zdarzeń? Nie. Cztery możliwości zakończyły się wstrzymaniem prognozy. Poprawna karta podaje osobno trafność warunkową, pokrycie i zachowanie zdarzenia zmieniającego wzorzec. Taki zapis umożliwia ocenę zarówno ostrożności, jak i kosztu powrotu do stabilnego działania.

## Bibliografia i przypięte źródła

1. **E-AOC-06.** DonkeyJJLove/ai-observability-cyclometer, commit **3126a7059e9420461f9697f35c01369f6e492d2b**, [validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json).
2. Źródło historycznego wykonania, commit **714aa163a635454c1a1762a7c441ea326d3b04dc**, [ai_observatory/perception.py](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/714aa163a635454c1a1762a7c441ea326d3b04dc/ai_observatory/perception.py).
3. [Run 49176246871, job 151278332487](https://github.com/DonkeyJJLove/ai-observability-cyclometer/actions/runs/49176246871/job/151278332487), head **714aa163a635454c1a1762a7c441ea326d3b04dc**, completed/success; [ci-verification.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/ci-verification.json).
4. **E-LOG-04.** DonkeyJJLove/do-t-log-observatory, commit **1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a**, [evidence/hdfs-scores.json](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-scores.json).
5. **E-SEM-05.** DonkeyJJLove/do-t-semantic-cyclometer, commit **98762b6fcec335c9ca3340ed5956e42c76e6fe48**, [evidence/texas/scores.json](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence/texas/scores.json).

