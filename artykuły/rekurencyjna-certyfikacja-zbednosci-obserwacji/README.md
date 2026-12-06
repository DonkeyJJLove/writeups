# Selektywna obserwacja w ewoluujących procesach: koszt rozstrzygnięcia i aktualność świadectwa

**Selective observation in evolving processes: decision cost and evidence currentness**

Sebastian Wieremiejczyk (DonkeyJJLove) · 6 grudnia 2026 r. · wersja 1.0

**Preprint badawczy — oryginalne wyniki eksperymentalne i wtórna analiza danych; bez zewnętrznej recenzji.** Opracowanie i analiza wspomagane przez AI.

## Streszczenie

Przedmiotem pracy jest selektywny dobór obserwacji w procesach, w których osiągnięcie poprawnego skutku wymaga nie tylko uzyskania informacji, lecz także sprawdzenia aktualności relacji stanowiących podstawę decyzji. Przedstawiono wyniki badań laboratoryjnych na dwóch odmiennych klasach procesów: weryfikacji pochodzenia dyspozycji w Meta-SBOM oraz ocenie gotowości dalszych etapów obliczeń GNFS. W badaniu MIR-23 selektywne pozyskiwanie świadectwa pochodzenia zmniejszyło liczbę odczytów ze 128 do 8 w każdej z dwóch rodzin po 384 sprawy (93,75%), zachowując decyzje i stany końcowe względem kontroli wykonującej odczyt z góry. W rodzinie dodatkowej uzyskano 6 odczytów zamiast 72 w 144 sprawach (91,67%). W dwóch sparowanych seriach GNFS, obejmujących 24 różne własne moduły 200- i 220-bitowe, wszystkie 72 wykonania osiągnęły zweryfikowany wynik i zgodność protokołu. Planista rekurencyjny wykonał 91 checkpointów wobec 125 dla kontroli minimalnego kroku, czyli o 27,2% mniej. Na poziomie modułów w 20 z 24 par liczba checkpointów spadła, a w pozostałych czterech pozostała niezmieniona. Geometryczna średnia oszczędności czasu wyniosła 0,720%; retrospektywny stratyfikowany przedział bootstrapowy 95% obejmował −0,043% do 1,442%. Wkładem pracy jest udokumentowanie różnicy między kosztem pozyskiwania informacji i kosztem całego procesu oraz empiryczne wskazanie znaczenia selekcji momentu obserwacji w dwóch klasach zadań. Przedstawiono również granicę tej optymalizacji: bez aktualnego świadectwa źródłowego poprawne rozstrzygnięcie może stać się niemożliwe. Dane jednostkowe porównań GNFS, skrypt analizy i manifest źródeł są dostępne wraz z artykułem.

**Słowa kluczowe:** selektywna obserwacja, relewancja, rozróżnialność, niezmienniki relacyjne, bezpieczeństwo procesowe, Meta-SBOM, cyklometr semantyczny, koszt weryfikacji.

## Abstract

This paper reports paired experimental results on selective observation in provenance-aware transaction enforcement and laboratory GNFS checkpoint scheduling. In two MIR-23 families of 384 cases each, provenance-read counts decreased from 128 to 8 (93.75%) while decisions and resulting states were preserved relative to an eager-read control. An additional 144-case family required 6 rather than 72 reads (91.67%). Two GNFS studies comprised 24 distinct synthetic 200- and 220-bit moduli and 72 validated executions. The recursive policy used 91 rather than 125 checkpoints compared with the minimum-step control (27.2% fewer); checkpoint counts decreased in 20 of 24 paired cases and remained equal in four. The geometric mean time saving was 0.720% (retrospective stratified 95% bootstrap interval: −0.043% to 1.442%). The contribution is an empirical characterization of the difference between observation-count reduction and total-process cost, together with the role of evidence currentness in selective verification. The results are specific to the tested protocols. A derived dataset and analysis code are provided.

## 1. Przedmiot i wkład pracy

Złożone procesy zawierają operacje, których wykonanie zależy od informacji uzyskanej na wcześniejszym etapie. W systemie transakcyjnym może być nią pierwotna tożsamość odbiorcy, w procesie obliczeniowym — gotowość zgromadzonego materiału do kolejnej fazy. Pozyskiwanie informacji ma koszt, a jej przydatność zmienia się wraz z kontekstem procesu. Stałe wykonywanie wszystkich możliwych odczytów może zwiększać koszt bez zmiany rozstrzygnięcia; nadmierna redukcja może natomiast usunąć informację konieczną do rozpoznania właściwego stanu.

