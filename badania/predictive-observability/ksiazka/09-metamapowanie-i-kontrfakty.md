# 09. Metamapowanie i kontrfakty

Metamapowanie opisuje, jak przenosimy obiekty, relacje i pytania między reprezentacjami. Może łączyć surowe zdarzenia z grafem wykonania, graf z rodziną wzorców albo model problemu z katalogiem pomiarów. Jego wartość polega na zachowaniu potrzebnych rozróżnień. Sam fakt, że dwa opisy można narysować podobnie, nie ustanawia ich równoważności.

Kontrfakt służy sprawdzeniu zależności: pytamy, jak zmieniłby się wynik po określonej zmianie przy zachowaniu pozostałych warunków. Wykonany kontrfakt w laboratorium ma prawdę referencyjną względem silnika tego laboratorium. Przeniesienie wniosku na rzeczywisty proces wymaga osobnego uzasadnienia zgodności modelu ze środowiskiem.

## 1. Mapowanie potrzebuje kontraktu

Dobry kontrakt mapowania wymienia dziedzinę wejścia, znaczenie obiektów, zachowane relacje, reguły wiązania tożsamości i pytania, na które wynik ma odpowiadać. Jeżeli źródło rozróżnia wykonanie, próbę i artefakt, mapowanie nie może połączyć ich w jeden węzeł tylko dlatego, że mają wspólną nazwę zadania.

Rozważmy projektowy graf, w którym wykonanie używa wersji wejścia, wytwarza wynik, a agregator przyjmuje wynik konkretnej próby. Wzorzec może zastąpić nazwy powtarzalnych ról symbolami. Wystąpienie musi jednak zachować wiązania symboli z rzeczywistymi identyfikatorami. Bez tego pytanie „który wynik wymaga ponownego przeliczenia?” traci obiekt odpowiedzi.

Mapowanie oznaczmy T, pytanie o źródło Q, a odpowiadające mu pytanie w reprezentacji Q'. Oczekiwany warunek ma postać Q'(T(E)) = Q(E) dla zadeklarowanego zakresu wejść E. Warunek można sprawdzać przez porównywanie odpowiedzi, niezależny dekoder albo dowód dla ograniczonej klasy struktur. Zakres musi być jawny; zachowanie jednej funkcji nie oznacza zachowania wszystkich przyszłych pytań.

Szczególnie ważne są relacje negatywne i nieznane. „Nie znaleziono rodzica” nie powinno być mapowane na „rodzic nie istniał”. „Wynik mógł zależeć od wejścia” nie powinno stawać się „wykazano wpływ”. Reprezentacja potrzebuje miejsca na brak dowodu, aby jej uporządkowanie nie usuwało istotnej niepewności.

## 2. Nierozróżnialność wyznacza granicę

Dwa wykonania są nierozróżnialne dla obserwatora, jeżeli do chwili decyzji dostarczają mu identyczne całe wejście. Obejmuje ono dane, metadane, wcześniej dostępne fakty i stan pamięci. Podobieństwo dwóch wybranych komunikatów nie wystarcza do takiego twierdzenia.

Jeżeli identyczne wejścia wymagają różnych odpowiedzi, dowolna deterministyczna funkcja tego wejścia musi pomylić się w przynajmniej jednym przypadku. Losowanie nie daje pewności rozwiązania obu. Metastruktura wyliczona wyłącznie z niepełnego wejścia może usprawnić pracę, ale nie odtworzy dowodu rozstrzygającej różnicy, której wejście nie zawiera.

Praktyczny wniosek jest konstruktywny. Zamiast bez końca przebudowywać abstrakcję, trzeba wskazać najmniejszy znany zestaw faktów rozdzielających tę parę. Następnie ustalamy, czy można zmierzyć go w odpowiednim miejscu i czasie. Nowa obserwacja musi zachować związek z właściwym wystąpieniem procesu; dodatkowa kolumna bez tego związku może pozostawić tę samą niejednoznaczność.

