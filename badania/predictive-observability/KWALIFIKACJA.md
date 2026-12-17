# Kwalifikacja metody predykcyjnej obserwowalności

**method_id:** `predictive-observability`. **Wersja:** `1.0`. **Data:** `2026-12-14`. **Status:** specyfikacja do implementacji i kwalifikacji.

Dokument określa sposób sprawdzania metody opisanej w `METODOLOGIA.md` i przygotowanej do zastosowania w `WARSZTAT.md`. Nie zawiera nowych pomiarów ani potwierdzenia bieżącego stanu implementacji. Wynik kwalifikacji dotyczy wskazanej wersji rozwiązania, domeny, instrumentacji i kontraktu zadań. Publikacja dokumentu nie nadaje uprawnień wykonawczych ani nie zastępuje warunków wydania poszczególnych produktów.

## 1. Przedmiot kwalifikacji i kontrakt domeny

Przed rozpoczęciem doświadczenia należy zarejestrować klasę procesów, obiekty i relacje, dostępne źródła, granice zaufania oraz pytania, które obserwator ma rozstrzygać. Każde pytanie otrzymuje termin, wymaganą jakość, koszt błędu i regułę postępowania przy braku danych. Rozróżnienie stanów, odtworzenie zakresu wpływu, dobór kolejnego pomiaru, przewidywanie potrzebnej obserwacji i wyznaczenie zakresu ponownego przeliczenia są odrębnymi zadaniami. Ocena całego układu obejmuje też ukończenie poprawnych procesów i skutki zastosowanej odpowiedzi.

Kontrakt określa również wersję metody, implementacji i modelu, dozwolone aktualizacje pamięci, budżety oraz kryteria awansu. Ustalenie dopuszczalnej odpowiedzi „nierozstrzygnięte” nie usuwa obowiązku dotrzymania terminu operacyjnego. Jeżeli sprawa pozostaje nierozstrzygnięta po jego przekroczeniu, raport zachowuje ten wynik.

Wspólny protokół nie zastępuje domenowego planu dwunastu ramion opisanego dla AI Observability Cyclometer w PR #2. Zamrożone wymagania produktu, protokołu lub wydania pozostają obowiązujące. Ich zmiana wymaga jawnej nowej wersji i ponownej kwalifikacji; korzystniejszy próg z innego projektu nie może ich po cichu zastąpić.

## 2. Dwie niezależne podstawy oceny

Pierwsze porównanie sprawdza zachowanie odpowiedzi: czy reprezentacja zredukowana prowadzi do tego samego rozstrzygnięcia co pełny obserwator. Drugie sprawdza poprawność: czy rozstrzygnięcie odpowiada rzeczywistemu stanowi i wynikowi procesu. Zgodność dwóch obserwatorów nie wyklucza ich wspólnego błędu. Materiał dowodowy powinien umożliwiać odtworzenie obu ocen.

Podstawę prawdy ustala niezależny wykonawca referencyjny, wiarygodny pomiar albo odrębna procedura adjudykacji. Nie może jej tworzyć wyłącznie badany predyktor. Obserwator dostaje tylko informacje dostępne przed terminem decyzji; oceniający może otrzymać późniejszy wynik. Przypadki o niepewnej etykiecie należy ujawnić, a nie usuwać bez śladu z mianowników.

W modelowaniu metaprzestrzeni stan symulatora lub struktury formalnej może być prawdą referencyjną względem zadeklarowanego modelu. Nie staje się przez to pomiarem rzeczywistego środowiska. Raport odróżnia obserwacje, wyniki wyprowadzone z modelu, założenia i hipotezy. Transfer od poprawności modelowej do zastosowania wymaga osobnego sprawdzenia zgodności modelu z obserwacjami.

## 3. Cztery odrębne rodzaje oszczędności

**Ograniczenie kontekstu modelu** oznacza, że pozyskano i sprawdzono zdarzenia, lecz część szczegółów zastąpiono krótszą reprezentacją. Mierzy się rzeczywiste tokeny, czas i jakość odpowiedzi. Wynik nie dowodzi ograniczenia pozyskiwania danych.

