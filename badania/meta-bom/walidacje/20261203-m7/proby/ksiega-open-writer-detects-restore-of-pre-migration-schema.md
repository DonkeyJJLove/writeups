# Przywrócenie starego schematu przy otwartym połączeniu

*M7-ANCHOR-20261203--ksiega-open-writer-detects-restore-of-pre-migration-schema · część M7-ANCHOR-20261203.*

## Czy wcześniej otwarty wykonawca zauważa przywrócenie obrazu sprzed migracji?

Po otwarciu połączenia podstawiono własną kopię wcześniejszego schematu i sprawdzono oba wejścia do zapisu w laboratoryjnej księdze.

SQLite odmówił wpisu, zwykła operacja zwróciła DENY, a czytnik stwierdził ABSENT. Pełny powrót całej infrastruktury do starej, spójnej generacji jest osobnym zagadnieniem.

![Odczyt osobnej próby dla M7-ANCHOR-20261203--ksiega-open-writer-detects-restore-of-pre-migration-schema](ksiega-open-writer-detects-restore-of-pre-migration-schema-wynik.svg)

## Co sprawdza ta próba

Wynik dotyczy wskazanej metody uruchomionej na syntetycznej księdze SQLite i przypiętej rewizji.

## Dowód

Twierdzenie `W-M7-ANCHOR-20261203--ksiega-open-writer-detects-restore-of-pre-migration-schema` · przebieg `LINUX-METODY-2026-12-03T12:57:54.071010+00:00` · status `PASS`.

[test_ledger.ResourceTests.test_open_writer_detects_restore_of_pre_migration_schema](../METODY-TESTOW.json) · `E-M7-ANCHOR-20261203--ksiega-open-writer-detects-restore-of-pre-migration-schema-1` · SHA-256 `b4ee7eaab91654accf7008ccaa3614d02abdb953f5b635d8c05867b5ba25ce78`.

[test_open_writer_detects_restore_of_pre_migration_schema](https://github.com/DonkeyJJLove/meta-bom-ai/blob/af10c955310b09ec11c5acd89cd2b16b1c2083fc/przyklady/ksiega-m7/test_ledger.py) · `E-M7-ANCHOR-20261203--ksiega-open-writer-detects-restore-of-pre-migration-schema-2` · SHA-256 `d3350ca5dd0f69e71cf13664e921ed66992b9631a4ee7dcc41e666d872491ebb`.

[Badanie nadrzędne](../README.md) · [Artykuł z ilustracjami](../../../../../artykuły/m7-od-luster-do-ksiegi/README.md) · [Proces badawczy](../../../README.md).
