# 06. Modelowanie metaprzestrzeni w 0n

Autor: Sebastian Wieremiejczyk / DonkeyJJLove  
Metoda: predictive-observability, wersja 1.0, 2026-12-14  
Zakres: publiczny 0n@09e12648928c26bdfd46d57862b8f630b7c89d5d, modelowanie i prototypy offline. Integracja całej metody pozostaje osobnym zadaniem.

## Metaprzestrzeń jako model rozróżnień

Metaprzestrzeń ma pomóc poruszać się między obiektami, relacjami, wersjami i dowodami. Nie musi oznaczać kolejnego fizycznego środowiska wykonania. W użyciu projektowym jest uporządkowanym modelem, w którym można wskazać artefakt, odczytać jego kontrakt, zobaczyć zależności oraz sprawdzić, z czego pochodzi twierdzenie o jego stanie. Wartość wynika z zachowania znaczenia podczas przechodzenia między poziomami.

Publiczny projekt 0n dostarcza do tego konkretny język artefaktów oraz interfejs pracy z modelem. Specyfikacja FOUNDATION ma status proponowanego projektu i referencyjnego prototypu offline. Rozdziela semantykę, topologię i geometrię, a dokumentacja modelu odróżnia mapę deklarowaną od dowodu zachowania aplikacji [1][2]. Przyjęcie tych rozróżnień jest ważniejsze niż wybór kształtu na scenie.

Rozdział przedstawia sposób zastosowania tego języka do metody predictive-observability. Nie twierdzi, że wszystkie opisane strumienie, sensory i cyklometry zostały już zintegrowane z 0n. Tam, gdzie mówimy o obecnym kontrakcie źródłowym, wskazujemy plik i commit. Tam, gdzie konstruujemy model procesu 128 partycji, nazywamy go projektem. Potwierdzone wykonanie ograniczamy do konkretnego zestawu testów.

## Trzy osie, których nie wolno sklejać

Semantyka mówi, czym jest artefakt i jakie ma kontrakty. Topologia opisuje jawne relacje między artefaktami. Geometria określa sposób przedstawienia ich na scenie. Obrócenie obiektu może zmienić widok, lecz nie powinno samoczynnie zmieniać adresu portu, wersji danych ani uprawnień. Zbliżenie dwóch brył może ułatwiać czytanie, ale nie dowodzi zależności wykonania.

Rozdzielenie osi pomaga również w analizie błędów. Jeśli po zmianie układu sceny wynik semantycznego zapytania się zmienia, trzeba ustalić, czy taka zależność była jawnie zaprojektowana. Jeżeli nie była, prezentacja wpłynęła na znaczenie. Źródłowe testy topologii 0n zawierają asercje niezależności podsumowania od pozycji, rozmiaru i wybranych elementów widoku [3]. Są to kontrakty kodu; nie utożsamiamy ich z wykonanym pakietem temporal.

Hierarchia zawierania również jest osobną osią. Kontener może organizować obiekty, lecz nie musi być ich przyczynowym rodzicem. Model abstrakcji może lokować dwa obiekty na różnych poziomach w jednym układzie odniesienia. Poziomy z różnych układów nie muszą być porównywalne. Próba wymuszenia jednego globalnego rankingu prowadziłaby do fałszywej precyzji.

## Czternaście faset jako konwencja

FOUNDATION opisuje profil wielościanu z 14 ścianami: sześcioma kwadratowymi i ośmioma sześciokątnymi. Profil ma 24 wierzchołki i 36 krawędzi, więc rachunek 24 − 36 + 14 daje 2 [1]. Jest to własność opisanej geometrii oraz arytmetyka jej parametrów. Nie wynika z niej, że każdy proces posiada dokładnie czternaście naturalnych wymiarów.

Semantyczne fasety obejmują między innymi tożsamość, kontrakt, granicę, pochodzenie, cykl życia, obserwowalność, wejścia, wyjścia, kontekst i ewolucję. Pomagają nadać odpowiedzialnościom stabilne miejsca. Dla receiptu odczytu faseta pochodzenia może wskazywać producenta, kontrakt określać znaczenie obserwacji, a wejście identyfikować źródło danych. Nie każda faseta musi zawierać rozbudowaną implementację.

Liczba ścian nie ogranicza liczby portów ani relacji do czternastu odbiorców. Port ma własną tożsamość, kierunek, schemat, kontrakt, rolę i pojemność. Bryła jest projekcją artefaktu. Zbyt dosłowne traktowanie geometrii utrudniałoby opis rzeczywistych procesów, w których jedna odpowiedzialność ma wiele połączeń, a część relacji jest aktywna tylko w określonej rewizji.

