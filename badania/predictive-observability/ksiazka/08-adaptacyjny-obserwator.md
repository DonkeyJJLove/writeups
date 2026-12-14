# 08. Adaptacyjny obserwator

Adaptacyjny obserwator zmienia sposób pozyskiwania i przetwarzania informacji w odpowiedzi na to, czego już się dowiedział. Jego działanie oceniamy przez jakość rozstrzygnięcia i koszt całej drogi do odpowiedzi. Samo utrzymywanie historii, zwiększanie pewności prognozy lub uruchamianie kolejnych narzędzi nie wystarcza do wykazania korzyści.

Najważniejszym produktem obserwatora jest dobrze uzasadniony wybór: zakończyć analizę, pobrać określony dowód, rozszerzyć zakres, czy zwrócić nierozstrzygnięcie. Własność tę można realizować regułą deterministyczną, polityką uczoną albo współpracą z LLM. Wybór technologii następuje po ustaleniu dostępnych pomiarów, ich granic i kryterium odpowiedzi.

## 1. Stan wiedzy jako jawny obiekt

Stan obserwatora powinien zawierać więcej niż ostatnią etykietę. Potrzebuje zbioru dostępnych faktów, ich pochodzenia i czasu dostępności, aktualnych wiązań obiektów, nierozstrzygniętych hipotez oraz pozostałego budżetu. Dla każdej odpowiedzi musi być możliwe wskazanie prefiksu informacji, na którym ją wydano. Późniejszy odczyt może poprawić rekonstrukcję, lecz nie zmienia wcześniejszego stanu wiedzy.

Przydatny jest podział pamięci na trzy części. Pamięć strukturalna opisuje typowe role i zależności. Pamięć bieżąca wiąże role z konkretnymi obiektami, wersjami i próbami. Pamięć statystyczna opisuje częstości, koszty oraz dotychczasową skuteczność wyborów. Każda część ma inną regułę ważności. Zachowanie schematu procesu nie uprawnia do zachowania starego numeru wersji wejścia.

Nierozstrzygnięcie zapisujemy jako pytanie z zestawem brakujących faktów. „Nie wiadomo, czy wynik pochodzi z właściwego wejścia” jest użyteczne dopiero po wskazaniu, którego wyniku dotyczy i jaki odczyt może wyjaśnić jego pochodzenie. Gdy możliwe pomiary nie rozróżniają pozostałych hipotez, większa liczba podobnych obserwacji może jedynie powiększyć koszt.

Obserwator powinien też pamiętać próby nieudane: odczyt pusty, spóźniony lub pozbawiony właściwego zakresu. Usunięcie ich z historii prowadzi do zbyt optymistycznego szacowania wartości kolejnych działań. Jest to szczególnie ważne, gdy źródła mają niestabilne opóźnienie.

## 2. Katalog pomiarów i reguła wyboru

Każdy dostępny pomiar otrzymuje typ, źródło, zakres, wymagane parametry, koszt i przewidywany czas udostępnienia. Dozwolony odczyt może obejmować konkretną próbę wykonania, manifest agregacji albo następne okno sygnału. Jego nazwa nie powinna ukrywać szerokiego dostępu do całego środowiska. Zespół musi wiedzieć, jakie pytania dany pomiar potrafi rozstrzygać.

Najpierw pobieramy fakty obowiązkowe dla kontraktu. Ranking ekonomiczny nie usuwa wymagania identyfikacji obiektu, aktualności czy kompletności. Dopiero pozostałe działania można uszeregować według spodziewanej poprawy decyzji w dostępnym czasie. Istotna jest wartość dla zadania, a nie sama liczba nowych pól.

Trzeba oceniać również małe pakiety pomiarów. Numer wersji bez powiązania z właściwą próbą może być bezużyteczny; powiązanie bez wersji również nie rozstrzyga pochodzenia. Razem dostarczają potrzebny fakt. Badanie active feature acquisition Valanciusa, Lennona i Olivy opisuje ograniczenia zachłannego wyboru pojedynczych cech, gdy cechy są informacyjne łącznie [6]. Nie oznacza to, że opisany w nim algorytm został wdrożony w naszych repozytoriach.

