# R21-D3 — certyfikat niezmienności decyzji przy pominiętych obserwacjach

**17 grudnia 2026 · dowód dla modelu syntetycznego, nie kwalifikacja cyberobrony.**

R21-D3 zmienia przedmiot optymalizacji: zamiast szacować, czy niewykonany odczyt prawdopodobnie nic nie wniesie, obliczamy przedział wszystkich decyzji możliwych po uzupełnieniu nieodczytanych bitów. Jeżeli oba krańce dają identyczny werdykt, dalszy odczyt jest logicznie zbędny dla zamrożonej funkcji decyzji. Dotyczy również abstencji. Przy przekroczonym budżecie lub braku źródła system zwraca nierozstrzygnięcie zamiast zgadywać.

W modelu równoznaczność jest twierdzeniem dla każdego uzupełnienia, nie wnioskiem statystycznym z prób. Warunek wymaga określonej struktury: wzajemnie wykluczających się dróg obserwacji, warunkowo niezależnych bitów, jednego właściwego czujnika i znanej kalibracji sygnału kontekstu. Z niej wynika ważony posterior, którego granice daje suma znanej dodatniej masy oraz całej masy pozostałej. Dokładna arytmetyka całkowita eliminuje tu błędy zmiennoprzecinkowe na progach decyzji.

W przebiegu 100 000 syntetycznych sesji nie wystąpiła żadna różnica decyzji przy pełnym budżecie pomiędzy certyfikowanym a pełnym dekoderem. Przy 64 czujnikach i 98% trafności metasygnału zapisano 50 000 logicznych odczytów zamiast 1 625 000 na 25 000 sesji (96,92% redukcji), przy FPR 2,01%, FNR 2,13% i braku abstencji. Osobna enumeracja objęła 17 920 konfiguracji i trzy limity odczytów. Przy rozjechanej kalibracji 98%/60% równoważność decyzji zachowała się, ale wspólna FPR i FNR wzrosły do około 21%. W poprawnie skalibrowanym wariancie 60%/60% pełny dekoder abstynował we wszystkich przypadkach. Wyniki nie są pomiarami CPU, I/O, opóźnienia ani przewagi nad OpenTelemetry; równie poinformowana polityka certyfikowana może osiągnąć to samo.

W istniejącym eksperymencie HDFS certyfikat przedziałowy dla zamrożonego drzewa 24 zdarzeń potrzebował wszystkich 219 037 zdarzeń (14 312 bloków). D3 nie rozwiązuje tego empirycznego ograniczenia. Dalsza praca polega na sprawdzeniu, czy właściwy wcześniejszy metasygnał oraz struktura relacji pozwalają wyznaczyć na realnym materiale istotnie węższy, audytowalny przedział decyzji, bez dostępu do dalszych danych, i czy koszt wygenerowania metasygnału opłaca się w całościowym budżecie. Holdout R21 pozostaje nieotwarty.

## Odtwarzanie

- [Formalny dowód i opis eksperymentu](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/8af2b202d381a97412feac0d7145956fbb91d4fe/docs/R21-D3-CERTIFIED-ROUTING.md).
- [Implementacja certyfikatu](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/8af2b202d381a97412feac0d7145956fbb91d4fe/arena/certified_routing.py).
- [Wynik maszynowy](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/8af2b202d381a97412feac0d7145956fbb91d4fe/reports/r21-d3-results.json).
- [Ograniczenie zastanej telemetrii HDFS](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/main/docs/risk-frontier-hdfs.md).