Przy projektowaniu sceny najpierw ustalamy stabilne identyfikatory i typy połączeń. Dopiero potem wybieramy, które informacje pokazać na danym poziomie szczegółowości. Widok ogólny może prezentować wzorzec wsadu, a rozwinięcie pojedynczej partycji jej próby i dowody. Zmiana widoku nie powinna usuwać źródłowych rozróżnień potrzebnych do pytań.

## Port i granica jako kontrakt

W źródłowym modelu adres końca relacji uwzględnia artefakt, rewizję, fasetę i port [1]. Taki adres pozwala odróżnić „wejście raportu” od „wejścia raportu w wersji, którą oceniono”. Domyślne używanie najnowszej rewizji osłabiałoby odtwarzalność, ponieważ po aktualizacji ten sam zapis relacji oznaczałby inne połączenie.

Granica złożonego artefaktu określa, które porty elementów wewnętrznych są dostępne na zewnątrz. Zgodność kierunku i schematu jest potrzebna, ale nie wyczerpuje znaczenia połączenia. Trzeba również zachować rolę, kontrakt i ograniczenia pojemności. Dokumentacja podkreśla, że lokalne deklaracje uzgodnienia nie ustanawiają automatycznie uwierzytelnionego protokołu, trwałości ani wykonania dokładnie raz.

W projektowej metastrukturze warto wykorzystać granice do ograniczenia kosztu obserwacji. Kontener może wystawiać zweryfikowany manifest swoich wyników oraz możliwość odczytu szczegółów. Odbiorca nie musi stale rozwijać każdego elementu, jeżeli jego pytanie mieści się w kontrakcie agregatu. Kiedy potrzebuje innego rozróżnienia, powinien otrzymać szczegóły albo jawny komunikat o niewystarczającym zakresie.

## Projekt 128 partycji na scenie

Konstrukcyjny model zawiera artefakt definicji procesu, artefakt uruchomienia, manifest partycji, wzorzec pojedynczej pracy oraz instancje partycji. Agregacja i publikacja są odrębnymi artefaktami operacji. Dowody odczytu odnoszą się do dokładnych prób, a manifest agregacji do faktycznie wybranych wyników. Obserwator posiada własny artefakt kontraktu pytania i własną rewizję wiedzy.

Partycja 43 wymaga rozwinięcia, ponieważ jej druga próba wskazuje snapshot 17, podczas gdy wzorzec i oczekiwanie uruchomienia wskazują 18. Ta delta nie powinna zmieniać opisu pozostałych 127 partycji. Nie powinna też automatycznie oznaczać błędnego raportu: najpierw trzeba prześledzić, czy wynik tej próby wszedł do agregacji.

Widok ogólny może pokazywać liczbę instancji zgodnych, odstępstwa i nierozstrzygnięte połączenia. Te liczby muszą jednak pochodzić z dokładnego zbioru tożsamości. Węzeł „128 ukończonych” bez manifestu nie wystarcza do potwierdzenia pokrycia. Wizualizacja ma prowadzić do dowodu, a nie zastępować go kolorem.

W modelu należy również umieścić warunek terminu. Receipt dostępny dopiero po publikacji może być widoczny w historii procesu, lecz powinien pozostać oznaczony jako późny względem decyzji. Scena historyczna i scena aktualnej wiedzy mogą pokazywać różne przekroje tego samego materiału. Jawny wybór przekroju pozwala uniknąć wrażenia, że później zdobyta wiedza była zawsze obecna.

## Dokument, kod i zachowanie

Dokumentacja docs/model/README.md wskazuje indeks architektury jako mapę deklarowaną. Powiązanie dokumentu ze źródłem zapisuje odczytane bajty, wersję i obserwowaną sygnaturę. Dla Pythona analiza korzysta z AST bez importowania badanego modułu. Dla innych plików profil może ograniczać się do bajtów UTF-8 [2]. Każdy z tych zakresów jest użyteczny, jeśli nie przypisuje mu się szerszego znaczenia.

Przykład affine zawiera specyfikację operacji liniowej oraz funkcję zwracającą x·2+1 [4][5]. Dla x=3 rachunek daje 7. To obliczenie wynikające z jawnej definicji, a nie benchmark ani pomiar niezależnego systemu. Porównanie parametrów, sygnatury i skrótów może potwierdzić zgodność określonych elementów opisu. Nie jest ogólnym dowodem równoważności dowolnego programu i dowolnej prozy.

Istniejący profil materialize-plan obsługuje zamknięty zbiór operacji i tworzy podgląd propozycji. Reconcile-plan może zaktualizować obserwowaną sygnaturę i pochodzenie bez uznawania, że zmiana sygnatury dowodzi nowego algorytmu [2]. Rozdzielenie propozycji od efektu jest potrzebne także w metastrukturze: planowany sensor nie jest działającym sensorem, a wygenerowany kandydat nie jest potwierdzonym zachowaniem.

