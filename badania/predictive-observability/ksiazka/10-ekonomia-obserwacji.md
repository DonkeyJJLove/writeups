# 10. Ekonomia obserwacji

Obserwacja ma wartość, kiedy pomaga odpowiedzieć na potrzebne pytanie w wymaganym czasie. Ma też koszt: powstania danych, ich przesłania, przechowania, przetworzenia i wykorzystania przez człowieka. Skrócenie jednego fragmentu tej drogi nie przesądza o wyniku całego procesu. Dlatego ekonomię obserwacji zaczynamy od granicy rachunku oraz warunków jakości, które rozwiązanie musi spełnić.

W tym rozdziale publiczne pomiary służą do pokazania różnych granic tego rachunku. Nie przeliczamy bajtów na pieniądze bez cennika i pomiaru rzeczywistego zużycia. Nie nazywamy poprawy wewnętrznej metryki oszczędnością operacyjną. Oddzielamy wyniki zapisane w raportach od wykonanych tutaj działań arytmetycznych oraz od projektowych przykładów.

## 1. Jednostka korzyści i granica kosztu

Najpierw definiujemy jednostkę pracy. Może nią być zakończony przepływ, poprawnie rozstrzygnięty alarm, zbadany artefakt lub odpowiedź dostarczona przed terminem. Sam rekord wejściowy często jest niewłaściwą jednostką: jeden proces generuje ich wiele, a najdroższa decyzja może zależeć od kilku nietypowych zdarzeń.

Następnie opisujemy, kiedy koszt zaczyna być liczony i kiedy pomiar się kończy. Pomiar serializowanego kontekstu obejmuje reprezentację przekazaną dalej. Nie obejmuje automatycznie kosztu wytworzenia i zweryfikowania pełnego strumienia. Licznik odczytów dostawcy benchmarku opisuje wykonane wywołania tego dostawcy. Nie jest sam przez się licznikiem fizycznych operacji dyskowych ani rachunkiem za produkcyjną infrastrukturę.

Przydatny jest wektor kosztów: bajty, czas procesora, czas do decyzji, pamięć, liczba odczytów, wywołania usług oraz praca operatora. Zachowujemy jednostki. Dodawanie milisekund do bajtów nie tworzy sensownego kosztu całkowitego. Można je później przeliczyć na wspólną funkcję celu, lecz współczynniki muszą pochodzić z jawnego modelu ekonomicznego.

Warunki jakości zapisujemy obok kosztów. Rozwiązanie musi zachować wymagane pytania, akceptowalny poziom błędów, pokrycie i termin. Oszczędność uzyskana przez nieudzielanie trudnych odpowiedzi ma inne znaczenie niż oszczędność przy zachowaniu tego samego zakresu pracy. Dlatego raportujemy zarówno koszt wszystkich przypadków, jak i koszt poprawnych rozstrzygnięć, wskazując wspólny mianownik.

## 2. Księga kosztów całego przebiegu

Projektowa księga kosztów powinna obejmować przygotowanie reprezentacji, uczenie lub kalibrację, odczyt bieżących danych, aktualizację pamięci, decyzję, kontrolę jej poprawności i obsługę wyjątków. Koszty jednorazowe oddzielamy od powtarzalnych. Zapisujemy także przechowanie materiału potrzebnego do późniejszego audytu.

Podział nie służy ukrywaniu składników poza głównym wykresem. Pozwala ustalić, przy jakiej liczbie zastosowań inwestycja może się zwrócić. Jeżeli przygotowanie modelu kosztuje C₀, a każde użycie oszczędza średnio s po doliczeniu aktualizacji i audytu, projektowy próg zwrotu wynosi C₀/s. Wzór ma sens tylko dla dodatniego s i okresu, w którym założenia pozostają ważne.

Dodatkowy koszt pojawia się po zmianie domeny lub schematu. Wtedy reprezentację trzeba odświeżyć, przeprowadzić rewalidację lub przejść na pełne odczyty. Amortyzacja przez dowolnie długi okres dawałaby fałszywą korzyść. Horyzont ekonomiczny nie może być dłuższy niż uzasadniony horyzont stosowania ocenianej konfiguracji.

