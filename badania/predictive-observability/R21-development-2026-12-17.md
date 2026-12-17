# R21 — wyniki rozwojowe: faktoryzacja obliczeń (17.12.2026)

**Status: dowód ograniczonej przewagi obliczeniowej, nie kwalifikacja R21.** Próba końcowa nie została otwarta. Nie zmieniono progów ani wymagań protokołu. Nie wykonano porównania całego systemu z OpenTelemetry Collector.

Dwa odrębne doświadczenia pokazują ten sam mechanizm: nie usuwać informacji, lecz współdzielić obliczenia tylko tam, gdzie odrębne obserwacje składają się na identyczne wejście do konkretnej funkcji.

## Publiczne logi HDFS (D6C)

Na historycznym TEST: 14 312 bloków, 219 037 zdarzeń, 32 powtórzenia z losowaną kolejnością ramion. Wartości wyjściowe zamrożonego klasyfikatora były identyczne element po elemencie. Mediana sparowanej oszczędności CPU wyniosła 80,83% względem pierwotnego dekodera i 40,99% względem mocnej referencji wykorzystującej tę samą eager factorization; najmniejsza oszczędność wobec drugiej referencji wyniosła 26,76%. FPR 103/14 091, FNR 0/221 w obu. Nie jest to oszczędność fizycznego odczytu ani end-to-end. TUNE i historyczny TEST nie są ślepą walidacją końcową. Nieskuteczne D4 i D5 umieszczono w historii rozwojowej; D5 nie spełnił progu FNR.

[Specyfikacja i odtworzenie D6C](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/f5bb7b9448451226b87da977bbfd5095e9cb592f/docs/r21-d6c-factorized-computation.md).

## Rzeczywista implementacja MOON ŁOŚ 16.0.5 DEV

Pełny replay 1265 rzeczywistych zakończonych okien w jednej transakcji tylko do odczytu, w tym 1136 rzeczywistych wywołań S2-G. Zmiana liczebności komórek przez faktoryzację ich przecięć i dopełnień nie zmieniła żadnego wyniku całej projekcji. Mediana sparowanej oszczędności CPU funkcji S2-G wyniosła 54,44% w 12 blokach po 12 przejść, minimum 51,55%; mediana czasu jednej serii 1136 wywołań zmieniła się z 220,70 ms na 100,91 ms. Złożona tabela par okazała się wolniejsza od prostego wariantu, dlatego wybrano prostszy. Nie zmieniono silnika, wersji ani dzienników.

[Materiał, kod, powtórzenia i ograniczenia S2-G](https://github.com/DonkeyJJLove/moon-los/blob/a9b78e5a2fdf42ee212337373e1d16ef393817d1/research/r21/README.md).

Te doświadczenia nie są niezależnymi testami skuteczności detekcji incydentów. Mogą stanowić podstawę zwiększenia dostępnego budżetu na dalszą weryfikację, lecz trzeba jeszcze empirycznie zmierzyć korzyść z jego wykorzystania w całym układzie. Pełny R21 wymaga zamrożonego protokołu, niezależnych jednostek, makrootoczenia i porównania przy równym koszcie z rzeczywistym torem Collector.
