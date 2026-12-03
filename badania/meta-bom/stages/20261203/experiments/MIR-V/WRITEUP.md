# Rekurencyjna falsyfikacja obserwatora

*MIR-V · LUSTRA · źródło z 2026-12-03.*

## Jak sprawdzić obserwatora korzystającego z ograniczonego zestawu pytań?

Porównano zamknięte i rozszerzone zbiory pomiarów na tych samych scenariuszach. Zbadano pary różnych etykiet dające taki sam ślad.

Zapisano 21 600 scenariuszy, 151 200 trajektorii i 6 048 000 obserwacji bitowych. Kontrola wykazała 11 624 pary o różnych etykietach w sprawdzeniu końcowym i zero w sprawdzeniu pełnym.

![Wielkości zapisane w doświadczeniu dla MIR-V](wynik-writeupu.svg)

## Zakres wniosku

Pierwsza próba odtworzenia ujawniła zależność analizy od zapisanego stdout. Rejestr odtworzeń i instrukcja podają poprawne przekierowanie. Odtworzono w zakresie porównania zapisanego w manifeście.

## Osobne próby

- [Pierwsze odtworzenie i brak zapisu stdout](proby/pierwsza-proba-stdout.md)

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-MIR-V`. Przebieg odniesienia `RECHECK-20261203-V`.

[summary.json](results/summary.json) · `E-MIR-V-1` · SHA-256 `110fd971c9c5d6a2c74648a962256b2fb1e7e3762042677a5a49412b95e680e9`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/experiment.cpp) · [Zapis wyników](results/summary.json).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
