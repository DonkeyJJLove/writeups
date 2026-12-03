# Interwencje kontrfaktyczne

*MIR-IX · LUSTRA · źródło z 2026-12-03.*

## Czy wyliczona interwencja osiąga ten sam wynik co pełne przeszukanie możliwych działań?

Dla planowania w horyzoncie ośmiu kroków porównano wyniki programu dynamicznego z wyczerpującym sprawdzeniem 4096 opcji na instancję.

W kontroli nominalnej i odpornej zbadano po 1000 instancji, czyli po 4 096 000 porównań. W obu audytach licznik rozbieżności wyniósł zero.

![Wielkości zapisane w doświadczeniu dla MIR-IX](wynik-writeupu.svg)

## Zakres wniosku

Zgodność rozwiązań odnosi się do określonych działań, kosztów i horyzontu. Nie mówi, czy przyszły system będzie miał taki sam model błędów. Odtworzono w zakresie porównania zapisanego w manifeście.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-MIR-IX`. Przebieg odniesienia `RECHECK-20261203-IX`.

[audits.nominal_dp i audits.robust_dp](results/summary.json) · `E-MIR-IX-1` · SHA-256 `39e9a405762997b730fcec3bfd52c298567f54bc5c7c8f42d30b6651e67d60f1`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/lab.py) · [Zapis wyników](results/summary.json).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
