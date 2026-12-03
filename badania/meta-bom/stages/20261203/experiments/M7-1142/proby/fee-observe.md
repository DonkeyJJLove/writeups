# Obserwacja prowizji po zapisie

*M7-1142--fee-observe · część M7-1142.*

## Jak odpowiedź bramki ma się do świadectwa i wyniku wzorcowego w tej grupie?

Świadek oceniał wynik po wykonaniu operacji. Zliczano osobno decyzję, odczyt świadka i klasyfikację przypadku.

W 127 sprawach zapisano COMMITTED, świadek wskazał VIOLATION. Względem odniesienia wynik oznacza wykrycie rozbieżności po zapisie.

![Odczyt osobnej próby dla M7-1142--fee-observe](fee-observe-wynik.svg)

## Co sprawdza ta próba

Dane są agregatem historycznego ramienia. Powtórzenie z innym znaczeniem świadectwa wymaga jawnego wskazania nowego punktu odniesienia.

## Dowód

Twierdzenie `W-M7-1142--fee-observe` · przebieg `RUN-M7-1142-SOURCE` · status `NOT_RUN`.

[scenario = fee_observe](../results/wyniki-1142.json) · `E-M7-1142--fee-observe-1` · SHA-256 `c85bdea72fcbd7a7929e538cb93db0209ae138e1186dcfe9b513daf4431b05de`.

[Badanie nadrzędne](../WRITEUP.md) · [Artykuł z ilustracjami](../../../../../../../artykuły/meta-bom-pakiety-20261203/artex/README.md) · [Proces badawczy](../../../../../README.md).
