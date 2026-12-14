# 04. Niezmienniki relacji i cyklometr

Autor: Sebastian Wieremiejczyk / DonkeyJJLove  
Metoda: predictive-observability, wersja 1.0, 2026-12-14  
Zakres: projekt i ocena relacji rozstrzygających; wyniki C16C dotyczą opublikowanej próby rozwojowej.

## Relacja bywa stabilniejsza od pojedynczego sygnału

Pojedyncza wartość często jest niejednoznaczna. Wyższe ciśnienie może oznaczać inny stan pracy, inną skalę pomiarową albo odchylenie czujnika. Zmiana liczby odczytów może wynikać z większej liczby danych lub z nowej strategii wyboru. Dopiero odniesienie wartości do innych wielkości i warunków nadaje jej znaczenie.

Niezmiennik jest własnością, która ma pozostać zachowana przy określonej klasie dopuszczalnych zmian. Najważniejsza część definicji brzmi „przy określonej klasie”. Odległość ekranowa nie jest niezmiennikiem po zmianie skali widoku, lecz identyfikator portu może nim być. Stosunek dwóch dodatnich wartości jest niezmienny przy wspólnym mnożniku, ale zmienia się przy zaburzeniu jednej z nich. Żaden z tych przykładów nie daje uniwersalnej odporności na wszystkie transformacje.

Cyklometr rozumiemy w tej metodzie jako procedurę porównywania uporządkowanych relacji i ich zmian, ze wskazaniem, które własności odróżniają badane historie. Nie zakładamy, że każdy projekt nazywany cyklometrem implementuje identyczny algorytm. Wspólny rdzeń polega na sprawdzaniu spójności odpowiednio dobranych zależności oraz na analizie tego, jakiej wiedzy brakuje do diagnozy.

## Kontrakt niezmiennika

Każda relacja powinna mieć kontrakt obejmujący zmienne, jednostki, dziedzinę wartości, zakres czasu i warunki stosowalności. W danych fizycznych ważne są faza procesu, kalibracja i sposób agregacji próbek. W danych programowych mogą to być wersje schematu, reguły kanonikalizacji oraz zakres wybranych obiektów. Bez tych warunków „odchylenie” jest po prostu różnicą.

Załóżmy konstrukcyjnie, że dwa kanały mierzą dodatnie wielkości p₁ i p₂. Relacja r = log(p₂) − log(p₁) odpowiada logarytmowi ich ilorazu. Pomnożenie obu wartości przez ten sam dodatni współczynnik pozostawia r bez zmiany. Pomnożenie tylko p₁ przesuwa r. To dokładna własność algebraiczna. Nie dowodzi jeszcze, że w danym urządzeniu p₁ i p₂ powinny pozostawać w ustalonej relacji.

Potrzebujemy więc modelu oczekiwania. Może być wyprowadzony z jawnego prawa, z kontraktu programu albo oszacowany na danych treningowych. Reszta jest różnicą między obserwacją a oczekiwaniem. Próg może odzwierciedlać błąd instrumentu, tolerancję procesu lub empiryczny rozkład reszt. Po przekroczeniu progu wiemy, że obserwacja nie pasuje do modelu w danym zakresie. Nie znamy jeszcze automatycznie przyczyny.

Właśnie dlatego karta relacji musi mieć pole „alternatywne wyjaśnienia”. Odchylenie może oznaczać zmianę sensora, zmianę procesu, niewłaściwą fazę, brak ważnej zmiennej albo wyjście poza zakres uczenia. Przypisanie przyczyny wymaga kolejnych relacji lub niezależnego świadka. Liczba relacji jest mniej istotna niż to, czy wykluczają właściwe alternatywy.

## Co oznacza cykl w grafie

Cykl może być źródłem kontroli spójności. Jeżeli zestaw niezależnie uzyskanych przekształceń prowadzi od A przez B i C z powrotem do A, można sprawdzić, czy wynik powrotu jest zgodny z punktem wyjścia. Różnica może ujawnić niespójny kontrakt lub nieaktualną wersję. Warunek wymaga jednak, aby przekształcenia miały określone dziedziny i składanie miało sens.

Cykl może też być legalną relacją semantyczną: dokument opisuje test, test ocenia kod, a wynik testu aktualizuje dokumentację. Nie oznacza to, że wszystkie te czynności muszą wykonywać się jednocześnie. W modelu wykonania trzeba określić wersje i kierunek zależności. Inaczej cykl opisu zostanie błędnie uznany za harmonogram.

Źródła 0n rozróżniają te rodzaje relacji. FOUNDATION oraz tests/test_candidate.py opisują historię wpływu w grafie wiedzy i osobne ograniczenie dla cyklu zależności wykonania [1][2]. Są to kontrakty prototypu. Z ich odczytu wynika użyteczna zasada projektowa: walidator cyklu musi znać typ krawędzi. Uniwersalna reguła „każdy cykl jest błędem” usuwałaby część potrzebnej semantyki.