Polityka zatrzymuje pozyskiwanie, gdy spełniono kontrakt, zabrakło budżetu lub żaden dostępny pomiar nie nadejdzie przed terminem. Ostatnie dwa powody wymagają jawnego nierozstrzygnięcia. Wybranie najtańszego pomiaru, który nie zdąży wpłynąć na odpowiedź, nie jest oszczędnym rozwiązaniem zadania.

Wdrożenie powinno zachować rozdział wyboru obserwacji i wykonania skutku. Uzyskanie odpowiedzi diagnostycznej nie tworzy uprawnienia do zmiany badanego systemu. Katalog opisany w tym rozdziale służy obronnej analizie oraz odczytom w określonym zakresie.

## 3. Wykonany przykład: warunkowe drugie okno

Przypadek E-SEM-04 pochodzi z publicznego DO-T Semantic Cyclometer. Analizujemy zapis wariantu C16C w commicie 98762b6fcec335c9ca3340ed5956e42c76e6fe48: plik cycle16/results_C/timing_and_audit.json [1]. Jest to materiał rozwojowego badania sygnałów stanowiska hydraulicznego, z zadeklarowanymi symulowanymi zmianami własności pomiaru. Nie przedstawiamy go jako prospektywnego pomiaru działania instalacji produkcyjnej.

W głównym zestawie raport obejmuje 419 przypadków. Polityka poprosiła o drugie okno w 283 przypadkach, a w 136 zakończyła obserwację po pierwszym. Pierwsze okno odpowiadało 12 sekundom sygnału; skorzystanie z drugiego oznaczało horyzont 24 sekund. Raportowana średnia wynosi 20,105011933174225 sekundy.

Możemy niezależnie odtworzyć tę średnią z liczników: (136 × 12 + 283 × 24) / 419. Jest to arytmetyka z zapisanych wyników. Nie jest nowym pomiarem czasu programu. Średnia opisuje dostępny zakres sygnału, nie uwzględnia automatycznie czasu transmisji, obliczeń, kolejki i reakcji operatora.

Wśród spraw bez wprowadzonej zmiany wzmocnienia pomiaru cztery trafiły do dodatkowej obserwacji. Sam wniosek o drugi odczyt nie jest końcowym alarmem. Powiązany raport E-SEM-03 wykazuje w głównym wariancie zero końcowych wyników fałszywie dodatnich dla symulowanego zaburzenia pomiaru ciśnienia wśród 140 przypadków bez takiej zmiany oraz zero fałszywie ujemnych wśród 279 przypadków zmienionych [2]. Jednocześnie pełne łączne rozstrzygnięcie miało inne liczniki: 413 poprawnych na 419 i trzy nierozstrzygnięcia. Nie wolno zastępować tych odrębnych pytań jednym wskaźnikiem.

Ten przypadek pokazuje konkretną architekturę obserwatora: wczesny sygnał kieruje pozyskiwaniem informacji, a końcowa decyzja powstaje po wymaganej kontroli. Publiczne pokwitowanie reprodukcji dokumentuje wcześniejsze odtworzenie wyników na osobnym przypiętym commicie d17c0b8c135792fd0627672f36ed386b016bf8de [3]. Podczas przygotowania książki odczytaliśmy te artefakty; nie powtórzyliśmy eksperymentu.

Wykonany kontrprzykład E-SEM-07 wyznacza granicę tej samej polityki. Gdy zaburzenie obejmowało wyłącznie drugie okno, końcowy alarm wystąpił w 44/1676 prezentacji, a źródło rozpoznano w 11/1676 [7]. Wiele przypadków zakończyło obserwację przed pojawieniem się tej zmiany. Wynik dla trwałego zaburzenia obecnego w obu oknach nie obejmuje więc krótkich zmian ani zmian zaczynających się później. Lepsza kontrola końcowych fałszywych alarmów może współistnieć ze słabym pokryciem innej klasy zdarzeń. Wymaga to jawnego określenia zadania, a nie przemilczenia niekorzystnego panelu.

## 4. Adaptacja wewnątrz okna i trwałe uczenie

W E-AOC-06 predyktor ram działa w obrębie pojedynczego wywołania. Publiczna kontrola międzywywołaniowa porównała prognozy przed i po ekspozycji funkcji na dłuższą historię. Prognozy okazały się identyczne; kod tworzy lokalne struktury historii na początku wywołania [4]. Jest to potwierdzenie zakresu pamięci, a nie dowód trwałego uczenia między sprawami.