W projekcie uwzględniamy osobno koszt braku danych. Odczyt zakończony błędem nadal zużył czas i może wymusić inny pomiar. Także nierozstrzygnięcie ma koszt obsługi. Nie wolno usuwać takich przypadków z zestawienia tylko dlatego, że system nie dostarczył końcowej odpowiedzi.

## 3. Zmierzona redukcja kontekstu i silniejsza baza

E-AOC-06 zawiera osiem warunków badania selektora kontekstu. W warunku stable pełny zapis zajmuje 38 969 bajtów, zapis predykcyjny 9471, a dokładna deduplikacja 8679 [1]. Są to opublikowane pomiary serializowanej reprezentacji. W czasie przygotowania książki odczytano raport, bez powtarzania eksperymentu.

Przeliczenie 1 − 9471/38 969 daje redukcję około 75,70% względem pełnego zapisu. To poprawna arytmetyka, lecz nie kompletny argument za wyborem predykcji. W tym samym przypadku predykcyjny wynik jest większy od deduplikacji o 792 bajty, czyli około 9,13% względem jej rozmiaru. Prosta baza zmienia ocenę korzyści.

Nie wynika z tego, że selektor jest zbędny w każdej domenie. Wynika konkretna kolejność badań: najpierw sprawdzamy proste rozwiązanie mające dostęp do równoważnej informacji, potem poszukujemy zakresu dodatkowej wartości bardziej złożonego mechanizmu. Potrzebne byłyby inne dane lub inny cel, aby uzasadnić koszt predykcji ponad deduplikację.

W warunkach zmiany wersji, śladu i odstępów czasu ten sam raport podaje brak pominięć oraz zachowanie pełnego rozmiaru. Wynik należy zachować w mianowniku kampanii. Wybranie tylko powtarzalnego strumienia zawyżyłoby obraz typowej oszczędności. Udział poszczególnych warunków w środowisku użytkowym pozostaje osobnym pytaniem badawczym.

Historyczny run 49176246871 i job 151278332487 mają status completed/success dla commita źródłowego 714aa163a635454c1a1762a7c441ea326d3b04dc [2]. Archiwum raportu znajduje się w późniejszym publicznym snapshocie 3126a7059e9420461f9697f35c01369f6e492d2b. Te identyfikatory pełnią różne role.

## 4. Trafniejsze prognozy bez oszczędności kosztu

E-AOC-04 opisuje rozwojowy prototyp pamięci metastruktury na dwóch strumieniach [3]. W pierwszym liczba poprawnych prognoz względem wszystkich możliwości rośnie z 16/31 do 30/31, a w drugim z 17/30 do 30/30. Są to deskryptywne wyniki zapisane przy punktach kontrolnych, obejmujące także możliwości, przy których obserwator wcześniej wstrzymywał prognozę.

Rozmiar danych pozostaje jednak taki sam w obu ramionach: odpowiednio 14 964 i 14 637 bajtów dla tych strumieni. Liczba pominiętych odczytów źródła wynosi zero. Poprawa przewidywania nie spowodowała w tym pomiarze redukcji bajtów ani odczytów. Wartość predykcji może ujawnić się w przyszłym zastosowaniu, lecz takie zastosowanie wymaga osobnego eksperymentu.

Przy punkcie kontrolnym 128 średni czas procesora zapisany dla bazy wynosi 14 017 492,5 ns, a dla kandydata 19 383 003,5 ns [4]. Przeliczenie ich różnicy względem bazy daje wzrost około 38,28%. Nie jest to prognoza kosztu każdej produkcji; to arytmetyczne porównanie tych konkretnych opublikowanych pomiarów.

Raport kwalifikuje główną przewagę kosztową jako INCONCLUSIVE. Dwa strumienie oraz brak redukcji podstawowej miary kosztu nie uzasadniają mocniejszego twierdzenia. Ten przykład uczy konstruować cel: przewidywalność jest potencjalnym środkiem, a oszczędność musi zostać wykazana w rzeczywistej ścieżce wykorzystania prognozy.