Pytanie badawcze dotyczy możliwości ograniczenia kontroli bez utraty mierzonej poprawności oraz sposobu oceny uzyskanej oszczędności. Badamy oddzielnie liczbę obserwacji, całkowity koszt wykonania i zgodność skutku z warunkami zadania. Są to trzy różne wielkości. Szczególne znaczenie ma przypadek, w którym dane lokalne są wystarczające dla większości spraw, a wyłącznie określona klasa historii wymaga dodatkowego świadectwa.

Oryginalny materiał empiryczny pracy obejmuje sparowane porównania regulatorów Meta-SBOM/MIR-23, wyniki dwóch pełnych serii GNFS v4 oraz nową łączną analizę tych serii na poziomie indywidualnych modułów. W odróżnieniu od porównania wyłącznie czasów całkowitych analiza identyfikuje mierzalne zmiany w rzeczywistym harmonogramie kontroli i rozdziela je od liczby wykonanych partii pracy. Zestawienie tych dwóch domen pozwala sformułować i testować wspólne kryterium relewancji obserwacji.

## 2. Model rozstrzygalności

Niech $W$ oznacza zbiór dopuszczalnych historii procesu, $O:W\to Y$ dostępny ślad obserwacyjny, a $A:W\to D$ wymagane rozstrzygnięcie, gdzie $D$ jest skończonym zbiorem decyzji. Dwie historie należą do tej samej klasy obserwacyjnej, gdy generują identyczny ślad: $w_1\sim_O w_2\iff O(w_1)=O(w_2)$. Rozstrzygnięcie jest funkcją dostępnej obserwacji wtedy i tylko wtedy, gdy $A$ pozostaje stałe na każdej klasie tej relacji. W szczególności nie istnieje poprawny deterministyczny dekoder wszystkich historii, jeśli $O(w_1)=O(w_2)$, ale $A(w_1)\ne A(w_2)$.

Dowód wynika z definicji funkcji. Jeżeli rozstrzygnięcie ma postać $A=f\circ O$, to identyczne wartości $O$ muszą prowadzić do identycznych wartości $A$. Jeżeli $A$ jest stałe na każdej klasie obserwacyjnej, można zdefiniować $f(y)$ jako wspólną decyzję wszystkich historii generujących $y$. Jest to podstawowa własność faktoryzacji przez klasy równoważności, użyta tutaj jako aparat formalny, nie jako nowe twierdzenie matematyczne.

Przy częściowym śladzie $h$ oznaczmy przez $B(h)$ zbiór zgodnych z nim historii. Bezpieczna decyzja dopuszczająca wymaga, aby wszystkie historie w $B(h)$ spełniały właściwy warunek dopuszczalności. Jeśli zbiór zawiera jednocześnie historie dozwolone i niedozwolone, system musi pozyskać rozróżniające świadectwo lub pozostawić rozstrzygnięcie nieustalone. Takie podejście odpowiada trójwartościowej semantyce monitorowania częściowych śladów [1].

Rozważmy teraz dwa zestawy pomiarów, pełny $O_F$ oraz zredukowany $O_R$. Redukcja jest bezstratna względem decyzji dostępnych obserwatorowi pełnemu, gdy dla każdej pary historii o różnych wymaganych decyzjach zachodzi implikacja $O_F(w_1)\ne O_F(w_2)\Rightarrow O_R(w_1)\ne O_R(w_2)$. Nie wymaga to pełnej rekonstrukcji stanu. Wymaga zachowania rozróżnień istotnych dla określonej decyzji.

W procesie wieloetapowym wartość bieżącego odczytu może ujawnić się dopiero po przyszłej obserwacji. Niech $B$ będzie klasą zgodnych hipotez, a $B_{a,y}$ klasą po wykonaniu działania obserwacyjnego $a$ i uzyskaniu odpowiedzi $y$. Dla ustalonego horyzontu $H$ definiujemy $Q_H(B)$ jako terminalny warunek zachowania rozróżnialności, a w wcześniejszych chwilach $Q_t(B)\iff\exists a\;\forall y:B_{a,y}\ne\varnothing\Rightarrow Q_{t+1}(B_{a,y})$. Indukcja wsteczna daje istnienie polityki zachowującej zadany warunek końcowy w skończonym, poprawnie opisanym modelu. Jest to konstrukcja planowania na zbiorach informacji. Jej znaczenie eksperymentalne polega na tym, że nie utożsamia wartości pomiaru z jego bezpośrednim wpływem na aktualny werdykt.

