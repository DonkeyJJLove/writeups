# 03. Nierozróżnialne przebiegi i projekt falsyfikacji

Autor: Sebastian Wieremiejczyk / DonkeyJJLove  
Metoda: predictive-observability, wersja 1.0, 2026-12-14  
Zakres: projekt sprawdzenia hipotezy o obserwowalności; dane historycznych raportów pozostają wynikami tych raportów.

## Najpierw przypadek, w którym odpowiedź może się pomylić

Praktyczna metodologia potrzebuje sposobu odkrywania własnych ograniczeń. Sam zbiór udanych przykładów pokazuje, że coś działa w wybranych sytuacjach. Nie wyjaśnia jeszcze, czy działa z właściwego powodu. Obserwator może korzystać z przypadkowej cechy nazwy pliku, identyfikatora generatora albo kolejności przygotowania danych. Gdy taka cecha znika, pozorna zdolność rozumienia procesu również może zniknąć.

Para nierozróżnialnych przebiegów służy wykryciu takiego problemu. Budujemy dwie historie, które wymagają różnych odpowiedzi, ale dostarczają ten sam dopuszczony widok. Nie pytamy wtedy, czy wybrany model poradzi sobie gorzej. Pytamy, czy w obserwacji w ogóle znajduje się informacja potrzebna do rozstrzygnięcia. Dopiero po ustaleniu tej granicy sensownie porównuje się sposoby wykorzystania dostępnej wiedzy.

Falsyfikatorem nazywamy obserwację, która obaliłaby określone twierdzenie. Dla twierdzenia „ta projekcja zachowuje odpowiedzi na pytanie Q” falsyfikatorem jest para historii o tej samej projekcji i różnych poprawnych odpowiedziach. Dla twierdzenia „kandydat oszczędza odczyty bez utraty odpowiedzi” falsyfikatorem może być rozbieżność odpowiedzi albo brak postulowanej oszczędności po policzeniu wszystkich odczytów. Różne twierdzenia potrzebują różnych prób obalenia.

## Równość wejścia obejmuje cały prefiks

Zapis O(H₁,t) = O(H₂,t) powinien być wymaganiem wykonywalnym. W eksperymencie porównujemy dokładne bajty wszystkich dopuszczonych informacji, ich dostępność przed chwilą t oraz stan pamięci obserwatora. Sam identyczny fragment logu nie ustanawia nierozróżnialności, jeśli jeden plik nazywa się „wariant_poprawny”, a drugi „wariant_błędny”. Nazwa również jest obserwacją.

Istotne są także wcześniejsze interakcje. Jeśli obserwator raz zobaczył pełny wynik, późniejsze przedstawienie skróconego prefiksu nie odtwarza warunków niewiedzy. Pamięć sesji, cache, historia narzędzi i stan uczenia muszą być kontrolowane. W eksperymentach adaptacyjnych nie trzeba wszystkiego zerować; trzeba jednoznacznie ustalić, jakie doświadczenie jest dozwolone i kiedy zostało zdobyte.

Prawda odniesienia musi znajdować się poza kanałem badanego obserwatora. Generator może przechowywać pełne rodzicielstwo i wersje, ale projekcja nie powinna bezwarunkowo otrzymywać tego rejestru. W przeciwnym razie można nieświadomie wygenerować obserwację na podstawie przyszłej odpowiedzi. Wynik będzie doskonały, ponieważ zadanie zostało rozwiązane przy tworzeniu wejścia.

## Od świadka do dowodu o skończonym zbiorze

Jedna para świadków wystarcza do obalenia uniwersalnego twierdzenia, że dany widok zawsze rozstrzyga Q. Nie wystarcza natomiast do oszacowania częstości problemu w rzeczywistym środowisku. To dwie odmienne role przykładu: dowód istnienia ograniczenia i estymacja jego znaczenia operacyjnego.

Gdy uniwersum jest małe i jawne, można podzielić wszystkie historie na klasy równoważności względem O. W każdej klasie sprawdzamy, czy odpowiedź Q jest stała. Jeżeli nie jest, otrzymujemy klasę niejednoznaczną. Dodając kanał O′, pytamy, czy rozdziela on odpowiednie historie. Operacja jest zrozumiała bez odwołania do intuicji o inteligencji obserwatora.

Publiczny E-AOC-01 wykonuje takie sprawdzenie dla 1728 wariantów. Trzy klasy O0 pozostają niejednoznaczne, a O1 rozdziela uniwersum na 1728 klas i pozwala dokładnie odzyskać zadeklarowane odpowiedzi. Raport osobno sprawdza zgodność z konwencjonalną bazą odniesienia, odseparowanie prawdy oraz 1224 grupy wspólnego prefiksu [1]. Jest to potwierdzony wynik raportowanego certyfikatora dla zamkniętego zakresu.

