# Orbity na danych syntetycznych · V4

*ORB-V4 · LUSTRA · źródło z 2026-12-03.*

## Jak oddzielić koszt inicjalizacji od kosztu pojedynczej próby w kolejnej wersji modelu?

Zmierzono tę samą kolekcję próbek w wielu powtórzeniach. W podsumowaniu oddzielono czas przygotowania, pomiary grup i sprawdzenie pozycji orbit.

Dla 48 próbek i pięciu powtórzeń zachowano 960 pomiarów. Raport ma osobne zestawienia według grup i długości danych.

![Wielkości zapisane w materiale dla ORB-V4](wynik-writeupu.svg)

## Zakres wniosku

Wynik czasowy zależy od implementacji i środowiska. Pięć przebiegów tej samej próbki nie daje pięciu nowych obiektów. W archiwizacji v1 zachowano źródło bez ponownego wykonania tej kampanii.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-ORB-V4`. Przebieg odniesienia `RUN-ORB-V4-SOURCE`.

[rsa_orbit_v4_summary.json](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · `E-ORB-V4-1` · SHA-256 `c37ac3e1ca6f17d5689880d5d161bff5f2e420400414bee226bcc0f731285d40`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