W przypadku modelowania metaprzestrzeni jest to przejście od konstrukcji do planu pomiaru. Model pomaga wyznaczyć brakujące rozróżnienie. Nie nadaje swoim relacjom statusu obserwacji środowiska ani uprawnienia do wykonania operacji.

## 3. Wykonany przykład skończonego rozróżnienia

E-AOC-01 jest publicznym raportem walidatora w AI Observability Cyclometer, zachowanym w commicie 3126a7059e9420461f9697f35c01369f6e492d2b pod ścieżką validation/evidence/current/structural-proof.json [1]. Raport ma status PASS i obejmuje skończony świat 1728 wykonań. Przy przygotowaniu książki odczytano ten artefakt; nie uruchomiono ponownie certyfikacji.

Kanał O0 dzieli badany świat na trzy klasy identycznych obserwacji. O1 i O2 mają po 1728 takich klas. Raport potwierdza, że O1 uszczegóławia O0 oraz że odpowiedzi na zadeklarowane pytania są stałe wewnątrz każdej klasy O1. Oznacza to sprawdzone rozróżnienie w tym skończonym modelu.

Istotny jest zakres pytań. Dokumentacja wskazuje między innymi przypisanie żądania do backendu, zapisane relacje rodziców, deklarowane wersje komponentów i status weryfikacji skonfigurowanego producenta [2]. Deklarowana wersja komponentu nie jest niezależnym pomiarem zawartości uruchomionego pliku. Zapisany rodzic nie staje się automatycznie dowodem każdej zależności przyczynowej.

Wynik O2 jest równie ważny jak wynik O1. Raport potwierdza zgodność odpowiedzi z kompletnym konwencjonalnym tracingiem wyposażonym w równoważną informację. Dodatkowy kanał pomaga względem celowo ograniczonego O0; zapis nie wykazuje przewagi informacyjnej nad równie kompletnym konkurentem.

Kontrola prefiksów obejmuje 1224 grupy wspólnej przeszłości. Jej zadaniem jest sprawdzenie, czy przyszłe różnice nie przeciekają do wcześniejszej projekcji. Ten rodzaj kontroli powinien towarzyszyć metamapowaniu: reprezentacja przeszłości musi zależeć od tego, co już ujawniono, a nie od później znanej etykiety wykonania.

Sam raport jawnie pozostawia przewagę modeli poza zakresem certyfikatora oraz nie nadaje dopuszczenia wydania. To potrzebna granica między wynikiem walidacji skończonej konstrukcji a oceną produktu.

## 4. Od modelu do wykonanego kontrfaktu

E-AOC-02 dostarcza odrębnego, wykonanego stanowiska. Publiczne archiwum zawiera 14 424 rzeczywiste wywołania replay przez loopback HTTP, wykonane dla 600 seedów, i podsumowanie kontroli skutków [3]. Odczyt GitHub potwierdził run 49176246871 oraz job 151278332487 jako completed/success, dla źródła 714aa163a635454c1a1762a7c441ea326d3b04dc [4].

W 600 porównaniach zapisano identyczne projekcje O0, odróżnialne O1 i różne wykonane skutki. Jest to silniejszy przykład inżynierski niż samo napisanie dwóch ręcznych opisów. Silnik rzeczywiście wykonał własne kontrolowane przebiegi, a osobny proces weryfikacyjny odczytał ich zapisy. Nadal jest to jednak skończone laboratorium o zadeklarowanej semantyce.

600 seedów pokryło 30 odmiennych bazowych trajektorii domenowych. Generator łączył dwa zasoby, pięć wartości wejścia i trzy wyniki workera. Iloczyn 2 × 5 × 3 = 30 wyjaśnia zakres podstawowych kombinacji; jest arytmetyką konstrukcji generatora, nie nowym pomiarem różnorodności rzeczywistych incydentów.