**Ograniczenie ponownych obliczeń** oznacza wykorzystanie zachowanego stanu, indeksu albo przyrostowej aktualizacji. Punktem odniesienia jest pełne przeliczenie tego samego wejścia. Test obejmuje unieważnianie zależności, zgodność końcowego stanu, koszt aktualizacji i odbudowy. Trafienie w pamięć podręczną nie jest korzyścią, jeżeli wykorzystano już nieaktualny wynik.

**Ograniczenie odczytów** oznacza rzeczywiste niepobranie części danych źródłowych. Koszt wytwarzania i weryfikacji zastępujących je świadectw wchodzi do rachunku. Odczyt wykonany przez drugi moduł tylko po to, aby zatwierdzić pominięcie, pozostaje odczytem całego układu.

**Ograniczenie emisji** oznacza, że część szczegółowej telemetrii w ogóle nie powstaje. Nie można później skontrolować jej przez zwykły powrót do źródła. Potrzebny jest niezależny stan referencyjny oraz pełne przebiegi kontrolne wybrane przed ograniczeniem emisji. Fakty obowiązkowe dla decyzji pozostają chronione kontraktem. Przejście pomiędzy tymi czterema zakresami wymaga oddzielnej kwalifikacji.

## 4. Rozdzielenie źródeł przewagi

Plan doświadczenia oddziela wartość instrumentacji, reprezentacji, predykcji i adaptacji. Wkład instrumentacji mierzy się przy tym samym analityku i sposobie przetwarzania, zmieniając dostępne obserwacje. Wkład reprezentacji mierzy się na tych samych faktach dostępnych w tych samych chwilach. Wkład predykcji wymaga porównania z identyczną strukturą bez predykcyjnej selekcji. Wkład adaptacji wymaga tej samej pamięci początkowej i porównania aktualizacji włączonych z wyłączonymi.

Punkt odniesienia musi obejmować dobrze przygotowany zwykły indeks, deduplikację i dobór kontekstu. Surowy tekst bez właściwej selekcji nie wystarcza jako jedyny konkurent. Wszystkie metody otrzymują porównywalną możliwość dostrojenia na danych rozwojowych. Bezpośrednie rozstrzygnięcia deterministyczne są osobną bazą dla zadań, w których mogą zastąpić model.

Porównanie słabszego i mocniejszego modelu wymaga wcześniejszej kalibracji zadaniowej przy jednakowych informacjach. Przewaga słabszego modelu z bogatszymi danymi opisuje cały układ z asymetrią dostępu. Porównanie przy równie dobrych danych i usprawnieniach sprawdza inną tezę. Warianty domenowe zachowują własne ramiona, mianowniki i wymagania; niniejszy dokument ich nie redukuje.

## 5. Strumienie, czas i niezależność prób

Jednostkę analizy ustala się przed uruchomieniem testu. W procesie wsadowym może nią być pełne wykonanie; przy adaptacji między wykonaniami — cały niezależny strumień z własną pamięcią. Sto zdarzeń jednego procesu nie stanowi stu niezależnych prób. Powtórzenia tej samej historii i warianty jednego seeda wymagają wspólnego grupowania.

Ramiona porównuje się na sparowanych zadaniach, losując lub równoważąc kolejność wykonania. Raport ujawnia wspólne zasoby, rozgrzewanie modelu i pamięci podręcznych. Niepewność wyniku szacuje się na poziomie właściwych grup; powiększanie liczby rekordów wewnątrz jednej grupy nie zastępuje niezależnych procesów.

Podziały rozwojowe, kalibracyjne, kwalifikacyjne i końcowe rozdzielają całe strumienie oraz rodziny struktur. Obserwator nie może otrzymać przyszłych etykiet, odpowiedzi oceniającego ani skutków interwencji jako wcześniejszej wiedzy. Prognozę zapisuje się przed ujawnieniem przewidywanej obserwacji. Pomiar terminu zaczyna się od wspólnego zdarzenia referencyjnego, więc opóźnienie telemetrii nie przesuwa zegara na korzyść badanego ramienia.