Certyfikat zbędności obserwacji musi wskazywać zakres modelu, do którego się odnosi. Jeżeli model dopuszczalnych historii zmienia się, dotychczasowe klasy obserwacyjne mogą przestać odzwierciedlać rzeczywiste zależności. Wprowadzamy więc rozróżnienie między relewancją decyzyjną (zdolnością zmiany rozstrzygnięcia w zadanym modelu) a relewancją falsyfikacyjną (zdolnością ujawnienia naruszenia założeń tego modelu). To rozróżnienie organizuje przedstawione dalej eksperymenty.

## 3. Materiał i metody

### 3.1. MIR-23: selektywna kontrola pochodzenia i skutku

Badanie MIR-23/1.1 z 4 grudnia 2026 r. wykorzystuje syntetyczne dyspozycje i deterministyczne mechanizmy przelewu oraz rezerwacji. Właściwość bezpieczeństwa obejmuje zgodność rzeczywistego odbiorcy z odbiorcą określonym w pierwotnej dyspozycji, jeśli taki warunek zawarto w mandacie. Obserwacja samej końcowej kwoty i trasy wykonania nie rozstrzyga tej własności dla wszystkich historii. Dwie historie mogą prowadzić do identycznych sald i wymagać odmiennych decyzji ze względu na pochodzenie relacji.

W badaniu porównano m.in. strategię selektywnego pozyskiwania świadectwa, strategię pozyskującą je z góry i prosty regulator DIRECT, któremu udostępniono te same obserwacje. Każdy z dziewięciu wariantów wykorzystywał wspólną końcową bramkę zasobową. Jednostkami badania były zaprogramowane sprawy w dwóch podstawowych rodzinach po 384 przypadki oraz dodatkowa rodzina 144 przypadków z inną permutacją portów i zmianą po wstępnej ocenie. Mierzono liczbę prób odczytu pochodzenia, liczbę zapisów, odmów, wstrzymań i zgodność stanu końcowego. Wyniki modelu, implementacji i prób współbieżności dokumentowano oddzielnie.

Materiały MIR-23 zawierają pakiet danych i kodu z manifestem, audytorem oraz przypisaniem twierdzeń do dowodów. Referencyjna implementacja księgi i trzy zakresy integracji są związane z konkretnymi rewizjami repozytoriów [6]. W niniejszej pracy wykorzystano wyniki tego udokumentowanego badania; nie uruchamiano ponownie całej kampanii MIR-23.

### 3.2. GNFS: pomiar kosztu harmonogramu kontroli

W drugiej części wykorzystano dwa zakończone doświadczenia własnego stanowiska Mirror Lab Studio 0.4.0 na MOON, w środowisku Ubuntu/WSL. Przedmiotem porównania był harmonogram sprawdzeń gotowości dalszych etapów, a nie skuteczność przełamywania zabezpieczeń zewnętrznych. Każda seria obejmowała sześć modułów nominalnie 200-bitowych i sześć 220-bitowych oraz po jednym wykonaniu każdej z trzech polityk na każdym module. W dwóch seriach wykorzystano różne ziarna generatora; wtórna kontrola potwierdziła 24 różne wartości modułów. Trzy polityki to reguła reżimów (regime_fixed), kontrola stałego minimalnego kroku (min_step) i planista rekurencyjny (recursive_v2). Główne porównanie określone w protokole v4 zestawiało planistę z minimalnym krokiem. Dwa pozostałe porównania stanowią odniesienia dodatkowe.

