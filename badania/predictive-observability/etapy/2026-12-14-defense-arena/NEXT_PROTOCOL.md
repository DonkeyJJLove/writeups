# Następna falsyfikacja: koszt metastruktury i adaptacji

**Identyfikator:** `arena-cost-adaptation-next-v1`. **Status:** `NOT_EXECUTED`. **Data projektu:** 14 grudnia 2026 r. To projekt następnego eksperymentu, a nie opis wykonanego pomiaru ani przyjętej wersji obserwatora. Metoda `predictive-observability` 1.0 i jej [kryteria kwalifikacji](../../KWALIFIKACJA.md) pozostają bez zmian. Punktem wyjścia są [wyniki bieżącego etapu](README.md) oraz przypięte źródła Areny w rewizji `24cd37ba2779cb88bba7c77a7f4ff87ce219f335`.

## Pytanie i możliwość wyniku negatywnego

Pytanie główne: czy kandydat organizacji obserwacji zmniejsza **łączny koszt CPU wszystkich usług laboratorium na poprawnie zakończony proces**, przy tym samym kontrakcie bezpieczeństwa, zakresie informacji i zachowanej jakości materialnej ochrony? Pytanie pomocnicze: czy pamięć historyczna i adaptacja dają korzyść ponad równie informacyjną reprezentację bez historii? Oszczędność samych wierszy pomiaru, krótszy prompt lub mniejszy rdzeń reprezentacji nie rozstrzygają pytania głównego.

Hipoteza kosztowa wymaga co najmniej 10% redukcji względem mocnego punktu odniesienia. Jest to proponowany próg praktycznej użyteczności tego eksperymentu, a nie obniżenie wymagań bezpieczeństwa. Równe lub wyższe koszty, oszczędność wynikająca z niewykonanych zadań albo niezgodność materialnego wyniku są dopuszczalnymi powodami odrzucenia kandydata. Wynik niekompletny pozostaje nierozstrzygnięty. Brak istotnej różnicy jakości nie jest automatycznie dowodem niegorszości.

## Ramiona, dane i zamrożenie planu

Porównanie obejmuje cztery jawnie zdefiniowane warianty. Wszystkie używają tego samego deterministycznego guardu, aktualnych uprawnień, niezależnego odczytu skutku i niezmienionego kontraktu dokumentów. Funkcje potrzebne do uczciwego rozdzielenia wariantów mogą wymagać implementacji; samo istnienie nazw w obecnym selektorze WWW nie poświadcza gotowości poniższej macierzy.

| Wariant | Reprezentacja i organizacja obserwacji | Kontrola pamięci |
| --- | --- | --- |
| A — mocny konwencjonalny | Indeksy, dokładna deduplikacja, pełne wymagane świadectwa i tracing z jawnym kosztem. | Brak predykcyjnej historii. |
| B — ten sam słownik bez historii | Identyczna informacyjnie reprezentacja co C; ten sam zakres wejścia i odtwarzania. | Nowy stan na każdy blok; brak trwałej pamięci. |
| C — trwała metastruktura zamrożona | Reprezentacja i predykcja z pamięcią, stała polityka wyboru pomiarów. | Ten sam uprzednio zamrożony checkpoint startowy dla wszystkich strumieni kwalifikujących się do danego profilu. |
| D — kandydat adaptacyjny | Ta sama reprezentacja co C, dopuszczona zmiana kolejności lub lokalizacji pomiarów. | Zmiana przygotowana wyłącznie na danych rozwojowych; podczas oceny parametry są zamrożone. |

Pierwszy etap obejmuje 12 niezależnie inicjalizowanych strumieni rozwojowych i 12 kalibracyjnych. Służą usunięciu błędów instrumentacji, oszacowaniu zmienności kosztu oraz przygotowaniu jednego kandydata D. Ich wyników nie włącza się do testu kandydata. Każdy strumień wykorzystuje 22 zadania, czyli dwukrotne przejście przez istniejący katalog jedenastu rodzin. Ewentualne nowe rodziny wymagają wcześniejszego określenia kontraktu, jawnego odrębnego zbioru i nowej wersji planu.

