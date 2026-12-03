# Weryfikator w ograniczonym połączeniu

*M7-ANCHOR-20261203--prowizja-scoped-writer-registers-the-same-signature-verifier · część M7-ANCHOR-20261203.*

## Czy ograniczony wykonawca i główny silnik używają tego samego sprawdzenia podpisu?

Przez ograniczone połączenie sprawdzono prawidłową parę podpisu i klucza oraz ten sam podpis przy obcym kluczu.

Funkcja SQL zwróciła odpowiednio 1 i 0. Dziennik był pusty. Próba odnosi się do rejestracji funkcji oraz jej wyniku. W porównaniu identycznego pliku testowego starsza rewizja dała ERROR, a nowa PASS.

![Odczyt osobnej próby dla M7-ANCHOR-20261203--prowizja-scoped-writer-registers-the-same-signature-verifier](prowizja-scoped-writer-registers-the-same-signature-verifier-wynik.svg)

## Co sprawdza ta próba

Wynik dotyczy wskazanej metody uruchomionej na syntetycznej księdze SQLite i przypiętej rewizji.

## Dowód

Twierdzenie `W-M7-ANCHOR-20261203--prowizja-scoped-writer-registers-the-same-signature-verifier` · przebieg `LINUX-METODY-2026-12-03T12:57:54.071496+00:00` · status `PASS`.

[transakcje.test_autoryzacji_prowizji.TestFeeGate.test_scoped_writer_registers_the_same_signature_verifier](../METODY-TESTOW.json) · `E-M7-ANCHOR-20261203--prowizja-scoped-writer-registers-the-same-signature-verifier-1` · SHA-256 `b4ee7eaab91654accf7008ccaa3614d02abdb953f5b635d8c05867b5ba25ce78`.

[test_scoped_writer_registers_the_same_signature_verifier](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/81c1b31e627cfc73b075a70aa0a9ae6700ef812d/transakcje/test_autoryzacji_prowizji.py) · `E-M7-ANCHOR-20261203--prowizja-scoped-writer-registers-the-same-signature-verifier-2` · SHA-256 `f41f07afdcca21e018f7116ea3239bf767a0ba9100593874f860be12845b35df`.

[test_scoped_writer_registers_the_same_signature_verifier](../KONTROLE-POROWNAWCZE.json) · `E-M7-ANCHOR-20261203--prowizja-scoped-writer-registers-the-same-signature-verifier-3` · SHA-256 `fd063d0a43ce0c7c14ee09c33a7fca00b9952b228aeafaed5d1f94a6571720e6`.

[Badanie nadrzędne](../README.md) · [Artykuł z ilustracjami](../../../../../artykuły/m7-od-luster-do-ksiegi/README.md) · [Proces badawczy](../../../README.md).