Inny materiał, E-AOC-04, opisuje rozwój prototypu trwałej metastruktury. Opublikowane pomiary zawierają dwa strumienie, cztery checkpointy i dwa ramiona. W jednym strumieniu poprawne prognozy względem wszystkich okazji wzrosły z 16/31 do 30/31, a w drugim z 17/30 do 30/30. Raportowana liczba bajtów pozostała jednak taka sama dla każdego strumienia we wszystkich checkpointach [5].

Podsumowanie tego zapisu oznacza główną przewagę kosztową jako INCONCLUSIVE. Liczba pominiętych odczytów źródłowych wynosi zero, a kwalifikacja operacyjna ma status NOT_RUN. Lepsza prognoza jest zatem wynikiem opisowym mechanizmu, który należy zachować, lecz nie stanowi jeszcze dowodu tańszego działania całego obserwatora.

Ta różnica pomaga projektować badanie. Politykę wybierającą pomiar, pamięć motywów i reprezentację można oceniać osobno. Jeżeli jednocześnie zmienimy dane, sposób kodowania i regułę uczenia, nie rozpoznamy, który element odpowiada za zmianę wyniku. Punkt odniesienia powinien zaczynać od tej samej pamięci i otrzymywać te same dopuszczalne informacje.

## 5. Kontrprzykład: obserwator uczy się z przyszłości

Rozważmy konstrukcyjny system, który najpierw pobiera oba okna sygnału, oblicza końcową etykietę, a potem zapisuje, że już po pierwszym oknie wiedział, kiedy warto przerwać. Zestawienie wygląda jak aktywna obserwacja, ale decyzja o dodatkowym odczycie korzystała z informacji, którą miała dopiero zamówić. Taki eksperyment nie mierzy zdolności wcześniejszego wyboru.

Poprawny zapis utrwala stan pierwszego okna, dostępną pamięć, budżet i decyzję o kolejnym odczycie przed udostępnieniem jego wartości. Oceniający może poznać pełny przebieg później. Obserwator nie może otrzymać go wstecznie. Kontrola powinna obejmować także metadane, które przypadkiem kodują etykietę lub numer scenariusza.

Drugi kontrprzykład dotyczy pamięci wspólnej dla ramion. Jeżeli ramię adaptacyjne rozwiąże zadanie, a jego odpowiedź zasili cache używany później przez konkurenta, porównanie przestaje odpowiadać deklarowanemu podziałowi. Odwrócenie kolejności może wtedy zmienić wynik. Osobne stany pamięci i zarejestrowana kolejność pozwalają ujawnić tę zależność.

Trzeci problem pojawia się, gdy adaptacja zmienia samą definicję sukcesu. Obserwator może uczyć się lepszego wyboru odczytu, lecz nie może po niepowodzeniu samodzielnie przesunąć terminu, zmienić etykiety referencyjnej lub uznać trudnej klasy za wyłączoną. Te zmiany należą do nowej wersji protokołu.

## 6. Jak zbudować pierwszą politykę

Pierwszy prototyp powinien obsługiwać jedno pytanie i niewielki katalog odczytów. Zespół zapisuje dla każdego odczytu warunek przydatności oraz przypadek, w którym nie dostarcza on rozstrzygającej różnicy. Dzięki temu łatwo rozpoznać, czy polityka rzeczywiście korzysta z nowych danych, czy jedynie powtarza wnioski z wcześniejszego kontekstu.

Następnie tworzy się pełnego obserwatora referencyjnego, prostą politykę stałą i kandydata adaptacyjnego. Pełny wariant umożliwia ocenę utraconych informacji. Polityka stała pozwala sprawdzić, czy uczenie wnosi coś ponad dobrze dobraną kolejność odczytów. Kandydat otrzymuje jasno określone możliwości aktualizacji pamięci.

Każde żądanie odczytu zachowuje pytanie, źródło, parametry, przewidywaną wartość, chwilę wyboru oraz faktycznie uzyskany materiał. Następna odpowiedź wskazuje, czy i jak wykorzystała nowe świadectwo. Samo udane wywołanie narzędzia nie dowodzi użyteczności obserwacji. Potrzebne jest powiązanie pomiaru ze zmianą rozstrzygnięcia albo uzasadnionym zakończeniem analizy.

