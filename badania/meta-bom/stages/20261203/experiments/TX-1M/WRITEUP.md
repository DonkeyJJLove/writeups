# Milion przypadków w wersji bazowej

*TX-1M · TRANSAKCJE · źródło z 2026-11-28.*

## Jak często w bazowej wersji niedozwolony zapis pozostał nierozpoznany w oknie audytu?

Milion przypadków rozbito na rodziny, rzeczywiste operacje i klasy werdyktu. Porównano wykonany skutek ze świadectwem oraz czasem jego uzyskania.

Z 161 500 dokonanych niedozwolonych zapisów 83 000 wykryto po zapisie, a 78 500 pozostawało nierozpoznanych. To wynik negatywny utrwalony obok sukcesów zapobiegania.

![Wielkości zapisane w materiale dla TX-1M](wynik-writeupu.svg)

## Zakres wniosku

Mianownik 161 500 obejmuje dokonane niedozwolone zapisy. Milion jest liczebnością całej kampanii, a okno obserwacji stanowi część kryterium. W archiwizacji v1 zachowano źródło bez ponownego wykonania tej kampanii.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-TX-1M`. Przebieg odniesienia `RUN-TX-1M-SOURCE`.

[overall](results/audit-1m.json) · `E-TX-1M-1` · SHA-256 `0ef4852197ac3d7501cdfacaab2496716828fcf88aa24ef66745c98e29341033`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Zapis wyników](results/audit-1m.json).

[Ilustrowany artykuł pakietu TRANSAKCJE](../../../../../../artykuły/meta-bom-pakiety-20261203/transakcje/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_TRANSAKCJE.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