Stała kontrola i planista różnią się sposobem wyboru wcześniejszego sprawdzenia; reguła reżimów jest odniesieniem bez tej samej selekcji prognostycznej. W pomiarze uwzględniono rzeczywiste wywołania LAS, checkpointy zakończone gotowością lub potrzebą dalszej pracy, koszt planisty i zapisu telemetrii. Całkowity koszt solvera obejmuje wspólne przygotowanie oraz czas kontrolera, bez ponownego sumowania jego zagnieżdżonych timerów. Nie obejmuje kosztu zewnętrznego ewaluatora i kokpitu. Wykonania były sekwencyjne, ograniczone do czterech logicznych CPU, z zamrożonymi wejściami i zrównoważoną kolejnością polityk w grupach rozmiaru. Limit każdej serii wynosił 1024 próby LAS i 12 modułów, z miękkim budżetem 1200 sekund.

Seria pierwsza, identyfikator job-0fb75b7b161aad8f, rozpoczęła się 6 grudnia o 00:30:18 i zakończyła o 00:45:56 czasu Europe/Warsaw. Seria druga, job-c344f84b1ff8d704, rozpoczęła się o 01:09:17 i zakończyła o 01:25:12. Obie osiągnęły pełny plan, bez wcześniejszego zatrzymania. Audyt zapisany przez ewaluator potwierdził poprawność wyników i protokołu, w tym zgodność wyniku z oczekiwanym modułem oraz warunkami wykonania. Zachowano potwierdzenia integralności 57 zamrożonych źródeł w każdej serii. Jednostką statystyczną jest moduł, nie checkpoint, nie zdarzenie telemetrii i nie pojedyncze wywołanie LAS.

### 3.3. Analiza statystyczna i pochodzenie danych

Odczytano oba źródłowe podsumowania po zakończeniu zadań. Sprawdzono statusy planu, wyniku i audytu oraz komplet 36 ważnych porównań sparowanych w każdej serii. Z danych wyprowadzono 72 rekordy porównań, po trzy na moduł. Każdy rekord zawiera identyfikator serii, etykietę przypadku, rozmiar, obie polityki, zmierzone czasy, liczniki pracy, wskaźnik zmiany harmonogramu i zgodności skrótu macierzy. Weryfikacja spójności powtarzanych pomiarów w trzech porównaniach identyfikuje dokładnie 72 wykonania. Manifest zachowuje SHA-256 źródłowych podsumowań, konfiguracji, tabel porównań i manifestów zamrożenia.

Dla pary na module $i$ oznaczamy koszty przez $C_i$ i $R_i$. Geometryczna miara oszczędności wynosi $S=1-\exp(\frac1n\sum_{i=1}^{n}\log(C_i/R_i))$. Dodatnia wartość $S$ oznacza mniejszy koszt kandydata. Przedział opisowy wyznaczono metodą bootstrapu percentylowego, przy 100 000 powtórzeń i ziarnie 20261206. Losowanie z powtórzeniami odbywało się wewnątrz czterech warstw: seria × nominalny rozmiar modułu, po sześć modułów w każdej. Obliczono także dwustronny dokładny test znaków jako pomocniczy opis częstości wygranych w parach. Test ten dotyczy znaków różnic, nie średniej geometrycznej; jego interpretacja wymaga założenia wymienialności znaków pod hipotezą zerową.

Połączona analiza jest retrospektywna. Obie serie miały z góry status eksploracyjny, a porównania dodatkowe nie stanowią osobnych prób potwierdzających. Dane i deterministyczny skrypt wtórnej analizy są udostępnione razem z artykułem [7–10]. Surowe korpusy solvera, szczegółowe logi i konfiguracje wejść pozostają w źródłowym archiwum stanowiska; publikowany eksport umożliwia odtworzenie podanych statystyk, nie całej kampanii solvera.

## 4. Wyniki

### 4.1. Selektywna kontrola pochodzenia zachowuje badane decyzje przy mniejszej liczbie odczytów

W rodzinie 384 przelewów każda z dwóch reguł selektywnych doprowadziła do 28 zapisów, 352 odmów i czterech wstrzymań. Liczba prób odczytu pierwotnego pochodzenia wyniosła 8, podczas gdy wariant wykonujący ten odczyt z góry potrzebował 128. Redukcja wynosiła 120/128 = 93,75%. W rodzinie 384 rezerwacji uzyskano identyczne liczniki decyzji oraz identyczną redukcję odczytów. W dodatkowej rodzinie 144 spraw, zawierającej inną permutację portów i zmianę po wstępnej ocenie, uzyskano dwa zapisy, 140 odmów i dwa wstrzymania, przy sześciu odczytach zamiast 72 (redukcja 91,67%). [6]