W kolejnych próbach wprowadza się opóźnienie, brak danych oraz sprzeczność źródeł. Polityka musi umieć ograniczyć zakres twierdzenia, wybrać inne źródło lub zakończyć z nierozstrzygnięciem. Automatyczne ponawianie wszystkich odczytów może wyczerpać budżet bez zwiększenia wiedzy. Każde ponowienie potrzebuje powodu związanego z konkretną niepewnością.

Trwała pamięć otrzymuje checkpointy, wersję schematu i reguły resetu. Reset nie może usuwać niekorzystnych wyników z ewidencji eksperymentu. Jeśli utrata pamięci powoduje okres ponownego uczenia, jego koszt i błędy również należą do oceny.

### Jak sprawdzić, czy wybór pomaga

Dla każdego typu odczytu warto utrzymywać trzy oddzielne obserwacje: czy zamówiony materiał dotarł, czy zmienił zbiór dopuszczalnych odpowiedzi oraz czy poprawił końcowy wynik. Pomiar może być technicznie poprawny, lecz nieprzydatny dla pytania. Może również usunąć jedną hipotezę, a mimo to nie zmieścić się w terminie. Połączenie tych zdarzeń w jeden wskaźnik udanych wywołań zaciera źródło kosztu.

Przy ocenie następnej wersji potrzebujemy ponadto przypadków, których poprzednia polityka nie wybierała. Gdy uczymy się tylko na zamówionych obserwacjach, nie wiemy, co dałyby odrzucone możliwości. W kontrolowanym badaniu pełny przebieg referencyjny może dostarczyć ten materiał po decyzji obserwatora. W pracy rzeczywistej potrzebny jest zaplanowany zakres dodatkowego audytu. Jego koszt zapisujemy oddzielnie, a odpowiedzi oceniającego nie przekazujemy badanemu ramieniu jako darmowej wiedzy.

Przypuśćmy konstrukcyjnie, że dwa źródła zwykle odpowiadają tak samo, ale mają wspólny punkt pobrania. Wybranie obu może zwiększyć liczbę zgodnych komunikatów bez zwiększenia niezależności dowodu. Polityka powinna znać tę zależność źródeł. Jeżeli pytanie dotyczy błędu wspólnego instrumentu, potrzebny będzie inny pomiar, nie kolejna kopia tego samego wyniku.

Wersja polityki zachowuje także swoje uzasadnienie ekonomiczne. Jeżeli kolejka wydłuża czas kosztownego źródła, wcześniejszy ranking może przestać odpowiadać warunkom. Adaptacja może zmienić kolejność, ale musi ponownie sprawdzić obowiązkowe fakty i termin odpowiedzi. Wynik poprawny merytorycznie, uzyskany po zamknięciu użytecznego okna decyzji, pozostaje wynikiem spóźnionym w ewidencji.

## 7. Warunki PASS, FAIL i INCONCLUSIVE

Wynik PASS wymaga poprawnych odpowiedzi w zadeklarowanym zakresie oraz spełnienia warunków czasu i kosztu. W badaniu aktywnego pozyskiwania trzeba wykazać, że decyzje o odczytach powstały przed ujawnieniem ich wyników i że redukcja dotyczy rzeczywiście ograniczonej pracy. Liczba odczytów zamówionych przez LLM nie jest samodzielną miarą sukcesu.

FAIL zachodzi między innymi wtedy, gdy obowiązkowy fakt pozostaje nieodczytany, nieważna pamięć prowadzi do rozstrzygnięcia, nowe dane nie mogą już wpłynąć na terminową odpowiedź albo warunek błędu zostaje przekroczony. Można również uzyskać FAIL ekonomiczny przy poprawnych diagnozach: utrzymywanie polityki kosztuje więcej niż prosty wariant odniesienia.

INCONCLUSIVE oznacza, że dostępny materiał nie rozstrzyga kryterium. Przykładowo dwa rozwojowe strumienie mogą ujawnić poprawę prognoz, lecz nie wystarczyć do kwalifikacji przewagi dla nowej populacji procesów. Brak pomiaru opóźnienia całego toru pozostawia twierdzenie o terminowej reakcji otwarte, nawet jeśli czas dostępności sygnału jest znany.

