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

## D7–D10 — rzeczywisty Collector i kolejna faktoryzacja

Uruchomiono oficjalny OpenTelemetry Collector 0.167.0 na izolowanym LAB-DEBIAN, z rzeczywistym OTLP/HTTP JSON i kompletnymi kontrolami wejść i wyjść. D7 potwierdził dla HDFS TEST (14 312 jednostek, 219 037 zdarzeń) 18,99% mediany sparowanej oszczędności łącznego CPU wobec pierwotnego analityka, ale tylko 3,68% wobec eager z faktoryzacją. D8 krzyżował wektorowe dekodowanie i leniwe cechy: 21,14% mniej CPU względem row-eager, natomiast 5,03% względem vector-eager. D9 oblicza pojedynczą potrzebną cechę czasową zamiast materializować całą B dla danej jednostki: 34,11% mniej CPU względem już zoptymalizowanego D6C w 48/48 blokach, 59,83% względem eager-factorized. W D10 każde ramię miało ten sam wektorowy odbiorca: 23,23% mniej łącznego CPU wobec pierwotnego analityka, 8,01% wobec vector-eager i 4,02% wobec vector-lazy D6C (20/24 bloków). Wszystkie otrzymały identyczne prawdopodobieństwa. W każdym przypadku FPR=103/14 091, FNR=0/221. Pełna regresja repozytorium: 25 testów zaliczonych.

[Raport, kod, konfiguracja i wszystkie blokowe pomiary D7–D10](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/2d2c902f315023ec527e30ec4f33a04c5c582fff/docs/r21-d7-d10-collector.md). Zmierzono rzeczywisty tor na przygotowanych OTLP, nie pełen wektor kosztów produkcyjnych ani porównanie czterech ramion R21. Zastosowano zweryfikowaną binarkę, nie przypięty obraz kontenerowy. HDFS TEST jest historyczny i nie stanowi holdoutu. W obecnym teście istnieje twarda granica: maksymalna możliwa poprawa poprawnych rozstrzygnięć do idealnego klasyfikatora to 103/14 312 = 0,720 pp, znacznie poniżej bramki R21 +10 pp. Kolejny etap wymaga zatem nowych jednostek z rzeczywistą nierozstrzygniętością i niezależnym arbitrażem przy jednakowym budżecie, nie sztucznego osłabienia komparatora ani dalszego strojenia tego TEST. Wydanie 16.0.6 nie jest aktywowane.