Raport opisuje także siedem rodzin kontroli. Ich 4200 sparowanych porównań wynika z siedmiu wariantów dla każdego seeda. Wyniki dotyczą statycznego guardu stanowiska, który sprawdzał określone warunki przed zmianą własnego stanu. W tej kampanii liczba wywołań modelu wynosiła zero. Przypisanie uzyskanego efektu rozumowaniu AI zmieniałoby badaną tezę.

O2 było w tym stanowisku aliasem O1. Zgodność O1 i O2 nie jest więc niezależnym zwycięstwem nad innym systemem tracingu. W karcie kontrfaktu trzeba zapisać nie tylko nazwy ramion, lecz także rzeczywistą różnicę między nimi.

## 5. Metamorfizm zachowujący odpowiedź

Transformacja metamorficzna pozwala sprawdzać relacje między wynikami bez tworzenia nowej etykiety dla każdego przypadku. Przykładowo spójna zamiana technicznych nazw może zachować odpowiedź o kompletności. Jeżeli pytanie dotyczy wskazania konkretnego obiektu, odpowiedź powinna zmienić nazwę zgodnie z tą samą zamianą. Jest to równoważność po odwzorowaniu identyfikatorów, a nie dosłowna równość każdego tekstu.

Takie transformacje przygotowujemy jako jawne konstrukcje testowe. Spójna zmiana nazw, inny układ nieistotnych pól czy podział niezależnych zadań na partie mogą należeć do klasy zachowującej zadanie. Zmiana wersji wejścia, źródła lub członkostwa wyniku w agregacie może natomiast wymagać innej odpowiedzi. Każda transformacja otrzymuje uzasadnienie domenowe.

E-AOC-06 pokazuje praktyczną ostrożność. W zmiennych wersjach, śladach i odstępach czasu selektor zachował wszystkie zdarzenia, ponieważ nie miał certyfikowanego powtórzenia [5]. Te wyniki nie dowodzą, że każda różnica czasowa zawsze jest semantycznie istotna. Pokazują, że w badanym kontrakcie nie usunięto jej dla uzyskania lepszego stopnia redukcji.

Jeżeli chcemy później uznać pewną klasę różnic za nieistotną, potrzebujemy nowego kontraktu i porównań. Nie wolno przypisać takiej gwarancji historycznemu wynikowi selektora, który zachowywał znacznie więcej informacji.

## 6. Kontrprzykład: podobne grafy, różne znaczenie

**Konstrukcja dydaktyczna.** Dwa grafy mają te same trzy role: czytelnik, wykonawca, agregator. Każda rola zakończyła pracę i wysłała komunikat sukcesu. W pierwszym grafie agregator przyjął wynik aktualnej próby. W drugim przyjął wynik wcześniejszej próby korzystającej z innej wersji wejścia. Po usunięciu identyfikatorów prób oba grafy wyglądają jednakowo.

Mapowanie zachowuje topologię ról, lecz nie zachowuje pytania o pochodzenie końcowego wyniku. Dodanie pewności statystycznej nie przywróci usuniętej relacji. Potrzebne jest wiązanie konkretnego odczytu, próby, artefaktu i członkostwa w agregacie. Jeżeli instrumentacja nie zarejestrowała ostatniego związku, poprawnym rezultatem pozostaje nierozstrzygnięcie.

Podobna pułapka pojawia się przy kontrfakcie wykonanym na innym stanie początkowym. Jeśli jednocześnie zmieniono wejście, konfigurację i pamięć obserwatora, różnicy wyników nie można jednoznacznie przypisać samemu wejściu. Czasami zmiana złożona jest celem badania; wtedy należy właśnie tak nazwać interwencję. Nie przedstawiamy jej jako izolowanego efektu jednej cechy.

## 7. Warsztat mapowania i falsyfikatorów

Prace zaczynamy od dwóch reprezentacji i jednego pytania. Wypisujemy odpowiedniość typów, relacji i identyfikatorów. Osobno zaznaczamy elementy, które są scalane, usuwane lub zastępowane agregatem. To lista potencjalnych miejsc utraty rozróżnialności.