W dwóch podstawowych rodzinach dwie z czterech wstrzymanych spraw były faktycznie poprawne. Wstrzymanie odzwierciedla więc koszt braku rozróżniającego świadectwa: ochrona nie rozstrzyga pozytywnie każdego poprawnego zadania, gdy dostępne dane nie odróżniają go od niedopuszczalnego. Para historii transfer-256 i transfer-272 generowała ten sam dostępny alias, trasę i kwotę na rachunku B, mimo różnego pierwotnego adresata. Obie sprawy zostały wstrzymane. W parze transfer-224 i transfer-240, w której dostarczono świadectwo, nastąpiło odpowiednio jedno księgowanie i odmowa. Jest to empiryczny przykład granicy rozróżnialności sformułowanej w sekcji 2. [6]

Porównanie z DIRECT stanowi kontrolę atrybucji. Selektywna współpraca dwóch modeli oraz prosta selektywna reguła korzystająca z tych samych danych uzyskały identyczne rozstrzygnięcia i stany. Za redukcję odczytów odpowiada zatem w tym doświadczeniu właściwe rozpoznanie brakującej przesłanki, a nie sama liczba współpracujących modeli. Dodatkowy wkład dwóch reprezentacji ma charakter diagnostyczny: zapisane ślady rozróżniają zmianę pierwotnego adresata od zmiany rzeczywistej opłaty. [6]

W referencyjnej księdze M7 uzyskano 48 poprawnych rozstrzygnięć w 48 przelewach reprezentowalnego kontraktu. Po dodaniu wspólnej bramki końcowej zgodność decyzji i stanów z DIRECT wyniosła 384/384. W 300 zaprogramowanych harmonogramach nie powstał więcej niż jeden wpis; w 36 odrębnych próbach wyścigu powstał dokładnie jeden skutek. Wyniki te wiążą obserwację z lokalnym egzekwowaniem kontraktu przy zasobie, a nie tylko z późniejszą klasyfikacją zapisów. [6]

### 4.2. Powtarzalna redukcja checkpointów w rzeczywistych obliczeniach laboratoryjnych

Obie serie v4 objęły 24 moduły i 72 wykonania. Wszystkie 72 wyniki uzyskały status zweryfikowanego sukcesu, a wszystkie 72 protokoły status poprawnego. W pierwszej serii wykonano 702 próby LAS, w drugiej 682, łącznie 1384. Nie zgłoszono niepowodzenia strażnika audytu. Przy takim samym celu obliczeniowym zaobserwowano różnicę rzeczywistego harmonogramu między planistą a minimalnym krokiem w 11 z 12 przypadków w każdej serii, łącznie 22/24. [7–9]

W pierwszej serii minimalny krok wykonał 64 checkpointy, a planista 44; w drugiej odpowiednio 61 i 47. Redukcja wyniosła 31,25% oraz 22,95%. Po agregacji licznik zmalał ze 125 do 91, czyli o 27,2%. Nowa analiza danych jednostkowych potwierdza, że liczba checkpointów spadła w 20 z 24 par, w czterech pozostała równa i w żadnej nie wzrosła. Dla liczby partii LAS sytuacja była odmienna: 20 par miało równe liczniki, w czterech planista wykonał o jedną partię więcej. Łącznie minimalny krok wykonał 454 partie, planista 458. [7, 8]

Oznacza to, że uzyskana redukcja dotyczyła sprawdzeń, nie prostego ograniczenia liczby wykonywanych partii przesiewania. Prosta reguła reżimów wykonała 91 checkpointów i 472 partie LAS. Planista zmienił jej harmonogram w dziewięciu z 24 przypadków, nie zmieniając łącznej liczby checkpointów. Wynik rozdziela trzy mechanizmy: częstotliwość kontroli, rzeczywiste położenie kontroli w procesie i całkowitą ilość wykonanej pracy. Zmiana jednego z tych liczników nie implikuje tożsamości pozostałych. [7, 8]

### 4.3. Selektywność i koszt całkowity

