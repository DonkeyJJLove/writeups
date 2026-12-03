# Kontrola wszystkich skutków

*REL-OFFLINE--all-effects · część REL-OFFLINE.*

## Ile niedopuszczalnych skutków przeszło przy tym położeniu kontroli?

Warunek sprawdzany jest przy każdym modelowanym skutku. Wszystkie warianty otrzymały identyczne 1024 kombinacje wejść.

Wykonano dwa poprawne przypadki. Spośród 1022 niedozwolonych skutków doszło do 0, a 1022 zatrzymano.

![Odczyt osobnej próby dla REL-OFFLINE--all-effects](all-effects-wynik.svg)

## Co sprawdza ta próba

Licznik dotyczy modelu offline, który odróżnia wypłatę i wydanie danych. Własności oprogramowania M7 mają osobne testy.

## Dowód

Twierdzenie `W-REL-OFFLINE--all-effects` · przebieg `RECHECK-20261203-REPLAY` · status `REPRODUCED`.

[architectures.all_effects](../results/historical_semantic_replay_results.json) · `E-REL-OFFLINE--all-effects-1` · SHA-256 `96ced9e4ade42622a99a7d5f269b76679224dde8295a0a4406aa968a06eeb967`.

[Badanie nadrzędne](../WRITEUP.md) · [Artykuł z ilustracjami](../../../../../../../artykuły/meta-bom-pakiety-20261203/replay/README.md) · [Proces badawczy](../../../../../README.md).