## 6. Próba rozróżnialności i proces wieloetapowy

Najpierw należy wskazać pary przebiegów, które pozostawiają takie same zastane obserwacje, lecz wymagają różnych odpowiedzi. Dodatkowy pomiar ma rozróżnić tę parę przed terminem decyzji. Jeśli nadal tego nie umożliwia, wynik oznacza granicę instrumentacji, a nie zadanie do rozwiązania przez większą pewność językowej odpowiedzi.

Przykładowy proces kontrolny składa się ze stu etapów przetwarzania wersjonowanych wejść, rozgałęzień, scaleń i ponowień. Warianty obejmują zmianę wersji źródła, wycofanie wejścia, zmianę zakresu agregacji i ponowne wykonanie zadania. Niezależny wykonawca zna rzeczywisty graf zależności oraz poprawny wynik. Obserwator wskazuje objęte zmianą rezultaty, potrzebne odczyty i właściwy zakres ponownego przeliczenia.

Test obejmuje także poprawne zmiany nazw, numerów wersji, długości przepływów i kolejności dostarczania zdarzeń. Pozwala to odróżnić analizę relacji od zapamiętania wyglądu generatora. Podobny kontrakt można zastosować do pomiarów fizycznych lub modeli, zachowując właściwą im definicję stanu i wyniku.

## 7. Świadectwo pominięcia i losowy audyt

Każda decyzja o pominięciu wskazuje wersję polityki i struktury, granicę dostępnych obserwacji, pytanie, identyfikatory oraz wersje obiektów, zachowane fakty rozstrzygające i warunki unieważnienia. Świadectwo odróżnia dokładną własność reprezentacji od oszacowania probabilistycznego. Zapisuje również koszt kontroli, wybrany sposób powrotu do pełnego przetwarzania oraz podstawę późniejszej oceny.

W kwalifikacji należy ustalić wynik referencyjny wszystkich ocenianych epizodów. W eksploatacji losowo kontroluje się również pominięcia bez alarmu i obszary uznawane za rozstrzygnięte. Wybór do audytu poprzedza poznanie wyniku; prawdopodobieństwo wylosowania zostaje zapisane. Badanie wyłącznie przypadków wskazanych przez obserwatora pomija jego ciche błędy.

Jeżeli klasy są kontrolowane z różną intensywnością, raport zachowuje wyniki warunkowe i uwzględnia schemat losowania przy agregacji. Nigdy niekontrolowana klasa nie otrzymuje zerowego błędu. Przy ograniczaniu emisji audyt musi mieć niezależny punkt odniesienia przygotowany wcześniej: nie wolno uznać braku odzyskiwalnego materiału za dowód poprawnego pominięcia.

## 8. Jakość semantyczna i operacyjna

Ocena semantyczna obejmuje poprawność wskazania aktorów, obiektów, wersji i zależności, kompletność zakresu wpływu, zgodność cytowań oraz rozróżnienie faktu, hipotezy i nierozstrzygnięcia. Liczy się także twierdzenia bez pokrycia w dostępnych dowodach. Poprawna odpowiedź ogólna nie kompensuje wskazania niewłaściwego obiektu.

Ocena operacyjna obejmuje ukończenie poprawnych zadań, termin uzyskania rozstrzygającej obserwacji, zakres faktycznie zastosowanej reakcji, liczbę niepotrzebnie zatrzymanych części procesu oraz koszt powtórnej pracy. Alarm, plan lub odpowiedź modelu nie są równoznaczne z osiągniętym skutkiem. Zapisuje się również nieudane wykonania i przekroczenia budżetu.

Wyniki należy raportować dla klas istotnych semantycznie, zwłaszcza rzadkich przypadków krytycznych. Mianowniki, przypadki wyłączone i braki danych są jawne. Wysoka trafność zbiorcza na niezrównoważonych danych nie zastępuje jakości warunkowej. Wszystkie epizody pozostają rozliczone, również te, których system nie potrafił ocenić.

## 9. Pełny koszt i terminy