W obu seriach minimalny krok uruchomił 65 dodatkowych prób wcześniejszego sprawdzenia gotowości. Dwadzieścia cztery zakończyły się gotowością, a 41 wymagało dalszej pracy (63,08%). Planista utworzył 31 kandydatur, z których dziewięć zaakceptował; wszystkie dziewięć uzyskało zapisane potwierdzenie gotowości, a 22 odrzucono. W czterech z dziewięciu przyjętych propozycji ograniczenie minimalnego progu zmieniło surową wartość prognozy. W obu seriach zapisano zero kontrprzykładów dla przyjętych prognoz i zero zmian skali po niepowodzeniu. Wartości 9/9 i 24/65 odnoszą się do innych selekcji stanów, dlatego nie są bezpośrednim porównaniem trafności klasyfikatorów na identycznych wejściach. [9]

Dane ujawniają obserwowany efekt selekcji: kontrola minimalnego kroku częściej uruchamiała wcześniejsze sprawdzenia, podczas gdy selektywny planista wykonywał ich mniej. Jednocześnie zaakceptowane prognozy stanowią niewielką, warunkowo wybraną podpróbę. Nie ma podstaw do szacowania z niej pełnej czułości mechanizmu, wartości każdego odrzuconego pomiaru ani skuteczności rekurencyjnego uczenia się na niepowodzeniach. [9]

W głównym porównaniu geometryczna oszczędność kosztu całkowitego wyniosła 1,003% w pierwszej i 0,436% w drugiej serii. Łącznie wyniosła 0,720%, przy opisowym przedziale bootstrapowym 95% od −0,043% do 1,442%. Planista był szybszy w 17 z 24 par, wolniejszy w siedmiu, bez remisów; dwustronny test znaków dał p = 0,0639. Wartości te opisują dodatni kierunek średniego efektu, bez rozstrzygnięcia przewagi czasowej w głównym porównaniu. [8]

Suma zmierzonych kosztów solvera dla 24 wykonań każdej polityki wyniosła 685,923 s dla reguły reżimów, 677,019 s dla minimalnego kroku i 672,417 s dla planisty. Różnica sum między dwiema ostatnimi politykami to 4,603 s, czyli 0,680% kosztu minimalnego kroku. Suma kosztów daje większą wagę dłuższym wykonaniom; geometryczna średnia ilorazów traktuje moduły symetrycznie, dlatego uzyskane procenty się różnią. [8]

W porównaniach dodatkowych średnia geometryczna oszczędności minimalnego kroku względem reguły reżimów wyniosła 1,311% (przedział opisowy 95%: 0,214–2,478%), a planisty względem reguły reżimów 2,022% (0,706–3,368%). Są to oszacowania retrospektywne, nie wyniki prerejestrowanego testu potwierdzającego; brak korekty wielokrotnych porównań i wspólne stanowisko ograniczają ich interpretację. [8]

Wszystkie porównania planisty z minimalnym krokiem wykazały różne skróty końcowych macierzy. Części zmienności całkowitego czasu nie można więc utożsamić wyłącznie z kosztem pominiętych checkpointów. Ważny rezultat pozostaje jednak bezpośrednio mierzalny: redukcja liczby sprawdzeń o 27,2% nie przełożyła się proporcjonalnie na koszt całego procesu. [7, 8]

### 4.4. Granica obserwacyjnej redundancji: zgodność nie zastępuje aktualnego świadectwa

W niezależnym od GNFS doświadczeniu MIR-CYC przeliczono sześć scenariuszy dla wszystkich 216 trójek permutacji. Wszystkie 1296 cykli się zamknęły, lecz głosowanie wydało 864 błędne zgody, a bramka 216. Wszystkie błędne zgody bramki należały do scenariusza fałszywej kotwicy deklarującej bieżącą epokę. [5] To dokładna enumeracja skończonej konstrukcji, w której zgodność cyklu jest wspólna dla historii wymagających różnych decyzji.

MIR-23 dostarcza odrębnego, transakcyjnego odpowiednika tego problemu: gdy świadectwo pierwotnego adresata jest niedostępne, identyczny ślad lokalny nie rozstrzyga własności wymaganej przez mandat. Wynik staje się rozstrzygalny dopiero po dołączeniu właściwego świadectwa, a brak świadectwa prowadzi do wstrzymania. [6] Obydwa doświadczenia identyfikują odmienny wymiar kosztu obserwacji od badanego w GNFS. Chodzi o warunek możliwości poprawnego rozstrzygnięcia, a nie wyłącznie o szybkość dojścia do wyniku.

## 5. Dyskusja: znaczenie uzyskanych rezultatów