Werdykt powinien odrębnie opisywać wybór obserwacji, aktualizację pamięci, poprawność odpowiedzi i koszt. Taki podział wskazuje następny eksperyment bez ukrywania wyniku negatywnego.

## 8. Ćwiczenie z rozwiązaniem

**Pierwsza część jest przeliczeniem opublikowanych wyników E-SEM-04.** Z 419 przypadków 136 kończy obserwację po 12 sekundach, a 283 wymaga 24 sekund. Ile łącznych sekund sygnału obejmuje wybrana polityka i ile objąłby wariant zawsze korzystający z obu okien?

Polityka obejmuje 8424 sekundy sygnału, a wariant stały 10 056. Różnica wynosi 1632 sekundy, czyli około 16,23% zakresu wariantu stałego. To arytmetyka horyzontów obserwacji, nie pomiar oszczędności CPU, energii ani czasu obsługi wszystkich spraw. Przypadki mogą być przetwarzane równolegle; suma horyzontów nie jest czasem ściennym kampanii.

**Druga część jest konstrukcją dydaktyczną.** Obserwator może pobrać wersję wejścia, manifest wykorzystanych wyników albo niezależny odczyt stanu publikacji. Pytanie dotyczy pochodzenia opublikowanego raportu. Ma środki na dwa odczyty. Sam numer wersji nie wskazuje, czy jej wynik wykorzystano; sam manifest bez wiązania z odczytem nie ujawnia wersji. Jaki plan należy rozważyć?

Właściwym kandydatem jest pakiet wersji i manifestu, jeśli dotychczasowa wiedza już wiąże manifest z opublikowanym artefaktem. Gdy tego powiązania brakuje, dwa odczyty nie zapewniają kompletnej odpowiedzi. Obserwator powinien wskazać brakujący fakt, zamiast arbitralnie uznać jeden składnik za zbędny. Rozwiązanie zależy od stanu wiedzy, a nie od stałego rankingu nazw pomiarów. Tę zależność trzeba zachować w zapisie każdego wyboru.

## Bibliografia i przypięte źródła

1. **E-SEM-04.** DonkeyJJLove/do-t-semantic-cyclometer, commit **98762b6fcec335c9ca3340ed5956e42c76e6fe48**, [cycle16/results_C/timing_and_audit.json](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/timing_and_audit.json).
2. **E-SEM-03.** To samo repozytorium i commit, [cycle16/results_C/scores.json](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/scores.json). Rozwojowy wynik jednego stanowiska, z odrębnymi pytaniami diagnostycznymi.
3. **E-SEM-06.** To samo archiwum, [evidence/reprodukcja-publiczna.json](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence/reprodukcja-publiczna.json). Historyczna reprodukcja źródła **d17c0b8c135792fd0627672f36ed386b016bf8de**, nie nowa reprodukcja wykonana dla książki.
4. **E-AOC-06.** DonkeyJJLove/ai-observability-cyclometer, commit **3126a7059e9420461f9697f35c01369f6e492d2b**, [perception-matrix/report.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json). Kod wykonania: [ai_observatory/perception.py @714aa163a635454c1a1762a7c441ea326d3b04dc](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/714aa163a635454c1a1762a7c441ea326d3b04dc/ai_observatory/perception.py).
5. **E-AOC-04.** To samo repozytorium, commit **3126a7059e9420461f9697f35c01369f6e492d2b**, [progression-dev-3/metrics.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/metrics.json) i [summary.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/summary.json).
6. Michael Valancius, Maxwell Lennon, Junier Oliva, [Acquisition Conditioned Oracle for Nongreedy Active Feature Acquisition](https://proceedings.mlr.press/v235/valancius24a.html), ICML 2024, PMLR 235, s. 48957–48975. Pierwotne badanie aktywnego pozyskiwania cech; przywołane dla problemu wspólnej wartości pomiarów.
7. **E-SEM-07.** DonkeyJJLove/do-t-semantic-cyclometer, commit **98762b6fcec335c9ca3340ed5956e42c76e6fe48**, [cycle16/RAPORT.md](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/RAPORT.md) oraz [cycle16/PROTOKOL_C.md](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/PROTOKOL_C.md). Trwałe zaburzenia, panele przejściowe i semantyka czasu dostępności sygnału.

