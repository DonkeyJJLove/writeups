# Minimalna interwencja pomiarowa

*MIR-XXIV · LUSTRA · źródło z 2026-12-03.*

## Jak wybierać kolejny pomiar, jeżeli dokładniejszy odczyt zeruje pamięć badanego procesu?

Wyliczono 4096 statycznych harmonogramów dla dwunastu kroków i politykę adaptacyjną. Wynik obliczenia wstecznego sprawdzono niezależnym rachunkiem w przód.

Przy wadze kosztu 1/10 uzyskano prawdopodobieństwo błędu 0,290159 i oczekiwaną liczbę rozbieżnych zdarzeń 0,250843. W pliku wynikowym zachowano dokładne ułamki.

![Wielkości zapisane w doświadczeniu dla MIR-XXIV](wynik-writeupu.svg)

## Zakres wniosku

Badanie zakłada konkretny skutek odczytu. Współewolucja procedury i zmieniającego się prawa procesu pozostaje odrębnym pytaniem. Odtworzono w zakresie porównania zapisanego w manifeście.

Rejestr wskazuje m.in. następujący brak. Jednostkowe zaszumione obserwacje etapów, dla których zapisano wyłącznie statystyki.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-MIR-XXIV`. Przebieg odniesienia `RECHECK-20261203-XXIV`.

[exact_optimum, forward_verification i static_count](results/results.json) · `E-MIR-XXIV-1` · SHA-256 `68acd8105ee03b18a678391dc831e4de433dcb580702acc9dc35e5eef1b12621`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/lab.py) · [Zapis wyników](results/results.json).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