Wniosek nie rozszerza się automatycznie na historie, których generator nie obejmuje. Jeśli model nie przewiduje utraty źródła, współdzielonego klucza albo nowego typu relacji, pełne pokrycie jego stanów nie testuje tych sytuacji. Dlatego obok liczby wariantów publikujemy osie generatora, ograniczenia i warunki zaufania. „Wyczerpujący” znaczy wyczerpujący względem konkretnej definicji, nie względem świata.

## Projekt jednej rozstrzygającej obserwacji

W konstrukcyjnym przykładzie raportu 128 partycji pierwsza historia używa wyłącznie snapshotu 18. Druga używa wyniku partycji 43 ze snapshotu 17. Obie mają te same komunikaty o powodzeniu oraz tę samą deklarację konfiguracji. Najprostszy kandydat na dodatkowy kanał to receipt rzeczywistego odczytu, emitowany przez czytnik.

Ten kandydat może jednak nie wystarczyć do pytania o opublikowany raport. Jeśli błędny wynik został odrzucony i zastąpiony poprawnym, sam receipt snapshotu 17 nie dowodzi wpływu na publikację. Potrzebny jest również manifest faktycznie wybranych wejść. Para obserwacji „wersja odczytu” i „wybrane wejście agregacji” bywa wspólnie rozstrzygająca, choć żadna z osobna nie daje pełnej odpowiedzi.

To ważny kontrprzykład dla prostego rankingu sensorów. Ocena każdego kanału oddzielnie może uznać oba za mało użyteczne. Tymczasem ich przecięcie rozdziela dokładnie te historie, które są istotne. Projekt akwizycji powinien dopuszczać małe pakiety zależnych obserwacji, a koszt pakietu porównywać z operacyjną wartością rozstrzygnięcia.

Przed implementacją zapisujemy, kto może wiarygodnie wygenerować każdą obserwację, jak wiążemy ją z wersją i próbą, kiedy będzie dostępna oraz jak wykryjemy brak. Jeśli odpowiedź wymaga kompletności, dodajemy znany oczekiwany zakres i zamknięcie. Lista odebranych danych bez oczekiwanego zbioru pozostaje otwartą obserwacją, nawet gdy wygląda obszernie.

## Cztery hipotezy wymagają czterech porównań

Hipoteza o instrumentacji mówi, że nowy kanał wnosi brakującą informację. Jej sprawdzenie porównuje obserwacje przed dodaniem kanału i po dodaniu. Hipoteza o reprezentacji mówi, że przy tych samych informacjach można szybciej lub taniej uzyskać odpowiedź. Tutaj obaj uczestnicy muszą posiadać równoważne fakty w tym samym czasie.

Hipoteza o prognozie mówi, że przed pozyskaniem faktu można użytecznie przewidzieć jego wartość lub znaczenie. Wymaga zablokowania przewidywania przed ujawnieniem wyniku. Hipoteza o adaptacji mówi, że doświadczenie poprawia przyszłe działanie. Wymaga chronologii uczenia, rozdzielenia strumieni i porównania z wariantem zamrożonym. Łączenie tych czterech hipotez w jedną demonstrację utrudnia ustalenie, skąd pochodzi poprawa.

Najczęstszy błąd polega na wyposażeniu kandydata w nowy sensor, a bazy odniesienia wyłącznie w stare logi, po czym nazwaniu różnicy przewagą reprezentacji. W rzeczywistości zmieniono zasób informacji. Taki eksperyment może dowodzić wartości instrumentacji, lecz nie wartości grafu, kompresji ani modelu. Równie mylące jest ocenianie prognozy po obejrzeniu receiptu, który miał być przewidywany.

## Kontrprzykład: wybór kontekstu bez oszczędności bajtów

E-AOC-03 pochodzi z publicznego raportu laboratorium adaptive_observability. Dla 24 prób percepcji raport podaje 1 783 889 bajtów zarówno w pełnym wejściu, jak i w wejściu wybranym. Liczba zdarzeń prognozowanych oraz pominiętych wynosi zero [2]. Ten wynik nie potwierdza oszczędności obserwacji, nawet jeżeli pozostałe kontrole wykonania zakończyły się powodzeniem.

W tym samym raporcie E-AOC-02 obejmuje 600 seedów, 30 odmiennych trajektorii domenowych i 14 424 rzeczywiste wywołania odtwarzania. Liczba rzeczywistych wywołań modelu wynosi zero [2]. Uzasadnione jest więc twierdzenie o wykonanym laboratorium inżynierskim w podanym zakresie. Nieuzasadnione byłoby nazwanie go porównaniem zdolności modeli albo 600 niezależnymi rodzinami scenariuszy.

