# Ile mówi wynik, gdy znika pochodzenie świadectwa?

*Pakiet FINANSE · etap do 3 grudnia 2026 r.*

**[Pobierz artykuł z rycinami i opisami prób do czytania offline](../../../badania/meta-bom/stages/20261203/threads/FINANSE/ARTYKUL.zip?raw=1)**. Po rozpakowaniu otwórz plik ARTYKUL.html.

Czy zapis świadczy o określonym przebiegu sprawy, czy jedynie pasuje do kilku możliwych interpretacji? W tej symulacji cztery konkurencyjne hipotezy otrzymały po 12 000 sztucznych przykładów. Zmiana kontekstu lub usunięcie informacji o pochodzeniu materiału pozwala sprawdzić, od czego rzeczywiście zależy decyzja. Autor zachował rozkłady, ziarno, generator oraz tabelę prób mutacyjnych.

W 48 000 przykładów osobno oceniano klasyfikację przypadku i warunek wykorzystania go jako świadectwa. Przed usunięciem informacji o pochodzeniu bramka dopuściła 8373 przypadki prawdziwie dodatnie w przyjętym modelu. Po usunięciu pochodzenia licznik spadł do zera. Przeszło osiem testów mutacji. Wykres zestawia te dwa odczyty tego samego licznika. Liczba dopuszczeń nie określa samodzielnie czułości bez mianownika klasy.

![Co zmienia usunięcie pochodzenia świadectwa?](wynik.svg)

*FIN-MUT · wyniki_symulacji.json · metrics. Liczba prawdziwie dodatnich przykładów dopuszczonych przez bramkę.*

Taki test można odtworzyć, utrzymując przykłady i prawdę modelu oraz zmieniając wyłącznie badany element świadectwa. Wartość doświadczenia polega na tym, że znamy dokładny moment utraty podstawy dowodowej. Wnioski o motywach osób albo o rzeczywistych zdarzeniach wymagałyby osobnego materiału, dla którego pochodzenie i rozkład hipotez można zweryfikować.

## Doświadczenia i materiały

- [FIN-MUT · Mutacje semantyczne w próbach finansowych](../../../badania/meta-bom/stages/20261203/experiments/FIN-MUT/WRITEUP.md) — materiał źródłowy.

## Źródła i odtworzenie

[Koncepcja i formalizacja procesu](../../../badania/meta-bom/README.md) · [Manifest rodziny](../../../badania/meta-bom/stages/20261203/threads/FINANSE/MANIFEST.json) · [Procedura odtworzenia](../../../badania/meta-bom/stages/20261203/REPRODUCIBILITY.md) · [Braki i ograniczenia](../../../badania/meta-bom/stages/20261203/MISSING_ARTIFACTS.json).

[Pobierz rzeczywisty pakiet FINANSE w ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_FINANSE.zip). Rozmiar 29 961 B. SHA-256 `eed51ed73dd9432f07f8e0dd7c70e80d245af9c267ddff97aeb9c48e24436aa7`.

[Pokwitowanie pobrania](../../../badania/meta-bom/receipts/20261203-v1/RELEASE_DOWNLOADS.json) · [Synteza i dwa wdrożone mechanizmy M7](../../m7-od-luster-do-ksiegi/README.md).