## Przypadek potwierdzony: C16C i dodatkowe okno

Publiczne repozytorium do-t-semantic-cyclometer zawiera protokół C16C, implementację potwierdzania oraz raporty wyników przy commicie 98762b6fcec335c9ca3340ed5956e42c76e6fe48 [3–6]. Badanie rozróżnia problem wskazania zaburzonego kanału ciśnienia od decyzji dotyczącej przecieku. Dane zaburzeń wzmocnienia są konstruowane na rzeczywistych przebiegach stanowiska; etykieta przecieku pochodzi ze źródła. Nie są to niezależne awarie wielu instalacji.

Protokół stawia hipotezę o trwałym błędzie wzmocnienia: odchylenie danego kanału powinno zachować kierunek w drugiej fazie pracy. Zamiast zmieniać próg pierwszego okna po zobaczeniu wyników, C16C korzysta z nowych danych z przedziału od 12 do 24 sekund. Drugi odczyt jest warunkowy: następuje dla przypadków, w których pierwsze okno zgłosiło podejrzenie. To przykład instrumentacji czasowej dodającej informację, a nie samego przestawienia tych samych liczb.

Implementacja w cycle16/observer16c.py wyznacza późne cechy i trzy reszty: dwa poziomy kanałów oraz różnicę ich logarytmów. Dla wskazanego źródła sprawdza przekroczenie progu, zgodność kierunku z wcześniejszą estymacją oraz właściwą orientację relacji między kanałami. Jeżeli późniejsze relacje potwierdzają sprzeczność, ale nie pozwalają potwierdzić tego samego źródła, wynik może pozostać nierozstrzygnięty. Decyzja o przecieku zachowuje odrębny kontrakt pierwszego okna [3][4].

Raport E-SEM-03 dla głównego przydziału C16C obejmuje 419 jednostek. W części dotyczącej alarmu ciśnieniowego podaje zero fałszywych alarmów w 140 przypadkach bez dodatkowo nałożonego błędu wskazania i zero przeoczeń w 279 przypadkach ze zmianą wskazania. Stan nominalny oznacza oryginalny zapis bez tej ingerencji, bez niezależnej ekspertyzy metrologicznej czujnika. Wskazanie źródła, z uwzględnieniem przypadków nominalnych, jest poprawne w 416 przypadkach. Trzy pozostają nierozstrzygnięte. Łączna poprawność wszystkich ocenianych elementów wynosi 413/419 [5].

Rachunek 413/419 daje około 98,57%. Jest to arytmetyczny opis tej próby. Nie oznacza bezbłędnej diagnozy przyczyny, a zero zaobserwowanych fałszywych alarmów nie dowodzi zerowego prawdopodobieństwa błędu. Raport podaje także trzy fałszywe wyniki dodatnie dla przecieku spośród 293 przypadków bez przecieku. Zachowanie oddzielnych mianowników pozwala zobaczyć, która odpowiedź wymaga dalszej pracy.

## Co dokładnie zostało potwierdzone

W książce potwierdzamy odczyt publicznych raportów przypiętych do wersji i ich zgodność z przytoczonym zakresem. E-SEM-06 zawiera także historyczny receipt publicznej reprodukcji, z kodem wyjścia zero i pustą listą niezgodnych plików dla wskazanych grup porównania [7]. Nie przedstawiamy tego jako nowego eksperymentu uruchomionego podczas pisania rozdziału.

Wynik C16C jest rozwojowy, dotyczy jednego źródłowego stanowiska i określonego sposobu tworzenia zaburzeń. Dodatkowe okno było nową informacją względem pierwszego. Warianty wcześniejsze i późniejsze mają również różnice przydziałów, dlatego prostego odejmowania ich odsetków nie należy przedstawiać jako czystej estymacji przyczynowego efektu jednej zmiany. Możemy śledzić rozwój metody, zachowując wyniki i ograniczenia każdego etapu.

Ta ostrożność nie odbiera przykładowi wartości. Pokazuje, jak przejść od sprzeczności w jednym widoku do kontrolowanego żądania nowego faktu. Pokazuje też, że końcowa odpowiedź może zachować nierozstrzygniętą przyczynę przy rozpoznanej niespójności. Projektant nie musi wymuszać pełnej diagnozy, aby obserwacja była użyteczna.

## Kontrprzykład: wspólna zmiana ukryta w ilorazie

Jeżeli oba kanały zostaną pomnożone przez ten sam współczynnik, konstrukcyjna relacja log(p₂) − log(p₁) się nie zmieni. Obserwator korzystający wyłącznie z tej relacji może nie zobaczyć zmiany wspólnej. To nie wada rachunku. To jego przewidywalna symetria, która może być pożądana albo niepożądana zależnie od pytania.

