# Wyjście poza katalog hipotez

*MIR-III · LUSTRA · źródło z 2026-12-03.*

## Po czym rozpoznać, że obserwowany proces wyszedł poza katalog hipotez?

W pięciu scenariuszach porównano pięć polityk. Każda kombinacja miała 10 000 prób po 64 obserwacje, przy zadanym szumie i momencie zmiany.

Podczas powtórzenia odtworzono bajtowo tabelę trials.csv. Skrypt nie wygenerował ponownie zapisanego summary.json, dlatego wynik ma status częściowy.

![Wielkości zapisane w doświadczeniu dla MIR-III](wynik-writeupu.svg)

## Zakres wniosku

Zgodność wierszy wspiera wnioski, które można z tych wierszy wyprowadzić. Sam plik historycznego podsumowania ma inną podstawę dowodową. Odtworzenie częściowe. Manifest podaje wynik porównania dla każdego pliku.

Rejestr wskazuje m.in. następujący brak. Skrypt tworzący summary.json etapu III oraz agregaty uzupełniające XIII i XVI.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-MIR-III`. Przebieg odniesienia `RECHECK-20261203-III`.

[summary.json](results/summary.json) · `E-MIR-III-1` · SHA-256 `97e229054d419b1cd3ff0cb10bb751789b75ba7597499614aca0a21e0ffe1f5c`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/mirror_exit.cpp) · [Zapis wyników](results/summary.json).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