Następnie przygotowujemy trzy rodzaje par. Pierwsze powinny zachować odpowiedź mimo zmiany wyglądu danych. Drugie powinny zmienić odpowiedź po zmianie istotnej relacji. Trzecie mają pozostać nierozstrzygnięte, ponieważ dostępne obserwacje nie rozdzielają stanów. Ostatnia grupa chroni przed systemem, który zawsze wydaje pewną odpowiedź i dlatego pozornie ma pełne pokrycie.

Dla każdej pary utrwalamy pełny materiał dostępny przed terminem, wersję mapowania i wynik referencyjny. Porównanie nie powinno polegać wyłącznie na zgodności gotowych etykiet. Sprawdzamy również obiekty odpowiedzi, dowody oraz zakres wpływu. Prawidłowa etykieta przypisana do niewłaściwego artefaktu nadal jest błędem.

Kontrfakty laboratoryjne wykonujemy z jawnego stanu początkowego, z zamrożonym modelem i osobnym zapisem stanu końcowego. Ocena skutku korzysta z tego zapisu, a nie tylko z komunikatu aplikacji o sukcesie. Kolejność uruchomień i reset stanu należą do pakietu odtworzeniowego.

Wyniki łączymy w macierz kontraktów: transformacja, pytanie, oczekiwana relacja odpowiedzi, dowód oraz rezultat. Dzięki temu rozszerzenie metastruktury można ocenić na zachowanych falsyfikatorach, zamiast polegać na pamięci autora modelu.

## 8. Składanie mapowań i przenoszenie dowodów

W praktyce dane przechodzą przez kilka reprezentacji. Parser tworzy zdarzenia, normalizator nadaje typy, budowniczy grafu łączy wystąpienia, a selektor przygotowuje kontekst odpowiedzi. Każdy etap może osobno wyglądać poprawnie, chociaż ich złożenie usuwa potrzebny związek. Dlatego kontrakt końcowy sprawdzamy dla całej ścieżki, a kontrakty etapów wykorzystujemy do lokalizowania błędu.

**Konstrukcja projektowa.** Parser zachowuje identyfikator próby w osobnej kolumnie. Normalizator przekazuje go jako właściwość zdarzenia. Budowniczy grafu scala jednak węzły po samej nazwie zadania. Test parsera i test normalizatora przechodzą, lecz odpowiedź o próbie użytej przez agregator staje się nieodtwarzalna. Falsyfikator z dwiema próbami trzeba więc uruchamiać także na końcowej reprezentacji. Kontrola samej obecności kolumny w pośrednim pliku tego nie zastąpi.

Przy składaniu odwzorowań potrzebujemy również reguły dla świadectw. Odpowiedź powinna prowadzić do zdarzeń źródłowych, z których wyprowadzono konkretną relację. Jeżeli kilka obserwacji połączono w jeden węzeł, przechowujemy zakres tego połączenia i podstawę wyboru. W przeciwnym razie późniejszy audyt zobaczy poprawną nazwę relacji, ale nie rozstrzygnie, czy została odczytana, wywnioskowana, czy przyjęta jako założenie modelu.

Transformacja może zachować odpowiedź, a utracić możliwość wyjaśnienia. To dwa osobne kontrakty. Dla automatycznego licznika wystarczy czasem dokładna wartość agregatu; dla analizy pochodzenia wymagane są jeszcze obiekty i świadectwa. Zapisujemy tę różnicę przed wyborem metryki. Nie premiujemy krótszej reprezentacji za usunięcie informacji, której później zażąda niezadeklarowany wcześniej audytor.

Osobny przypadek stanowi mapowanie czasu. Przesunięcie wszystkich znaczników o tę samą stałą może zachować kolejność zdarzeń, ale zmienić odpowiedź o dotrzymaniu zewnętrznego terminu. Zachowanie porządku nie dowodzi zachowania terminowości. Podobnie zamiana jednostki pomiarowej wymaga poprawnego przeliczenia wartości i progów; skopiowanie samych liczb nie jest neutralnym przemianowaniem.

