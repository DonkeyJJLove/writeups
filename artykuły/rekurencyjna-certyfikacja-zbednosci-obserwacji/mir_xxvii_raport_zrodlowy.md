# Materiał źródłowy: MIR-XXVII-FOV

Odtworzony tekst raportu badawczego z 3 grudnia 2026 r., wersja odczytana z archiwum autora 6 grudnia. To zachowany raport, nie nowa replikacja. Kod, pierwotna konfiguracja, tablice światów i surowe czasy nie zostały skopiowane do tego katalogu; poniższe dane należy odczytywać jako wyniki raportowane w tym doświadczeniu. Wskazany na końcu historyczny SOURCE_AUDIT.md nie jest częścią niniejszego snapshotu.

---

# MIR-XXVII-FOV — wartość przyszłej obserwowalności

**Reżim naukowy.** Wykonano dokładne obliczenia oraz 200 000 sparowanych losowań. Punktem odniesienia jest pełny obserwator, a nie wyidealizowana wiedza o rzeczywistym stanie.

## Hipoteza i formalizm

Niech świat s opisuje całą zadeklarowaną trajektorię, A(s) poprawną decyzję, O(s) pełny ślad. Zbiór B po historii h zawiera wszystkie światy zgodne z wykonanymi odczytami. Bezstratne zakończenie zachodzi, gdy dla każdej pary s,t w B z A(s) != A(t), pełne ślady O(s), O(t) są takie same. Jeżeli pełny obserwator może je odróżnić, polityka redukcji nie może ich pozostawić w jednej klasie. Jeżeli pełne ślady są już identyczne, UNKNOWN jest poprawnym epistemicznie zachowaniem, nie dowodem prawdy.

Definiujemy roboczy **Future Observability Binding (FOB)**: w chwili wyboru pomiaru każda możliwa odpowiedź musi pozostawiać klasę hipotez, z której istnieje dalsza polityka spełniająca warunek końcowy. Dla t=H: W_H(B) oznacza powyższą własność. Rekurencyjnie W_t(B) zachodzi wtedy, gdy istnieje dostępny wybór a taki, że dla każdego możliwego wyniku y zachodzi W_{t+1}(B_{a,y}). Definicja różni się od bieżącego zysku informacyjnego: pomiar może być bezużyteczny samodzielnie, lecz pozwalać na właściwy wybór kolejnego sensora. Dowód warunkowy wynika z indukcji wstecznej. Przy jednolitym priorze koszt V_t(B) obliczamy jako minimum kosztu a pomnożonego przez liczebność B plus suma optymalnych kosztów niepustych podklas; V_H wynosi 0 lub nieskończoność. Jest to standardowa konstrukcja planowania na zbiorach informacji; nowość matematyczna nie została wykazana.

## Model i kontrole

Trzy fazy, zadeklarowane rodziny mechanizmów z odczytem b (dawny stan, już dostępny) i niezależnym stanem x (prawda dla decyzji). Wczesny sygnał routingu może nie informować o x, lecz wskazywać, który świadek jest niezależny przed zamknięciem okna. W rodzinie shares potrzebne są dwa składniki XOR z różnych faz; w blind część światów pozostaje nierozróżnialna nawet w pełnym śladzie. Jedna rodzina rozwojowa, jedna walidacyjna i pięć strukturalnie odmiennych testowych; reguła ogólna zna deklarację modelu rodziny, nie rzeczywisty świat. Nie jest to uczenie nowej dynamiki z nieznanych danych. Kod i konfiguracja zamrożone przed wykonaniem. Porównano pełny wariant, optimum statyczne, zachłanny wybór według bezpośredniej redukcji błędu Bayesa na koszt, optimum adaptacyjne i losowanie harmonogramu o równym oczekiwanym koszcie.

## Wyniki dokładne

88 światów testowych. 464 pary przeciwnej prawdy liczone wewnątrz rodzin; 8 nierozróżnialnych w pełnym śladzie, 456 rozróżnialnych. Adaptacyjne i statyczne optimum zachowały 456/456 i wszystkie decyzje (72 poprawne, 16 UNKNOWN). Zachłanna metoda straciła 152 pary. Losowa metoda straciła w wartości oczekiwanej 56,65079365 par. Wyliczono 384 harmonogramy statyczne w rodzinach testowych (dla obu znanych b sprawdzano ich dopuszczalność). 1784 kontrole dekodera przez jawne wyliczenie hipotez obejmują rozwój, walidację, test i dopuszczone losowe harmonogramy. Niezależne DP na jawnych zbiorach sprawdziło 800 stanów podproblemów i odtworzyło koszt każdej z siedmiu rodzin. W niezależnej kontroli 928 par obu certyfikowanych polityk nie stwierdzono utraty żadnego rozróżnienia dostępnego pełnej metodzie.

| Rodzina | Średni koszt pełny | Optimum statyczne | Optimum adaptacyjne |
|---|---:|---:|---:|
| deadline3 | 16 | 12 | 6 |
| parity | 11 | 8 | 6 |
| staggered | 11 | 8 | 5 |
| shares | 14 | 11 | 8 |
| blind | 17 | 16 | 7,5 |

Walidacyjna rodzina fallback nie wymaga drogiej obserwacji wczesnej: zarówno optimum statyczne, jak i adaptacyjne osiągają koszt 3. Zatem adaptacja nie musi dawać przewagi. W rodzinie shares zachłanny wybór nie rozstrzyga ani jednego z 16 stanów, chociaż wszystkie są rozróżnialne dla pełnej metody. Sama ocena marginalnej wartości kolejnego pomiaru jest nieadekwatna.