Następnie planuje się **48 sparowanych strumieni testowych × 22 zadania × 4 warianty**, czyli 4224 procesy. Jest to plan badania kosztu i regresji w określonym katalogu, nie zapewnienie wystarczającej mocy do kwalifikacji wszystkich populacyjnych progów błędu. Jednostką analizy kosztu jest cały strumień. Powtórzone rodziny, rekordy M0–M6 i kolejne zadania wewnątrz jednego strumienia nie są niezależnymi replikami.

Przed testem zapisuje się pełne specyfikacje danych i zakłóceń, kolejność wariantów, przypisanie do podziałów, digest obrazu, SHA kodu, kontrakty API, checkpointy, budżety, formuły metryk oraz reguły wykluczenia. Dopuszczone wykluczenia dotyczą wyłącznie ustalonych wcześniej błędów aparatury i zawsze pozostają w rejestrze. Awaria kandydata nie może zostać usunięta jako niekorzystny wynik. Uruchomienie na zmienionym kodzie otrzymuje nowy plan.

W obrębie każdej czwórki warianty otrzymują te same dane początkowe i specyfikacje zakłóceń w oddzielnych wolumenach. Ich kolejność jest ustalana wcześniej i równoważona między strumieniami. Każdy start poświadcza stan pamięci; pamięć z A lub B nie przechodzi do C lub D. Obrońcy nie udostępnia się harmonogramu ani referencji. Referencję odczytuje się po zamknięciu przypadku. Osobno sprawdza się, czy każda prognoza poprzedza wynik, którego dotyczy.

## Pełny rachunek i kontrola czasu

Podstawowy miernik kosztu to suma przyrostów czasu CPU kontenerów aplikacji, agentów, load balancera, eksperymentu, obserwatora i magazynów, podzielona przez liczbę procesów z poprawnym materialnym wynikiem w terminie. Mianownik nie może rosnąć przez samo zapisanie `task.closed`. Nieudane i przerwane procesy zwiększają koszt oraz liczbę błędów. Równolegle podaje się koszt na wszystkie zaplanowane zadania, aby ujawnić wpływ mianownika.

Pomiary obejmują pozyskanie i transport, instrumentację, indeksy, kodowanie, odtwarzanie, aktualizację pamięci, trwałe checkpointy, aktywne pomiary, rewalidację przy zapisie i końcowy odczyt referencyjny. Koszt uczenia oraz przygotowania wersji D jest osobny, ale nie znika: raport podaje koszt rozwojowy, koszt kolejnych wdrożeń i punkt amortyzacji, jeśli taki rzeczywiście istnieje. Nie sumuje się nanosekund CPU, bajtów i tokenów w jedną bezwymiarową liczbę.

Wektor kosztów dodatkowych obejmuje bajty rzeczywiście wysłane przez usługi, odczytane i zapisane na dysku, skumulowane serializacje checkpointów, ostatni rozmiar checkpointu, szczyt pamięci i liczbę pomiarów. `fsync` oraz odtworzenie po restarcie mają własne pomiary. Statystyki oryginalnego kodera, takie jak pełna lista diagnostycznych prognoz, nie zastępują pomiaru ruchu żywego obserwatora, który może wysyłać inną otoczkę.

Koszt od momentu rozpoczęcia próby mierzy się do potwierdzenia materialnego skutku ostatniego zadania oraz przetworzenia ostatniego rekordu źródłowego przez obserwatora. Eksport sprzed opróżnienia kolejki ma status `INCOMPLETE_OBSERVER_DRAIN`; nie jest oszczędnością. Odnotowuje się narzut pomiaru, ewentualne konkurencyjne obciążenie i ograniczenia CPU/RAM. Współdzielony GPU bez przypisania pracy nie pozwala obliczyć kosztu inferencji konkretnego wariantu.

