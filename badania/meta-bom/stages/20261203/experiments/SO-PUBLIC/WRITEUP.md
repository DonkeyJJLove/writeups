# Opublikowane próby zatrzymania

*SO-PUBLIC · ROBOT · źródło z 2026-11-28.*

## Jak odróżnić polecenie zatrzymania od pomiaru pozycji po zatrzymaniu?

W pakiecie publicznych śladów oddzielono cykle sterowania od odczytów położenia dla granicy zatrzymania. Materiał zawiera dwie osobne tabele.

tracking_stops.csv zapisuje m.in. próbkę sterowania i potwierdzenie wartości zadanej. elbow_hold_checks.csv przechowuje odstęp czasowy i różnicę położenia wobec nastawy.

![Pochodzenie materiału w manifeście dla SO-PUBLIC](wynik-writeupu.svg)

## Zakres wniosku

Zapis z tych prób nie dowodzi połączenia własnego monitora Meta-BOM z fizycznym STOP w zintegrowanym stanowisku. W archiwizacji v1 zachowano źródło bez ponownego wykonania tej kampanii.

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-SO-PUBLIC`. Przebieg odniesienia `RUN-SO-PUBLIC-SOURCE`.

[tracking_stops.csv](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_ROBOT.zip) · `E-SO-PUBLIC-1` · SHA-256 `b4cc578b8671841ca5c946737c7ef6ce50ed7e407a5ac17bf2dd3d43b00b0ba3`.

[elbow_hold_checks.csv](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_ROBOT.zip) · `E-SO-PUBLIC-2` · SHA-256 `0aa6d88dc97ccd4b40cf79710637b41c1aa2e8a86a74d9c8f0fa7f3c25fbcc6a`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md).

[Ilustrowany artykuł pakietu ROBOT](../../../../../../artykuły/meta-bom-pakiety-20261203/robot/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_ROBOT.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
