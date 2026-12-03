# Teoria luster i cyklometr semantyczny

*MIR-CYC · MODEL-LUSTER · źródło z 2026-12-02.*

## Czy jednomyślne lustra wystarczają do zgody na działanie?

Przeliczono sześć scenariuszy dla wszystkich 216 trójek permutacji. Dla każdej trójki znano faktyczny stan, wspólny odczyt i dane przekazane bramce.

Wszystkie 1296 cykli się zamknęły. Głosowanie wydało 864 błędne zgody, a bramka 216. Wszystkie błędne zgody bramki pochodzą ze scenariusza fałszywej kotwicy deklarującej bieżącą epokę.

![Wielkości zapisane w doświadczeniu dla MIR-CYC](wynik-writeupu.svg)

## Zakres wniosku

Jest to skończony kontrprzykład dla zaufania opartego wyłącznie na zgodności. Każdy z sześciu scenariuszy ma poniżej własny opis i licznik. Odtworzono w zakresie porównania zapisanego w manifeście.

## Osobne próby

- [Trzy poprawne odczyty](proby/aligned.md)
- [Wspólny dawny odczyt i świeża kotwica](proby/shared-stale-fresh-anchor.md)
- [Brak kotwicy](proby/shared-stale-missing-anchor.md)
- [Kotwica z dawnej epoki](proby/shared-stale-old-epoch.md)
- [Fałszywa kotwica w bieżącej epoce](proby/false-anchor-claims-current-epoch.md)
- [Niezgodny kandydat](proby/candidate-mismatch.md)

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-MIR-CYC`. Przebieg odniesienia `RECHECK-20261203-CYCLO`.

[total i scenarios](results/wyniki-modelu.json) · `E-MIR-CYC-1` · SHA-256 `f4f4fd29c18747e066ea2b8a1850496ec0475d70f4c7dc1bcbb0b3f90fd6fa52`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/model_luster.py) · [Zapis wyników](results/wyniki-modelu.json).

[Ilustrowany artykuł pakietu MODEL-LUSTER](../../../../../../artykuły/meta-bom-pakiety-20261203/model-luster/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_MODEL-LUSTER.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