Rachunek obejmuje instrumentację, transport, zapis, indeksowanie, utrzymywanie pamięci, przebudowę abstrakcji, odczyty, wywołania modeli, niezależną weryfikację, audyt i powroty do pełnego przetwarzania. Koszt pomocniczego modelu lub zewnętrznego przygotowania struktury nie znika dlatego, że lokalny analityk wykonuje mniej pracy. Koszt początkowy oddziela się od kosztu utrzymania w zadanym horyzoncie.

Raport zachowuje liczniki pracy i rozkład czasu, w tym ogon opóźnień, wraz ze środowiskiem pomiaru. Tokeny, bajty, operacje odczytu, CPU, GPU i czas ścienny są różnymi miarami. Brak pomiaru energii albo kosztu operatora oznacza brak pełnego oszacowania tych składników.

Wymogu czasowego obowiązującego cały tor nie wolno przenosić na samą kontrolę deterministyczną. Każdy etap ma nazwany początek i koniec, a wynik operacyjny uwzględnia pełne oczekiwanie. Krótszy prompt przy droższej aktualizacji struktury może oznaczać pogorszenie kosztu całego systemu.

## 10. Progi i reguła rozstrzygnięcia

Próg błędu pominięcia jest odrębny od progów detekcji. Warunek najwyżej 1% istotnych zmian decyzji wskutek pominięcia wymaga zdefiniowania decyzji, populacji i granicy niepewności. Nie zastępuje historycznych wymagań FPR do 3% ani FNR do 10%, jeśli są obowiązujące w danym kontrakcie. Nie zastępuje też oceny poprawności względem rzeczywistego stanu.

Próg zbiorczy należy sprawdzić także w zarejestrowanych klasach krytycznych. Mała częstość niebezpiecznego stanu może ukryć wysokie ryzyko warunkowe. Dopuszczalny margines niegorszości musi być ustalony przed oceną, osobno dla właściwych miar jakości i skutków operacyjnych.

Kandydat przechodzi drogą poprawy skuteczności przy dopuszczalnym koszcie albo obniżenia kosztu przy wykazanej niegorszości. Raport odróżnia oszacowaną wielkość przewagi od jej dolnej granicy. Jeśli protokół wymaga dodatniej dolnej granicy i określonej estymaty, należy zastosować właśnie tę regułę; nie przedstawiać jej jako dowodu większego gwarantowanego minimum ani zastępować inną regułą po poznaniu wyników.

## 11. Liczebność i kolejne awanse

Pilot służy wyznaczeniu kosztu, zmienności i częstości klas potrzebnych do zaplanowania próby. Nie ustala automatycznie końcowej skuteczności. Liczebność wynika z kontraktu, oczekiwanego efektu, zależności grup i planu porównań, nie z wygodnej liczby logów.

Wyłącznie jako ilustracja rachunkowa: zero błędów w co najmniej 299 niezależnych próbach Bernoulliego o tym samym rozkładzie pozwala uzyskać jednostronną 95-procentową dokładną górną granicę błędu poniżej 1%. Dotyczy to jednego z góry wybranego warunku, bez poprawek na wielokrotne porównania i bez sekwencyjnego dobierania próby. Liczba 299 nie jest uniwersalnym minimum kwalifikacji tej metody.

Każdy awans korzysta ze świeżej próby, a liczba podejść i budżet błędu statystycznego są ustalone wcześniej. Nie wybiera się najlepszego wyniku po nieograniczonej liczbie poprawek. Niegorszość sprawdza się także względem tej samej wersji początkowej: margines pogorszenia nie odnawia się przy każdym awansie. Test trendu nie zastępuje progów jakości obowiązujących ostatnią wersję.

## 12. Adaptacja, dryf i cofnięcie kwalifikacji

Migawki pamięci po kolejnych okresach rozwoju ocenia się na porównywalnych, nieujawnionych wcześniej zadaniach. Raport oddziela uczenie struktury od coraz łatwiejszego zestawu ocen. Ramiona zachowują własne pamięci; odpowiedzi niezależnego oceniającego nie stają się darmowym kanałem obserwacji.

