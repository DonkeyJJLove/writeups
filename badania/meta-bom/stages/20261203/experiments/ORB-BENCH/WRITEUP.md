# Pomiar kosztu przeszukiwania na danych syntetycznych

*ORB-BENCH · LUSTRA · źródło z 2026-12-02.*

## Ile wniosków o koszcie porównywanych obliczeń można uzyskać ze sztucznego korpusu liczb?

Porównano wykonania metod na wygenerowanych danych i zapisano osobno koszt przygotowania wspólnych struktur oraz liczność różnych wejść.

W tabeli podsumowującej są 2 000 000 prób i 1 621 523 różne moduły o długości 31 lub 32 bitów. Powtórzenie wejścia wpływa na interpretację median i całkowitego kosztu.

![Wielkości zapisane w materiale dla ORB-BENCH](wynik-writeupu.svg)

## Zakres wniosku

To benchmark małych liczb. Weryfikacji prawdziwych kluczy kryptograficznych ani kosztu dla nich nie obejmował. W archiwizacji v1 zachowano źródło bez ponownego wykonania tej kampanii.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-ORB-BENCH`. Przebieg odniesienia `RUN-ORB-BENCH-SOURCE`.

[rsa_orbit_benchmark.json](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · `E-ORB-BENCH-1` · SHA-256 `9a6098f3bf0d33bc9a7319f89f774c1f374b213de39ec591011d11ad8d401f4d`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