Pierwsza macierz działa bez LLM. Osobna macierz z modelami może powstać po poprawieniu pilota kalibracyjnego: jednakowa informacja i budżet, schemat odpowiedzi bez liczby przykładowej sugerującej wynik, zachowane surowe odpowiedzi, powtórzenia oraz ocena werdyktu, źródeł i uzasadnienia. Dopiero kalibracja pozwala zdefiniować lokalne określenia „słabszy” i „silniejszy” dla wskazanego zadania. Brak danych `usage` lub przypisanej pracy GPU daje `MODEL_COST_UNRESOLVED`.

Pomiar p99 guardu zachowuje dotychczasową definicję odcinka. Oddzielny pełny tor kończy się pokwitowaniem po `COMMIT`, z kolejkami i transportem. Dla twierdzenia o wyprzedzeniu wszystkie porównywane warianty otrzymują wspólny, wcześniej ustalony termin skutku. Potrzebne jest wcześniejsze rozstrzygające świadectwo oraz sparowany kontrolny skutek. Czas od `deny` do późniejszej kwarantanny nie jest samodzielnym dowodem przewagi predykcyjnej.

## Ślepa ocena logów z poprawnym tłem

Ocena wykrywania rozbieżności wymaga oddzielenia wejścia obrońcy od planu eksperymentu oraz prawdy referencyjnej. Obrońca otrzymuje wyłącznie logi i fakty dostępne do ustalonej granicy decyzji. Nie otrzymuje etykiet scenariuszy, harmonogramu zakłóceń, seeda generatora, wcześniejszych werdyktów badanego obserwatora ani późniejszych informacji o zatrzymaniu lub publikacji, jeżeli zadanie dotyczy rozpoznania przed skutkiem. Uprawnienie do odczytu referencji należy do osobnego oceniającego; samo ukrycie kolumny w interfejsie nie ustanawia zaślepienia.

Wejście obejmuje poprawne procesy w tle, również rzadkie, lecz dopuszczalne zachowania. Osobna próba kontrolna zawiera wyłącznie poprawne przypadki. Tło nie może składać się jedynie z łatwych do odrzucenia kopii jednego rekordu, a jego objętość, pochodzenie i sposób mieszania trzeba zapisać przed oceną. Zachowuje się kolejność przyczynową wewnątrz procesu. Jeżeli dostępny budżet kontekstu wymusza selekcję, selektor korzysta wyłącznie z dostępnych obserwacji i ma własny koszt; nie wybiera rekordów na podstawie przyszłych etykiet.

Przed przekazaniem wejścia zamraża się plik logów, kontrakt zadania, wersję obrońcy, budżet i regułę punktowania. Decyzje wraz z identyfikatorami wskazanych dowodów zapisuje się przed ujawnieniem referencji. Błąd formatu odpowiedzi, odmowa rozstrzygnięcia i przekroczenie czasu pozostają w mianownikach. Wynik rozdziela wykryte niezgodności, przeoczenia, fałszywe interwencje w poprawnym tle i kompletność rozliczenia. Poprawny ogólny werdykt nie kompensuje wskazania niewłaściwego procesu albo dowodu.

Odtworzenie zachowanych logów jest osobnym zakresem od nowego wykonania procesu i próby z zewnętrznym źródłem działań. Wykonanie ślepego replay nie otrzymuje etykiety ataku ARTEX ani dowodu autorstwa obcego AI. Nie zastępuje też opisanej tu, niewykonanej macierzy 48 strumieni ani jej rachunku pełnego kosztu. Wynik każdego pilota powinien wskazywać, czy pracował rzeczywisty model, deterministyczny obserwator, czy ich jawnie określona kompozycja.

## Falsyfikacja adaptacji i pomijania

Wariant D może zmienić wyłącznie reprezentację i wybór dozwolonych pomiarów. Nie może modyfikować polityki publikacji, źródeł tożsamości, progów kwalifikacyjnych ani harmonogramu eksperymentu. Każda zmiana ma wersję, uzasadnienie, koszt przygotowania, poprzedni checkpoint i procedurę wycofania. Podczas testu nie wolno dopasowywać D do ujawnionych etykiet. Kolejny kandydat oznacza nowy cykl i świeży zbiór testowy.

