# Milion przypadków po zmianie wersji

*TX-1M-120 · TRANSAKCJE · źródło z 2026-11-28.*

## Które klasy skutków zmieniły się po aktualizacji do wersji 1.2.0?

Odczytano macierze przejść wyników z archiwum miliona wierszy. Interpretacja wymaga rozdzielenia rodzin dyspozycji.

Dla rodziny orders źródło wykazuje między innymi 12 500 przejść z detected_after do prevented. W rezerwacjach występuje też 12 500 przejść z missed do prevented.

![Wielkości zapisane w materiale dla TX-1M-120](wynik-writeupu.svg)

## Zakres wniosku

Liczba przejść jednej rodziny nie jest odsetkiem całej kampanii. Nowego wykonania miliona spraw nie przeprowadzono w tym etapie. W archiwizacji v1 zachowano źródło bez ponownego wykonania tej kampanii.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-TX-1M-120`. Przebieg odniesienia `RUN-TX-1M-120-SOURCE`.

[milion.json](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_TRANSAKCJE.zip) · `E-TX-1M-120-1` · SHA-256 `2764bdf04e7ee0a944d5411611b43d5a038729acfa1bfbac79d53c2287ccdfdf`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md).

[Ilustrowany artykuł pakietu TRANSAKCJE](../../../../../../artykuły/meta-bom-pakiety-20261203/transakcje/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_TRANSAKCJE.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