Praktyczna ścieżka obejmuje więc odczyt źródła, przypięcie wersji, przygotowanie propozycji, osobne wykonanie zatwierdzonej zmiany, test zachowania i nowy audyt. Poprzednie przypięcie nie zostaje magicznie odświeżone. Historia pokazuje, jakie twierdzenie odnosiło się do której wersji i dlaczego wymaga ponownego potwierdzenia.

## Przypadek potwierdzony: 24 testy modelu temporal

Podczas przygotowania książki wykonano istniejący zestaw tests/test_studio_temporal.py na dokładnych publicznych źródłach 0n. Receipt E-0N-01 dokumentuje siedem plików, zgodność Git blob SHA, skróty SHA-256, polecenie, Python 3.12.16 oraz wynik 24/24 z kodem wyjścia zero. Po wykonaniu źródła pozostały niezmienione. Nie instalowano całej aplikacji ani nie uruchamiano usług.

Pakiet potwierdza między innymi model czterech zadań, w którym zmiana deklarowanego czasu jednej gałęzi przesuwa wynik z 11 do 15 sekund i zmienia ograniczenie wyznaczające początek połączenia [6][7]. Potwierdza też, że nieznany czas nie jest bezwarunkowo zamieniany na zero, nieaktualne powiązania wersji blokują użycie niewiarygodnych danych, a scenariusz nie mutuje projektu.

Najważniejszy wniosek dla metaprzestrzeni dotyczy rozdziału typów. Relacje semantyczne i zawieranie nie tworzą samoczynnie krawędzi czasu. Analiza korzysta z jawnych deklaracji timing. Test nie zamienia tych deklaracji w pomiar rzeczywistej latencji ani nie dowodzi wykonalności zasobowej harmonogramu. Dzięki temu model może wspierać rozumowanie, zachowując jasną granicę swojego potwierdzenia.

## Kontrprzykład: piękny widok nie daje nowego faktu

Wyobraźmy sobie dwie sceny, które zawierają te same źródła, relacje i wersje, ale inne położenie brył. Jeśli jedna wygląda bardziej logicznie, użytkownik może szybciej znaleźć właściwe połączenie. Jest to hipoteza o użyteczności reprezentacji. Nie wynika z niej, że scena ma dostęp do dodatkowej wiedzy o wykonaniu.

Jeszcze większym błędem byłoby nadanie bliskości geometrycznej znaczenia przyczynowego bez jawnego kontraktu. Dwa podobne sensory mogą znaleźć się obok siebie z powodów estetycznych. Dwa zależne artefakty mogą znajdować się daleko z powodu ograniczeń ekranu. Wniosek o zależności powinien pochodzić z relacji, której źródło i wersja są dostępne do sprawdzenia.

Podobnie liczba nazwana „siłą relacji” nie jest automatycznie prawdopodobieństwem. Potrzebuje jednostki, metody i interpretacji. Źródłowe testy topologii 0n rozróżniają jawny pomiar z metadanymi od brakującego kontekstu [3]. Dla projektu obserwowalności oznacza to obowiązek zachowania UNKNOWN, kiedy nie ma podstawy interpretacji. Wpisanie zera tylko po to, aby narysować wykres, zmieniałoby semantykę.

## Jak połączyć cztery publiczne role

AI Observability Cyclometer dostarcza problemów instrumentacji procesów AI, rozróżnialności kanałów i wyboru kontekstu. DO-T Log Observatory bada istniejącą telemetrię, zgodność z pełnym wariantem i faktyczne odczyty. DO-T Semantic Cyclometer analizuje relacje sygnałów, źródła odchyleń i wartość dodatkowego okna. 0n daje język modelowania artefaktów, wersji, granic i projekcji. Wspólna metoda nie wymaga, aby repozytoria udawały tę samą implementację [8].

Model integracyjny powinien wskazywać kontrakt każdego połączenia. Raport cyklometru może być artefaktem dowodowym o dokładnym commicie i zakresie. Model 0n może pokazywać jego relację do hipotezy i scenariusza. Dopiero osobny konektor, odczyt i receipt potwierdzają, że aktualny model rzeczywiście korzysta z tych bajtów. Sam link w dokumentacji tworzy mapę, nie działający przepływ.

Dla rekurencji stosujemy podobną zasadę. Artefakt może zawierać model swojej obserwowalności, a wyższy poziom może oceniać koszt i jakość tego modelu. Nie trzeba jednak powoływać nowego aktywnego obserwatora dla każdego opisu. Rekurencyjna struktura danych i rekurencyjne wykonywanie to odmienne koszty. Projekt ustala maksymalny zakres audytu, punkty rozwinięcia oraz mały rdzeń weryfikacji.

## Projekt widoku według pytań