## Monte Carlo i koszty

Losowano 200000 niezależnych przypadków z mieszaniny pięciu ustalonych rodzin (równomierna rodzina i świat w rodzinie). Są to powtórzenia skończonego katalogu, nie 200000 niezależnych mechanizmów ani fizycznych pomiarów. Wyniki deterministyczne odczytywano z uprzednio dokładnie obliczonych tablic; losowe harmonogramy próbkowano osobno. 

| Wariant | Poprawne | Błędne zgody/odmowy | UNKNOWN | Odczyty | Ważony koszt |
|---|---:|---:|---:|---:|---:|
| pełny | 180140 | 0/0 | 19860 | 1199867 | 2759259 |
| statyczny | 180140 | 0/0 | 19860 | 639001 | 2198393 |
| zachłanny | 65048 | 0/0 | 134952 | 190339 | 761356 |
| adaptacyjny | 180140 | 0/0 | 19860 | 589723 | 1298986 |
| losowy | 49867 | 0/0 | 150133 | 569229 | 1299003 |

Adaptacja oszczędza 53% kosztu względem pełnego, 40,91% względem statycznego i 50,85% liczby odczytów względem pełnego. Sparowana średnia oszczędność kosztu wobec pełnego wynosi 7,301365 jednostki na przypadek (95% CI 7,29226–7,31047); wobec statycznego 4,497035 (4,48636–4,50771). Poprawa nad losowym przy równym oczekiwanym koszcie wynosi 65,1365 pkt proc. (64,92765–65,34535). Koszt różni się tu o 17 jednostek w całej próbce, zgodnie z losowaniem. Przy koszcie UNKNOWN=5 łączny koszt adaptacji to 1398286 wobec 2858559 pełnej metody (−51,08%) i 2297693 statycznej (−39,14%). Założenie kosztu UNKNOWN jest umowne.

## Rzeczywisty czas wykonania

Dwa benchmarki z rzeczywistym wywoływaniem tylko wybranych sensorów (po 800 przypadków, 7 powtórzeń, kolejność losowana). Pomiar drugi obejmuje wszystkie 5 strategii. Mediana online przy koszcie CPU 128 rund PBKDF2 na umowną jednostkę: full 217,187 ms, static 171,417 ms, adaptive 103,711 ms, random 104,048 ms, myopic 59,184 ms (ta ostatnia nie zachowuje rozróżnień). Oszczędność online adaptive względem full 52,25%, względem static 39,50%. Łączny koszt przygotowania wszystkich pięciu modeli, obejmujący również enumerację harmonogramów statycznych, wyniósł 5,173 ms w dodatkowym pomiarze. Przypisując w całości tę kwotę adaptacji i nie doliczając jej pełnemu obserwatorowi, otrzymujemy 108,884 wobec 217,187 ms, ok. 49,87% oszczędności w droższym reżimie. Jest to konserwatywny szacunek łączący medianę online z pojedynczym pomiarem planowania, nie rozkład czasu end-to-end. Tani sensor: online 2,071 ms wobec 2,510 ms, ale z planowaniem ok. 7,244 ms; na krótkiej partii brak oszczędności netto. Maksimum pamięci śledzonej przez tracemalloc dla pojedynczej syntezy 156285 B. Nie jest to RSS ani koszt atestacji. Wcześniejszy benchmark i surowe czasy pozostają zapisane osobno.

## Najmniejszy kontrprzykład spoza modelu

Nominalnie dwa lustra odczytują x. Solver bez utraty decyzji wybiera tylko pierwsze. Po niezgłoszonej substytucji pierwszego źródła na stare b=1 przy x=0, pełny ślad zawiera sprzeczność (1,0) i dekoder daje UNKNOWN. Zredukowany ślad (1) daje ALLOW, czyli fałszywą zgodę. Przy b=0,x=1 powstaje fałszywa odmowa. Dokładnie zbadano oba symetryczne warianty (8 przypadków), jedna nowa fałszywa zgoda i jedna nowa fałszywa odmowa. W poprawnym modelu oba świadki są redundantne, ale po mutacji drugi ma wartość falsyfikacyjną. To obala bezwarunkową gwarancję. Do pełnego systemu potrzebny niezależny dowód aktualności modelu i zdolność do audytu nawet wtedy, gdy z modelu wynika jego pozorna zbędność.

## Wniosek

W skonstruowanej przestrzeni udało się wykazać i zmierzyć zachowanie przyszłej rozróżnialności. Można pominąć obserwację wtedy, gdy pozostałe działania zachowują możliwość rozstrzygnięcia wszystkich par istotnych dla przyszłej decyzji. Przed pomiarem wiadomo to z zadeklarowanego modelu i rekurencyjnego rozwiązania problemu na klasach zgodnych hipotez. Ekonomiczny efekt zależy od kosztu planowania oraz sensora. Gwarancja zawodzi po ukrytej mutacji relacji, więc nie dowodzi bezpieczeństwa realnego black-box ani dowolnej współewolucji. Wynik jest zgodny z istniejącą teorią aktywnego doboru sensorów; nową wartością programu jest połączenie z rozróżnieniem wartości falsyfikacyjnej i bieżącej relewancji w ewoluujących dowodach Meta-BOM. Nie jest to nowy ogólny rezultat matematyczny. Literatura i źródła: SOURCE_AUDIT.md.
