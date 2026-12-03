# Dwa miliony spraw po poprawce

*TX-2M-AFTER · TRANSAKCJE · źródło z 2026-11-29.*

## Jak powiązać dane po poprawce z odpowiadającymi im sprawami sprzed zmiany?

W pakiecie 1.2.1 obok czterech tabel zapisano wyniki, regresje oraz dane o parowaniu. Identyczność wejścia sprawdza się przed interpretacją klasy wyniku.

Audyt porównujący obie strony uzyskał łącznie 2 000 000 par o zgodnym identyfikatorze i skrócie wejścia. Tabele po poprawce stanowią jeden koniec tego porównania.

![Wielkości zapisane w materiale dla TX-2M-AFTER](wynik-writeupu.svg)

## Zakres wniosku

Zgodność wejść nie oznacza identycznej decyzji ani skutku. Wnioski o tych wielkościach wymagają odpowiednich kolumn. W archiwizacji v1 zachowano źródło bez ponownego wykonania tej kampanii.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-TX-2M-AFTER`. Przebieg odniesienia `RUN-TX-2M-AFTER-SOURCE`.

[pary dla czterech domen](../TX-PAIRS/results/paired_audit.json) · `E-TX-2M-AFTER-1` · SHA-256 `cb9fb66ed25599116d7ded3a8d5f2293f6b9447c22b693b4ad1f91c4ca56c932`.

[pochodzenie właściwego wydania](manifest.json) · `E-TX-2M-AFTER-2` · SHA-256 `fdb82c5c7895194b16df0b448721e311603f2d12b1bafd90a657365f18011037`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md).

[Ilustrowany artykuł pakietu TRANSAKCJE](../../../../../../artykuły/meta-bom-pakiety-20261203/transakcje/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_TRANSAKCJE.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
