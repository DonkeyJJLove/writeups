# Osiem testów i próg wolnego miejsca

*M7-ANCHOR-20261203--prog-dysku · część M7-ANCHOR-20261203.*

## Czy niepowodzenie ośmiu testów wynikało ze zmiany kodu?

Powtórzono kontrolę w starej rewizji oraz uruchomiono zmienione źródła z katalogiem tymczasowym na woluminie spełniającym próg.

Objaw wystąpił także na bazie. Po zapewnieniu wymaganego miejsca pełny zestaw transakcji przeszedł 139/139.

![Odczyt osobnej próby dla M7-ANCHOR-20261203--prog-dysku](prog-dysku-wynik.svg)

## Co sprawdza ta próba

To ograniczenie środowiska próby. Próg programu pozostał częścią testowanego kontraktu.

## Dowód

Twierdzenie `W-M7-ANCHOR-20261203--prog-dysku` · przebieg `M7-ANCHOR-20261203-LINUX` · status `RECOVERY_OBSERVED`.

[linux.initial_disk_floor_failures i linux.resolved_by](../WYNIKI.json) · `E-M7-ANCHOR-20261203--prog-dysku-1` · SHA-256 `26ee91742d50c3ba5498df2219674dd8b6d7f22e8242a48118b35b7770b08b23`.

[Badanie nadrzędne](../README.md) · [Artykuł z ilustracjami](../../../../../artykuły/m7-od-luster-do-ksiegi/README.md) · [Proces badawczy](../../../README.md).
