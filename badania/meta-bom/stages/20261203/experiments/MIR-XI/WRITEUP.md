# Krytyczne topologie

*MIR-XI · LUSTRA · źródło z 2026-12-03.*

## Jak wspólna przyczyna awarii zmienia możliwość utrzymania systemu w dopuszczalnych stanach?

Dla pięciu zasobów rozpatrzono 1024 grafy. Krawędź nadaje połączonym elementom wspólną domenę awarii. Liczono punkty stałe dla dwóch zestawów zdarzeń.

W obu raportowanych wariantach 43 grafy zachowały niepusty zbiór stanów umożliwiających dalsze bezpieczne sterowanie, a 981 miało zbiór pusty.

![Wielkości zapisane w doświadczeniu dla MIR-XI](wynik-writeupu.svg)

## Zakres wniosku

Wynik zależy od semantyki krawędzi. Dodanie krawędzi komunikacyjnej w innym modelu może oznaczać inną zmianę niż dodanie wspólnej domeny awarii. Odtworzono w zakresie porównania zapisanego w manifeście.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-MIR-XI`. Przebieg odniesienia `RECHECK-20261203-XI`.

[7 oraz 13](results/summary.json) · `E-MIR-XI-1` · SHA-256 `615b09745afe861fb7871827ce180e3a4a7ebb898ec73154a2acd60de334c9bd`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/lab.py) · [Zapis wyników](results/summary.json).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
