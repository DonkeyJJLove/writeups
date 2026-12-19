# Bezstratna faktoryzacja procesu poznawczego

**Sebastian Wieremiejczyk · 19 grudnia 2026 · MOON ŁOŚ / S2-G**

## Abstrakt

Czy obserwator może zachować dokładnie ten sam wynik analizy, zużywając mniej zasobów? W historycznym replay 1265 okien Windows, obejmującym 1136 rzeczywistych wywołań S2-G, uzyskano zero rozbieżności pełnych struktur wynikowych oraz medianę sparowanej redukcji CPU 54,44%. Wynik dotyczy konkretnej projekcji semantycznej, nie całego procesu poznawczego człowieka, modelu AI ani całego SOC. Mechanizm włączono do MOON ŁOŚ 16.0.6 DEV i zachowano w 16.0.8 DEV.

## Mechanizm

W klasycznym przetwarzaniu odrębne grupy zdarzeń mogą prowadzić do identycznych obliczeń. Nie wynika z tego, że grupy są tym samym obiektem. Rozdzielamy tożsamość obiektu od równoważności rachunku. Dla ustalonego celu y, predyktora x i maski M (treningowej F lub walidacyjnej V) wystarczą cztery liczebności: N=|M|, a=|M∩x|, b=|M∩y|, c=|M∩x∩y|. Cztery komórki tabeli binarnej to c, a−c, b−c, N−a−b+c. Dopełnienie x zamienia odpowiednie komórki, nie wymaga ponownego pozyskania tych liczebności. Zachowanie kolejności operacji zmiennoprzecinkowych, wygładzania, progów, remisów i round(alt,12) jest częścią kontraktu implementacyjnego.

Jeżeli dwie grupy mają identyczny wektor x w tym samym kontekście celu, masek i wersji algorytmu, można współdzielić rachunek, zachowując oddzielne klucze i wynik każdej grupy. Nie wolno utożsamiać braku obserwacji z zerem ani przenosić wyniku do zmienionej historii. Formalna tożsamość liczebności wynika z algebry zbiorów; równoważność kompletnej implementacji jest tu potwierdzona empirycznie, nie uniwersalnym dowodem formalnym.

```mermaid
flowchart LR
 subgraph A["Referencja"]
 G1["Grupa A"] --> C1["Rachunek x"]
 G2["Grupa B"] --> C2["Rachunek x"]
 C1 --> O1["Wynik A"]
 C2 --> O2["Wynik B"]
 end
 subgraph B["S2-G"]
 H1["Grupa A"] --> K["Wspólny rachunek x"]
 H2["Grupa B"] --> K
 K --> P1["Wynik A"]
 K --> P2["Wynik B"]
 end
```

Rysunek 1. Schemat ideowy: współdzielenie obliczenia nie usuwa tożsamości grup.

## Dowód eksperymentalny

Referencją był semantics.py z 16.0.5 DEV, SHA-256 11dd917e140b4a027967f17e6c2112bc79a8d763852753452f6b6e065d375632. Windows, Python 3.13.13, zatrzymany monitor, zamrożone wejścia. Pełny replay obejmował 1265 okien i 1136 wywołań. Równość obiektów Python: zero rozbieżności. Mediany CPU na serię: 220,70 ms referencji i 100,91 ms wariantu bez tabeli par. Mediana sparowanej oszczędności wyniosła 54,44%, minimum 51,55% w 12 blokach po 12 przejść. Kolejność trzech ramion losowano ze stałym ziarnem. Rozdzielczość zegara CPU 15,625 ms uzasadnia agregowanie pomiarów. Mediana sparowanych ilorazów nie jest ilorazem median. W osobnej próbie syntetycznej 600 historii, 546 kwalifikujących się, nie wykazało rozbieżności. Limit implementacji: 24 grupy, minimum 20 okien.

```mermaid
xychart-beta
 title "CPU klasyfikatora — mediana serii (ms)"
 x-axis ["Referencja","S2-G"]
 y-axis "ms" 0 --> 250
 bar [220.70,100.91]
```

Rysunek 2. Mediany CPU, nie czas całej aplikacji. Pojedynczy replay ścienny: 1195,03 ms referencji i 1037,98 ms wariantu bez tabeli par; pojedynczy pomiar nie uzasadnia deklaracji przyspieszenia całego systemu.

## Praktyczne zastosowanie

