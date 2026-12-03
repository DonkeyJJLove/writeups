# Kontrola dla liczb wielkiej precyzji

*ORB-BIGINT · LUSTRA · źródło z 2026-12-03.*

## Czy obserwacje ze sprzętowego zakresu małych liczb da się sprawdzić przy arytmetyce wielkiej precyzji?

Wykonano powtórzenia z ustalonym limitem pracy. Raport rozdziela rozmiary danych, kompletne wiersze i przypadki niezakończone.

Zapisano 432 wiersze pomiarowe na 48 modułach, po trzy powtórzenia metody. Do audytu dostępne są podsumowanie i tabela pomiarowa.

![Wielkości zapisane w materiale dla ORB-BIGINT](wynik-writeupu.svg)

## Zakres wniosku

Przekroczenie budżetu oznacza wynik ocenzurowany przez limit. Nie jest dowodem nieistnienia rozwiązania ani miarą dla systemu kryptograficznego. W archiwizacji v1 zachowano źródło bez ponownego wykonania tej kampanii.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-ORB-BIGINT`. Przebieg odniesienia `RUN-ORB-BIGINT-SOURCE`.

[rsa_orbit_bigint_summary.json](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · `E-ORB-BIGINT-1` · SHA-256 `20061f5796542c7d5dd1ed2bd717c4b7b547d75088c671f48d539fee6db9888b`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
