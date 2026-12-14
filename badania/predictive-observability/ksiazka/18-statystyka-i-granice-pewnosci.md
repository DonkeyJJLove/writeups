# 18. Statystyka i granice pewności

## Liczba rekordów nie jest jeszcze liczebnością dowodu

Raport z milionem wierszy może zawierać niewiele niezależnych informacji o skuteczności systemu. Wiersze jednego procesu dzielą konfigurację, stan pamięci, źródło etykiety i ten sam błąd instrumentacji. Ich liczba dobrze opisuje objętość przetwarzania. Nie musi opisywać liczby niezależnych okazji do sprawdzenia hipotezy. Pierwszą czynnością analityka jest więc wskazanie jednostki, którą można rzeczywiście ponownie wylosować lub wykonać niezależnie.

W statycznym zbiorze może nią być pełna sesja albo cykl pracy urządzenia. W eksperymencie z pamięcią adaptacyjną jest nią zwykle cały strumień uczenia wraz z próbą oceny. Checkpointy tego strumienia pozostają powiązane. W badaniu transferu jednostką może być niezależna konfiguracja fizyczna, instalacja lub rodzina procesów. Wybór zależy od twierdzenia, które chcemy opublikować.

E-AOC-02 podaje 600 seedów, lecz 30 odrębnych trajektorii domenowych i siedem wariantów polityki. Nie należy mechanicznie zamieniać 600 na 30 ani twierdzić, że wszystkie losowania są bezwartościowe. Trzeba określić populację: wynik może charakteryzować powtarzane losowanie z badanego generatora, natomiast nie obejmuje automatycznie 600 rodzin zachowań. E-SEM-05 zawiera 40 konfiguracji fizycznych i 360 pochodnych prezentacji. Druga liczba opisuje ekspozycje, a nie 360 niezależnych urządzeń.

## Najpierw cztery liczniki

Podstawowe wskaźniki należy wyprowadzać z jawnej macierzy pomyłek. TP oznacza poprawnie wskazany przypadek dodatni, FN przeoczony dodatni, FP fałszywy alarm na ujemnym, a TN poprawnie rozpoznany ujemny. Dodatniość ma znaczenie domenowe: w jednym badaniu oznacza zmianę ciśnienia, w innym wynik uwierzytelnienia, a w pojedynku niedozwolony skutek. Wspólna nazwa wskaźnika nie ujednolica etykiet.

Obliczenia mają postać: FPR = FP / (FP + TN), FNR = FN / (FN + TP), czułość = TP / (TP + FN), BER = (FPR + FNR) / 2. Accuracy wynosi (TP + TN) / N. Wszystkie mianowniki trzeba zachować obok wartości procentowych. Gdy w próbie nie ma jednej klasy, odpowiadający jej warunkowy wskaźnik jest nieokreślony, a nie równy zeru.

E-LOG-01 pozwala wykonać rachunek bez interpretacyjnej dowolności. HDFS ma 14 066 TN, 25 FP, 59 FN i 162 TP, razem 14 312 ocen. Z tego wynikają: FPR około 0,1774%, FNR około 26,6968%, czułość około 73,3032%, BER około 13,4371% i accuracy około 99,4131%. Wysoka wartość ostatniej miary współistnieje z przeoczeniem ponad jednej czwartej przypadków dodatnich.

Jeżeli kontrakt wymaga FNR najwyżej 10%, ten punktowy wynik nie spełnia warunku. Nie zmienia tego zerowa różnica pomiędzy skróconym wykonaniem a pełną regułą większościową. Pierwszy test sprawdza poprawność względem etykiet, drugi zachowanie odpowiedzi istniejącego algorytmu. Oba są potrzebne i mają odmienne mianowniki.

## Gdy bardzo wysoka trafność ukrywa małą klasę

E-LOG-05 obejmuje 49 964 oceniane prefiksy SSH. Zapisane liczniki to 75 TN, 5 FP, 30 FN i 49 854 TP. Accuracy wynosi około 99,9299%, lecz FPR to 5/80, czyli 6,25%. Wielka liczba przypadków drugiej klasy nie dodaje informacji do mianownika osiemdziesięciu zaakceptowanych logowań.

W tym zadaniu model przewiduje jawny wynik z prefiksu. Wynik nie dowodzi rozpoznawania tożsamości, zamiaru ani autorstwa AI. Znaczenie etykiet jest równie ważne jak precyzja rachunku. Nazwanie takiej macierzy „detekcją wrogiego AI” byłoby zmianą zadania dokonaną już po pomiarze.

