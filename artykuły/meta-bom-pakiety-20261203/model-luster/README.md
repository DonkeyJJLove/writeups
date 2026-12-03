# Trzy zgodne lustra mogą wskazywać błędny stan

*Pakiet MODEL-LUSTER · etap do 3 grudnia 2026 r.*

**[Pobierz artykuł z rycinami i opisami prób do czytania offline](../../../badania/meta-bom/stages/20261203/threads/MODEL-LUSTER/ARTYKUL.zip?raw=1)**. Po rozpakowaniu otwórz plik ARTYKUL.html.

Trzy lustra mogą zgadzać się idealnie, nawet gdy wszystkie pamiętają stan sprzed zmiany. W tym doświadczeniu znamy faktyczny stan i osobno ustawiamy informację dostępną obserwatorom. Każde lustro może użyć jednej z sześciu permutacji oznaczeń. Dla dowolnego scenariusza daje to 216 trójek. Wszystkie można sprawdzić, więc mianownik błędnej zgody jest tutaj dokładny.

W programie rozdzielono poprawność przeliczenia reprezentacji od prawdziwości odczytu. W sześciu scenariuszach wszystkie 1296 cykli się zamknęły. Głosowanie wydało 864 błędne zgody. Dodatkowy punkt odniesienia zatrzymał błędną zgodę, gdy pokazywał faktyczny stan, oraz wstrzymał wykonanie przy braku danych lub dawnej epoce. W jednym scenariuszu sam punkt odniesienia podał złą wartość i właściwą epokę. Wszystkie 216 ustawień doprowadziło wtedy do błędnej zgody bramki.

![Błędne zgody bramki przy wspólnym nieaktualnym odczycie](wynik.svg)

*MIR-CYC · wyniki-modelu.json · scenarios. Liczba błędnych zgód wśród 216 ustawień w każdym z czterech scenariuszy.*

![Sześć scenariuszy głosowania i bramki](../../m7-od-luster-do-ksiegi/figury/01-model-luster.svg)

Ten przypadek wyznacza granicę dalszej implementacji. Księga może ponownie sprawdzić, kto ustalił źródło i do której generacji należy zgoda. Pozostaje osobne pytanie o prawdziwość danych tego źródła. Poniższe odsyłacze prowadzą do warunków i wyniku każdego z sześciu scenariuszy, a późniejsza walidacja M7 pokazuje, którą własność rzeczywiście sprawdzono w działającym kodzie.

## Doświadczenia i materiały

- [MIR-CYC · Teoria luster i cyklometr semantyczny](../../../badania/meta-bom/stages/20261203/experiments/MIR-CYC/WRITEUP.md) — odtworzono.

## Źródła i odtworzenie

[Koncepcja i formalizacja procesu](../../../badania/meta-bom/README.md) · [Manifest rodziny](../../../badania/meta-bom/stages/20261203/threads/MODEL-LUSTER/MANIFEST.json) · [Procedura odtworzenia](../../../badania/meta-bom/stages/20261203/REPRODUCIBILITY.md) · [Braki i ograniczenia](../../../badania/meta-bom/stages/20261203/MISSING_ARTIFACTS.json).

[Pobierz rzeczywisty pakiet MODEL-LUSTER w ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_MODEL-LUSTER.zip). Rozmiar 13 258 B. SHA-256 `3079403ba906e479ee5a83e161c3ec676529384e4f053338372dd57ff52f8933`.

[Pokwitowanie pobrania](../../../badania/meta-bom/receipts/20261203-v1/RELEASE_DOWNLOADS.json) · [Synteza i dwa wdrożone mechanizmy M7](../../m7-od-luster-do-ksiegi/README.md).
