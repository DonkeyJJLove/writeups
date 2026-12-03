# Od trzech zgodnych luster do jednego zapisu w księdze

*Badania Meta-BOM, 3 grudnia 2026. Od modelu MIR-CYC do dwóch zmian w kodzie M7.*

**[Pobierz artykuł z rycinami i opisami prób do czytania offline](../../badania/meta-bom/walidacje/20261203-m7/ARTYKUL.zip?raw=1)**. Po rozpakowaniu otwórz plik ARTYKUL.html.

[Ilustrowane artykuły pakietów źródłowych](../meta-bom-pakiety-20261203/) · [Proces badawczy i indeks osobnych prób](../../badania/meta-bom/).

Właściciel zatwierdza przelew. Zanim księga dostanie polecenie zapisu, właściciel zmienia źródło, któremu ufa. Numer epoki pozostaje ten sam, a wykonawca wciąż ma dawną zgodę. Czy pieniądze mogą zmienić konto? W pierwszym doświadczeniu zgoda przeszła wstępną kontrolę, po czym zmieniliśmy źródło. Księga odmówiła zapisu. Na koncie operacyjnym nadal było 1000 jednostek, a na dwóch pozostałych po zero. W drugim doświadczeniu pierwszy wpis przelewu był już widoczny wewnątrz operacji, gdy zawiodła weryfikacja prowizji. Kiedy osobny czytnik otworzył dziennik, nie znalazł żadnego z obu wpisów. Do obu prób doprowadziło wcześniejsze doświadczenie, w którym trzy lustra jednomyślnie opisywały niewłaściwy stan.

## Co pokazały trzy lustra

W modelu lustro jest sposobem oznaczenia tych samych trzech elementów. Jedno może nazywać dany element inaczej niż pozostałe. Ponieważ znamy przekształcenia między oznaczeniami, możemy przeliczyć wskazania do wspólnego układu i sprawdzić, czy przejście przez trzy układy prowadzi do punktu wyjścia. Dla każdego lustra istnieje sześć permutacji oznaczeń. Daje to 6 × 6 × 6 = 216 ustawień. Program wypisuje wszystkie, więc każde zliczenie ma dokładny mianownik. Niezależnie określamy stan faktyczny, wspólny odczyt luster oraz informację dostępną bramce. Tę ostatnią parę, odczyt i jego epokę, nazywamy w tym modelu kotwicą.

W sześciu scenariuszach wykonano łącznie 1296 prób. W każdej cykl się zamknął i wszystkie trzy lustra po przeliczeniu wskazały to samo. Różnicę widać dopiero po porównaniu decyzji ze stanem faktycznym. Kiedy wspólny odczyt był nieaktualny, zwykłe głosowanie wydało 216 błędnych zgód. Świeża kotwica wskazująca faktyczny stan pozwoliła bramce odmówić we wszystkich 216 wariantach. Gdy zabrakło kotwicy lub miała dawną epokę, bramka wstrzymała decyzję. W najważniejszej próbie kontrolnej kotwica potwierdziła błędny stan i podała bieżącą epokę. Wszystkie 216 błędnych zgód przeszło. Ponowne wykonanie opublikowanego programu dało plik wynikowy identyczny bajt po bajcie z archiwalnym.

![W sześciu scenariuszach głosowanie wydało błędną zgodę po 216 razy w czterech z nich. Bramka wydała 216 błędnych zgód przy fałszywej kotwicy deklarującej aktualną epokę.](figury/01-model-luster.svg)

Wcześniejsze etapy wyjaśniają, dlaczego interesował nas właśnie ten kontrprzykład. W MIR-I 168 operatorów i osiem stanów początkowych dały 1344 pary. Po pięciu pełnych obserwacjach pozostały 764 rozróżnialne klasy. Ten sam ślad może więc mieć kilka wyjaśnień. W MIR-XIV program wyprowadził 320 reguł naprawy dla 504 660 stanów modelu. Pełna polityka i polityka złożona z wyprowadzonych reguł uzyskały po 403 120 stanów dopuszczalnych. W MIR-XXIV sam dokładniejszy pomiar zerował pamięć obserwowanego procesu. Można było porównać 4096 stałych harmonogramów obserwacji w dwunastu krokach z polityką dobierającą kolejny pomiar do poprzedniego wyniku. Każde z tych doświadczeń ma własny model i miarę. Do zmiany księgi wybraliśmy konkretny wynik MIR-CYC, ponieważ pozwalał postawić pytanie o uprawnienie, na które da się odpowiedzieć odczytem sald.