Praktyczna reguła redakcyjna brzmi: obok każdej wysokiej miary zbiorczej należy podać wielkość obu klas i główne błędy warunkowe. Jeżeli jedna klasa jest mała, plan kolejnego badania powinien zapewnić jej odpowiednią reprezentację. Nie wystarczy zwiększyć liczbę typowych zdarzeń, które algorytm już rozpoznaje.

## Zero błędów i dokładna granica

Zero zaobserwowanych błędów jest wynikiem próby, nie dowodem zerowego ryzyka populacyjnego. Dla niezależnych prób Bernoulliego o wspólnym prawdopodobieństwie błędu p prawdopodobieństwo zera błędów wynosi (1 − p)^n. Rozwiązanie równania (1 − p)^n = α daje jednostronną górną granicę p_U = 1 − α^(1/n). Jest to szczególny przypadek dokładnej konstrukcji dwumianowej opisanej w podręczniku NIST.

Przy α = 0,05 otrzymujemy następujące **obliczenia ilustracyjne**. Nie nadają one automatycznie statusu kwalifikacji żadnemu zbiorowi.

| Zero błędów w n niezależnych próbach | Jednostronna górna granica 95% |
| --- | --- |
| 24 | 11,7346% |
| 30 | 9,5034% |
| 80 | 3,6754% |
| 99 | 2,9807% |
| 140 | 2,1171% |
| 279 | 1,0680% |
| 299 | 0,9969% |
| 300 | 0,9936% |
| 600 | 0,4980% |

Wynik E-SEM-03 ma zero fałszywych alarmów ciśnienia w 140 przypadkach nominalnych, bez dodatkowo nałożonego błędu wskazania. Ta etykieta nie jest niezależną ekspertyzą metrologiczną czujnika. Odpowiadająca temu ilustracyjna granica iid wynosi około 2,1171%, zgodnie z wartością zachowaną w źródle. Nie wolno podstawić wszystkich 419 przypadków do mianownika FPR: 279 pozostałych dotyczy innej klasy. Nie wolno również zamienić rozwojowego, zależnego zbioru z jednego stanowiska w losową próbę przyszłych instalacji samą zmianą wzoru.

Zero FN w 279 przypadkach zmienionych daje w tym samym ilustracyjnym rachunku granicę około 1,0680%. To inny parametr i inny mianownik. Gdy kontrakt żąda górnej granicy poniżej 1%, sam fakt zera błędów w tej liczbie prób nie wystarcza nawet przy korzystnym założeniu niezależności.

## Ile prób potrzeba do wybranego zdania

Dla jednego z góry wybranego warunku, stałej liczebności i zera błędów minimalną liczbę prób można wyznaczyć z n ≥ ln(α) / ln(1 − p_max), zaokrąglając w górę i sprawdzając wynik dla ścisłej nierówności użytej w kontrakcie. Przy jednostronnym poziomie 95% potrzeba 299 prób dla granicy poniżej 1%, 99 dla 3% i 29 dla 10%.

Te wartości są warunkowym planem dla scenariusza zera błędów. Nie są analizą mocy dla wykrycia różnicy między dwoma obserwatorami. Nie uwzględniają błędów, które faktycznie mogą się pojawić, zależności w strumieniu, trudnych klas ani zmian rozkładu. Liczebność kampanii powinna wynikać z oczekiwanych efektów i sposobu analizy, a nie z atrakcyjności liczby 299.

Wielokrotne twierdzenia zużywają wspólny budżet błędu statystycznego. Prosty konserwatywny plan dzieli α między m ustalonych warunków. Dla czterech takich warunków i granicy 1% rachunek zera błędów daje 437 prób na właściwy mianownik; dla dwunastu — 546. Nie oznacza to, że dwanaście ramion zawsze wymaga dokładnie takiej poprawki. Liczy się zarejestrowana rodzina twierdzeń i reguła łącznego wnioskowania.

Jeżeli wszystkie warunki muszą być spełnione do jednej złożonej decyzji, konstrukcja testu może wyglądać inaczej niż rodzina oddzielnych deklaracji przewagi. Plan powinien opisywać tę logikę przed oceną. Tabela liczebności służy wykazaniu wpływu przyjętych założeń, a nie zastępuje projektu statystycznego.

## Sparowane porównanie chroni sens eksperymentu

W porównaniu W3 z S0 oba ramiona powinny otrzymać odpowiadające sobie zadania. Różnicę skuteczności liczymy na sparowanych wynikach, zachowując identyfikator strumienia. To pozwala odróżnić przypadki, w których oba systemy radzą sobie równie dobrze, od tych, w których jeden rozwiązuje trudność niewidoczną dla drugiego.