Jeżeli pytanie dotyczy wyłącznie względnego rozkalibrowania jednego kanału, odporność na wspólny mnożnik jest zaletą. Jeżeli pytanie dotyczy absolutnej poprawności obu wskazań, ta sama odporność usuwa potrzebną informację. W drugim przypadku trzeba dodać niezależny odniesieniowy pomiar albo ograniczyć odpowiedź do relacji względnej.

Podobna pułapka występuje w oprogramowaniu. Dwie zgodne kopie metadanych mogą pochodzić z tego samego błędnego źródła. Ich zgodność nie jest niezależnym potwierdzeniem. Porównanie kopii wykrywa niektóre rozbieżności transportu, ale nie każdą wadę pochodzenia. Dlatego w grafie dowodowym warto zachować wspólnych przodków; pozorna liczba świadków nie może zastępować niezależności.

## Przeniesienie domenowe jako warunek niezmienności

E-SEM-05 dokumentuje zewnętrzny transfer mechanizmu na 40 konfiguracjach fizycznych w danych Texas. Modele ponownie uczono na jednej topologii Texas i oceniano na drugiej; nie przeniesiono niezmienionego modelu UCI. Dla głównego wariantu raport podaje 9/40 odpowiedzi dokładnych, 6 fałszywych alarmów ciśnieniowych w 16 przypadkach odniesienia oraz niewystarczające wyniki wykrywania i przypisania źródła [8]. To negatywny rezultat transferu, którego nie wolno przykryć wysokim wynikiem z rozwojowego stanowiska.

Przykład pozwala lepiej określić, co nazywamy niezmiennikiem. Relacja skuteczna w jednej rodzinie przebiegów może zależeć od charakterystyki urządzenia, zakresu obciążeń, jednostek albo sposobu synchronizacji. Użycie tej samej formuły w nowym zbiorze nie gwarantuje zachowania jej znaczenia. Trzeba sprawdzić warunki kontraktu, a następnie wykonać kwalifikację w nowej domenie.

Jeżeli wiele prezentacji powstaje z tych samych konfiguracji, liczbę konfiguracji i liczbę prezentacji zapisujemy oddzielnie. Powtórzone warianty pozwalają badać zachowanie reguły, ale nie zwiększają automatycznie liczby niezależnych instalacji. W przeciwnym razie można uzyskać bardzo przekonujący procent na niewielkiej liczbie fizycznych źródeł.

## Warstwa metodyczna cyklometru

W praktycznym projekcie zaczynamy od dwóch lub trzech relacji mających jasne znaczenie. Dla każdej zapisujemy transformacje, które mają zachować wynik, oraz transformacje, które powinny go zmienić. Zestaw ten stanowi podstawę testów metamorficznych: nie potrzebujemy znać odpowiedzi na każdy nowy przypadek, jeżeli wiemy, jaka zmiana odpowiedzi wynika z dozwolonej transformacji.

Następnie oddzielamy wykrycie niespójności od przypisania przyczyny. Pierwsze może wymagać jednej reszty. Drugie może wymagać układu reszt, niezależnego świadka lub późniejszego okna. Wprowadzamy jawne stany: zgodny w zakresie modelu, niespójny, źródło potwierdzone, źródło nierozstrzygnięte i brak danych. Nie zamieniamy braku wartości w zero, ponieważ zero jest konkretną obserwacją.

Przy wyborze następnej obserwacji oceniamy, które hipotezy zostaną rozdzielone i czy wynik zdąży wpłynąć na decyzję. Odczyt bardzo dokładny po terminie może pomóc analizie historycznej, ale nie poprawia wcześniejszego działania. Odczyt tańszy i mniej dokładny może wystarczyć do wąskiego pytania. Cyklometr powinien zachować tę zależność od celu, zamiast maksymalizować liczbę obliczonych relacji.

W modelu programowym można analogicznie badać niezmienność semantyki przy obrocie sceny, zmianie kolejności serializacji albo ponownym dostarczeniu tej samej wiadomości. W 0n te przypadki są rozdzielone w kontraktach tożsamości, topologii i reduktora [1][2][9]. Odczyt źródła potwierdza obecność takich asercji. Wynik wykonania określonego pakietu trzeba jednak wskazać osobno; nazwa repozytorium nie jest wspólnym certyfikatem wszystkich modułów.

## Karta pojedynczej relacji

Przed dodaniem relacji do wspólnego modelu warto wypełnić krótką kartę roboczą. Zawiera ona pytanie, wejściowe obiekty i wersje, regułę obliczenia, warunki dziedziny oraz sens wyniku. Dla logarytmu warunek dodatniości jest częścią kontraktu, a nie technicznym szczegółem do pominięcia. Dla relacji czasu konieczna jest jednostka i porównywalna podstawa.

