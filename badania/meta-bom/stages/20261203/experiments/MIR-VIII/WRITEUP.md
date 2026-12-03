# Przewidywanie zależności

*MIR-VIII · LUSTRA · źródło z 2026-12-03.*

## Czy mapa zależności przewiduje późniejszy problem, jeżeli zachowamy tylko zgodność statystyczną odczytów?

Użyto osobnych zbiorów treningowych, kalibracyjnych i testowych. W kontroli negatywnej usunięto zgodność przypisania pomiaru do zasobu.

Po zniszczeniu przypisania wariant grafowy miał AUC 0,5 na 30 000 spraw. W tym zestawie było 8347 przykładów dodatnich.

![Wielkości zapisane w doświadczeniu dla MIR-VIII](wynik-writeupu.svg)

## Zakres wniosku

Wynik dotyczy jednej kontroli negatywnej. Ocena zwykłego działania oraz pracy przy innym szumie wymaga odczytu odpowiadających im grup. Odtworzono w zakresie porównania zapisanego w manifeście.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-MIR-VIII`. Przebieg odniesienia `RECHECK-20261203-VIII`.

[controls.resource_alignment_destroyed.graph](results/summary.json) · `E-MIR-VIII-1` · SHA-256 `b8b02097cead736a254d20069af2812d513b8d0243e747e237b27c8d0725fa14`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/lab.py) · [Zapis wyników](results/summary.json).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