Badania luster przebiegały w kilku krokach. Najpierw pytaliśmy, które stany da się rozdzielić dostępnymi obserwacjami i jaki nowy pomiar może je odróżnić. Następnie zmienialiśmy zależności między obserwatorami, aby ustalić, kiedy wspólne źródło nadaje kilku raportom ten sam błąd. W kolejnych etapach program odbudowywał utracone zależności w granicach zadanego budżetu. Ostatnia grupa doświadczeń odwracała pytanie. Co będzie kosztować następny pomiar, jeżeli sam zmienia przyszły stan procesu? Numerowane etapy I–XXIV stanowią jedną linię w archiwum obejmującym 62 doświadczenia lub kampanie i osiem zbiorów pomocniczych.

![Mapa etapów luster I–XXIV, od obserwowalności po koszt pomiaru. Dwadzieścia jeden etapów ma status odtworzony, trzy częściowy.](figury/00-mapa-badan.svg)

Przy odtwarzaniu etapu III program wygenerował identyczny plik wierszy prób, lecz nie wygenerował ponownie zapisanego podsumowania. W XIII zgadzały się między innymi trzy binarne zbiory wyników, w XVI obie tabele CSV i biblioteka reguł. W obu przypadkach zabrakło nowo wygenerowanego pliku zbiorczego. Właśnie dlatego te trzy pozycje mają w rejestrze status częściowej reprodukcji. Osobny model MIR-CYC pozwala mocniej powiązać wniosek z danymi, ponieważ jego kompletny wynik można odtworzyć jednym uruchomieniem programu.

## Jak kontrprzykład stał się testem kodu

Przed zmianą kodu rozdzieliliśmy trzy momenty. Pierwszy to dopuszczenie mandatu przez właściciela, drugi to próba skorzystania z niego przez wykonawcę, trzeci to odczyt stanu po zakończeniu operacji. Sam komunikat `DENY` byłby za słabym kryterium. Program mógłby odmówić po wykonaniu części pracy. Dlatego sprawdzaliśmy również liczbę wpisów, ich powiązanie z konkretną dyspozycją i salda widziane przez oddzielne połączenie SQLite. Wprowadziliśmy też próby poprawne. System, który odrzuca każde polecenie albo księguje ponowienie po raz drugi, oblałby je mimo poprawnego wyniku próby odmownej.

W samodzielnej księdze w repozytorium `meta-bom-ai` zmiana dotyczy tego, kto określa obowiązującą konfigurację. Właściciel zapisuje w zasobie identyfikator polityki i zbiór uznawanych źródeł. Kolejność nazw w tym zbiorze jest obojętna. Przy dopuszczeniu księga porównuje deklarację w mandacie z konfiguracją właściciela i przypisuje mandat do jej generacji. Przy pierwszym wpisie wyzwalacz SQLite ponownie porównuje to przypisanie z aktualną konfiguracją. Epoka operacji i generacja konfiguracji są osobnymi wielkościami. Dzięki temu test może zmienić jedno i utrzymać drugie na stałym poziomie.

![Graf konfiguracji A, B i ponownie A. Stary mandat powiązany z pierwszą generacją traci możliwość pierwszego zapisu. Świeży mandat w trzeciej generacji daje potwierdzony wpis.](figury/02-generacja-mandatu.svg)

Najbardziej rozstrzygająca okazała się sekwencja A → B → A. Powrót do dawnej nazwy polityki daje nową generację. Próba ponownego dopuszczenia starego identyfikatora kończy się odmową, a świeży mandat prowadzi do wpisu potwierdzonego odczytem. Osobno sprawdziliśmy ponowne ustawienie identycznej konfiguracji. W takim przypadku generacja się nie zmienia i poprawny mandat działa. Gdy płatność została już wykonana, ponowienie identycznego żądania po rotacji zwraca `REPLAY`. W dzienniku widnieje jeden wpis. Te trzy próby odróżniają rzeczywistą zmianę właścicielskiej decyzji, powtórzenie ustawienia oraz odczyt wyniku już zakończonego działania.

Osiem nowych testów księgi objęło również stare bazy i długo żyjące połączenia. Historyczny, oczekujący mandat bez przypisanej kotwicy po migracji czeka na ponowne dopuszczenie przez właściciela. Dwukrotne uruchomienie inicjalizacji tego nie zmienia. Sprawdziliśmy też próbę otwarcia wykonawcy na obcej bazie, bazę współdzieloną w pamięci oraz przywrócenie starego schematu przy już otwartym połączeniu. Zmiana objęła również uruchamianie benchmarku i programu kampanii dwumilionowej, które otwierają wykonawcę na zainicjalizowanym zasobie. Wyniki historycznych kampanii zachowują odniesienie do wersji, na której je zebrano.

## Co dzieje się pomiędzy płatnością a prowizją