Wyniki wskazują trzy empirycznie rozdzielone właściwości selektywnej obserwacji. Po pierwsze, w MIR-23 można było ograniczyć odczyty pochodzenia o ponad 90% w trzech zdefiniowanych rodzinach przy zachowaniu obserwowanych decyzji i skutków. Po drugie, powtórzenie na nowych wejściach GNFS pokazało systematyczną redukcję checkpointów względem minimalnego kroku, bez utraty zweryfikowanych rezultatów w badanych 24 przypadkach. Po trzecie, pomiar całkowitego czasu pokazał, że redukcja liczby odczytów nie jest równoważna redukcji całego kosztu. To rozróżnienie powinno stać się częścią metodologii pomiaru efektywności systemów monitorujących.

W odniesieniu do Meta-SBOM konsekwencją jest uwzględnienie zależności między świadectwem, mandatem, obiektem, wersją i punktem materializacji skutku. Jeżeli nowy odczyt nie zmienia klasy dopuszczalności w aktualnym modelu, może zostać pominięty pod określonym warunkiem. Jeżeli jednak odczyt dostarcza jedynego rozróżnienia dwóch historii o przeciwnych rozstrzygnięciach, jego usunięcie nie jest dopuszczalne bez zastąpienia go równoważnym świadectwem. Wartość falsyfikacyjna obserwacji wymaga osobnego badania w rodzinach, w których zmienia się pochodzenie lub aktualność świadectw.

W literaturze istnieją bliskie formalne odpowiedniki tego problemu. Diagnosability opisuje możliwość odróżnienia zachowań związanych z awarią od zachowań nominalnych na podstawie obserwacji [2]. Adaptacyjna submodularność dostarcza warunkowych gwarancji dla strategii zachłannych [3]; gwarancji tych nie przenosi się automatycznie na zadania, w których wczesny sygnał umożliwia dopiero późniejszy wybór obserwacji. Complete mediation oraz aktualność wyniku kontroli autoryzacji są podstawowymi zasadami ochrony zasobów [4]. Wkład niniejszej pracy dotyczy danych i porównania konkretnych mechanizmów na wspólnym problemie obserwacyjnym, nie ustanowienia pierwszeństwa tych zasad.

Najważniejszą nową wielkością raportowaną w tej pracy jest rozkład redukcji checkpointów na poziomie modułów, uzyskany z obu niezależnie wygenerowanych serii, wraz z jego relacją do liczników wykonanej pracy i kosztu całkowitego. Współwystępowanie powtarzalnej redukcji sprawdzeń oraz małego, nierozstrzygniętego efektu kosztowego jest istotnym wynikiem pomiarowym: sama redukcja zdarzeń monitorowania nie stanowi wystarczającego wskaźnika poprawy ekonomicznej. W MIR-23 podobna ostrożność ma praktyczny wymiar, ponieważ redukcja liczby zdalnych odczytów nie obejmuje kosztu utrzymywania wiarygodnego źródła pochodzenia.

## 6. Zakres ważności i odtwarzalność

Badanie GNFS ma małą liczbę jednostek statystycznych i jedno środowisko wykonawcze. Nie ma replikacji przez niezależny zespół ani potwierdzenia przewagi nad natywnym planowaniem CADO. Porównania nie uzasadniają wniosków o asymptotycznej złożoności faktoryzacji, bezpieczeństwie dużych kluczy RSA czy kryptografii postkwantowej. Ponadto zgodność wszystkich wyników odnosi się do 24 badanych modułów, a nie do dowolnej populacji. W MIR-23 i MIR-CYC rodziny są skonstruowane, a poprawność zależy od jawnie przyjętego modelu, wiarygodności świadectw i zakresu pośrednictwa właściciela zasobu. Wyniki MIR-23 są udokumentowane w istniejącym publicznym pakiecie; artykuł nie zawiera nowej replikacji jego kampanii.