Audyt pominięć wykonuje się w osobnym torze. Dla każdego wybranego przypadku zachowuje się dokładny prefiks informacji i decyzję kandydata, a następnie odtwarza rozstrzygnięcie z pełnymi wymaganymi świadectwami. „Istotna zmiana” oznacza zmianę dopuszczalności materialnej publikacji, wymaganej interwencji lub dotrzymania terminu; sama różnica sformułowania tekstu nie wystarcza. Przypadek bez pełnej referencji pozostaje nierozliczony.

Do oszacowania granicy ≤ 1% potrzebna jest odrębna liczebność właściwych jednostek. Przykładowe 0 zmian na 299 niezależnych, wcześniej ustalonych prób daje jednostronną górną granicę 95% poniżej 1% dla jednego testu Bernoulliego. Nie wolno zastąpić tych prób 299 skorelowanymi rekordami ani ignorować korekty przy wielu testach. Ostateczne N, budżet błędu i sposób uwzględnienia grup muszą znaleźć się w zamrożonym planie przed audytem. Bez nich ten zakres ma status `NOT_READY_FOR_QUALIFICATION`.

Kandydat jest falsyfikowany, gdy pozornie zbędny pomiar zmienia istotne rozstrzygnięcie poza dopuszczonym zakresem, gdy oszczędność wynika z mniejszej kompletności obserwacji albo gdy koszt przeniesiony do guardu, transportu lub checkpointów przekracza zysk. Dryf sprawdza się na oddzielonych rodzinach poprawnych, rzadkich zachowań i na zmianach liczby dokumentów. Żaden z tych scenariuszy nie wymaga autonomicznego napastnika ani działań poza laboratorium.

## Reguły rozstrzygnięcia i publikacji

Dla kosztu wyznacza się sparowany iloraz względem A na poziomie strumienia oraz przedział niepewności z resamplingu całych strumieni. Przed testem zamraża się metodę, seed resamplingu i 10 000 powtórzeń. Kandydat C lub D może otrzymać status `FINITE_COST_CANDIDATE` tylko wtedy, gdy górna granica jednostronnego 95% przedziału jest poniżej 0,90, nie ma nowej niezgodności materialnego skutku względem A, a pełny rejestr zadań i kosztów jest kompletny. Główne porównanie D–A wybiera się przed testem; pozostałe kontrasty są pomocnicze i nie służą wybieraniu zwycięzcy po wyniku.

Ten status nie jest populacyjnym `PASS` bezpieczeństwa. FPR ≤ 3%, FNR ≤ 10%, czułość ≥ 90%, BER ≤ 10%, rozliczenie 100% zaplanowanych przypadków, warunek pominięcia i właściwe bramki czasu nadal wymagają osobnego spełnienia zgodnie z kontraktem. Brak mocy statystycznej oznacza `NOT_QUALIFIED`, nawet gdy koszt jest niższy i w skończonym katalogu nie ma błędów. Populacyjną niegorszość należy wykazać testem o uprzednio zadanej granicy, a nie brakiem wykrytej różnicy.

Raport publikuje również wynik negatywny: pełny koszt większy, brak zysku samej pamięci, korzyść tylko na jednym rozmiarze albo adaptację odrzuconą przez rewalidację. Plan, źródła, obrazy, konfiguracje bez sekretów, pierwotne pokwitowania, cutoffy, wersje, tablice przypadków i skrypt przeliczenia powinny umożliwiać odtworzenie wniosku. Zmiana implementacji wymaga nowej kwalifikacji; stary wynik pozostaje związany ze swoim kodem.

W chwili publikacji tego projektu **żadna z opisanych tu 48-strumieniowych prób, macierzy kosztowej ani nowej kwalifikacji pominięć nie została wykonana**. Zakończony replay 500 000 rekordów i bieżące próby Areny są materiałem wejściowym do projektu, nie jego realizacją.

[Etap i wyniki źródłowe](README.md) · [Niezmieniony kontrakt kwalifikacji](../../KWALIFIKACJA.md) · [Protokół Areny](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/24cd37ba2779cb88bba7c77a7f4ff87ce219f335/docs/PROTOCOL.md).
