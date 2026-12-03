# Podpis sprawdzony przy księgowaniu

*M7-ANCHOR-20261203--prowizja-posting-rechecks-the-enrolled-authority-and-exact-case · część M7-ANCHOR-20261203.*

## Czy poprawny certyfikat jest ponownie sprawdzany podczas wykonania?

Po instalacji prawidłowego certyfikatu zarejestrowano wywołania weryfikatora oraz odczytano wpisy i odpowiedź na ponowienie.

Nowa wersja sprawdziła klucz i dane sprawy. Odczyt wykazał 200 jednostek dla odbiorcy i 2 prowizji. Ponowienie oddało identyfikatory tych samych dwóch wpisów. W porównaniu identycznego pliku testowego starsza rewizja dała FAIL, a nowa PASS.

![Odczyt osobnej próby dla M7-ANCHOR-20261203--prowizja-posting-rechecks-the-enrolled-authority-and-exact-case](prowizja-posting-rechecks-the-enrolled-authority-and-exact-case-wynik.svg)

## Co sprawdza ta próba

Wynik dotyczy wskazanej metody uruchomionej na syntetycznej księdze SQLite i przypiętej rewizji.

## Dowód

Twierdzenie `W-M7-ANCHOR-20261203--prowizja-posting-rechecks-the-enrolled-authority-and-exact-case` · przebieg `LINUX-METODY-2026-12-03T12:57:54.071496+00:00` · status `PASS`.

[transakcje.test_autoryzacji_prowizji.TestFeeGate.test_posting_rechecks_the_enrolled_authority_and_exact_case](../METODY-TESTOW.json) · `E-M7-ANCHOR-20261203--prowizja-posting-rechecks-the-enrolled-authority-and-exact-case-1` · SHA-256 `b4ee7eaab91654accf7008ccaa3614d02abdb953f5b635d8c05867b5ba25ce78`.

[test_posting_rechecks_the_enrolled_authority_and_exact_case](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/81c1b31e627cfc73b075a70aa0a9ae6700ef812d/transakcje/test_autoryzacji_prowizji.py) · `E-M7-ANCHOR-20261203--prowizja-posting-rechecks-the-enrolled-authority-and-exact-case-2` · SHA-256 `f41f07afdcca21e018f7116ea3239bf767a0ba9100593874f860be12845b35df`.

[test_posting_rechecks_the_enrolled_authority_and_exact_case](../KONTROLE-POROWNAWCZE.json) · `E-M7-ANCHOR-20261203--prowizja-posting-rechecks-the-enrolled-authority-and-exact-case-3` · SHA-256 `fd063d0a43ce0c7c14ee09c33a7fca00b9952b228aeafaed5d1f94a6571720e6`.

[Badanie nadrzędne](../README.md) · [Artykuł z ilustracjami](../../../../../artykuły/m7-od-luster-do-ksiegi/README.md) · [Proces badawczy](../../../README.md).
