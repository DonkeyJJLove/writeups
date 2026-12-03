# Co daje następna obserwacja? Modele luster I–XXIV i próby orbit

*Pakiet LUSTRA · etap do 3 grudnia 2026 r.*

**[Pobierz artykuł z rycinami i opisami prób do czytania offline](../../../badania/meta-bom/stages/20261203/threads/LUSTRA/ARTYKUL.zip?raw=1)**. Po rozpakowaniu otwórz plik ARTYKUL.html.

Pierwsze pytanie tej serii można zadać bez odwołania do bezpieczeństwa komputerowego. Obserwator dostaje pięć kolejnych odpowiedzi urządzenia. Czy potrafi z nich wskazać mechanizm, który je wytworzył? W etapie I znamy wszystkie rozwiązania, więc można wyliczyć, gdzie odpowiedź jest rozstrzygalna. Spośród 1344 par operator–stan początkowy po pełnej obserwacji pozostały 764 klasy śladów. Dwie różne przyczyny mogą zostawić dokładnie takie samo świadectwo. To uzasadnia następne doświadczenie, w którym obserwator wybiera kolejny pomiar.

Etapy I–IV dotyczą informacji potrzebnej do rozróżnienia stanów. W V–XI pytanie przenosi się na wspólne źródła błędu i zmienne zależności. W VIII kontrola celowo zrywa powiązanie sygnału z zasobem. W próbie na 30 000 spraw AUC spada w tej kontroli do 0,5. W IX wynik planowania można dodatkowo skontrolować pełnym przeszukaniem. W XI ten sam graf opisuje wspólne domeny awarii. Tylko 43 spośród 1024 grafów zachowują niepusty zbiór bezpiecznego sterowania w badanych wariantach.

![Co zostaje po pięciu obserwacjach?](wynik.svg)

*MIR-I · mirror_identifiability_exact.json · pełna obserwacja. Liczba par wejściowych i liczba odróżnialnych klas w wariancie pełnego odczytu.*

![Odtworzenia numerowanych etapów I–XXIV](../../m7-od-luster-do-ksiegi/figury/00-mapa-badan.svg)

W XII–XVI przedmiotem pomiaru jest możliwość odbudowy. W XIV ze skończonego modelu wyprowadzono 320 reguł naprawy. W XVII–XXIV do gry wchodzi czas, losowość i koszt samego odczytu. W XXIV dokładniejsza obserwacja zeruje pamięć procesu. Dzięki rachunkowi wstecz i w przód wynik polityki adaptacyjnej można porównać z 4096 stałymi harmonogramami. Odmienny eksperyment byłby potrzebny do wykazania, jak zmienia się samo prawo reakcji procesu na historię obserwacji.

W tej samej rodzinie archiwalnej znajduje się jedenaście zestawów orbit na sztucznych danych. Pokazują m.in. różnicę między liczbą pomiarów, liczbą różnych obiektów i liczbą powtórzeń. Zestawienie nie ustanawia transferu wyniku na rzeczywiste klucze kryptograficzne. Poniżej są osobne opisy 24 etapów, dodatkowego audytu XXI oraz jedenastu zestawów orbit. Etapy III, XIII i XVI mają jawnie opisane braki reprodukcji.

## Doświadczenia i materiały

