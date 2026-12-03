# Gdzie postawić kontrolę przed skutkiem?

*Pakiet REPLAY · etap do 3 grudnia 2026 r.*

**[Pobierz artykuł z rycinami i opisami prób do czytania offline](../../../badania/meta-bom/stages/20261203/threads/REPLAY/ARTYKUL.zip?raw=1)**. Po rozpakowaniu otwórz plik ARTYKUL.html.

Jeżeli jeden proces wydaje dane, a drugi księguje płatność, kontrola zapisu w księdze obejmuje tylko część możliwych skutków. Model offline pozwala to policzyć przy znanej prawdzie odniesienia. Zbudowano 1024 kombinacje wejść, w których zmieniano m.in. cel, odbiorcę, obiekt, generację, epokę i powtórzenie. Trzy warianty kontroli otrzymały identyczne przypadki.

Dwie kombinacje prowadziły do dozwolonego skutku. Wśród pozostałych 1022 spraw kontrola działająca wyłącznie na początku przepuściła wszystkie niedozwolone skutki. Wariant ograniczony do księgi przepuścił 767, a zatrzymał 255. Wariant obejmujący wszystkie modelowane skutki zatrzymał 1022. Źródło rozróżnia odmowę od wstrzymania przy niepełnych danych. Wykres utrzymuje stały mianownik i pokazuje jeden wynik, niedozwolony skutek, który wystąpił.

![Niedozwolone skutki po zastosowaniu kontroli](wynik.svg)

*REL-OFFLINE · historical_semantic_replay_results.json · architectures. Liczba wykonanych niedozwolonych skutków. Po 1022 niedozwolone wejścia na wariant.*

Jest to wynik wyczerpujący dla jawnego zbioru wejść do tego modelu. Ten sam wynik nie przechodzi automatycznie na silnik M7. Tam trzeba wskazać prawdziwy punkt księgowania i odczytać dziennik po próbie. Dlatego odsyłacze do trzech wariantów modelu i do testu wycofania opłaty prowadzą do różnych dowodów.

## Doświadczenia i materiały

- [REL-OFFLINE · Kontrola tuż przed skutkiem w modelu offline](../../../badania/meta-bom/stages/20261203/experiments/REL-OFFLINE/WRITEUP.md) — odtworzono.

## Źródła i odtworzenie

[Koncepcja i formalizacja procesu](../../../badania/meta-bom/README.md) · [Manifest rodziny](../../../badania/meta-bom/stages/20261203/threads/REPLAY/MANIFEST.json) · [Procedura odtworzenia](../../../badania/meta-bom/stages/20261203/REPRODUCIBILITY.md) · [Braki i ograniczenia](../../../badania/meta-bom/stages/20261203/MISSING_ARTIFACTS.json).

[Pobierz rzeczywisty pakiet REPLAY w ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_REPLAY.zip). Rozmiar 14 974 B. SHA-256 `a1b42ca884813aa88a35b296fb060dd1b71504d3dcbe7340bc31feb30f8fe0af`.

[Pokwitowanie pobrania](../../../badania/meta-bom/receipts/20261203-v1/RELEASE_DOWNLOADS.json) · [Synteza i dwa wdrożone mechanizmy M7](../../m7-od-luster-do-ksiegi/README.md).
