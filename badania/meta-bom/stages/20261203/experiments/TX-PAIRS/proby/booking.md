# Rezerwacje przed poprawką i po niej

*TX-PAIRS--booking · część TX-PAIRS.*

## Czy obie tabele domeny zawierają te same wejścia w tym samym porządku?

Czytnik zestawił kolejne wiersze z dwóch skompresowanych tabel. Dla każdej pary porównał identyfikator oraz skrót wejścia.

Sprawdzono 500 000 par. Rozbieżności identyfikatora lub skrótu wyniosły 0.

![Odczyt osobnej próby dla TX-PAIRS--booking](booking-wynik.svg)

## Co sprawdza ta próba

Miara dotyczy zgodności danych wejściowych. Rezultat wykonawcy i skuteczność kontroli wymagają odrębnej obserwacji.

## Dowód

Twierdzenie `W-TX-PAIRS--booking` · przebieg `RECOUNT-20261203-TX-PAIRS` · status `RECOUNTED`.

[dane/booking.csv.gz](../results/paired_audit.json) · `E-TX-PAIRS--booking-1` · SHA-256 `cb9fb66ed25599116d7ded3a8d5f2293f6b9447c22b693b4ad1f91c4ca56c932`.

[Badanie nadrzędne](../WRITEUP.md) · [Artykuł z ilustracjami](../../../../../../../artykuły/meta-bom-pakiety-20261203/transakcje/README.md) · [Proces badawczy](../../../../../README.md).
