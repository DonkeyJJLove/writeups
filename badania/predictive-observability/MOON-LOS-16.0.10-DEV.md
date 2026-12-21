# MOON ŁOŚ 16.0.10 DEV — szybsza rekonstrukcja K2

21 grudnia 2026 · [Karta wydania i ograniczenia](https://github.com/DonkeyJJLove/moon-los/blob/0dcddd6aef9314f5cd8d6b7719ba2f0c307c00c5/R27-RELEASE-16.0.10-DEV.md)

Gdy w historii obiektu brakuje jednego lub dwóch zdarzeń, silnik rozważa możliwe uzupełnienia na podstawie dostępnych sąsiadów. K2 utrzymuje po dwóch najlepszych kandydatów w trakcie obliczeń i raz oblicza koszt krawędzi wspólnej dla dwóch prefiksów. Po zmianie generacji poprzednia ramka otrzymuje HOLD. Bez przekazanego źródła system wstrzymuje rozstrzygnięcie.

W pięciu parach pomiarów po 10 000 ramek syntetycznych na MOON mediana względnego skrócenia czasu z walidacją i potwierdzeniem wyniosła 28,90%, a czasu CPU 32,14%. Wyniki obu rankingów były zgodne z pełnym sortowaniem. Identyczność potwierdzeń sprawdzono przy wspólnej epoce testowej. Powtórzenie pod Linuksem dało 28,64% dla obu miar. Koszt akwizycji, energii i pracy całej aplikacji pozostaje poza zakresem próby.

W osobnej próbie M1 prognozował zmianę pary rankingów. Na 2604 historycznych prognozach czułość wyniosła 97,405%, a FPR 25,167%. Ten wynik wykluczył użycie M1 do oszczędzania obserwacji przy progach 99,9% i 3%. W 16.0.10 DEV pozostawiono pełny odczyt. Ranking pomaga ustalić kolejność sprawdzania hipotez. Atrybucja i reakcja wymagają odrębnych dowodów.

## Kod i pomiary

- [Silnik wydania](https://github.com/DonkeyJJLove/moon-los/blob/0dcddd6aef9314f5cd8d6b7719ba2f0c307c00c5/reconstruction27.py)
- [Prerejestracja i odtworzenie](https://github.com/DonkeyJJLove/moon-los/blob/0dcddd6aef9314f5cd8d6b7719ba2f0c307c00c5/research/r27/evidence/R27.008.md)
- [Koszty i wyniki walidacji](https://github.com/DonkeyJJLove/moon-los/blob/0dcddd6aef9314f5cd8d6b7719ba2f0c307c00c5/research/r27/evidence/R27.009-GK.json)