W repozytorium `meta-bom-ai-transactions` istniała już możliwość przypisania organizacji osobnego klucza publicznego wystawcy reguł prowizji. Certyfikat wiąże podpisem Ed25519 organizację, identyfikator sprawy, skrót zatwierdzonej dyspozycji i rachunek opłaty. Poprzedni kod sprawdzał podpis przy instalacji certyfikatu. Aby ustalić, co dzieje się później, zainstalowaliśmy prawidłowy certyfikat, a potem objęliśmy pomiarem wyłącznie wykonanie operacji. Na poprzedniej rewizji przelew się powiódł, lecz licznik nie zarejestrował w tej fazie wywołania weryfikatora dla badanego podpisu. To ważne rozróżnienie przy interpretacji wyniku wyjściowego. Odrzucenie obcego wystawcy podczas instalacji i odmowa po zmianie epoki działały już wcześniej.

Po poprawce silnik sprawdza podpis przy decyzji o wykonaniu, a księga sprawdza go przed każdym z dwóch wpisów. Ograniczone połączenie wykonawcy rejestruje tę samą funkcję weryfikującą. Profil dotyczy organizacji, która go włączyła, i dyspozycji z dodatnią prowizją. Brak wymaganego certyfikatu daje `HOLD`. Negatywny wynik weryfikacji podpisu daje `DENY`. Ponowienie operacji już zaksięgowanej może zwrócić dotychczasowe identyfikatory wpisów. Pozwala to odróżnić oczekiwanie na dokument, odmowę pierwszego wykonania i odczyt pokwitowania.

![Dwa przebiegi księgowania tej samej syntetycznej dyspozycji. Poprawna płatność tworzy wpisy 200 i 2. Kontrolowana odmowa przy prowizji wycofuje również wpis płatności.](figury/03-atomowosc-ksiegowania.svg)

W najtrudniejszej próbie dyspozycja przewidywała płatność 200 jednostek oraz prowizję 2, z maksymalnym obciążeniem 202. Weryfikator testowy dopuszczał pierwszy zapis. Dopiero gdy jego własne połączenie zobaczyło wpis płatności, zwracał wynik negatywny przy prowizji. Po wycofaniu osobne połączenie tylko do odczytu znalazło zero wpisów tej operacji. Rachunek źródłowy nadal miał 100 000 jednostek, odbiorca, konto pomocnicze i konto opłat po zero. Następnie przywróciliśmy zwykłą weryfikację i ponowiliśmy tę samą dyspozycję. Czytnik zobaczył dwa wpisy, 200 dla odbiorcy i 2 dla rachunku opłaty. W osobnej próbie powtórzenie poprawnej płatności zwróciło identyfikatory obu istniejących pozycji. To daje obserwowalną różnicę między skutecznym wycofaniem, poprawnym pierwszym zapisem i ponowieniem po sukcesie.

## Ile zmieniła poprawka i jak to powtórzyć

Pięć nowych metod testowych uruchomiliśmy ponownie z identycznego pliku przeciwko dwóm rewizjom silnika. Na starszej przeszła jedna. Trzy zakończyły się niespełnioną asercją, a jedna błędem wywołania brakującej funkcji SQL w ograniczonym połączeniu. Na zmienionej rewizji przeszło pięć. Na wykresie każda komórka oznacza wynik jednej nazwanej próby. Przypadek zielony w obu kolumnach dokumentuje własność zachowaną przy zmianie. Taki projekt pozwala wskazać, które zachowania faktycznie wniósł nowy kod. Oszacowanie częstości tych zdarzeń w działającym systemie wymagałoby reprezentatywnych danych z jego eksploatacji.

![Macierz pięciu regresji. Kontrola wystawcy i epoki przechodzi na obu rewizjach. Pozostałe cztery przechodzą dopiero po zmianie.](figury/04-macierz-regresji.svg)

Ostatnim krokiem było wykonanie pełnych zestawów. Na Linuksie przeszło 20 testów samodzielnej księgi, 139 silnika i 41 portalu. Podczas pierwszego przebiegu osiem testów zatrzymał wymagany przez badany program próg wolnego miejsca. Ten sam objaw udało się odtworzyć na wersji bazowej. Po skierowaniu plików tymczasowych na wolumin z wymaganym zapasem zestaw przeszedł bez zmiany progu. Pierwsza walidacja na Windows MOON objęła pełną księgę i silnik oraz dziesięć wybranych regresji portalu. Następnie zaktualizowaliśmy właściwe kopie robocze i bezpośrednio z nich wykonaliśmy wszystkie trzy zestawy. Z zainstalowanymi zależnościami projektu wynik na Windows wyniósł również 20, 139 i 41. Pełny przebieg na drugim systemie powtarza te same 200 testów i daje dodatkowy pomiar ich przenośności.

![Trzy zestawy na Linuksie i Windows MOON. Oba pełne przebiegi zaliczyły odpowiednio 20, 139 i 41 testów. Pierwsza próba portalu na Windows objęła 10 testów.](figury/05-zakres-testow.svg)

