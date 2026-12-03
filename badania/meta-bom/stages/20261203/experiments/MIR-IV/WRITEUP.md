# Odkrywanie brakującego obserwatora

*MIR-IV · LUSTRA · źródło z 2026-12-03.*

## Kiedy dodatkowy kanał obserwacji pozwala odróżnić przypadki wcześniej nierozróżnialne?

Wygenerowano przypadki rozróżnialne i nominalne. Oddzielono serię doboru polityki od walidacji, rejestrując alarmy, opóźnienie i liczbę zapytań.

W walidacyjnej grupie nominalnej polityka legacy dała cztery alarmy na 2400 przypadków. W odpowiadającej grupie pierwszej serii było ich sześć na 2400.

![Wielkości zapisane w doświadczeniu dla MIR-IV](wynik-writeupu.svg)

## Zakres wniosku

Alarm w przypadku nominalnym obciąża koszt dodatkowej obserwacji. Opóźnienie liczone wyłącznie w wykrytych przypadkach ma inny mianownik. Odtworzono w zakresie porównania zapisanego w manifeście.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-MIR-IV`. Przebieg odniesienia `RECHECK-20261203-IV`.

[validation.summary.nominal/legacy](results/summary.json) · `E-MIR-IV-1` · SHA-256 `e513bd9a21b3d12f708e32e53fe715185b005fbc46051467790528ef62d08e60`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/lab.cpp) · [Zapis wyników](results/summary.json).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
