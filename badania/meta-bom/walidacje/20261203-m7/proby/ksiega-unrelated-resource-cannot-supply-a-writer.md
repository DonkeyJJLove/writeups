# Obca baza o zgodnym numerze wersji

*M7-ANCHOR-20261203--ksiega-unrelated-resource-cannot-supply-a-writer · część M7-ANCHOR-20261203.*

## Czy zgodna wartość user_version wystarczy do otwarcia wykonawcy na obcej bazie?

Utworzono osobny zasób SQLite ze zgodną wersją schematu i innym identyfikatorem aplikacji.

Otwieranie połączenia wykonawcy zakończyło się odmową wymagającą inicjalizacji właściciela. Próba dotyczy tożsamości zasobu.

![Odczyt osobnej próby dla M7-ANCHOR-20261203--ksiega-unrelated-resource-cannot-supply-a-writer](ksiega-unrelated-resource-cannot-supply-a-writer-wynik.svg)

## Co sprawdza ta próba

Wynik dotyczy wskazanej metody uruchomionej na syntetycznej księdze SQLite i przypiętej rewizji.

## Dowód

Twierdzenie `W-M7-ANCHOR-20261203--ksiega-unrelated-resource-cannot-supply-a-writer` · przebieg `LINUX-METODY-2026-12-03T12:57:54.071010+00:00` · status `PASS`.

[test_ledger.ResourceTests.test_unrelated_resource_cannot_supply_a_writer](../METODY-TESTOW.json) · `E-M7-ANCHOR-20261203--ksiega-unrelated-resource-cannot-supply-a-writer-1` · SHA-256 `b4ee7eaab91654accf7008ccaa3614d02abdb953f5b635d8c05867b5ba25ce78`.

[test_unrelated_resource_cannot_supply_a_writer](https://github.com/DonkeyJJLove/meta-bom-ai/blob/af10c955310b09ec11c5acd89cd2b16b1c2083fc/przyklady/ksiega-m7/test_ledger.py) · `E-M7-ANCHOR-20261203--ksiega-unrelated-resource-cannot-supply-a-writer-2` · SHA-256 `d3350ca5dd0f69e71cf13664e921ed66992b9631a4ee7dcc41e666d872491ebb`.

[Badanie nadrzędne](../README.md) · [Artykuł z ilustracjami](../../../../../artykuły/m7-od-luster-do-ksiegi/README.md) · [Proces badawczy](../../../README.md).