- [MIR-I · Obserwowalność i identyfikowalność](../../../badania/meta-bom/stages/20261203/experiments/MIR-I/WRITEUP.md) — odtworzono.
- [MIR-II · Aktywny wybór właściwości](../../../badania/meta-bom/stages/20261203/experiments/MIR-II/WRITEUP.md) — odtworzono.
- [MIR-III · Wyjście poza katalog hipotez](../../../badania/meta-bom/stages/20261203/experiments/MIR-III/WRITEUP.md) — odtworzenie częściowe.
- [MIR-IV · Odkrywanie brakującego obserwatora](../../../badania/meta-bom/stages/20261203/experiments/MIR-IV/WRITEUP.md) — odtworzono.
- [MIR-V · Rekurencyjna falsyfikacja obserwatora](../../../badania/meta-bom/stages/20261203/experiments/MIR-V/WRITEUP.md) — odtworzono.
- [MIR-VI · Wspólne źródła błędu](../../../badania/meta-bom/stages/20261203/experiments/MIR-VI/WRITEUP.md) — odtworzono.
- [MIR-VII · Zależności zmienne w czasie](../../../badania/meta-bom/stages/20261203/experiments/MIR-VII/WRITEUP.md) — odtworzono.
- [MIR-VIII · Przewidywanie zależności](../../../badania/meta-bom/stages/20261203/experiments/MIR-VIII/WRITEUP.md) — odtworzono.
- [MIR-IX · Interwencje kontrfaktyczne](../../../badania/meta-bom/stages/20261203/experiments/MIR-IX/WRITEUP.md) — odtworzono.
- [MIR-X · Rekurencyjne interwencje](../../../badania/meta-bom/stages/20261203/experiments/MIR-X/WRITEUP.md) — odtworzono.
- [MIR-XI · Krytyczne topologie](../../../badania/meta-bom/stages/20261203/experiments/MIR-XI/WRITEUP.md) — odtworzono.
- [MIR-XII · Samonaprawa grafu](../../../badania/meta-bom/stages/20261203/experiments/MIR-XII/WRITEUP.md) — odtworzono.
- [MIR-XIII · Metastabilność](../../../badania/meta-bom/stages/20261203/experiments/MIR-XIII/WRITEUP.md) — odtworzenie częściowe.
- [MIR-XIV · Synteza reguł naprawy](../../../badania/meta-bom/stages/20261203/experiments/MIR-XIV/WRITEUP.md) — odtworzono.
- [MIR-XV · Synteza operatorów](../../../badania/meta-bom/stages/20261203/experiments/MIR-XV/WRITEUP.md) — odtworzono.
- [MIR-XVI · Metajęzyk relacji](../../../badania/meta-bom/stages/20261203/experiments/MIR-XVI/WRITEUP.md) — odtworzenie częściowe.
- [MIR-XVII · Faktoryzacja przyczynowa](../../../badania/meta-bom/stages/20261203/experiments/MIR-XVII/WRITEUP.md) — odtworzono.
- [MIR-XVIII · Przyczynowość sekwencyjna](../../../badania/meta-bom/stages/20261203/experiments/MIR-XVIII/WRITEUP.md) — odtworzono.
- [MIR-XIX · Obserwacja stochastyczna](../../../badania/meta-bom/stages/20261203/experiments/MIR-XIX/WRITEUP.md) — odtworzono.
- [MIR-XX · Krytyczność stochastyczna](../../../badania/meta-bom/stages/20261203/experiments/MIR-XX/WRITEUP.md) — odtworzono.
- [MIR-XXI · Samonaprawa stochastyczna](../../../badania/meta-bom/stages/20261203/experiments/MIR-XXI/WRITEUP.md) — odtworzono.
- [MIR-XXII · Adaptacja obserwacji](../../../badania/meta-bom/stages/20261203/experiments/MIR-XXII/WRITEUP.md) — odtworzono.
- [MIR-XXIII · Wpływ obserwatora na proces](../../../badania/meta-bom/stages/20261203/experiments/MIR-XXIII/WRITEUP.md) — odtworzono.
- [MIR-XXIV · Minimalna interwencja pomiarowa](../../../badania/meta-bom/stages/20261203/experiments/MIR-XXIV/WRITEUP.md) — odtworzono.
- [MIR-XXI-R · Ponowne badanie XXI z dodatkowym audytem](../../../badania/meta-bom/stages/20261203/experiments/MIR-XXI-R/WRITEUP.md) — odtworzono.
- [ORB-BENCH · Pomiar kosztu przeszukiwania na danych syntetycznych](../../../badania/meta-bom/stages/20261203/experiments/ORB-BENCH/WRITEUP.md) — materiał źródłowy.
- [ORB-BIGINT · Kontrola dla liczb wielkiej precyzji](../../../badania/meta-bom/stages/20261203/experiments/ORB-BIGINT/WRITEUP.md) — materiał źródłowy.
- [ORB-HYBRID · Orbity na danych syntetycznych · HYBRID](../../../badania/meta-bom/stages/20261203/experiments/ORB-HYBRID/WRITEUP.md) — materiał źródłowy.
- [ORB-MC · Próby Monte Carlo na zapisanej sekwencji](../../../badania/meta-bom/stages/20261203/experiments/ORB-MC/WRITEUP.md) — materiał źródłowy.
- [ORB-V10 · Orbity na danych syntetycznych · V10](../../../badania/meta-bom/stages/20261203/experiments/ORB-V10/WRITEUP.md) — materiał źródłowy.
- [ORB-V11 · Orbity na danych syntetycznych · V11](../../../badania/meta-bom/stages/20261203/experiments/ORB-V11/WRITEUP.md) — materiał źródłowy.
- [ORB-V2 · Orbity na danych syntetycznych · V2](../../../badania/meta-bom/stages/20261203/experiments/ORB-V2/WRITEUP.md) — materiał źródłowy.
- [ORB-V4 · Orbity na danych syntetycznych · V4](../../../badania/meta-bom/stages/20261203/experiments/ORB-V4/WRITEUP.md) — materiał źródłowy.
- [ORB-V5 · Orbity na danych syntetycznych · V5](../../../badania/meta-bom/stages/20261203/experiments/ORB-V5/WRITEUP.md) — materiał źródłowy.
- [ORB-V8 · Orbity na danych syntetycznych · V8](../../../badania/meta-bom/stages/20261203/experiments/ORB-V8/WRITEUP.md) — materiał źródłowy.
- [ORB-V9 · Orbity na danych syntetycznych · V9](../../../badania/meta-bom/stages/20261203/experiments/ORB-V9/WRITEUP.md) — materiał źródłowy.

## Źródła i odtworzenie

[Koncepcja i formalizacja procesu](../../../badania/meta-bom/README.md) · [Manifest rodziny](../../../badania/meta-bom/stages/20261203/threads/LUSTRA/MANIFEST.json) · [Procedura odtworzenia](../../../badania/meta-bom/stages/20261203/REPRODUCIBILITY.md) · [Braki i ograniczenia](../../../badania/meta-bom/stages/20261203/MISSING_ARTIFACTS.json).

[Pobierz rzeczywisty pakiet LUSTRA w ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip). Rozmiar 123 349 828 B. SHA-256 `bcdf9f1890341d40d2261c85223574c36982760e0d6f1f2657f660cc2aba6a9b`.

[Pokwitowanie pobrania](../../../badania/meta-bom/receipts/20261203-v1/RELEASE_DOWNLOADS.json) · [Synteza i dwa wdrożone mechanizmy M7](../../m7-od-luster-do-ksiegi/README.md).