Przykład ilustracyjny: SOC analizuje 24 odrębne grupy zdarzeń, których profile tworzą sześć klas identycznych wektorów. Dla jednego celu zamiast 24 powtórzeń wspólnego rachunku wykonuje sześć i rekonstruuje 24 oddzielne wyniki. To 75% mniej wywołań tej części rachunku, nie 75% mniej CPU całego SOC. Koszt tworzenia kluczy, pamięci i odtworzenia wyników pozostaje. W skrajnym przypadku wszystkich różnych profili korzyść ze współdzielenia zanika.

W analizie alertów zachowujemy oddzielne identyfikatory źródeł i ślady dowodowe, dzięki czemu operator nie traci możliwości rozróżnienia dwóch grup o tej samej historii aktywności. W systemie wieloagentowym analogiczny kontrakt może umożliwić współdzielenie deterministycznych ocen na tej samej migawce; nie wolno bez dodatkowego dowodu współdzielić odpowiedzi stochastycznych modeli ani decyzji autoryzacyjnych między różnymi podmiotami. W strumieniach telemetrii klucz musi obejmować zakres, wersję, maski i semantykę braków; zmiana kontekstu unieważnia równoważność.

## Ocena fachowa i granice nowości

Eliminacja wspólnych podwyrażeń (CSE), memoizacja i faktoryzacja algebraiczna są znanymi technikami. S2-G jest konkretnym zastosowaniem tych zasad do projekcji semantycznej z zachowaniem tożsamości grup, a nie odkryciem samej idei współdzielenia obliczeń. Mocny wynik to równoważność pełnego wyjścia w replay oraz powtarzalna oszczędność CPU. Odrębne doświadczenia HDFS D9 i D10 raportują odpowiednio 34,11% dodatkowej oszczędności CPU względem D6C oraz 8,01% łącznego CPU wobec eager-factorized przy rzeczywistym Collectorze; nie są pomiarem MOON ani dowodem przewagi nad OpenTelemetry jako całością.

Hipoteza dalsza: odzyskany budżet można przeznaczyć na niezależne obserwacje, które zwiększą liczbę poprawnych rozstrzygnięć. Nie wynika to automatycznie z faktoryzacji. Potrzebny jest sparowany test przy równym rzeczywistym budżecie, z silną referencją, niezależnymi etykietami, pomiarem CPU, pamięci, I/O i opóźnień oraz ablacją faktoryzacji. Wynik nie dowodzi światowego pierwszeństwa, uniwersalnej atrybucji AI ani przewagi słabszej inteligencji. Brakuje niezależnej replikacji i publicznego dostępu do prywatnej historii Windows; publiczne są skrypty i agregaty.

## Odtworzenie

W odpowiedniej wersji repozytorium moon-los: `python -B research/r21/s2g_experiment.py --engine . --repeats 1`. Uprawniony operator może użyć `python -B research/r21/s2g_replay_verify.py <dist>` z zachowanym engine16.0.5 i kompletną próbą; odczyt tylko do odczytu, bez eksportu zdarzeń. Nie należy traktować syntetycznego odtworzenia jako replikacji prywatnego replay.

## Bibliografia i dowody

[1] [S2-G — konstrukcja, metodologia, wyniki](https://github.com/DonkeyJJLove/moon-los/blob/7509300a9b597f6f0f1b78853f705af506b3abf6/research/r21/README.md).

[2] [Surowe czasy i agregaty](https://github.com/DonkeyJJLove/moon-los/blob/7509300a9b597f6f0f1b78853f705af506b3abf6/research/r21/measurements.json).

[3] [Skrypt eksperymentu](https://github.com/DonkeyJJLove/moon-los/blob/7509300a9b597f6f0f1b78853f705af506b3abf6/research/r21/s2g_experiment.py) i [weryfikator replay](https://github.com/DonkeyJJLove/moon-los/blob/7509300a9b597f6f0f1b78853f705af506b3abf6/research/r21/s2g_replay_verify.py).

[4] [D6C — HDFS](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/f5bb7b9448451226b87da977bbfd5095e9cb592f/docs/r21-d6c-factorized-computation.md).

[5] [D7–D10 — Collector](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/2d2c902f315023ec527e30ec4f33a04c5c582fff/docs/r21-d7-d10-collector.md).

[6] [Cornell University — Redundancy elimination, 2026](https://www.cs.cornell.edu/courses/cs4120/2026sp/notes.html?id=redund_elim).

[7] [Flajolet, Sipala, Steyaert — Analytic Variations on the Common Subexpression Problem, 1990](https://algo.inria.fr/flajolet/Publications/FlSiSt90.pdf).
