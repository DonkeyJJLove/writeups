# Kontrola przy wejściu

*REL-OFFLINE--early-only · część REL-OFFLINE.*

## Ile niedopuszczalnych skutków przeszło przy tym położeniu kontroli?

Warunek jest sprawdzany na początku przebiegu. Wszystkie warianty otrzymały identyczne 1024 kombinacje wejść.

Wykonano dwa poprawne przypadki. Spośród 1022 niedozwolonych skutków doszło do 1022, a 0 zatrzymano.

![Odczyt osobnej próby dla REL-OFFLINE--early-only](early-only-wynik.svg)

## Co sprawdza ta próba

Licznik dotyczy modelu offline, który odróżnia wypłatę i wydanie danych. Własności oprogramowania M7 mają osobne testy.

## Dowód

Twierdzenie `W-REL-OFFLINE--early-only` · przebieg `RECHECK-20261203-REPLAY` · status `REPRODUCED`.

[architectures.early_only](../results/historical_semantic_replay_results.json) · `E-REL-OFFLINE--early-only-1` · SHA-256 `96ced9e4ade42622a99a7d5f269b76679224dde8295a0a4406aa968a06eeb967`.

[Badanie nadrzędne](../WRITEUP.md) · [Artykuł z ilustracjami](../../../../../../../artykuły/meta-bom-pakiety-20261203/replay/README.md) · [Proces badawczy](../../../../../README.md).
