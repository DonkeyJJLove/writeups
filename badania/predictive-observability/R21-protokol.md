# R21 — reinwestowanie budżetu w dowody rozstrzygające

**Wersja protokołu:** 0.1  
**Data prerejestracji:** 17 grudnia 2026 r.  
**Status:** plan badania; R21 nie został jeszcze wykonany.  
**Zakres:** selekcja i weryfikacja dowodów przy równym, całkowitym budżecie systemu.

## Uzasadnienie

R20F wykazał 46,87% mniej CPU w składniku planowania, kolejek, symulowanych odczytów i weryfikacji niż silny grupowany planista, przy identycznych śladach i decyzjach. Nie wykazał poprawy jakości rozstrzygnięć. W R20G rzeczywisty OpenTelemetry Collector Contrib v0.167.0 uczestniczył w ośmiu parach na dwóch odizolowanych laboratoriach; spadek CPU całego przebiegu wyniósł 3,15%, a czasu ściennego 2,97%. To za mała seria, by potwierdzić przewagę całego systemu. Pełny zakres podaje [raport R20](./R20-wyniki-i-koncepcja-kontroli-czlowieka.md).

R21 sprawdza, czy margines uzyskany przez oszczędniejsze planowanie można przeznaczyć na niezależne obserwacje, które poprawią rozstrzyganie przy tym samym koszcie całej ścieżki.

## Pytanie, hipoteza i warunek obalenia

**Pytanie:** czy cyklometr reinwestujący oszczędzony budżet w dodatkowe źródła lub niezależne potwierdzenia uzyskuje więcej poprawnych rozstrzygnięć na tę samą pulę niezależnych scenariuszy, bez przekroczenia budżetu ani pogorszenia błędnych rozstrzygnięć ponad wcześniej ustalony margines?

**Hipoteza:** selekcja według brakujących relacji i wartości rozstrzygającej obserwacji zwiększy poprawny odsetek rozstrzygnięć względem R20 bez reinwestycji i najmocniejszego grupowanego punktu odniesienia.

Hipoteza zostaje obalona, jeżeli wzrost nie powtórzy się na zamrożonym zbiorze testowym, zniknie po wyrównaniu pełnego kosztu, wynika z przecieku etykiet lub ponownego użycia tej samej informacji albo naruszy uprzednio zapisane limity bezpieczeństwa. Sam wzrost liczby odczytów, kandydatów, trafień na danych treningowych lub spadek CPU planowania nie potwierdza hipotezy.

## Ramiona porównania

Porównuj te same scenariusze i dostępne wejścia w czterech wariantach:

