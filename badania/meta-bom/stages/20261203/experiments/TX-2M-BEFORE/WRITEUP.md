# Dwa miliony spraw przed poprawką

*TX-2M-BEFORE · TRANSAKCJE · źródło z 2026-11-29.*

## Czy zachowano wejścia potrzebne do uczciwego porównania wersji przed poprawką?

Archiwum sprzed zmiany ma cztery skompresowane tabele domen, protokół, audyt i kontrolę sum. Wspólny późniejszy audyt porównał je z wydaniem po poprawce.

Odtworzono dostęp do tabel sklepu, rezerwacji, M7 i robota. W niezależnym przeliczeniu każda domena dostarczyła 500 000 par wejść do porównania.

![Wielkości zapisane w materiale dla TX-2M-BEFORE](wynik-writeupu.svg)

## Zakres wniosku

Ta pozycja opisuje stronę bazową. Dowód zgodności wejść ma osobny identyfikator TX-PAIRS i wspólny mianownik obu wersji. W archiwizacji v1 zachowano źródło bez ponownego wykonania tej kampanii.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-TX-2M-BEFORE`. Przebieg odniesienia `RUN-TX-2M-BEFORE-SOURCE`.

[pary dla czterech domen](../TX-PAIRS/results/paired_audit.json) · `E-TX-2M-BEFORE-1` · SHA-256 `cb9fb66ed25599116d7ded3a8d5f2293f6b9447c22b693b4ad1f91c4ca56c932`.

[pochodzenie właściwego wydania](manifest.json) · `E-TX-2M-BEFORE-2` · SHA-256 `467a262fb42690d75158e4b222323892dde4b6539ac58eed232faef8db19036f`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md).

[Ilustrowany artykuł pakietu TRANSAKCJE](../../../../../../artykuły/meta-bom-pakiety-20261203/transakcje/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_TRANSAKCJE.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