Po zmianie jednego etapu ponawiamy sprawdzenia dotyczące jego wyjść i wszystkich dalszych pytań zależnych od tych wyjść. Można zachować dowody dla niezależnych gałęzi, jeżeli ich zależności są jawne i niezmienione. Nie wystarczy argument, że końcowy diagram wygląda podobnie. To mechanizm rewalidacji mapowania, który rozdział 11 rozwinie w odniesieniu do całego obserwatora.

Tak skonstruowany pakiet nie nadaje modelowi uprawnienia do sterowania środowiskiem. Dostarcza sprawdzalnej odpowiedniości między opisami oraz wskazuje granice, poza którymi potrzebny jest nowy pomiar lub nowe uzasadnienie. Przejście od wyniku analizy do działania pozostaje odrębnym problemem operacyjnym.

## 9. Rozstrzygnięcie i ćwiczenie

PASS oznacza zachowanie zadeklarowanych odpowiedzi lub ich prawidłowe przekształcenie dla określonej klasy mapowań. FAIL pojawia się, gdy dwa różnie oceniane wejścia zostają nierozróżnialne po redukcji albo nieistotna zmiana nazw niszczy poprawne rozstrzygnięcie. INCONCLUSIVE oznacza brak podstawy prawdy, niejasny zakres transformacji lub niepotwierdzoną zgodność modelu ze środowiskiem.

**Ćwiczenie konstrukcyjne.** Obserwator wskazuje zbiór artefaktów zależnych od danego wejścia. W każdym identyfikatorze zamieniamy nazwy według jawnej, odwracalnej tabeli. Jak powinien zmienić się wynik? Następnie usuwamy jedną rzeczywistą relację wykorzystania wejścia, pozostawiając podobne czasy zdarzeń. Czy oczekiwanie powinno być takie samo?

W pierwszej części poprawny zbiór odpowiedzi otrzymuje te same zamiany nazw. Sprawdzenie dosłownej równości tekstu byłoby błędnym testem; należy porównać wyniki po odwrotnym odwzorowaniu. W drugiej części zmieniono informację o zależności. Jeśli znana jest prawda wykonania, oczekujemy odpowiedniej zmiany zbioru. Jeśli jedynie utracono świadectwo istniejącej relacji, oczekujemy zaznaczenia niepewności. Usunięcie zdarzenia z obserwacji i usunięcie zależności z procesu są różnymi eksperymentami.

Na koniec oceń zdanie: „600 seedów laboratoryjnych dowodzi skuteczności w 600 rodzinach procesów”. Jest nieuprawnione. E-AOC-02 podaje 30 bazowych trajektorii i wspólny generator. Poprawny opis zachowuje liczbę wykonań, zakres generatora i poziom zależności między przypadkami. Taka precyzja umożliwia zaprojektowanie następnego, rzeczywiście szerszego badania.

## Bibliografia i przypięte źródła

1. **E-AOC-01.** DonkeyJJLove/ai-observability-cyclometer, commit **3126a7059e9420461f9697f35c01369f6e492d2b**, [validation/evidence/current/structural-proof.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/current/structural-proof.json).
2. To samo repozytorium i commit, [docs/STRUCTURAL_ADVANTAGE.md](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/docs/STRUCTURAL_ADVANTAGE.md). Definicje kanałów, pytań i granic skończonego certyfikatu.
3. **E-AOC-02.** To samo repozytorium i commit, [validation/evidence/adaptive-lab/docker-49176246871/run/summary.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/summary.json).
4. [Run 49176246871, job 151278332487](https://github.com/DonkeyJJLove/ai-observability-cyclometer/actions/runs/49176246871/job/151278332487), head **714aa163a635454c1a1762a7c441ea326d3b04dc**, completed/success; [przypięte ci-verification.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/ci-verification.json). Historyczny run pozostaje odrębny od commita archiwum.
5. **E-AOC-06.** To samo archiwum, commit **3126a7059e9420461f9697f35c01369f6e492d2b**, [validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json).

