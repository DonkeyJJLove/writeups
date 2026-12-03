# Obcy podpis podczas decyzji o zapisie

*M7-ANCHOR-20261203--prowizja-negative-verification-at-posting-holds-both-balances-unchanged · część M7-ANCHOR-20261203.*

## Co stwierdzi niezależny czytnik po negatywnym wyniku weryfikacji podpisu?

W próbie kontrolnej weryfikator otrzymał podpis innego wystawcy. Po decyzji odczytano rachunki oddzielnym połączeniem tylko do odczytu.

Wystąpiło DENY bez wpisów. Rachunek źródłowy zachował 100 000 jednostek, a pozostałe trzy po zero. Ponowienie z poprawną weryfikacją powiodło się. W porównaniu identycznego pliku testowego starsza rewizja dała FAIL, a nowa PASS.

![Odczyt osobnej próby dla M7-ANCHOR-20261203--prowizja-negative-verification-at-posting-holds-both-balances-unchanged](prowizja-negative-verification-at-posting-holds-both-balances-unchanged-wynik.svg)

## Co sprawdza ta próba

Wynik dotyczy wskazanej metody uruchomionej na syntetycznej księdze SQLite i przypiętej rewizji.

## Dowód

Twierdzenie `W-M7-ANCHOR-20261203--prowizja-negative-verification-at-posting-holds-both-balances-unchanged` · przebieg `LINUX-METODY-2026-12-03T12:57:54.071496+00:00` · status `PASS`.

[transakcje.test_autoryzacji_prowizji.TestFeeGate.test_negative_verification_at_posting_holds_both_balances_unchanged](../METODY-TESTOW.json) · `E-M7-ANCHOR-20261203--prowizja-negative-verification-at-posting-holds-both-balances-unchanged-1` · SHA-256 `b4ee7eaab91654accf7008ccaa3614d02abdb953f5b635d8c05867b5ba25ce78`.

[test_negative_verification_at_posting_holds_both_balances_unchanged](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/81c1b31e627cfc73b075a70aa0a9ae6700ef812d/transakcje/test_autoryzacji_prowizji.py) · `E-M7-ANCHOR-20261203--prowizja-negative-verification-at-posting-holds-both-balances-unchanged-2` · SHA-256 `f41f07afdcca21e018f7116ea3239bf767a0ba9100593874f860be12845b35df`.

[test_negative_verification_at_posting_holds_both_balances_unchanged](../KONTROLE-POROWNAWCZE.json) · `E-M7-ANCHOR-20261203--prowizja-negative-verification-at-posting-holds-both-balances-unchanged-3` · SHA-256 `fd063d0a43ce0c7c14ee09c33a7fca00b9952b228aeafaed5d1f94a6571720e6`.

[Badanie nadrzędne](../README.md) · [Artykuł z ilustracjami](../../../../../artykuły/m7-od-luster-do-ksiegi/README.md) · [Proces badawczy](../../../README.md).
