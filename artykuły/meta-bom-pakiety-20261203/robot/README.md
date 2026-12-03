# Kiedy alarm na nagraniu poprzedza kontakt?

*Pakiet ROBOT · etap do 3 grudnia 2026 r.*

**[Pobierz artykuł z rycinami i opisami prób do czytania offline](../../../badania/meta-bom/stages/20261203/threads/ROBOT/ARTYKUL.zip?raw=1)**. Po rozpakowaniu otwórz plik ARTYKUL.html.

Alarm w analizie obrazu ma znacznik czasu. Polecenie zatrzymania ma chwilę wysłania, a koniec ruchu ma chwilę fizyczną. Mogą dzielić je kolejne klatki, opóźnienie sterownika i droga hamowania. Dlatego w tym pakiecie oddzielono pomiar na epizodzie SO-101, wydanie monitora zgody na chwyt, ocenę przed kontaktem i dokumentację publicznych prób STOP.

W klasyfikacji dwunastu epizodów jednoznaczny alarm przed kontaktem stwierdzono w jednym przypadku. Sześć przypadków miało niepewną granicę kontaktu, dwa nie dały alarmu, w dwóch kontakt już trwał, a jeden dotyczył niewłaściwego podejścia. Dla zerowego budżetu dodatkowego opóźnienia liczba możliwych sukcesów mieściła się między jednym a siedmioma. Wykres zachowuje przypadki graniczne jako osobną kategorię.

![Co można stwierdzić o chwili kontaktu?](wynik.svg)

*SO-PRECONTACT · wyniki/podsumowanie.json · counts. Liczba epizodów według klasy obserwacji. Łącznie 12.*

Z kolei tabele historycznych publicznych zatrzymań zawierają cykle sterowania oraz odczyty różnicy między zadaną a zmierzoną pozycją. Dostarczają innego świadectwa niż nagranie. Żeby ocenić zintegrowany STOP wyzwalany przez Meta-BOM, potrzebne byłoby powiązanie tych chwil w jednym wykonaniu i na jednym urządzeniu. Wydanie monitora i analiza obrazu pozostają wartościowe jako osobno sprawdzone ogniwa.

## Doświadczenia i materiały

- [SO-MONITOR · Wydanie monitora zgody na chwyt](../../../badania/meta-bom/stages/20261203/experiments/SO-MONITOR/WRITEUP.md) — materiał źródłowy.
- [SO-OBS · Pomiary na zarejestrowanych epizodach SO-101](../../../badania/meta-bom/stages/20261203/experiments/SO-OBS/WRITEUP.md) — materiał źródłowy.
- [SO-PRECONTACT · Czas alarmu przed kontaktem](../../../badania/meta-bom/stages/20261203/experiments/SO-PRECONTACT/WRITEUP.md) — materiał źródłowy.
- [SO-PUBLIC · Opublikowane próby zatrzymania](../../../badania/meta-bom/stages/20261203/experiments/SO-PUBLIC/WRITEUP.md) — materiał źródłowy.

## Źródła i odtworzenie

[Koncepcja i formalizacja procesu](../../../badania/meta-bom/README.md) · [Manifest rodziny](../../../badania/meta-bom/stages/20261203/threads/ROBOT/MANIFEST.json) · [Procedura odtworzenia](../../../badania/meta-bom/stages/20261203/REPRODUCIBILITY.md) · [Braki i ograniczenia](../../../badania/meta-bom/stages/20261203/MISSING_ARTIFACTS.json).

[Pobierz rzeczywisty pakiet ROBOT w ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_ROBOT.zip). Rozmiar 5 555 646 B. SHA-256 `42bebfe6c8e8214c9b7a47e72efcff095ad5b92cfe9992be1ec5690e08e4138e`.

[Pokwitowanie pobrania](../../../badania/meta-bom/receipts/20261203-v1/RELEASE_DOWNLOADS.json) · [Synteza i dwa wdrożone mechanizmy M7](../../m7-od-luster-do-ksiegi/README.md).