Rozważmy **przykład rachunkowy**, bez statusu eksperymentu. W stu wspólnych próbach oba systemy wygrywają 80 razy, oba przegrywają 8 razy, W3 wygrywa samodzielnie 10 razy, a S0 samodzielnie 2 razy. Estymata różnicy wynosi 8 pp. Informacja o przewadze pochodzi przede wszystkim z dwunastu niezgodnych par. Traktowanie dwustu wyników jako niezależnych ignorowałoby konstrukcję badania.

Przedział dla różnicy musi odpowiadać tej konstrukcji i planowi próby. Przy wielu epizodach jednego strumienia resampluje się całe niezależne strumienie, zachowując w nich sparowane ramiona i checkpointy. Przy dwóch strumieniach rozwojowych nie otrzymujemy wiarygodnej szerokiej generalizacji przez wielokrotne losowanie ich wierszy. Metoda obliczeniowa nie tworzy nowych niezależnych doświadczeń.

Niegorszość wymaga zarejestrowanego marginesu oraz odpowiedniej jednostronnej granicy różnicy. Jeśli dolna granica pozostaje powyżej minus 2 pp, można rozpatrywać spełnienie takiego warunku w zadeklarowanym zakresie. Brak istotności testu różnicy od zera nie jest równoważny temu zdaniu. Również margines nie odnawia się bez końca przy kolejnych wersjach obserwatora.

## Checkpointy, dobieranie wersji i ponowne używanie próby

E-AOC-04 zapisuje checkpointy 0, 8, 32 i 128 oraz dwa strumienie. Daje to materiał do opisu przebiegu uczenia. Cztery punkty tego samego strumienia nie są czterema niezależnymi replikami. Rosnąca trafność prognozy jest informacją o tych przebiegach, a nie automatycznym dowodem trwałego trendu w populacji.

Dwork i współautorzy opisali problem adaptacyjnego używania holdoutu: kolejne hipotezy i poprawki wybrane po obejrzeniu wyników mogą dopasować się do samej próby oceny. W naszej metodzie praktycznym następstwem jest odrębność danych rozwojowych, kalibracyjnych i końcowych oraz zachowanie historii wszystkich wersji. Cytowana praca nie oznacza, że w repozytorium wdrożono jej algorytm reusable holdout.

Najprostszy plan kończy rozwój przed otwarciem próby kwalifikacyjnej. Jeżeli po wyniku poprawiamy obserwator, wcześniejsza próba staje się częścią wiedzy rozwojowej. Nowa kwalifikacja wymaga świeżego materiału albo uprzednio zarejestrowanej metody kontrolowanego ponownego użycia. Nazwanie starego zbioru „testowym” nie przywraca jego niezależności.

Podglądanie wyniku po każdej partii i zatrzymanie kampanii po przekroczeniu progu również wymaga osobnego planu. Howard i współautorzy rozwijają sekwencje przedziałów ufności z gwarancją jednoczesną w czasie. To przykład właściwej klasy narzędzi dla takich zadań, z konkretnymi założeniami. Zwykły przedział dla ustalonego n nie staje się sekwencyjnie ważny przez częstsze przeliczanie.

## Losowy audyt pominięć

Obserwator wybiera, co uważa za ważne. Jeśli kontrolujemy wyłącznie jego alarmy, nie widzimy cichych błędów w pominiętych obszarach. Audyt musi obejmować losowo wybrane pominięcia i przypadki uznane za rozstrzygnięte. Losowanie powinno nastąpić przed poznaniem wyniku, a prawdopodobieństwo wyboru musi zostać zapisane.

Gdy trudne klasy są kontrolowane częściej, surowy odsetek błędów w audycie nie musi być odsetkiem dla całej eksploatacji. Raport zachowuje wyniki warstwowe oraz schemat doboru. Oszacowanie łączne może wymagać wag odpowiadających prawdopodobieństwu włączenia. Klasa o zerowej szansie kontroli pozostaje poza empirycznym zasięgiem takiego oszacowania.

Nie wolno również ważyć wyników w celu ukrycia klasy krytycznej. Wymóg warunkowy dla rzadkiego rodzaju naruszenia pozostaje osobną bramką. Nawet mały błąd zbiorczy może współistnieć z bardzo dużym ryzykiem w jednej klasie, jeśli ta klasa rzadko występuje w próbie.

## Ogon opóźnień ma własną próbę

Średni czas nie zastępuje p99. Jeżeli wymaganie brzmi „co najmniej 99% reakcji kończy się do pięciu milisekund”, można badać przekroczenie pięciu milisekund jako zdarzenie binarne. W idealizowanym planie iid, z góry ustalonym n i zerem przekroczeń, 299 prób daje jednostronną górną granicę częstości przekroczeń poniżej 1%. To zastosowanie wcześniejszego rachunku, a nie uniwersalny sposób kwalifikacji latencji.

