# Niezależne dopasowanie wejść przed zmianą i po niej

*TX-PAIRS · TRANSAKCJE · źródło z 2026-12-03.*

## Czy w kampaniach przed zmianą i po niej porównano rzeczywiście te same przypadki?

Niezależny czytnik przeszedł równolegle przez cztery pary skompresowanych tabel. Porównywał identyfikator i skrót wejściowy dla każdej pary wierszy.

W rezerwacjach, M7, robocie i sklepie sprawdzono po 500 000 par. W każdej domenie licznik rozbieżności identyfikatora lub skrótu wyniósł zero.

![Wielkości zapisane w materiale dla TX-PAIRS](wynik-writeupu.svg)

## Zakres wniosku

Status RECOUNTED opisuje ponowny odczyt zapisanych danych. Nie oznacza kolejnego wykonania dwóch milionów operacji przez zasób. Ponownie przeliczono istniejące wiersze.

## Osobne próby

- [Rezerwacje przed poprawką i po niej](proby/booking.md)
- [Mandaty M7 przed poprawką i po niej](proby/m7.md)
- [Robot przed poprawką i po niej](proby/robot.md)
- [Sklep przed poprawką i po niej](proby/shop.md)

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-TX-PAIRS`. Przebieg odniesienia `RUN-TX-PAIRS-SOURCE`.

[cztery tabele domen](results/paired_audit.json) · `E-TX-PAIRS-1` · SHA-256 `cb9fb66ed25599116d7ded3a8d5f2293f6b9447c22b693b4ad1f91c4ca56c932`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/recount.py) · [Zapis wyników](results/paired_audit.json).

[Ilustrowany artykuł pakietu TRANSAKCJE](../../../../../../artykuły/meta-bom-pakiety-20261203/transakcje/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_TRANSAKCJE.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