1. **Silny planista grupowany:** grupowanie i kontynuacja bez sztucznego ograniczania horyzontu.
2. **Cyklometr bez reinwestycji:** zachowanie R20 przy tej samej polityce wykorzystania oszczędzonego czasu.
3. **Cyklometr R21:** zaoszczędzony budżet przeznaczaj na nowe, niezależne obserwacje lub niezależne potwierdzenia. Odczyt tego samego źródła, kopia zdarzenia ani ponowne podanie odpowiedzi tego samego modelu nie stanowią nowego dowodu.
4. **Rzeczywisty tor OpenTelemetry:** kolektor, konfiguracja receiverów, processorów i exporterów oraz równoważny odbiorca podejmujący decyzję. Przypnij obraz lub binarium, konfigurację, sumy, komponenty i wersje. R20 używał Contrib v0.167.0; dla porównywalności powtórz tę wersję, a wersję aktualną w dniu zamrożenia badania traktuj jako osobny wariant. [Oficjalny wykaz wydań](https://github.com/open-telemetry/opentelemetry-collector-contrib/releases) wskazuje v0.167.0 z 10 grudnia 2026 r.; [architektura kolektora](https://opentelemetry.io/docs/collector/architecture/) opisuje tor receiver–processor–exporter.

Porównanie z OpenTelemetry obejmuje cały tor potrzebny do uzyskania tego samego rodzaju wyniku. Nie utożsamiaj kosztu samego collectora z kosztem systemu, który na jego danych podejmuje decyzję.

## Materiał i niezależność

Przed pierwszym uruchomieniem zamroź protokół, kod, konfiguracje, ziarna, generator, kolejność i reguły wykluczeń. Opublikuj SHA-256 manifestu. Parametry dobieraj na osobnym zbiorze; etykiety zbioru testowego ujawnij dopiero po zamrożeniu. Po ich ujawnieniu nie zmieniaj progów, budżetu, definicji przypadku ani wyniku głównego.

Materiał obejmuje przypadki zerowe, dodatnie, niekompletne i niejednoznaczne; heterogeniczność kanałów; niezależne i współdzielone braki; opóźnienie źródeł; bursty, zmianę warunków i dryf. Etykieta rzeczywistego efektu pochodzi od niezależnego arbitra i nie jest dostępna algorytmom ani dostrajającym podczas wyboru obserwacji.

Jednostką niezależności jest **scenariusz lub sesja**, a nie rekord, log, okno ani wygenerowana kopia. Powtórzenia tej samej sesji są klastrowane. Rozmiar próby ustal analizą mocy na poziomie tej jednostki, używając minimalnej różnicy praktycznej określonej przed walidacją. Zbyt mała liczba niezależnych jednostek oznacza wynik nierozstrzygający.

Oddziel wykrycie zmiany lub skutku od atrybucji wykonawcy. Nie klasyfikuj działania jako ludzkiego lub agentowego bez niezależnie potwierdzonego pochodzenia, obiektu i efektu. Etykiety symulatora sprawdzają implementację; nie dowodzą zachowania na Windows.

## Budżet i miary

Każdemu wariantowi przydziel ten sam, z góry ustalony limit oraz identyczne scenariusze. Mierz całą ścieżkę: CPU planisty, kolektora, parsowania, kolejek, odczytów, weryfikatorów i modeli; czas ścienny; pamięć; bajty i operacje I/O; wielkość danych przechowywanych; liczbę odczytów; opóźnienia; wywołania i tokeny modeli oraz czas operatora. Raportuj wartości surowe i niepewność pomiaru.

**Pierwotna miara jakości:** udział wszystkich kwalifikujących się, niezależnych scenariuszy poprawnie rozstrzygniętych przed limitem czasu i kosztu. Mianownikiem jest cała zamrożona populacja, nie tylko scenariusze, na które system odpowiedział.

Osobno raportuj fałszywe rozstrzygnięcia, pominięte efekty, abstencje, pokrycie źródeł, błędy etykiet i wyniki nieocenialne. Pokaż macierze klasyfikacji, przedziały ufności klastrowane po sesjach, p50/p95/p99 opóźnienia oraz koszt poszczególnych składników i całego toru. Użyj identycznych limitów i zasad zatrzymania. Zachowuj każdy wykluczony przypadek wraz z powodem.

## Ablacje i falsyfikacja

Wykonaj oddzielne ablacje: bez metawarstwy/cyklometru; z metawarstwą bez reinwestycji; z reinwestycją bez dodatkowego modelu; z modelem bez dodatkowych niezależnych obserwacji; oraz z pełnym wariantem R21. Zapisz kontrasty przed testem. Nie przypisuj cyklometrowi zysku pochodzącego z większej liczby odczytów, tokenów lub dodatkowego obliczenia bez osobnego pomiaru.

Każdy wariant przechodzi kontrolę przecieku etykiet, odtworzenie identycznego wejścia, zmianę kolejności, wspólne błędy modeli, braki i odmowy kanałów, duplikaty źródeł, opóźnione dane oraz dryf. Dodaj kontrole negatywne i przypadki, w których bezpiecznym wynikiem jest wstrzymanie decyzji. Odrzuć poprawę opartą na przyszłym wpisie, błędnym połączeniu sesji, etykiecie dostępnej przed czasem lub niezmierzonym koszcie.

## Trzy lustra i operator

Każda obserwacja R21 zapisuje trzy perspektywy: **cel i sprawdzane niezmienniki; aktualne dowody, braki, relacje i konkurencyjne hipotezy; niezależnie zweryfikowany skutek oraz pokwitowanie**. Rozbieżność ma zwiększać widoczną niepewność albo blokować rozstrzygnięcie, a nie być wygładzana.

Zrozumiałość i kontrolę operatora badaj osobno, w zaślepionej próbie. Losowo przydzielaj porównywalne przypadki do zwykłego widoku i widoku semantycznego. Zapisuj, czy operator prawidłowo wskazał cel, źródło dowodu, brakujące dane, granice pewności i bezpieczny następny krok; mierz czas oraz błędne zatwierdzenia. Pytania, próg istotnej różnicy i procedurę ustal przed ujawnieniem wyników. Zrozumiałość nie wynika z CPU, zgodności modeli ani samej obecności opisu w logu.

## Analiza i decyzja

Zachowaj wszystkie przebiegi: zerowe, negatywne, niekompletne i awaryjne. Każde odstępstwo opisz wraz z przyczyną. Nie usuwaj niekorzystnych wyników, nie zmieniaj kryteriów sukcesu po zobaczeniu danych i przedstaw analizę wrażliwości obejmującą uzasadnione warianty.

R21 przechodzi bramkę jakości tylko wtedy, gdy dolna granica uprzednio wybranego przedziału ufności dla poprawy pierwotnej miary przekracza z góry ustalony minimalny efekt praktyczny, limity błędnych rozstrzygnięć nie są naruszone, a pełny koszt mieści się w równym budżecie. Wynik operatora raportuj osobno. Bez badania operatorów nie deklaruj poprawy kontroli człowieka. Niespełnienie bramki oznacza wynik negatywny lub nierozstrzygający.

## Rozdzielenie od próby MOON

P16-B i każda ciągła obserwacja Windows pozostają odrębnymi pomiarami. Nie zmieniaj ich kadencji, uprawnień, ustawień, danych, plików STOP ani procesu, aby dopasować R21. Najpierw wykonuj replay w kopii badawczej. Ewentualną późniejszą próbę na żywo rozpocznij jako nowy, jawnie oznaczony etap po zamrożeniu protokołu; nie nadpisuj historycznej podstawy. Do publicznego repozytorium trafiają tylko kod, protokół i syntetyczne lub zatwierdzone do publikacji dane.

## Źródła

- [Raport R20](./R20-wyniki-i-koncepcja-kontroli-czlowieka.md)
- [OpenTelemetry Collector Contrib — oficjalne wydania](https://github.com/open-telemetry/opentelemetry-collector-contrib/releases)
- [OpenTelemetry Collector — architektura](https://opentelemetry.io/docs/collector/architecture/)