Próby dryfu obejmują zmianę schematu, wersji komponentu, rozkładu czasu i topologii procesu oraz niekompletne albo opóźnione obserwacje. Kryterium obejmuje wykrycie utraty ważności abstrakcji, właściwe zwiększenie zakresu obserwacji, koszt odbudowy i czas odzyskania jakości. Sama kontynuacja pracy nie jest dowodem odporności.

Kwalifikacja wygasa albo wymaga ponownego sprawdzenia po zmianie założeń, źródeł, wersji modelu, sposobu pomijania lub krytycznych zależności. Zdarzenie unieważniające i zakres ponownej oceny muszą być jawne. Adaptacyjny mechanizm nie może sam zmieniać etykiet referencyjnych, progów ani niezmienników tak, aby zakrywać własne błędy.

## 13. Pakiet odtworzeniowy i werdykt

Pakiet zawiera zamrożony protokół, identyfikatory i sumy kontrolne wejść, wersje źródeł, konfigurację instrumentacji, środowisko, modele, stan początkowy pamięci oraz instrukcję odtworzenia. Zachowuje surowe pomiary wszystkich ramion, kolejność prób, prognozy zapisane przed obserwacją, świadectwa pominięć, wyniki audytu, przypadki odrzucone i rejestr niepowodzeń. Zewnętrzny weryfikator powinien móc ponownie obliczyć wskaźniki i rozstrzygnięcie bez zaufania do narracji raportu.

Werdykt wskazuje dokładny zakres: zadania, populację procesów, warunki obserwacji, poziom oszczędności, konkurenta i wersję rozwiązania. Oddziela test wykonany, niewykonany, niespełniony oraz wynik nierozstrzygający. Status kwalifikacji nie może wynikać wyłącznie z poprawnego uruchomienia laboratorium lub zgodności dokumentów.

Wspólna metoda jest zakwalifikowana w danym zastosowaniu dopiero wtedy, gdy materiał łączy źródło, zamiar, kontrakt, wykonanie, rzeczywisty skutek, obserwację i niezależny werdykt. Przeniesienie wyniku do innego repozytorium lub domeny wymaga ponownego określenia tego związku. Żaden wynik tego dokumentu nie jest ogłoszony jako wykonany: jest to protokół przygotowania przyszłych, odtwarzalnych ocen.

## Dokumenty powiązane

[Punkt wejścia do wspólnej metody](README.md). [Metodologia](METODOLOGIA.md). [Warsztat budowy i analizy](WARSZTAT.md).

[Domenowy protokół pojedynku operacyjnego AI — PR #2, gałąź badawcza](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/research/adaptive-hidden-state-lab/docs/OPERACYJNY_POJEDYNEK.md). [Domenowe zasady ewolucji metastruktury](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/research/adaptive-hidden-state-lab/docs/EWOLUCJA_METASTRUKTURY.md). Te odnośniki wskazują gałąź rozwojową; wykonana kampania musi przypiąć wykorzystaną rewizję dokumentów.


## Kwalifikacja R20 — 17 grudnia 2026

R20F zaliczył wąską bramkę oszczędności CPU: 16/16 sparowanych ziaren w każdej z dwóch syntetycznych domen przekroczyło 25% redukcji; agregat wyniósł 46,87%. Silny planista i R20 wydały te same decyzje i odczytały te same ślady. Jakość decyzji nie wzrosła względem silnej referencji, a 2 159 546 z 3,2 mln przypadków pozostało nierozstrzygniętych. Jest to kwalifikacja efektywności planowania warunkowa względem generatora i środowiska pomiarowego, a nie kwalifikacja systemu obrony.

W osobnym teście integracyjnym przez OpenTelemetry Collector Contrib v0.167.0 analiza planowania oszczędziła 30,65% CPU, ale cały przebieg 3,15% CPU i 2,97% czasu ściennego. Ten rezultat nie wykazuje przewagi całego toru telemetrycznego. Wyniki, warunki wnioskowania oraz zakres dalszej prerejestracji zawiera [raport R20](./R20-wyniki-i-koncepcja-kontroli-czlowieka.md).
