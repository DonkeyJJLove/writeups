# R21 — przegląd przydatności publicznych zbiorów

**Stan na 17 grudnia 2026 r.** To przegląd kwalifikacyjny źródeł, nie wynik eksperymentu. Żaden z poniższych zbiorów nie został użyty do wyboru parametrów R21 ani nie stanowi dowodu przewagi.

## Kryteria wejścia

Próba końcowa R21 wymaga minimum 400 niezależnych jednostek, rozdzielonych bez przecieku między rozwojem, walidacją i holdoutem. Jednostką ma być sesja lub scenariusz, a nie pojedynczy log, host ani etykieta. Potrzebne są też etykiety niezależne od badanego systemu, zdefiniowany materiał wejściowy dla wszystkich ramion, możliwość policzenia pełnego kosztu oraz brak powtarzających się zdarzeń lub kampanii między splitami.

## Kandydaci i decyzje

**WitFoo Precinct6 v2.1** ma 51 371 grafów incydentów oraz publiczne sygnały z produkcyjnych środowisk. To duży kandydat do rozwojowego stress-testu, ale w obecnej postaci nie kwalifikuje próby końcowej. Własna dokumentacja dostawcy mówi, że etykiety pochodzą z automatycznego silnika korelacji Precinct, a statusy analityków są rzadkie; część grafów nie ma odpowiadających sygnałów w oknie przechwycenia, a incydenty mogą dzielić leady i infrastrukturę. Metadane mniejszego wariantu pokazują 2 011 674 sygnałów na żywo, z czego 7 728 oznaczono jako złośliwe; 5 779 z nich ma status `Disrupted`, który dokumentacja określa jako status nadany automatycznie, a 1 931 pozostaje `Unprocessed`. Tabela sygnałów na żywo obejmuje 1 584 odrębne incydenty, podczas gdy oddzielna tabela historycznych leadów obejmuje 49 797 incydentów. Zatem 51 371 grafów nie oznacza 51 371 niezależnych, kompletnych sekwencji obserwacji z potwierdzonymi etykietami. Ewentualny użytek badawczy wymaga ograniczenia do jawnie wskazanych statusów ludzkiej adjudykacji, weryfikacji pokrycia w logach, grupowania po organizacji, wspólnych leadach, hostach i nakładających się przedziałach czasu oraz odseparowania tych samych grup między splitami. Dopóki te warunki i dostępność wystarczającej liczby grup nie zostaną sprawdzone, zbiór nadaje się co najwyżej do eksploracji etykiet automatycznych.

**AIT Log Data Set v2.1** zawiera wielodniowe normalne tło, etykiety zdarzeń i osiem przebiegów testbedu. To przydatny materiał do developmentu i testowania pipeline'u, ale osiem przebiegów nie osiąga wymaganego minimum 400 niezależnych scenariuszy końcowych. Wiele okien wyciętych z tych samych przebiegów nie zwiększa liczby niezależnych jednostek.

**CAM-LDS** udostępnia siedem scenariuszy ataku i warianty kroków, z etykietami powiązanymi z wykonaniem scenariuszy. Jest dobry do sprawdzenia interpretacji manifestacji ataku i integracji wielu źródeł, lecz nie zapewnia 400 niezależnych prób; dokumentacja wskazuje także brak symulacji normalnego zachowania użytkowników. Warianty z jednego łańcucha nie mogą być automatycznie liczone jako niezależne holdouty.

**Cyber Defense Benchmark — publiczny sample** zawiera jeden wieloetapowy campaign. Może służyć do sprawdzenia adaptera i odtworzenia pojedynczego scenariusza, ale nie do strojenia szerokiej generalizacji ani do kwalifikacji statystycznej R21.

**LANL, OpTC i zbiory oparte na dniach lub zdarzeniach** mają użyteczne dane telemetryczne, ale sama liczba rekordów i długość przechwycenia nie zapewniają niezależnych sesji/scenariuszy. Przed wykorzystaniem trzeba najpierw ustalić granice kampanii, sesji i wspólnych źródeł oraz zbudować audyt ich rozdziału. Nie wolno zamieniać tysięcy skorelowanych okien w tysiące niezależnych obserwacji.

## Wniosek operacyjny

Nie znaleziono w tym przeglądzie gotowego, publicznego holdoutu spełniającego jednocześnie wymóg 400 niezależnych sesji, niezależnych etykiet, porównywalnego wejścia i pełnego pomiaru kosztu. Najlepszy kolejny krok to użyć AIT-LDS i CAM-LDS wyłącznie do zamrożonego rozwoju adapterów i cech; osobno zbadać, czy WitFoo udostępnia wystarczającą liczbę incydentów z ludzką adjudykacją oraz czy da się je bezpiecznie pogrupować. Jeżeli nie, trzeba zorganizować kontrolowaną serię nowych scenariuszy z niezależnym arbitrem. Nie należy ogłaszać sukcesu na podstawie tych zbiorów ani traktować ich automatycznych etykiet jako prawdy.

## Źródła

- WitFoo Precinct6 dataset card, v2.1.0: https://huggingface.co/datasets/witfoo/precinct6-cybersecurity
- Wersjonowane metadane sygnałów: https://huggingface.co/datasets/witfoo/precinct6-cybersecurity/resolve/main/signals/metadata.json
- WitFoo dataset description and limitations: https://www.witfoo.com/research/precinct-6-dataset/
- AIT Log Data Set v2.1: https://zenodo.org/records/19483937
- CAM-LDS: https://zenodo.org/records/18390561
- Cyber Defense Benchmark public sample: https://huggingface.co/datasets/simbian/cyber-defense-benchmark
- LANL cyber data: https://csr.lanl.gov/data/cyber1/
- OpTC data release: https://github.com/FiveDirections/OpTC-data
