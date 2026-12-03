# Kontrola tuż przed skutkiem w modelu offline

*REL-OFFLINE · REPLAY · źródło z 2026-12-02.*

## Czy miejsce sprawdzenia dyspozycji wpływa na liczbę niedopuszczalnych skutków modelu?

Przeliczono pełne 1024 kombinacje wejść dla trzech architektur. Osobno liczono dozwolony zapis, niedozwolony zapis, blokadę i wstrzymanie.

Sprawdzenie wyłącznie na początku przepuściło 1022 niedozwolone skutki. Wariant ograniczony do księgi przepuścił 767. Wariant obejmujący wszystkie modelowane skutki zatrzymał 1022.

![Wielkości zapisane w materiale dla REL-OFFLINE](wynik-writeupu.svg)

## Zakres wniosku

Wyniki dotyczą modelu offline o jawnych regułach. Nie mierzą skuteczności faktycznego silnika ani zdarzeń w zewnętrznych usługach. Odtworzono w zakresie porównania zapisanego w manifeście.

Rejestr wskazuje m.in. następujący brak. Pierwsze wersje rsa_orbit_v8_results.csv i historical_semantic_replay_results.json.

## Osobne próby

- [Kontrola przy wejściu](proby/early-only.md)
- [Kontrola ograniczona do księgi](proby/ledger-only.md)
- [Kontrola wszystkich skutków](proby/all-effects.md)

## Materiał i sprawdzenie

Identyfikator twierdzenia `W-REL-OFFLINE`. Przebieg odniesienia `RECHECK-20261203-REPLAY`.

[architectures](results/historical_semantic_replay_results.json) · `E-REL-OFFLINE-1` · SHA-256 `96ced9e4ade42622a99a7d5f269b76679224dde8295a0a4406aa968a06eeb967`.

[Manifest](manifest.json) · [Oryginalna karta wydania](README.md) · [Kod wykorzystany przy odtworzeniu](source/historical_semantic_replay.py) · [Zapis wyników](results/historical_semantic_replay_results.json).

[Ilustrowany artykuł pakietu REPLAY](../../../../../../artykuły/meta-bom-pakiety-20261203/replay/README.md) · [Pobierz pakiet ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_REPLAY.zip) · [Procedura odtworzenia](../../REPRODUCIBILITY.md) · [Centralny katalog](../../../../README.md).