Do odtworzenia służą dwie rewizje przypięte poniżej i plik `transakcje/requirements.txt`. W katalogu `przyklady/ksiega-m7` pierwszego repozytorium uruchamia się `python -m unittest test_ledger`. W katalogu głównym drugiego uruchamia się kolejno `python -m unittest discover -s transakcje -t .` i `python -m unittest discover -s portal -t .`. Dla testów archiwizacji katalog tymczasowy musi mieć co najmniej 12 GiB wolnego miejsca i zapas na przebieg. Do powtórzenia wykresów służy `python rysunki.py` z Matplotlib 3.10.8. Skrypt czyta zapisane wyniki obu systemów. Przebiegi porównawcze zapisują nazwy pięciu metod, obie rewizje oraz skrót użytego pliku testowego.

Granica wniosku pozostaje tam, gdzie wskazał ją cyklometr. Na badanych zasobach potrafimy wykazać, że zmiana konfiguracji zatrzymuje pierwszy zapis starego mandatu, że po rotacji można odczytać wynik już wykonanej płatności oraz że płatność i prowizja są zatwierdzane razem. Podpis wiąże oświadczenie ze skonfigurowanym wystawcą. Prawdziwość danych wystawcy wymaga osobnego świadectwa. Otwarta pozostaje między innymi próba przywrócenia starszego, wewnętrznie spójnego stanu całej infrastruktury razem z jej obserwatorem. Taki eksperyment wymagałby zewnętrznego punktu odniesienia, który zachowa informację o późniejszej generacji. Wynik będzie można ocenić tym samym kryterium co tutaj — po tym, co niezależny czytnik zastanie po próbie zapisu.

## Źródła, kod i dane

[Archiwum etapu, katalog doświadczeń i pakiety ZIP](../../badania/meta-bom/stages/20261203/) · [Chronologia badań](../../badania/meta-bom/stages/20261203/RESEARCH_TIMELINE.md) · [Doświadczenia z niepełną reprodukcją i braki w materiałach](../../badania/meta-bom/stages/20261203/MISSING_ARTIFACTS.json).

[Model trzech luster, źródło i warunki doświadczenia](../../badania/meta-bom/stages/20261203/experiments/MIR-CYC/) · [Wyniki wszystkich sześciu scenariuszy](../../badania/meta-bom/stages/20261203/experiments/MIR-CYC/results/wyniki-modelu.json) · [MIR-I](../../badania/meta-bom/stages/20261203/experiments/MIR-I/) · [MIR-XIV](../../badania/meta-bom/stages/20261203/experiments/MIR-XIV/) · [MIR-XXIV](../../badania/meta-bom/stages/20261203/experiments/MIR-XXIV/).

[Księga i testy generacji mandatu, af10c95](https://github.com/DonkeyJJLove/meta-bom-ai/tree/af10c955310b09ec11c5acd89cd2b16b1c2083fc/przyklady/ksiega-m7) · [Różnica względem cbeac37](https://github.com/DonkeyJJLove/meta-bom-ai/compare/cbeac37787af929dc72ebbf8c705b77d92026bed...af10c955310b09ec11c5acd89cd2b16b1c2083fc).

[Silnik, kontrola podpisu i testy prowizji, 81c1b31](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/tree/81c1b31e627cfc73b075a70aa0a9ae6700ef812d/transakcje) · [Różnica względem 88ed6c5](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/compare/88ed6c5fc8f9be5d8d7f34c9a283cea131f1b89b...81c1b31e627cfc73b075a70aa0a9ae6700ef812d).

[Raport techniczny i warunki odtworzenia](../../badania/meta-bom/walidacje/20261203-m7/) · [Linux](../../badania/meta-bom/walidacje/20261203-m7/WYNIKI.json) · [Porównanie pięciu testów](../../badania/meta-bom/walidacje/20261203-m7/KONTROLE-POROWNAWCZE.json).

[Windows MOON, izolowane próby kontrolne](../../badania/meta-bom/walidacje/20261203-m7/MOON.json) · [Pełny przebieg silnika](../../badania/meta-bom/walidacje/20261203-m7/MOON-transakcje.json) · [Windows MOON, pełne zestawy z kopii roboczych](../../badania/meta-bom/walidacje/20261203-m7/MOON-kopie-robocze.json) · [Skrypt generujący rysunki](rysunki.py).


[Pakiet uzupełniający M7 z kodem, wynikami i oryginalnymi logami](../../badania/meta-bom/walidacje/20261203-m7/pakiety/META_BOM_RESEARCH_20261203_M7-ANCHOR.zip) · [Sprawdzenie po rozpakowaniu](../../badania/meta-bom/walidacje/20261203-m7/ODTWORZENIE-PAKIETU.json).
