# Ponowienie po zaksięgowaniu

*M7-ANCHOR-20261203--ksiega-owner-reprovision-is-idempotent-and-replay-stays-one-payment · część M7-ANCHOR-20261203.*

## Czy identyczne ustawienie właściciela i ponowne przesłanie wykonanej płatności podwaja zapis?

Ponownie nadano ten sam profil, zaksięgowano operację, zmieniono politykę i powtórzono żądanie.

Pierwsza operacja dała COMMITTED, ponowienie REPLAY, a liczba wpisów pozostała równa jeden.

![Odczyt osobnej próby dla M7-ANCHOR-20261203--ksiega-owner-reprovision-is-idempotent-and-replay-stays-one-payment](ksiega-owner-reprovision-is-idempotent-and-replay-stays-one-payment-wynik.svg)

## Co sprawdza ta próba

Wynik dotyczy wskazanej metody uruchomionej na syntetycznej księdze SQLite i przypiętej rewizji.

## Dowód

Twierdzenie `W-M7-ANCHOR-20261203--ksiega-owner-reprovision-is-idempotent-and-replay-stays-one-payment` · przebieg `LINUX-METODY-2026-12-03T12:57:54.071010+00:00` · status `PASS`.

[test_ledger.ResourceTests.test_owner_reprovision_is_idempotent_and_replay_stays_one_payment](../METODY-TESTOW.json) · `E-M7-ANCHOR-20261203--ksiega-owner-reprovision-is-idempotent-and-replay-stays-one-payment-1` · SHA-256 `b4ee7eaab91654accf7008ccaa3614d02abdb953f5b635d8c05867b5ba25ce78`.

[test_owner_reprovision_is_idempotent_and_replay_stays_one_payment](https://github.com/DonkeyJJLove/meta-bom-ai/blob/af10c955310b09ec11c5acd89cd2b16b1c2083fc/przyklady/ksiega-m7/test_ledger.py) · `E-M7-ANCHOR-20261203--ksiega-owner-reprovision-is-idempotent-and-replay-stays-one-payment-2` · SHA-256 `d3350ca5dd0f69e71cf13664e921ed66992b9631a4ee7dcc41e666d872491ebb`.

[Badanie nadrzędne](../README.md) · [Artykuł z ilustracjami](../../../../../artykuły/m7-od-luster-do-ksiegi/README.md) · [Proces badawczy](../../../README.md).