Te dane pokazują pożyteczną rolę wyniku ograniczającego. Eksperyment może potwierdzić działanie mechaniki odtwarzania i jednocześnie pozostawić główną korzyść nierozstrzygniętą. Taki raport pomaga wybrać następny krok. Nie trzeba zmieniać etykiety celu po obejrzeniu wyników ani przemianowywać braku oszczędności na inny sukces.

## Czym jest dobry przypadek negatywny

Kontrola negatywna powinna usunąć dokładnie warunek niezbędny do postulowanego wniosku. Przy pochodzeniu może to być brak powiązania wersji z konkretną próbą. Przy czasie może to być receipt otrzymany po terminie. Przy reprezentacji może to być zmiana pola pomijanego przez kompresję, które wpływa na odpowiedź. Przy przewidywaniu może to być nowy reżim, którego historia nie zapowiada.

Kontrola nie powinna zarazem ujawniać swojej etykiety. Jeśli wszystkie trudne przypadki mają dłuższe identyfikatory, obserwator może wykrywać format. Jeżeli każdy brakujący fakt występuje na końcu pliku, może nauczyć się pozycji. Dobre parowanie zachowuje cechy nieistotne lub zmienia je niezależnie od odpowiedzi. Jawny generator ułatwia przejrzenie takich zależności.

Własne systemy można badać przez bezpieczne warianty danych, kontrolowane opóźnienie receiptu, zmianę deklarowanej wersji w fixture oraz powtórzenie zdarzenia. Do badania granicy informacji nie potrzeba operacji przeciw obcym systemom. Istotna jest kontrola znaczenia i dostępności faktów, a nie dramatyczność scenariusza.

## Jednostka dowodowa i ryzyko nadmiernego liczenia

Długi strumień może zawierać tysiące zdarzeń, ale wszystkie mogą zależeć od jednego ustawienia, jednej trajektorii albo jednego stanowiska pomiarowego. Traktowanie każdego zdarzenia jak niezależnego eksperymentu zawyża pewność. W protokole trzeba wskazać jednostkę niezależności: strumień, uruchomienie, urządzenie, konfigurację albo inną jednostkę uzasadnioną procesem generowania danych.

Powtarzanie tej samej trajektorii jest nadal użyteczne. Pozwala sprawdzić deterministyczność, warianty polityki czy stabilność implementacji. Nie zastępuje jednak zróżnicowania sytuacji, na które chcemy uogólniać. Dlatego liczba powtórzeń i liczba odmiennych przypadków powinny być widoczne obok siebie.

Przedziały niepewności również wymagają właściwego mianownika i założeń. Zero błędów w wielu powiązanych przykładach nie daje automatycznie mocnego ograniczenia błędu na nowej populacji. W raporcie możemy zachować obliczony przedział warunkowy, ale musimy nazwać jego założenia. Brak ich spełnienia ogranicza interpretację, nawet jeśli sam rachunek jest poprawny.

## Minimalna macierz porównania

Praktyczny protokół można rozpocząć od czterech ramion. Pierwsze używa starej instrumentacji i prostej reprezentacji. Drugie dodaje nowy kanał, zachowując tę samą reprezentację. Trzecie zachowuje stare informacje, ale zmienia sposób ich organizacji. Czwarte łączy nowy kanał z nową reprezentacją. Taki układ jest konstrukcją planu badania, a nie opisem wykonanych czterech uruchomień.

Porównanie drugiego ramienia z pierwszym dotyczy wartości nowego faktu. Porównanie trzeciego z pierwszym dotyczy wartości reprezentacji przy starym zasobie informacji. Porównanie czwartego z drugim ocenia reprezentację wtedy, gdy nowy fakt już istnieje. Ostatnie rozróżnienie jest istotne: graf może okazać się użyteczny dopiero przy bogatszym rodzicielstwie, a zbędny przy bardzo ubogim kanale.

Każde ramię powinno otrzymać te same jednostki oceny, zadania i terminy. Różnice niedotyczące badanej zmiany należy kontrolować lub przynajmniej raportować. Gdy jedno rozwiązanie ma trwały indeks, porównanie z drugim każdorazowo skanującym wszystko może odpowiadać na pytanie o konkretną implementację, ale nie o ogólną przewagę całej klasy reprezentacji. Dlatego sensowna baza odniesienia powinna wykorzystywać dostępne jej proste optymalizacje.

Do każdego ramienia przypisujemy wynik oczekiwany przed oceną, dopuszczalne nierozstrzygnięcia i warunek porażki. Po zakończeniu zachowujemy również te komórki, które nie wykazały przewagi. Jeżeli któregoś ramienia nie wykonano, jego status pozostaje „niewykonane”. Obecność szczegółowego planu, pliku konfiguracji lub wygenerowanego formularza nie zmienia tego statusu.

