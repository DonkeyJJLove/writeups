# Co zostaje z eksperymentu, gdy obserwator sam zmienia wynik?

**[Ilustrowane artykuły dla każdego z dwunastu pakietów](../meta-bom-pakiety-20261203/)** · [Formalizacja badań i spis prób](../../badania/meta-bom/).

**[Pobierz artykuł z rycinami i opisami prób do czytania offline](ARTYKUL.zip?raw=1)**. Po rozpakowaniu otwórz plik ARTYKUL.html.

Pakiet zbiorczy pozwala wybrać doświadczenie i odtworzyć pierwotne nazwy z obiektów zapisanych pod SHA-256. Zarejestrowano 153 pozycje źródłowe i 147 różnych skrótów. Przy weryfikacji trzeba odróżnić odzyskanie identycznych bajtów od ponownego wykonania programu. Poniższa ilustracja pokazuje status wszystkich 70 pozycji wydania w przyjętym zakresie. Późniejsze testy księgi i prowizji mają [własny artykuł i pokwitowania](../m7-od-luster-do-ksiegi/).

![Siedemdziesiąt zapisów archiwum. Odtworzone 24, częściowo odtworzone 3, ponownie przeliczony 1, zachowane bez wykonania 42.](wynik.svg)


W pierwszym doświadczeniu znamy każdą z 1344 par złożonych z operatora i stanu początkowego. Po pięciu pełnych obserwacjach potrafimy je rozdzielić na 764 klasy. Dwie różne pary mogą pozostawić ten sam ślad. Przy projektowaniu kontroli znaczenie ma wtedy to, czy obie prowadzą do tej samej decyzji o działaniu. Pełny wynik enumeracji został ponownie uzyskany z kodu. [C01](../../badania/meta-bom/stages/20261203/experiments/MIR-I/)

W modelu cyklometru trzy zgodne obserwacje mogą odziedziczyć jeden nieaktualny stan. Zmieniając nazwy elementów, można zachować relacje pomiędzy odbiciami i wciąż odnosić je do niewłaściwego obiektu. Gdy układ miał świeżą, niezależną kotwicę, we wszystkich 216 wariantach głosowanie wydało błędną zgodę, a bramka odmówiła. W osobnej kontroli fałszywa kotwica podawała aktualną epokę. Wszystkie 216 błędnych zgód przeszło także przez bramkę. To ograniczenie dotyczy źródła wiedzy, na którym oparto decyzję. [C02 i C03](../../badania/meta-bom/stages/20261203/experiments/MIR-CYC/)

W XIV etapie stanem był między innymi układ dostępnych zasobów, powiązań i budżetu. Dla 504 660 modelowanych stanów program wyprowadził 320 reguł naprawy. Zbiór stanów dopuszczalnych miał po 403 120 elementów dla polityki pełnej i zsyntetyzowanej. Zakres wniosku wyznaczają model przejść i zawarte w nim zakłócenia. [C04](../../badania/meta-bom/stages/20261203/experiments/MIR-XIV/)

W etapie XXIV samo dokładniejsze odczytanie stanu zeruje pamięć obserwowanego procesu. Na 12 krokach można wypisać wszystkie 4096 statycznych harmonogramów obserwacji. Dla współczynnika kosztu 1/10 optymalna polityka adaptacyjna osiągnęła prawdopodobieństwo błędu 0,290159 i oczekiwaną liczbę rozbieżnych zdarzeń 0,250843 w przyjętym porównaniu kontrfaktycznym. Mechanizm oddziaływania został tu zadany z góry. Jego ewolucja pod wpływem historii obserwacji pozostaje hipotezą kolejnego etapu. [C05](../../badania/meta-bom/stages/20261203/experiments/MIR-XXIV/)

W modelu transakcyjnym offline wygenerowano 1024 kombinacje wejść. Kontrola działająca wyłącznie na początku przepuściła 1022 niedozwolone skutki. Wariant sprawdzający wszystkie modelowane skutki powstrzymał każdy z tych 1022 przypadków. Historyczny, osobny audyt wersji bazowej Meta-BOM zawiera znacznie trudniejszy wynik. Spośród 161 500 dokonanych niedozwolonych zapisów 78 500 pozostało nierozpoznanych w oknie sprawdzenia. Wydanie zachowuje kod, pomiary i ten negatywny rezultat. [C06](../../badania/meta-bom/stages/20261203/experiments/REL-OFFLINE/) · [C07](../../badania/meta-bom/stages/20261203/experiments/TX-1M/)

Porównanie wersji wymaga najpierw ustalenia, czy dostały to samo zadanie. Po ponownym odczycie czterech par tabel każda z 2 000 000 par miała zgodne ID i skrót wejścia. To osobny wynik audytu danych. Kampania wersji 1.2.1 opisuje 200 000 000 ocenionych przypadków i zero fizycznych prób STOP. Jej oryginalny pakiet ma potwierdzony skrót po ponownym pobraniu. W tej edycji przeprowadzono nowe wykonania w zakresie wyszczególnionym w rejestrze reprodukcji. [C08](../../badania/meta-bom/stages/20261203/experiments/TX-PAIRS/) · [C09](../../badania/meta-bom/stages/20261203/experiments/TX-200M/)

## Materiały i ograniczenia

[Katalog badań](../../badania/meta-bom/stages/20261203/) · [Archiwum zbiorcze ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_MASTER_RESEARCH_20261203_v1.zip) · [Pakiety poszczególnych wątków](../../badania/meta-bom/stages/20261203/packages/PACKAGES_INDEX.json) · [Rejestr twierdzeń](../../badania/meta-bom/stages/20261203/CLAIMS_REGISTER.json) · [Rejestr dowodów](../../badania/meta-bom/stages/20261203/EVIDENCE_REGISTER.json) · [Spis źródeł i danych surowych](../../badania/meta-bom/stages/20261203/MANIFEST.json) · [Procedury i ograniczenia reprodukcji](../../badania/meta-bom/stages/20261203/REPRODUCIBILITY.md) · [Kontrprzykłady](../../badania/meta-bom/stages/20261203/counterexamples/REGISTER.json) · [Luki w materiale](../../badania/meta-bom/stages/20261203/MISSING_ARTIFACTS.json).

[Pokwitowania pobrania i dodatkowe materiały z kampanii MOON](../../badania/meta-bom/receipts/20261203-v1/README.md)

[Kontynuacja eksperymentalna. Zmiany w kodzie M7 i wyniki regresji](../../badania/meta-bom/walidacje/20261203-m7/README.md)

[Od trzech zgodnych luster do jednego zapisu w księdze. Pełny artykuł o kontynuacji badań](../m7-od-luster-do-ksiegi/)
