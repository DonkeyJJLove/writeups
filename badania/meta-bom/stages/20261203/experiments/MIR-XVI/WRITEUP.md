# Metajęzyk relacji

*MIR-XVI · LUSTRA · źródło z 2026-12-03.*

## Ile zachowania relacji da się zachować w krótszym opisie programu?

Przeprowadzono syntezę i kompresję programów, a ich wartości porównano dla przypisań logicznych. Biblioteka reguł i tabele obu operacji są odrębnymi artefaktami.

Zarejestrowano 45 000 kontroli programów oraz 2 880 000 sprawdzeń przypisań. Odtworzono obie tabele CSV i bibliotekę, a źródło nie wytworzyło agregatu.

![Wielkości zapisane w doświadczeniu dla MIR-XVI](wynik-writeupu.svg)

## Zakres wniosku

Poprawność semantyczna dotyczy użytego języka i dziedziny. Status częściowy obejmuje brak nowo wygenerowanego aggregate.json. Odtworzenie częściowe. Manifest podaje wynik porównania dla każdego pliku.

Rejestr wskazuje m.in. następujący brak. Skrypt tworzący summary.json etapu III oraz agregaty uzupełniające XIII i XVI.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-MIR-XVI`. Przebieg odniesienia `RECHECK-20261203-XVI`.

[summary.json](results/summary.json) · `E-MIR-XVI-1` · SHA-256 `3713c9791c27fcab91ec2777ee287d3ac8261dde9bf3656afbb2b469ed862c9e`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/lab.py) · [Zapis wyników](results/summary.json).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