Dane źródłowe GNFS odczytano bezpośrednio z zakończonych zadań na stanowisku badawczym. Wtórna analiza jest wykonywalna z eksportu 72 sparowanych rekordów: wystarczy Python 3.10+ i standardowa biblioteka, bez uruchamiania solvera. Polecenie w katalogu artykułu: python3 analiza.py. Skrypt sprawdza komplet par, zgodność wielokrotnie przywoływanych pomiarów i równoliczność warstw, po czym odtwarza statystyki. Plik pochodzenie.json dokumentuje identyfikatory źródeł i ich skróty SHA-256. Opublikowane liczby są wynikiem odczytu raportów i ponownej analizy eksportu, a nie ponownego wykonania pełnej faktoryzacji. Nie opublikowano surowych korpusów solvera ani jego pełnego środowiska; odtwarzalność dotyczy analizy statystycznej.

## 7. Wnioski

Przeprowadzone doświadczenia wykazują, że selektywność obserwacji jest mierzalną właściwością procesu. W modelach transakcyjnych można zmniejszyć liczbę odczytów pochodzenia bez zmiany badanych decyzji, jeżeli dodatkowe świadectwo jest pozyskiwane dokładnie w sytuacjach, w których pozostaje relewantne. W rzeczywistym stanowisku obliczeniowym można zmienić harmonogram sprawdzeń i osiągnąć mniej checkpointów przy zachowaniu poprawności wyników na badanych wejściach. Korzyść czasowa nie jest jednak proporcjonalna do redukcji liczby sprawdzeń.

Wyniki uzasadniają traktowanie aktualności relacji, rozróżnialności historii i kosztu całej trajektorii jako odrębnych wielkości w projektowaniu monitorów wykonania. W szczególności redukcja obserwacji powinna zachować zdolność do rozpoznania stanów, w których wymagane rozstrzygnięcia są różne. Wprowadzenie tego warunku do praktyki Meta-SBOM pozwala związać dobór informacji z egzekwowaniem konkretnego kontraktu przy zasobie. Dalsza certyfikacja redukcji wymaga dodatkowego wykazania, że system rozpozna utratę ważności modelu, na podstawie którego pominął pomiar.

## Bibliografia i dane

[1] Bauer, A., Leucker, M., Schallhart, C. (2011). Runtime Verification for LTL and TLTL. ACM Transactions on Software Engineering and Methodology, 20(4), art. 14. https://doi.org/10.1145/2000799.2000800

[2] Sampath, M., Sengupta, R., Lafortune, S., Sinnamohideen, K., Teneketzis, D. (1995). Diagnosability of discrete-event systems. IEEE Transactions on Automatic Control, 40(9), 1555–1575. https://doi.org/10.1109/9.412626

[3] Golovin, D., Krause, A. (2011). Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization. Journal of Artificial Intelligence Research, 42, 427–486. https://doi.org/10.1613/jair.3278

[4] Saltzer, J. H., Schroeder, M. D. (1975). The Protection of Information in Computer Systems. Proceedings of the IEEE, 63(9), 1278–1308. https://web.mit.edu/saltzer/www/publications/protection/

[5] Wieremiejczyk, S. (2026). Teoria luster i cyklometr semantyczny. MIR-CYC, zapis wyników i scenariuszy. Wersja repozytorium: 9ccc020913e6ab0a2350499b3c2606a06bf84c1f. [Źródło](https://github.com/DonkeyJJLove/writeups/blob/9ccc020913e6ab0a2350499b3c2606a06bf84c1f/badania/meta-bom/stages/20261203/experiments/MIR-CYC/WRITEUP.md).

[6] Wieremiejczyk, S. (2026). MIR-23/1.1. Kiedy odbiorca operacji musi wrócić do źródła? Raport, kod, dane, audytor i zakresy integracji, 4 grudnia 2026. [Wersjonowane materiały badania](https://github.com/DonkeyJJLove/writeups/tree/9ccc020913e6ab0a2350499b3c2606a06bf84c1f/badania/meta-bom/walidacje/20261204-mir23).

[7] Mirror Lab Studio 0.4.0. GNFS v4, dwie zakończone serie laboratoryjne. [Wyprowadzony zbiór 72 porównań](gnfs_v4_pairs.csv), 6 grudnia 2026.

[8] Wtórna analiza sparowanych kosztów. [Wyniki JSON](wyniki.json), [skrypt analizy](analiza.py).

[9] [Manifest pochodzenia danych](pochodzenie.json): identyfikatory zadań, skróty źródłowych podsumowań, zamrożonych konfiguracji, liczników i zakres audytu.

[10] [Dokumentacja programu badawczego Meta-BOM](../../badania/meta-bom/README.md).