Przy większym koszcie można wykonać najpierw mały pilot sprawdzający poprawność danych i mierników. Nie należy jednak używać tego samego pilota jednocześnie do wyboru wariantu i do potwierdzenia jego przewagi bez ujawnienia tej roli. Granica między rozwojem a kwalifikacją jest częścią pochodzenia wyniku.

## Warunek rozstrzygnięcia

Hipotezę o nowej obserwacji uznajemy za rozstrzygniętą w zadeklarowanym zakresie, gdy istnieje udokumentowana niejednoznaczność starego widoku, nowy kanał rozdziela właściwe historie, a kontrole nie wykazują przecieku prawdy ani późniejszej informacji. Dodatkowo wiarygodność producenta i kompletność wymaganych danych muszą spełniać uprzednio zapisany kontrakt.

Hipotezę o oszczędności rozstrzygamy osobno. Potrzebne są zachowane kryteria jakości, poprawne terminy odpowiedzi oraz pomiar kosztu obejmujący pozyskanie, kodowanie, indeksowanie, wybór, odczyt i weryfikację. Należy uwzględnić koszt nietrafionych prognoz, pełnego odczytu awaryjnego oraz przebudowy po zmianie wzorca. Sam krótszy komunikat końcowy nie dowodzi tańszego systemu.

Artefaktem kończącym etap jest karta falsyfikacji: hipoteza, świadek ograniczenia, kanał rozstrzygający, kontrola negatywna, jednostka niezależności i reguła wyniku. Dołączamy wersje danych i kodu oraz termin zamrożenia projektu. Jeżeli wynik pozostaje nierozstrzygnięty, karta powinna wskazywać dokładnie, czy zabrakło informacji, mocy porównania, pomiaru kosztu, czy poprawnego wykonania.

## Ćwiczenie z rozwiązaniem

**Zadanie.** Kandydat otrzymuje graf rzeczywistych rodziców, a baza odniesienia tekstowe logi bez tych informacji. Kandydat odpowiada bezbłędnie i odczytuje połowę bajtów. Autor twierdzi, że udowodnił przewagę reprezentacji. Zaproponuj poprawione porównanie i jeden falsyfikator.

**Rozwiązanie.** Pierwszy eksperyment ocenia łączny efekt dodatkowej informacji i sposobu jej przedstawienia. Aby ocenić reprezentację, należy dostarczyć obu stronom te same fakty o rodzicach, z tym samym zakresem czasowym i zaufaniem. Baza może korzystać z dobrego indeksu deterministycznego, a kandydat z grafu lub metastruktury. Koszt wytworzenia i utrzymywania obu postaci wchodzi do rachunku.

Falsyfikatorem zachowania odpowiedzi będzie para historii, które kandydat redukuje do identycznej reprezentacji, mimo że wymagają innych odpowiedzi na ustalone pytanie. Falsyfikatorem korzyści kosztowej będzie wynik, w którym utrzymanie grafu i fallback przekraczają oszczędności odczytu przy zachowanej jakości. Obydwa przypadki są wartościowe: pierwszy wskazuje utratę potrzebnej informacji, drugi zbyt drogi mechanizm.

W oddzielnym porównaniu instrumentacji można zachować stary kanał jako bazę i dodać rodzicielstwo kandydatowi. Wtedy wniosek powinien dotyczyć wartości nowego faktu. Dzięki rozdzieleniu eksperymentów wiadomo, czy następne środki przeznaczyć na sensor, indeks, predyktor czy zmianę pytania. To rozwiązanie ćwiczenia jest projektem badania, nie deklaracją jego wykonania.

## Źródła przypięte do wersji

1. [E-AOC-01: validation/evidence/current/structural-proof.json, ai-observability-cyclometer@3126a7059e9420461f9697f35c01369f6e492d2b](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/current/structural-proof.json).
2. [E-AOC-02 i E-AOC-03: validation/evidence/adaptive-lab/docker-49176246871/run/summary.json, ten sam commit](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/summary.json).
3. [Kontrakt kwalifikacji: KWALIFIKACJA.md, writeups@ab941df73e24e2d5a82d91eda17126e28b8cab48](https://github.com/DonkeyJJLove/writeups/blob/ab941df73e24e2d5a82d91eda17126e28b8cab48/badania/predictive-observability/KWALIFIKACJA.md).
4. [Karty przypadku i pary nierozróżnialnej: WARSZTAT.md, ten sam commit writeups](https://github.com/DonkeyJJLove/writeups/blob/ab941df73e24e2d5a82d91eda17126e28b8cab48/badania/predictive-observability/WARSZTAT.md).
