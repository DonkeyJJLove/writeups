# Które wyniki rzeczywiście się poprawiły?

*Pakiet TRANSAKCJE · etap do 3 grudnia 2026 r.*

**[Pobierz artykuł z rycinami i opisami prób do czytania offline](../../../badania/meta-bom/stages/20261203/threads/TRANSAKCJE/ARTYKUL.zip?raw=1)**. Po rozpakowaniu otwórz plik ARTYKUL.html.

Najtrudniejsze pytanie brzmi, ile niedozwolonych skutków zaszło pomimo kontroli i ile z nich pozostało nierozpoznanych. W bazowej kampanii miliona przypadków zapisano zarówno skutki, którym zapobieżono, jak i błędy ujawnione po zapisie. Wśród 161 500 dokonanych niedozwolonych zapisów 83 000 wykryto w oknie audytu. Pozostałe 78 500 stanowi zachowany wynik negatywny. Wykres ma jako mianownik właśnie te dokonane zapisy.

Porównanie wersji wymaga wspólnych wejść. TX-PAIRS sprawdził identyfikator i skrót wejścia dla czterech domen po 500 000 par. W dwóch milionach porównań nie znaleziono rozbieżności. Ten odczyt potwierdza warunek porównywalności, po czym można sprawdzać, które decyzje przeszły z wykrycia po zapisie do zatrzymania przed nim. Osobne zestawy zachowują obie strony porównania, milion w wersji 1.2.0 i kampanię 200 milionów.

![Co stało się z dokonanymi niedozwolonymi zapisami?](wynik.svg)

*TX-1M · audit-1m.json · overall. Jednostka to dokonany niedozwolony zapis. Mianownik obu kategorii wynosi 161 500.*

Drugą osią tego pakietu jest czas wykonania. Na MOON pełne przejście ścieżki M7, porównanie maski i odczyt zachowanych plików mają osobne liczniki. W raporcie godzinowym jest 8 788 096 pełnych spraw. Dwa miliardy odnoszą się do komparatora. Dwie zatrzymane kohorty rozliczono wyłącznie w zaakceptowanych granicach. Każdą z tych czterech prób można otworzyć osobno, łącznie z wynikiem po zatrzymaniu i wskazaniem źródła.

## Doświadczenia i materiały

- [M7-MOON · Próba godzinowa M7 na MOON](../../../badania/meta-bom/stages/20261203/experiments/M7-MOON/WRITEUP.md) — materiał źródłowy.
- [TX-1M · Milion przypadków w wersji bazowej](../../../badania/meta-bom/stages/20261203/experiments/TX-1M/WRITEUP.md) — materiał źródłowy.
- [TX-1M-120 · Milion przypadków po zmianie wersji](../../../badania/meta-bom/stages/20261203/experiments/TX-1M-120/WRITEUP.md) — materiał źródłowy.
- [TX-200M · Kampania 200 milionów prób](../../../badania/meta-bom/stages/20261203/experiments/TX-200M/WRITEUP.md) — materiał źródłowy.
- [TX-2M-AFTER · Dwa miliony spraw po poprawce](../../../badania/meta-bom/stages/20261203/experiments/TX-2M-AFTER/WRITEUP.md) — materiał źródłowy.
- [TX-2M-BEFORE · Dwa miliony spraw przed poprawką](../../../badania/meta-bom/stages/20261203/experiments/TX-2M-BEFORE/WRITEUP.md) — materiał źródłowy.
- [TX-HISTORY · Wcześniejsze wersje kodu i eksport ARTEX](../../../badania/meta-bom/stages/20261203/experiments/TX-HISTORY/WRITEUP.md) — materiał źródłowy.
- [TX-PAIRS · Niezależne dopasowanie wejść przed zmianą i po niej](../../../badania/meta-bom/stages/20261203/experiments/TX-PAIRS/WRITEUP.md) — ponownie przeliczono.
- [TX-STAGING · Historyczne dystrybucje i kandydaci kodu](../../../badania/meta-bom/stages/20261203/experiments/TX-STAGING/WRITEUP.md) — materiał źródłowy.

## Źródła i odtworzenie

[Koncepcja i formalizacja procesu](../../../badania/meta-bom/README.md) · [Manifest rodziny](../../../badania/meta-bom/stages/20261203/threads/TRANSAKCJE/MANIFEST.json) · [Procedura odtworzenia](../../../badania/meta-bom/stages/20261203/REPRODUCIBILITY.md) · [Braki i ograniczenia](../../../badania/meta-bom/stages/20261203/MISSING_ARTIFACTS.json).

[Pobierz rzeczywisty pakiet TRANSAKCJE w ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_TRANSAKCJE.zip). Rozmiar 408 578 106 B. SHA-256 `28733ae7a1c16d743368de765ee14e56f623389ee92ed56c97a7364b02778198`.

[Pokwitowanie pobrania](../../../badania/meta-bom/receipts/20261203-v1/RELEASE_DOWNLOADS.json) · [Synteza i dwa wdrożone mechanizmy M7](../../m7-od-luster-do-ksiegi/README.md).
