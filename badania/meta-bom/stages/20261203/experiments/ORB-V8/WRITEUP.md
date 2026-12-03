# Orbity na danych syntetycznych · V8

*ORB-V8 · LUSTRA · źródło z 2026-12-03.*

## Jak zweryfikować tablice kontroli i wyników, gdy wcześniejsza wersja pliku była nadpisywana?

Osobno przeliczono obserwacje i kontrolę w zachowanych eksportach CSV. Rejestr wskazuje również brak generatora i wcześniejszej wersji tabeli.

W bieżącym results.csv jest 1600 wierszy danych, w control.csv 800. Oba pliki mają osobne sumy kontrolne.

![Wielkości zapisane w materiale dla ORB-V8](wynik-writeupu.svg)

## Zakres wniosku

Tych dwóch mianowników nie łączy się bez znajomości powiązań wierszy. Reprodukcja generowania całego zestawu pozostaje otwarta. W archiwizacji v1 zachowano źródło bez ponownego wykonania tej kampanii.

Rejestr wskazuje m.in. następujący brak. Generator zapisanych pomiarów hybrid i v8, kompletne wyeksportowane wyniki pośrednich wersji orbit.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-ORB-V8`. Przebieg odniesienia `RUN-ORB-V8-SOURCE`.

[rsa_orbit_v8_results.csv](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · `E-ORB-V8-1` · SHA-256 `841fb3809786b62435d71ef1125ad6b2c9222fb48fbb9d004840cae72a3a7bbe`.

[rsa_orbit_v8_control.csv](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · `E-ORB-V8-2` · SHA-256 `c7956b07138b221a45c3c38eb9a9790f208372b699ca00e1a41d45a5edb2a18c`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