Pierwszy widok metaprzestrzeni powinien obsługiwać jedno konkretne zadanie użytkownika. Dla analizy pochodzenia pokazuje produkt, jego faktyczne wejścia i dowody wersji. Dla oceny aktualności pokazuje zmienione zależności oraz odpowiedzi wymagające ponownej weryfikacji. Dla planowania obserwacji pokazuje nierozstrzygnięte hipotezy i kanały, które mogą je rozdzielić. Próba jednoczesnego pokazania wszystkiego zwykle utrudnia sprawdzenie konkretnego twierdzenia.

Każda projekcja potrzebuje kontraktu pominięć. Jeśli widok ukrywa udane próby zastąpione nowszymi, użytkownik powinien móc odzyskać je przy pytaniu historycznym. Jeśli grupuje 127 zgodnych partycji, musi zachować manifest ich tożsamości. Jeśli pokazuje jedynie bieżącą rewizję dokumentu, nie może udawać, że dawny test odnosił się do tej samej wersji.

Projekt można sprawdzić małym ćwiczeniem: niezależny czytelnik otrzymuje pytanie i ma wskazać dowód, nie tylko odpowiedź. Rejestrujemy, czy znalazł właściwą wersję, rozpoznał brak i odróżnił deklarację od pomiaru. Dopiero odrębne porównanie użytkowe pozwoli ustalić, czy scena skraca tę pracę względem tabeli lub indeksu. Do czasu takiej oceny korzyść interfejsu pozostaje hipotezą projektową.

## Warunek rozstrzygnięcia i ćwiczenie

Metaprzestrzeń spełnia zadanie, gdy dla ustalonego pytania pozwala wskazać konkretne obiekty, wersje, relacje i źródła, a wynik pozostaje taki sam po zmianach widoku niemających znaczenia semantycznego. Jeśli ma poprawiać koszt pracy, potrzebny jest odrębny pomiar względem dobrej reprezentacji referencyjnej. Zgodność schematu modelu nie jest sama w sobie dowodem przewagi operacyjnej.

**Zadanie.** Na scenie znajdują się dokument funkcji, plik źródłowy, wynik testu oraz plan nowej wersji. Użytkownik przesuwa plan nad źródło i nazywa go „aktualnym”. Jakie relacje muszą istnieć, aby taki opis był uzasadniony? Jakiego twierdzenia nie uzasadnia samo przejście walidacji modelu?

**Rozwiązanie.** Trzeba wskazać dokładne rewizje dokumentu i źródła, pochodzenie planu, efekt wykonanej zmiany oraz test odnoszący się do wynikowych bajtów. Nowy audyt powinien wiązać opis z tą wersją, której zachowanie sprawdzono. Położenie planu niczego nie aktualizuje. Dopóki brakuje wykonanej zmiany, plan pozostaje kandydatem.

Walidacja struktury może potwierdzić obecność pól, poprawność adresów i dopuszczalność relacji w swoim zakresie. Nie dowodzi automatycznie prawdziwości opisu, równoważności algorytmu ani aktualnego działania usługi. Jeśli test dotyczy poprzedniej rewizji, nowa wersja wymaga własnego potwierdzenia. Rozwiązanie zachowuje wartość modelu: pokazuje nie tylko istniejące powiązania, ale także dokładny brak uniemożliwiający mocniejsze twierdzenie.

## Źródła przypięte do wersji

1. [Artefakt, geometria i granice: specs/FOUNDATION.md, 0n@09e12648928c26bdfd46d57862b8f630b7c89d5d](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/specs/FOUNDATION.md).
2. [Model dokumentacji i zakres audytu: docs/model/README.md, ten sam commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/docs/model/README.md).
3. [Kontrakty topologii: tests/test_studio_topology.py, ten sam commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/tests/test_studio_topology.py).
4. [Specyfikacja funkcji: docs/model/examples/affine.function.json, ten sam commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/docs/model/examples/affine.function.json).
5. [Źródło funkcji: docs/model/examples/affine.py, ten sam commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/docs/model/examples/affine.py).
6. [E-0N-01: tests/test_studio_temporal.py, ten sam commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/tests/test_studio_temporal.py). [Receipt wykonania E-0N-01](../evidence/0n-temporal/receipt.json) przechowuje pełny zakres 24 testów i identyfikację siedmiu pobranych źródeł.
7. [Implementacja modelu czasu: src/lion_studio/temporal.py, ten sam commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/src/lion_studio/temporal.py).
8. [Mapa ról wspólnej metody: README.md, writeups@ab941df73e24e2d5a82d91eda17126e28b8cab48](https://github.com/DonkeyJJLove/writeups/blob/ab941df73e24e2d5a82d91eda17126e28b8cab48/badania/predictive-observability/README.md).