## 5. Oszczędność przy złej odpowiedzi

E-LOG-02 dostarcza innego kontrprzykładu. Dla BGL raport podaje 120 048 odczytów pełnej procedury, 45 568 odczytów dostawcy w wariancie decyzyjnym i 74 480 odczytów zaoszczędzonych [5]. Porównanie klas wskazuje zachowanie odpowiedzi pełnego wariantu w badanej próbie.

Jednocześnie końcowa klasyfikacja ma 2855 fałszywych alarmów i 374 przeoczenia przy 5002 jednostkach. Zrównoważony błąd, BER, wynosi około 0,75778, podczas gdy stała odpowiedź „normalne” osiąga w tym raporcie 0,5. Zachowanie pełnej odpowiedzi nie naprawia jej jakości względem etykiet.

Przeliczenie 74 480/120 048 daje około 62,04% ograniczenia odczytów dostawcy. Ten wynik można uczciwie raportować jako osiągnięcie mechanizmu wcześniejszego zakończenia. Nie wystarcza do rekomendacji systemu diagnostycznego, jeżeli jego odpowiedź nie spełnia wymagań zadania. Oddzielna ocena mechanizmu i całego zastosowania zapobiega takiemu przeskokowi.

Gdy błędna odpowiedź wymaga ręcznego dochodzenia lub opóźnia reakcję, nieuwzględniony koszt może przewyższyć oszczędność obliczeniową. W tym raporcie nie zmierzono uniwersalnej ceny pracy operatora ani skutków produkcyjnych. Należy więc wskazać brak tej wiedzy, zamiast przypisywać błędom dowolne kwoty i przedstawiać wynik jako zmierzony rachunek ekonomiczny.

## 6. Czas przepływu, pracy i oczekiwania

Czas jest szczególnie podatny na nieporozumienia. Czas procesora oznacza pracę obliczeniową. Czas zegarowy obejmuje także oczekiwanie. Termin dostępności sygnału może wynikać z długości obserwacji zjawiska, nawet gdy samo obliczenie trwa krótko. Każdy z tych pomiarów odpowiada na inne pytanie projektowe.

E-AOC-02 podaje 14 424 rzeczywiste wywołania replay, około 48,219 s sumarycznego czasu tych wywołań i około 64,130 s czasu głównej kampanii [6]. Nie należy przypisywać całego czasu kampanii samym wywołaniom. Nie można też z jednego ilorazu odtworzyć percentyla opóźnienia, zachowania przy przeciążeniu ani czasu reakcji produkcyjnego systemu.

W tej kampanii nie wywoływano modeli językowych. Jej czas nie jest pomiarem kosztu analizy przez LLM. Zakres stanowiska obejmuje własne przebiegi przez loopback HTTP, a nie opóźnienia dowolnej rozproszonej infrastruktury. Takie ograniczenie zakresu pozwala wykorzystać wynik jako pomiar inżynierski bez obietnicy, której eksperyment nie sprawdzał.

W przyszłym protokole mierzymy czas do pierwszej przydatnej odpowiedzi, czas do pełnego rozstrzygnięcia oraz odsetek odpowiedzi spóźnionych. Wariant może mieć lepszą średnią i gorsze rzadkie opóźnienia. Jeżeli termin jest wymaganiem bezwzględnym, średnia nie zastępuje odpowiedniej miary dotrzymania terminu.

## 7. Jak zaplanować uczciwy pojedynek kosztów

Porównywane ramiona powinny otrzymać te same dostępne obserwacje, ten sam zakres pytań i równoważne warunki startowe. Jeśli jedno ma gotowy indeks zbudowany wcześniej, jego budowę trzeba uwzględnić albo jawnie uzasadnić, że badamy już istniejącą usługę. Jeśli drugie przechowuje pamięć między przypadkami, ten stan musi należeć do protokołu.

