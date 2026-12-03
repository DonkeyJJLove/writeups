# Oczekujący mandat w starej bazie

*M7-ANCHOR-20261203--ksiega-historical-pending-mandate-requires-fresh-enrollment · część M7-ANCHOR-20261203.*

## W jakim momencie historyczna dyspozycja może po raz pierwszy zmienić zasób?

Przygotowano bazę starego schematu z oczekującym mandatem. Właściciel dwukrotnie zainicjalizował bazę i dopiero później ponownie dopuścił dyspozycję.

Po migracji wystąpiły DENY i ABSENT. Po dopuszczeniu przez właściciela odnotowano COMMITTED i VERIFIED.

![Odczyt osobnej próby dla M7-ANCHOR-20261203--ksiega-historical-pending-mandate-requires-fresh-enrollment](ksiega-historical-pending-mandate-requires-fresh-enrollment-wynik.svg)

## Co sprawdza ta próba

Wynik dotyczy wskazanej metody uruchomionej na syntetycznej księdze SQLite i przypiętej rewizji.

## Dowód

Twierdzenie `W-M7-ANCHOR-20261203--ksiega-historical-pending-mandate-requires-fresh-enrollment` · przebieg `LINUX-METODY-2026-12-03T12:57:54.071010+00:00` · status `PASS`.

[test_ledger.ResourceTests.test_historical_pending_mandate_requires_fresh_enrollment](../METODY-TESTOW.json) · `E-M7-ANCHOR-20261203--ksiega-historical-pending-mandate-requires-fresh-enrollment-1` · SHA-256 `b4ee7eaab91654accf7008ccaa3614d02abdb953f5b635d8c05867b5ba25ce78`.

[test_historical_pending_mandate_requires_fresh_enrollment](https://github.com/DonkeyJJLove/meta-bom-ai/blob/af10c955310b09ec11c5acd89cd2b16b1c2083fc/przyklady/ksiega-m7/test_ledger.py) · `E-M7-ANCHOR-20261203--ksiega-historical-pending-mandate-requires-fresh-enrollment-2` · SHA-256 `d3350ca5dd0f69e71cf13664e921ed66992b9631a4ee7dcc41e666d872491ebb`.

[Badanie nadrzędne](../README.md) · [Artykuł z ilustracjami](../../../../../artykuły/m7-od-luster-do-ksiegi/README.md) · [Proces badawczy](../../../README.md).
