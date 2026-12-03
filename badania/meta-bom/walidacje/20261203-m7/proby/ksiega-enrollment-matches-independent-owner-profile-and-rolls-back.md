# Niezgodna polityka lub źródło

*M7-ANCHOR-20261203--ksiega-enrollment-matches-independent-owner-profile-and-rolls-back · część M7-ANCHOR-20261203.*

## Czy deklaracja poprawna dla kontrolera wystarcza do dopuszczenia przez zasób?

Osobno zmieniono identyfikator polityki i źródło właściciela. Po obu nieudanych próbach sprawdzono tabelę mandatów oraz księgę.

Obie próby zakończyły się wyjątkiem dopuszczenia. W tabeli nie pozostał mandat, a obserwacja wykazała ABSENT.

![Odczyt osobnej próby dla M7-ANCHOR-20261203--ksiega-enrollment-matches-independent-owner-profile-and-rolls-back](ksiega-enrollment-matches-independent-owner-profile-and-rolls-back-wynik.svg)

## Co sprawdza ta próba

Wynik dotyczy wskazanej metody uruchomionej na syntetycznej księdze SQLite i przypiętej rewizji.

## Dowód

Twierdzenie `W-M7-ANCHOR-20261203--ksiega-enrollment-matches-independent-owner-profile-and-rolls-back` · przebieg `LINUX-METODY-2026-12-03T12:57:54.071010+00:00` · status `PASS`.

[test_ledger.ResourceTests.test_enrollment_matches_independent_owner_profile_and_rolls_back](../METODY-TESTOW.json) · `E-M7-ANCHOR-20261203--ksiega-enrollment-matches-independent-owner-profile-and-rolls-back-1` · SHA-256 `b4ee7eaab91654accf7008ccaa3614d02abdb953f5b635d8c05867b5ba25ce78`.

[test_enrollment_matches_independent_owner_profile_and_rolls_back](https://github.com/DonkeyJJLove/meta-bom-ai/blob/af10c955310b09ec11c5acd89cd2b16b1c2083fc/przyklady/ksiega-m7/test_ledger.py) · `E-M7-ANCHOR-20261203--ksiega-enrollment-matches-independent-owner-profile-and-rolls-back-2` · SHA-256 `d3350ca5dd0f69e71cf13664e921ed66992b9631a4ee7dcc41e666d872491ebb`.

[Badanie nadrzędne](../README.md) · [Artykuł z ilustracjami](../../../../../artykuły/m7-od-luster-do-ksiegi/README.md) · [Proces badawczy](../../../README.md).