Kolejność pomiarów może wpływać na wynik przez rozgrzanie pamięci, buforów lub procesu. W projekcie przewidujemy zamianę kolejności, powtórzenia i identyfikację środowiska. Nie oznacza to obowiązku wykonania ogromnej kampanii przed każdym prototypem. Oznacza, że mały pomiar nazywamy małym pomiarem, a nie kwalifikacją dowolnego obciążenia.

Koszt podajemy dla wszystkich tras decyzyjnych: szybkiej, pełnej, błędnej, nierozstrzygniętej i audytowej. W przeciwnym razie można uzyskać atrakcyjny wynik przez przeniesienie drogich przypadków do niewidocznej kategorii. Osobno pokazujemy liczbę przypadków należących do każdej trasy oraz powód jej wyboru.

Należy zachować wyniki bazowe także wtedy, gdy wypadają lepiej. E-AOC-06 pokazuje wartość deduplikacji, a E-LOG-02 wartość bardzo prostego punktu odniesienia dla jakości. Dobrze zaprojektowany eksperyment może uzasadnić pozostanie przy prostszym rozwiązaniu. Jest to użyteczny wynik prac, bo ogranicza dalsze koszty bez utraty wiedzy.

## 8. Współdzielona wiedza i koszt utrzymania

Metastruktura może służyć wielu pytaniom i wielu odbiorcom. Jej kosztu nie należy jednak przypisywać w całości każdemu zapytaniu, a następnie sumować tych samych wydatków wielokrotnie. Potrzebna jest jawna reguła alokacji: koszt wspólnej usługi, koszt dodatkowego odbiorcy i koszt pojedynczego rozstrzygnięcia. Każdy z tych przekrojów odpowiada na inną decyzję organizacyjną.

**Konstrukcja projektowa.** Ten sam indeks pochodzenia wspiera analizę kompletności oraz ustalenie zakresu ponownego przeliczenia. Jeżeli indeks istnieje niezależnie od pierwszego zastosowania, pomiar kosztu dodatkowego pytania może obejmować jedynie odczyt i interpretację. Jeżeli projekt dopiero uzasadnia budowę indeksu, musi uwzględnić jego całe utrzymanie. Oba rachunki mogą być poprawne, lecz nie wolno zamieniać ich miejscami w uzasadnieniu inwestycji.

Do utrzymania należy również wygaszanie nieaktualnych wzorców. Pamięć rosnąca bez ograniczeń może poprawiać trafność, jednocześnie zwiększając czas wyszukiwania, koszt kontroli wersji i trudność wyjaśniania odpowiedzi. Projekt porównuje więc także polityki retencji oraz koszt ponownego nauczenia zapomnianej rodziny. Ta część rachunku pozostaje hipotezą, dopóki nie zostanie zmierzona w konkretnym systemie.

Koszt audytu zależy od sposobu doboru przypadków. Kontrola wyłącznie podejrzanych rozstrzygnięć nie mówi wiele o błędach pewnych siebie pominięć. Losowa lub wcześniej zaplanowana próba obejmująca również takie pominięcia dostarcza innej informacji. Jej udział ustalamy przed oceną wyników i doliczamy do kosztu kandydata.

Gdy przybywa odbiorców, rośnie również znaczenie wspólnej interpretacji. Jeżeli każdy zespół inaczej rozumie identyfikator wersji albo powód nierozstrzygnięcia, krótsza reprezentacja może generować więcej pracy wyjaśniającej. Tego kosztu nie da się wiarygodnie odczytać z rozmiaru pliku. Można go badać czasem wykonania zdefiniowanych zadań przez operatorów, z zachowaniem tego samego zakresu i jakości odpowiedzi.

## 9. Warunki rozstrzygnięcia

PASS dla ekonomii oznacza wykazaną korzyść we wskazanym koszcie, przy spełnieniu wcześniej ustalonych warunków jakości, pokrycia i czasu. Raport powinien mówić, wobec jakiej bazy oraz w jakim zakresie danych i środowiska otrzymano wynik. Pozytywny wynik lokalny nie wymaga udawania ogólnej przewagi.