Kolejna część karty określa oczekiwane zachowanie przy zmianach. Zmiana jednostki powinna być przeliczona zgodnie z kontraktem. Zmiana fazy pracy może wymagać innego modelu oczekiwania. Brak jednego wejścia powinien prowadzić do braku rozstrzygnięcia, jeśli nie istnieje uzasadniona reguła zastępcza. Przepisanie ostatniej wartości jest odrębną hipotezą o stabilności, którą trzeba oznaczyć.

W karcie zapisujemy także źródło progu i datę jego zamrożenia. Próg wybrany na danych treningowych ma inne pochodzenie niż próg poprawiony po obejrzeniu zbioru oceny. Oba mogą być przydatne podczas rozwoju, lecz tylko pełna historia pozwala zaplanować uczciwe następne sprawdzenie. Nowa wersja progu wymaga nowej tożsamości kandydata.

Ostatnia część dotyczy możliwych błędów interpretacji: wspólnej przyczyny wejść, opóźnienia jednego kanału, nieznanej kalibracji oraz transferu poza domenę. Nie jest to lista abstrakcyjnych zagrożeń. Każdy punkt powinien prowadzić do konkretnej kontroli albo jawnego ograniczenia odpowiedzi. Jeśli nie potrafimy wskazać obu, relacja wymaga doprecyzowania, zanim stanie się podstawą automatycznego wniosku.

## Warunek rozstrzygnięcia i ćwiczenie

Diagnoza jest rozstrzygnięta, gdy zbiór obserwacji odróżnia wskazaną przyczynę od alternatyw dopuszczonych w kontrakcie, źródła są wiarygodne, a relacje pozostają w swoim zakresie stosowalności. Jeśli możliwe są dwie różne przyczyny o identycznym układzie reszt, odpowiedź powinna zachować tę niejednoznaczność. Sam wysoki wynik klasyfikatora na wcześniejszych danych nie usuwa pary nierozróżnialnej.

**Zadanie.** Obserwator używa wyłącznie ilorazu dwóch dodatnich wskazań. Ma rozpoznawać zarówno względny błąd jednego czujnika, jak i wspólne przesunięcie skali obu. Zaproponuj kontrprzykład, dodatkową obserwację i sposób raportowania wyniku, gdy nowa obserwacja nie dotrze.

**Rozwiązanie.** Para (p₁,p₂) i para (k·p₁,k·p₂), dla k dodatniego i różnego od jedności, dają identyczny iloraz. Jeśli pytanie wymaga rozpoznania wspólnej skali, obserwator nie potrafi go rozstrzygnąć. Potrzebny jest niezależny punkt odniesienia dla skali absolutnej, z kontrolą własnej kalibracji i wspólnego pochodzenia. Kolejna kopia pierwszego kanału nie zapewnia niezależności.

Gdy punkt odniesienia nie dotrze, poprawna odpowiedź może brzmieć: „relacja względna jest zgodna z modelem; skala absolutna pozostaje nierozstrzygnięta”. To dwie precyzyjne informacje. Dla nowego kanału projektujemy własną parę świadków i termin dostępności. Cały przykład jest konstrukcją algebraiczną. Nie dopisuje pomiaru do C16C ani nie obiecuje, że wskazany sensor wystarczy w każdej instalacji.

## Źródła przypięte do wersji

1. [Semantyka i rodzaje relacji: specs/FOUNDATION.md, 0n@09e12648928c26bdfd46d57862b8f630b7c89d5d](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/specs/FOUNDATION.md).
2. [Kontrakty cykli, tożsamości i dowodów: tests/test_candidate.py, ten sam commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/tests/test_candidate.py).
3. [Protokół dodatkowego okna: cycle16/PROTOKOL_C.md, do-t-semantic-cyclometer@98762b6fcec335c9ca3340ed5956e42c76e6fe48](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/PROTOKOL_C.md).
4. [Implementacja: cycle16/observer16c.py, ten sam commit semantycznego cyklometru](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/observer16c.py).
5. [E-SEM-03: cycle16/results_C/scores.json, ten sam commit](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/scores.json).
6. [E-SEM-04: cycle16/results_C/timing_and_audit.json, ten sam commit](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/timing_and_audit.json).
7. [E-SEM-06: evidence/reprodukcja-publiczna.json, ten sam commit; receipt wskazuje własny historyczny commit źródłowy](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence/reprodukcja-publiczna.json).
8. [E-SEM-05: evidence/texas/scores.json, ten sam commit](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence/texas/scores.json).
9. [Niezależność geometrii i topologii: tests/test_studio_topology.py, przypięty commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/tests/test_studio_topology.py).
