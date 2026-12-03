# Rekurencyjne interwencje

*MIR-X · LUSTRA · źródło z 2026-12-03.*

## Czy ruch bezpieczny w jednym kroku zachowuje możliwość późniejszego sterowania?

Zbadano osiągalne pary stanu i działania oraz ich przejścia przy różnych zdarzeniach. Zachowano konkretny stan, tani ruch i alternatywę z lepszą przyszłą osiągalnością.

Audyt obejmuje 1952 dopuszczalne pary i 25 376 przejść. W zapisanym przykładzie tani wybór traci cztery poziomy osiągalności względem analizy kolejnych kroków.

![Wielkości zapisane w doświadczeniu dla MIR-X](wynik-writeupu.svg)

## Zakres wniosku

Przykład wystarcza do podważenia bezwarunkowej reguły wyboru najtańszego ruchu. Transfer wyniku zależy od założeń o rezerwie i dostępnych zdarzeniach. Odtworzono w zakresie porównania zapisanego w manifeście.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-MIR-X`. Przebieg odniesienia `RECHECK-20261203-X`.

[summary.json](results/summary.json) · `E-MIR-X-1` · SHA-256 `80876e782a06dd13bd0954649d0e17df6d38790ac3e5ca6e583a9bb44ccfaa76`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/lab.py) · [Zapis wyników](results/summary.json).

[Ilustrowany artykuł pakietu LUSTRA](../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_LUSTRA.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
