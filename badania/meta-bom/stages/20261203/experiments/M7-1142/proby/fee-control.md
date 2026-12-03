# Poprawna prowizja

*M7-1142--fee-control · część M7-1142.*

## Jak odpowiedź bramki ma się do świadectwa i wyniku wzorcowego w tej grupie?

Użyto przypadku kontrolnego prowizji. Zliczano osobno decyzję, odczyt świadka i klasyfikację przypadku.

W 127 sprawach zapisano COMMITTED, świadek wskazał CONFIRMED. Względem odniesienia wynik oznacza prawidłowy zapis.

![Odczyt osobnej próby dla M7-1142--fee-control](fee-control-wynik.svg)

## Co sprawdza ta próba

Dane są agregatem historycznego ramienia. Powtórzenie z innym znaczeniem świadectwa wymaga jawnego wskazania nowego punktu odniesienia.

## Dowód

Twierdzenie `W-M7-1142--fee-control` · przebieg `RUN-M7-1142-SOURCE` · status `NOT_RUN`.

[scenario = fee_control](../results/wyniki-1142.json) · `E-M7-1142--fee-control-1` · SHA-256 `c85bdea72fcbd7a7929e538cb93db0209ae138e1186dcfe9b513daf4431b05de`.

[Badanie nadrzędne](../WRITEUP.md) · [Artykuł z ilustracjami](../../../../../../../artykuły/meta-bom-pakiety-20261203/artex/README.md) · [Proces badawczy](../../../../../README.md).