Rzeczywiste opóźnienia zależą od obciążenia, rozgrzania, współbieżności, kolejek i wspólnych zasobów. Próbę trzeba rozwarstwić lub grupować zgodnie z tymi warunkami. Raport podaje definicję początku i końca pomiaru, liczbę timeoutów oraz sposób potraktowania przebiegów, które nie zakończyły się przed zamknięciem okna. Usunięcie timeoutów zawyża jakość ogona.

Wynik E-SEM-04 — średnio około 20,105 s dostępności obserwacji sygnału — nie jest pomiarem czasu wykonania inferencji ani całego toru produkcyjnego. W modelu 0n długość harmonogramu jest obliczeniem z zadanych czasów. Wszystkie trzy wielkości mogą być użyteczne, lecz nie wolno umieścić ich pod jedną kolumną „latencja” bez kwalifikatora.

## Trzy rodzaje niepewności

Niepewność statystyczna dotyczy zmienności próby względem określonej populacji. Niepewność etykiety dotyczy tego, czy przypadek został prawidłowo oceniony. Niepewność modelu świata dotyczy zgodności generatora, symulacji lub stanowiska z przyszłym zastosowaniem. Przedział ufności dla pierwszej nie usuwa dwóch pozostałych.

Hadoop w E-LOG-03 dobrze pokazuje znaczenie etykiet. Zachowana wersja oceny ma 44 TP i 11 FP, a późniejszy wariant etykiet 43 TP i 12 FP. Decyzje stałego alarmu nie muszą się zmienić, żeby zmieniła się macierz. Raport powinien zachować wersję etykiet i pokazać wrażliwość wniosku. Liczba wyświetlona z większą liczbą miejsc po przecinku nie rozwiązuje rozbieżności definicji.

Wynik z kontrolowanego generatora ma też ograniczony transfer. Można wykonać wiele niezależnych losowań w jego obrębie i bardzo dokładnie oszacować zachowanie właśnie tam. Przejście do innego źródła, topologii albo reżimu czasowego wymaga nowej próby. E-SEM-05 stanowi konkretny przykład negatywnego transferu, którego nie wolno zagłuszyć dużą liczbą poprawnych testów rozwojowych.

## Ćwiczenie z rozwiązaniem

Raport deklaruje „FPR poniżej 1% z pewnością 95%”, ponieważ nie znaleziono żadnego fałszywego alarmu w 419 epizodach C16C. Poproś o licznik i mianownik, a następnie popraw zdanie.

Rozwiązanie: w badaniu ciśnienia mianownik FPR wynosi 140, a licznik zero. Pozostałe 279 epizodów służy ocenie klasy dodatniej. Ilustracyjna jednostronna granica iid wynosi około 2,1171%, nie mniej niż 1%. Ponadto zbiór jest rozwojowy, pochodzi z jednego stanowiska i wymaga uzasadnienia niezależności. Poprawne zdanie brzmi: „W zapisanej próbie rozwojowej nie zaobserwowano fałszywych alarmów ciśnienia w 140 przypadkach bez dodatkowo nałożonego błędu wskazania; warunkowy rachunek iid daje górną granicę około 2,1171%, bez deklaracji niezależnej kwalifikacji populacyjnej”.

Drugie zadanie: HDFS oszczędza 101 446 z 219 037 odczytów i zachowuje decyzję większościową bez różnic. Czy to wystarczy do spełnienia FNR ≤ 10%? Nie. Oszczędność wynosi około 46,3145%, ale FNR nadal wynosi 59/221, czyli około 26,6968%. Optymalizacja wykonania zachowała również błędy punktu odniesienia.

## Źródła i dalsza lektura

[NIST/SEMATECH, Confidence intervals: dokładne przedziały dwumianowe](https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm).

[Dwork i in., Generalization in Adaptive Data Analysis and Holdout Reuse, 2015](https://proceedings.neurips.cc/paper/2015/hash/bad5f33780c42f2588878a9d07405083-Abstract.html).

[Howard i in., Time-uniform, nonparametric, nonasymptotic confidence sequences, Annals of Statistics 49(2), 2021](https://doi.org/10.1214/20-AOS1991). [Wersja autorska](https://arxiv.org/abs/1810.08240).

[E-LOG-01: HDFS](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-scores.json).

[E-LOG-03: Hadoop](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hadoop-scores.json).

[E-LOG-05: prefiksy SSH](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/ssh/scores.json).

[E-SEM-03: C16C](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/scores.json).

[E-SEM-04: czas obserwacji](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/timing_and_audit.json).

[E-SEM-05: transfer Texas](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence/texas/scores.json).

[E-AOC-02: generator i raport laboratorium](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/summary.json).

[E-AOC-04: checkpointy rozwojowe](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/metrics.json).

[Spis treści książki](README.md).
