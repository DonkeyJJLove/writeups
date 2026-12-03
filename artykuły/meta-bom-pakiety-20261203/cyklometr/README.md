# Jak sprawdzić, czy dwa odczyty opisują ten sam skutek

*Pakiet CYKLOMETR · etap do 3 grudnia 2026 r.*

**[Pobierz artykuł z rycinami i opisami prób do czytania offline](../../../badania/meta-bom/stages/20261203/threads/CYKLOMETR/ARTYKUL.zip?raw=1)**. Po rozpakowaniu otwórz plik ARTYKUL.html.

Odpowiedź „przydział wykonany” może odnosić się do zasobu, który zmienił się pomiędzy decyzją a zapisem. Cyklometr w tym programie bada zgodność relacji między żądaniem, właścicielem i skutkiem. Zestawienie obejmuje pierwotny protokół MSC, wiersze z doświadczeń na GPU i odrębną walidację, do której włączono nagrania robota. Każde źródło opisuje inny sposób obserwacji.

W wybranym przebiegu na karcie RTX 5090 zapisano 72 przypadki i 288 wierszy dla czterech wariantów. Źródło przechowuje osobno liczniki skutków, dodatkowych odczytów, naruszeń uprawnienia lub limitu i nadpisań zajętego zasobu. Ostatnie dwa liczniki odpowiadają na różne pytania. Dlatego wykres pokazuje jedną kolumnę wyniku w czterech wariantach, z zachowaniem nazw użytych w zbiorze. W kolejnym doświadczeniu atomowym zapisano odrębne podsumowanie i plik poszczególnych prób.

![Naruszenie uprawnienia lub limitu w czterech wariantach](wynik.svg)

*CYC-GPU · hardware_summary.json · arms. Liczba przypadków wskazanych przez odczyt sprzętowy. Po 72 przypadki w każdym wariancie.*

Przy weryfikacji warto zacząć od pytania, który komponent sam mierzył stan zasobu. Następnie trzeba ustalić wersję programu, liczbę kwalifikujących się przypadków i to, czy opóźnienie obejmuje same próby wymagające zapisu. Wynik sprzętowy jest przenośny w takim zakresie, w jakim kolejne stanowisko odtwarza te warunki. Kontrole na nagraniach robota wymagają innej miary, wyrażonej w czasie względem kontaktu.

## Doświadczenia i materiały

- [CYC-GPU · Zachowane wyniki i źródła stanowiska GPU](../../../badania/meta-bom/stages/20261203/experiments/CYC-GPU/WRITEUP.md) — materiał źródłowy.
- [CYC-MSC · Badanie cyklometru semantycznego z 27 listopada](../../../badania/meta-bom/stages/20261203/experiments/CYC-MSC/WRITEUP.md) — materiał źródłowy.
- [CYC-VALID · Walidacja cyklometru dla GPU i nagrań](../../../badania/meta-bom/stages/20261203/experiments/CYC-VALID/WRITEUP.md) — materiał źródłowy.

## Źródła i odtworzenie

[Koncepcja i formalizacja procesu](../../../badania/meta-bom/README.md) · [Manifest rodziny](../../../badania/meta-bom/stages/20261203/threads/CYKLOMETR/MANIFEST.json) · [Procedura odtworzenia](../../../badania/meta-bom/stages/20261203/REPRODUCIBILITY.md) · [Braki i ograniczenia](../../../badania/meta-bom/stages/20261203/MISSING_ARTIFACTS.json).

[Pobierz rzeczywisty pakiet CYKLOMETR w ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_CYKLOMETR.zip). Rozmiar 219 661 B. SHA-256 `00a3518717fd5d68a03cfc6c7c9061c15470a917c814fde057c7bfc00c0f8a27`.

[Pokwitowanie pobrania](../../../badania/meta-bom/receipts/20261203-v1/RELEASE_DOWNLOADS.json) · [Synteza i dwa wdrożone mechanizmy M7](../../m7-od-luster-do-ksiegi/README.md).
