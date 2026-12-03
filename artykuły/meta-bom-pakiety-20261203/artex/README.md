# Cztery odpowiedzi przeglądarki i dziewięć wariantów dyspozycji

*Pakiet ARTEX · etap do 3 grudnia 2026 r.*

**[Pobierz artykuł z rycinami i opisami prób do czytania offline](../../../badania/meta-bom/stages/20261203/threads/ARTEX/ARTYKUL.zip?raw=1)**. Po rozpakowaniu otwórz plik ARTYKUL.html.

Cztery odpowiedzi widoczne w przeglądarce dokumentują to, co aplikacja przekazała operatorowi. Aby ustalić, co zrobiła z zasobem, w ARTEX zestawiono je z mandatami, pokwitowaniami i saldami odpowiednich spraw. Osobny materiał dokumentuje powtórzenia na kolejnych księgach. Część źródeł sesji ma ograniczony dostęp, a zachowane publiczne zestawienia określają, jakie wnioski da się sprawdzić bez nich.

Szersza próba ma 1142 sprawy rozłożone na dziewięć ramion. Za odpowiedzią COMMITTED mogą stać zarówno prawidłowy skutek, jak i rozbieżność względem pierwotnego odniesienia. W ramieniu kwoty zmienionej przed dopuszczeniem świadek potwierdził 127 spraw, mimo że skutek odbiegał od wzorca. W ramieniu bez świadectwa prowizji zaksięgowano 127 operacji z wynikiem UNKNOWN. Wykres grupuje sprawy według skutku, a niżej każda odmiana ma własny opis.

![Pięć rodzajów wyniku w 1142 sprawach](wynik.svg)

*M7-1142 · wyniki-1142.json · suma n dla outcome. Liczba spraw. Dziewięć ramion zgrupowano według końcowej klasyfikacji.*

Porównanie pokazuje, dlaczego samo potwierdzenie od komponentu obsługującego dyspozycję może być niewystarczające. Należy ustalić, co dany świadek widział i jakie pytanie mu zadano. Odczyt niezależny na poziomie transportu może nadal odnosić się do błędnej wersji dyspozycji. Próby M7 z generacją konfiguracji i podpisem prowizji wykorzystują tę samą zasadę rozdzielania decyzji i skutku, już na konkretnym kodzie SQLite.

## Doświadczenia i materiały

- [ART-CHROME · Próba z przeglądarką na MOON](../../../badania/meta-bom/stages/20261203/experiments/ART-CHROME/WRITEUP.md) — materiał źródłowy.
- [ART-RECEIPTS · Podpisane odczyty i korelacja spraw](../../../badania/meta-bom/stages/20261203/experiments/ART-RECEIPTS/WRITEUP.md) — materiał źródłowy.
- [ART-REPEAT · Powtórzenia na dwóch stanowiskach](../../../badania/meta-bom/stages/20261203/experiments/ART-REPEAT/WRITEUP.md) — materiał źródłowy.
- [M7-1142 · M7 i 1142 przypadki z dwóch zbiorów](../../../badania/meta-bom/stages/20261203/experiments/M7-1142/WRITEUP.md) — materiał źródłowy.

## Źródła i odtworzenie

[Koncepcja i formalizacja procesu](../../../badania/meta-bom/README.md) · [Manifest rodziny](../../../badania/meta-bom/stages/20261203/threads/ARTEX/MANIFEST.json) · [Procedura odtworzenia](../../../badania/meta-bom/stages/20261203/REPRODUCIBILITY.md) · [Braki i ograniczenia](../../../badania/meta-bom/stages/20261203/MISSING_ARTIFACTS.json).

[Pobierz rzeczywisty pakiet ARTEX w ZIP](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v1/META_BOM_RESEARCH_20261203_ARTEX.zip). Rozmiar 13 379 B. SHA-256 `97da894d238e7e1344f22f6c5791346ce5935acb0a8b1d7533df42f07fd41a66`.

[Pokwitowanie pobrania](../../../badania/meta-bom/receipts/20261203-v1/RELEASE_DOWNLOADS.json) · [Synteza i dwa wdrożone mechanizmy M7](../../m7-od-luster-do-ksiegi/README.md).
