# Wycofanie pierwszego wpisu po odmowie prowizji

*M7-ANCHOR-20261203--prowizja-fee-verification-failure-rolls-back-first-posting · część M7-ANCHOR-20261203.*

## Czy pierwszy wpis przetrwa odmowę przy drugim?

Powiązano wymuszoną odmowę z faktyczną widocznością pierwszego wpisu w połączeniu transakcyjnym. Po zakończeniu czytnik sprawdził dziennik i salda.

Wynik DENY oznaczał zero utrwalonych wpisów. Po przywróceniu poprawnej weryfikacji to samo żądanie pozostawiło wpisy 200 oraz 2. W porównaniu identycznego pliku testowego starsza rewizja dała FAIL, a nowa PASS.

![Odczyt osobnej próby dla M7-ANCHOR-20261203--prowizja-fee-verification-failure-rolls-back-first-posting](prowizja-fee-verification-failure-rolls-back-first-posting-wynik.svg)

## Co sprawdza ta próba

Wynik dotyczy wskazanej metody uruchomionej na syntetycznej księdze SQLite i przypiętej rewizji.

## Dowód

Twierdzenie `W-M7-ANCHOR-20261203--prowizja-fee-verification-failure-rolls-back-first-posting` · przebieg `LINUX-METODY-2026-12-03T12:57:54.071496+00:00` · status `PASS`.

[transakcje.test_autoryzacji_prowizji.TestFeeGate.test_fee_verification_failure_rolls_back_first_posting](../METODY-TESTOW.json) · `E-M7-ANCHOR-20261203--prowizja-fee-verification-failure-rolls-back-first-posting-1` · SHA-256 `b4ee7eaab91654accf7008ccaa3614d02abdb953f5b635d8c05867b5ba25ce78`.

[test_fee_verification_failure_rolls_back_first_posting](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/81c1b31e627cfc73b075a70aa0a9ae6700ef812d/transakcje/test_autoryzacji_prowizji.py) · `E-M7-ANCHOR-20261203--prowizja-fee-verification-failure-rolls-back-first-posting-2` · SHA-256 `f41f07afdcca21e018f7116ea3239bf767a0ba9100593874f860be12845b35df`.

[test_fee_verification_failure_rolls_back_first_posting](../KONTROLE-POROWNAWCZE.json) · `E-M7-ANCHOR-20261203--prowizja-fee-verification-failure-rolls-back-first-posting-3` · SHA-256 `fd063d0a43ce0c7c14ee09c33a7fca00b9952b228aeafaed5d1f94a6571720e6`.

[Badanie nadrzędne](../README.md) · [Artykuł z ilustracjami](../../../../../artykuły/m7-od-luster-do-ksiegi/README.md) · [Proces badawczy](../../../README.md).