FAIL występuje, gdy wariant narusza wymaganą jakość, gubi istotne przypadki albo okazuje się droższy według głównego kryterium przy porównywalnym zadaniu. Możliwe jest jednoczesne PASS dla odwracalności reprezentacji i FAIL dla celu ekonomicznego. Statusy dotyczą tez, dlatego nie należy zastępować całej karty jednym zielonym znacznikiem.

INCONCLUSIVE stosujemy przy nieznanym koszcie istotnego etapu, niedostatecznie zróżnicowanej próbie lub nieporównywalnych warunkach. Nie oznacza ono automatycznie równoważności wariantów. Wyznacza brakujący pomiar: koszt audytu, udział zmian schematu, obciążenie w trudnych okresach lub częstość przejścia na pełną ścieżkę.

Praktyczna decyzja może polegać na ograniczeniu zakresu. Jeżeli przewaga występuje tylko w stabilnych strumieniach, można zaprojektować rozpoznanie takiego zakresu i osobno je zweryfikować. Koszt tego rozpoznania należy jednak dodać do rachunku. Nie jest darmowym warunkiem wstępnym.

## 10. Ćwiczenie z rozwiązaniem

**Konstrukcja dydaktyczna, bez pomiarów produkcyjnych.** Przygotowanie indeksu kosztuje 600 umownych jednostek. Pełne rozstrzygnięcie kosztuje 12 jednostek, a wariant z indeksem 8, łącznie z aktualizacją. Co dziesiąty przypadek wymaga dodatkowego audytu za 10 jednostek. Zakładamy jednakową jakość oraz identyczne pozostałe koszty. Po ilu przypadkach indeks zaczyna przynosić korzyść?

Średni dodatkowy koszt audytu wynosi jedną jednostkę na przypadek. Wariant indeksowy kosztuje więc średnio 9, a oszczędność wynosi 3. Przy 200 przypadkach skumulowana oszczędność pokrywa koszt przygotowania. Dodatnia korzyść zaczyna się po przekroczeniu tego progu, o ile nie pojawiają się inne koszty.

Jeżeli po 150 przypadkach obowiązkowa zmiana schematu unieważnia indeks, w tym skonstruowanym okresie zwrot nie nastąpi. Zysk powtarzalny wyniósłby 450 wobec kosztu przygotowania 600. Nie wolno doliczyć przyszłych przypadków z nowego schematu bez uwzględnienia przygotowania i rewalidacji kolejnej wersji.

Druga część korzysta z rzeczywistych liczb E-AOC-06. Czy wynik 9471 bajtów pozwala stwierdzić przewagę nad deduplikacją 8679 bajtów? Dla kryterium rozmiaru odpowiedź brzmi nie: jest większy o 792 bajty. Aby uzasadnić wybór mimo tego kosztu, trzeba wykazać dodatkową korzyść w innym zadeklarowanym wymiarze, a następnie ocenić jej cenę. Sam lepszy wynik wobec pełnego zapisu tego pytania nie rozstrzyga.

## Bibliografia i przypięte źródła

1. **E-AOC-06.** DonkeyJJLove/ai-observability-cyclometer, commit **3126a7059e9420461f9697f35c01369f6e492d2b**, [validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json).
2. [Run 49176246871, job 151278332487](https://github.com/DonkeyJJLove/ai-observability-cyclometer/actions/runs/49176246871/job/151278332487), head **714aa163a635454c1a1762a7c441ea326d3b04dc**, completed/success; [ci-verification.json w publicznym archiwum](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/ci-verification.json).
3. **E-AOC-04.** To samo repozytorium i commit archiwum, [validation/evidence/metastructure-20261214/development/progression-dev-3/metrics.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/metrics.json).
4. **E-AOC-04.** [learning-cost.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/learning-cost.json) oraz [summary.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/summary.json), ten sam commit.
5. **E-LOG-02.** DonkeyJJLove/do-t-log-observatory, commit **1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a**, [evidence/bgl-scores.json](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/bgl-scores.json).
6. **E-AOC-02.** DonkeyJJLove/ai-observability-cyclometer, commit **3126a7059e9420461f9697f35c01369f6e492d2b**, [validation/evidence/adaptive-lab/docker-49176246871/run/summary.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/summary.json).

