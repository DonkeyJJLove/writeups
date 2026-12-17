# Metamarkerowanie obserwacyjne — architektura obserwowalności stanów ukrytych

**Autor koncepcji i projektów: Sebastian Wieremiejczyk / DonkeyJJLove**  
**Metoda:** predictive-observability 1.0 · **Data:** 15 grudnia 2026 r.

> Rozwinięcie ilustrowane wspólnej metodyki. Status: koncepcja architektoniczna i przykłady projektowe. Nie jest to raport z zakończonych testów produkcyjnych MOON ani dowód uniwersalnej przewagi słabszego modelu.

## 1. Zmiana przedmiotu obserwacji

Nie konstruujemy systemu, którego nadrzędnym celem jest analizowanie coraz większej liczby zdarzeń. Konstruujemy system, którego celem jest uzyskanie coraz większej wiedzy o rzeczywistym stanie chronionego środowiska przy możliwie najmniejszym koszcie poznawczym i obliczeniowym. Nie chodzi wyłącznie o przyspieszenie przetwarzania logów, lecz o zmianę samej architektury percepcji.

Logi są częściowymi projekcjami rzeczywistego stanu systemu. Pojedynczy rekord najczęściej nie rozstrzyga, czy łańcuch uprawnień jest aktualny, czy rzeczywiście wykorzystano deklarowane wejście, czy raport powstał z właściwego zbioru danych, ani jakie znaczenie ma kompozycja wielu dopuszczalnych operacji. Stan ukryty odtwarzamy z jego obserwowalnych manifestacji. Problem ten ma związek z częściową obserwowalnością procesów oraz aktywnym wyborem obserwacji [1].

**Metamarker obserwacyjny jest wersjonowaną reprezentacją właściwości obiektu, relacji, procesu lub zbioru obserwacji, której kontrakt określa, jakie pytania można rozstrzygać bez każdorazowego rozwijania wszystkich danych źródłowych.** Metamarker może reprezentować stan systemu, ale również stan naszej wiedzy o nim: podstawę rozstrzygnięcia, brakujące fakty, zakres ważności i przewidywaną wartość następnej obserwacji.

![Od telemetrii do stanu ukrytego: obiekty, relacje, niezmienniki, hipoteza i sprzężenie zwrotne](metamarkery/01-stan-ukryty.svg)

*Rysunek 1. Koncepcyjny przebieg rekonstrukcji stanu ukrytego. Strzałka zwrotna oznacza skierowanie dodatkowej obserwacji do obszaru, w którym brakuje rozstrzygających faktów.*

Nie każdy stan ukryty jest identyfikowalny. Dwa różne przebiegi mogą pozostawić identyczny ślad dostępny obserwatorowi, a wymagać odmiennych decyzji. Żaden sposób przestawienia, indeksowania ani kompresji takiego śladu nie gwarantuje ich rozróżnienia. W tym przypadku potrzebujemy nowego pomiaru, a nie silniejszej retoryki modelu. Instrumentacja zwiększa dostępną informację; metamarkery organizują informację i ograniczają koszt korzystania z niej. Te dwa źródła przewagi należy mierzyć osobno.

## 2. Wielopoziomowa konstrukcja

Przedmiot obserwacji rozszerzamy stopniowo: od faktu materialnego przez jego wiarygodność, relacje i struktury aż po prognozę użyteczności dalszej pracy, dobór kolejnych pomiarów oraz obserwację samego obserwatora. Nazewnictwo M0–M6 poniżej jest zgodne z kontraktem predictive-observability 1.0; nie jest numeracją komponentów żadnej konkretnej aplikacji.

![Siedem metawarstw M0–M6 ze sprzężeniem zwrotnym](metamarkery/02-metawarstwy.svg)

*Rysunek 2. Siedem funkcjonalnych metawarstw. Informacja i dowody przechodzą w górę, a decyzje o rozdzielczości obserwacji wracają w dół.*

### M0 — instrumentacja i obserwacja materialna

Najniższą warstwę stanowią rzeczywiste świadectwa: uruchomienia i zakończenia operacji, zmiany konfiguracji i uprawnień, dostęp do obiektów, telemetria sieciowa oraz stan mechanizmów bezpieczeństwa. W środowisku Windows jednym z dostępnych mechanizmów jest Event Tracing for Windows (ETW), umożliwiający odbiór zdarzeń od dostawców telemetrii i dynamiczne sterowanie sesjami śledzenia [2]. Windows Event Log i ETW nie poświadczają automatycznie każdego interesującego faktu; zakres obserwacji zależy od instrumentacji, konfiguracji i kompletności śladu.

Dobór źródeł zaczynamy od pytania, którego odpowiedź zmienia działanie obrony, oraz od konstrukcji pary nierozróżnialnych przebiegów. Poszukujemy miejsca, w którym można uzyskać rozstrzygający fakt o obiekcie, jego wersji lub skutku operacji. Brak rekordu nie może zostać utożsamiony z brakiem aktywności, jeżeli utrata zdarzeń nie jest wykluczona.

### M1 — wiarygodność i semantyka faktów

Surowe zdarzenie otrzymuje kontekst: źródło, tożsamość obiektu i wystąpienia, wersję, czas wystąpienia i czas udostępnienia obserwatorowi. Ustalamy, czy informacja jest deklaracją, rzeczywistym pomiarem, wnioskiem deterministycznym czy prognozą. Każdy marker posiada odwołania do świadectw źródłowych oraz warunki ich aktualności.

Model nie musi za każdym razem analizować kilkuset rekordów dotyczących tego samego obiektu. Może korzystać z aktualnego markera, zawierającego właściwości potrzebne konkretnemu pytaniu, a materiał źródłowy rozwijać w razie wątpliwości. Tożsamość procesu, autentyczność źródła, wiarygodność treści i aktualność uprawnienia pozostają odrębnymi własnościami.

### M2 — metamarkery relacyjne

Przedmiotem obserwacji stają się relacje między obiektami. Nie wystarczy wiedzieć, że proces uzyskał dostęp do pliku. Istotna jest zgodność relacji pomiędzy procesem, plikiem, tożsamością użytkownika, wersją polityki, stanem uprawnień i realizowaną funkcją.

Metamarkery relacyjne reprezentują typowane związki wykonania, pochodzenia danych, zależności wersji, ciągłości autoryzacji lub rzeczywistego użycia wyniku. Nie indeksujemy wyłącznie obiektów, lecz także podstawy ich powiązań i odpowiedzi, które od tych podstaw zależą. Identyfikator śladu koreluje obserwacje, ale sam nie dowodzi zależności przyczynowej [3].

Takie podejście umożliwia kontrolowanie anomalii kompozycji: nawet gdy każdy element z osobna wygląda prawidłowo, jego relacje z pozostałymi elementami mogą nie spełniać kontraktu procesu.

### M3 — metamarkery strukturalne

Wydzielamy wspólne schematy, konkretne wystąpienia i różnice względem ważnej podstawy. Schemat opisuje oczekiwany przebieg, wystąpienie wiąże go z rzeczywistymi obiektami i wersjami, a delta identyfikuje zmianę. Niezmiennik jest określoną właściwością, która powinna pozostawać zachowana pomimo dopuszczalnych transformacji.

Przykładem jest wymaganie, aby każdy efekt wymagający autoryzacji był związany z aktualnym, możliwym do zweryfikowania łańcuchem uprawnień. Obserwacja nie musi obejmować wszystkich historycznych zdarzeń naraz, jeśli istnieje aktualna, odpowiednio poświadczona reprezentacja niezbędnych zależności.

Każdy agregat wymaga kontraktu wystarczalności: jeżeli dwa wejścia stają się nierozróżnialne po agregacji, a wymagana odpowiedź jest różna, redukcja jest niepoprawna. Nie wolno zgubić rozstrzygającej różnicy tylko dlatego, że oba przebiegi mają podobną strukturę.

### M4 — metamarkery predykcyjnej zbędności

System przewiduje, czy następna obserwacja, rozwinięcie relacji lub ponowne przeliczenie może zmienić wymagane rozstrzygnięcie. Nie chodzi o przewidywanie samego następnego komunikatu, lecz o przewidywanie jego wartości dla konkretnego pytania.

Prognoza wraz z wersją stanu musi powstać przed ujawnieniem kontrolowanego wyniku. Jeżeli predyktor otrzyma późniejsze zdarzenie, wcześniejsza prognoza nie może zostać retrospektywnie poprawiona. Możemy ograniczyć kontekst modelu, ponowne obliczenia lub odczyty, lecz każdy z tych rodzajów oszczędności wymaga własnego pomiaru.

### M5 — metamarkery epistemiczne i adaptacyjna obserwacja

System wybiera następny pomiar według znaczenia dla rozstrzygnięcia w dostępnym czasie i budżecie. Pyta, czego jeszcze nie wie, czy dodatkowy fakt może zmienić decyzję i czy potrzebny jest pakiet kilku obserwacji uzyskiwanych łącznie. Wymogi obowiązkowe oraz nieodwracalne konsekwencje pomyłki mają pierwszeństwo przed oszczędnością.

Powstaje architektura o zmiennej rozdzielczości poznawczej. Obserwator kieruje zasoby do obszarów niepewności, a w obszarach o wystarczających i aktualnych podstawach stosuje ograniczoną analizę oraz niezależny audyt kontrolny. Wartość metamarkera zależy od zdolności rozstrzygania oraz kosztu uzyskania i utrzymania informacji, a nie od długości jego opisu.

### M6 — rekurencyjna obserwacja obserwatora

Najwyższa warstwa ocenia jakość samego mechanizmu obserwacji. Sprawdza, czy kontrakty reprezentacji nadal zachowują potrzebne rozróżnienia, czy nierozstrzygnięcia są poprawnie identyfikowane, czy nie nastąpił dryf oraz czy pomijanie informacji nie wytworzyło systematycznej ślepoty.

M6 może zaproponować poprawienie, rewalidację lub wycofanie metamarkera. Nie może samodzielnie zmieniać polityki bezpieczeństwa, podstawy prawdy ani zamrożonych progów eksperymentu w celu zaliczenia testu. Rekurencję ograniczamy budżetem i niezależnym punktem odniesienia; nieskończony łańcuch równie kosztownych obserwatorów nie tworzy przewagi.

## 3. Cyklometr: obserwacja zgodności odwzorowań

Cyklometr jest instrumentem porównywania różnych reprezentacji tego samego procesu. W klasycznym podejściu próbujemy bezpośrednio zrozumieć obiekt. W podejściu cyklometrycznym dodatkowo obserwujemy spójność jego odwzorowań przy użyciu różnych soczewek poznawczych.

![Trzy soczewki cyklometru: materialna, logiczna i semantyczna](metamarkery/03-cyklometr.svg)

*Rysunek 3. Trzy soczewki jako proponowany profil obserwacji bezpieczeństwa. Zgodność jest informacją o odwzorowaniach, nie gwarancją prawdziwości całego ukrytego stanu.*

Soczewka materialna bada, co rzeczywiście zaszło. Soczewka logiczna bada zgodność powiązań, dozwolonych przejść i autoryzacji z kontraktem. Soczewka semantyczna bada funkcjonalne znaczenie obserwowanych działań i efektów.

Rozbieżność wskazuje przestrzeń nierozstrzygniętą, ale sama nie przesądza o przyczynie. Zgodność może uzasadniać ograniczenie dalszego badania, jeśli kontrakt to dopuszcza i jeśli źródła nie powielają wspólnego błędu. Trzy projekcje tego samego niewiarygodnego czujnika nie stanowią trzech niezależnych świadectw.

W tym sensie cyklometr nie jest zwykłym klasyfikatorem anomalii. Jest jednym z instrumentów sterowania procesem poznawczym: pozwala formułować pytanie, które powiązanie wymaga następnego rozstrzygającego sprawdzenia.

## 4. Przykład projektowy: obserwacja dokumentów na MOON

Wyobraźmy sobie host Windows, na którym aplikacja przetwarza duży zbiór dokumentów. W systemie powstają tysiące poprawnych zdarzeń, dotyczących różnych operacji i plików. Model korzystający z relacyjnej reprezentacji otrzymuje stan zależności pomiędzy dokumentami, procesami, aktualnymi członkostwami w grupach, wersją polityki i obserwowanymi efektami.

Przy zmianie jednego członkostwa w grupie indeks zależności wskazuje obszar, w którym dotychczasowe rozstrzygnięcia utraciły ważność. Pozostałe decyzje można zachować, jeśli aktualna podstawa i kontrakt wystarczalności są potwierdzone. Na wyższej warstwie kontrolujemy, czy zmiana ma charakter odosobniony, czy stanowi część szerszej transformacji systemu uprawnień.

Jeśli brakuje wiarygodnego stanu zależności, obserwator nie może automatycznie zatwierdzić operacji na podstawie poprzedniego wyniku. Potrzebuje dodatkowego pomiaru lub bezpiecznego rozstrzygnięcia przewidzianego przez politykę. To demonstracja zasady konstrukcyjnej, nie deklaracja wykonanego doświadczenia na MOON.

## 5. Predykcyjna certyfikacja zbędności obserwacji

Cache odpowiada na pytanie, czy mamy już wynik określonego obliczenia. Metamarker epistemiczny odpowiada na pytanie, czy wykonanie obliczenia jest potrzebne do podjęcia poprawnej decyzji. W pewnych przypadkach obliczenie dotyczy informacji, której wcześniej jeszcze nie analizowaliśmy; możemy ograniczyć jego wykonanie tylko na podstawie sprawdzalnego kontraktu zachowanych pytań albo kwalifikowanej prognozy.

Kryterium projektowe DO-T przyjmuje dopuszczalny udział decyzji zmienionych wskutek pominięcia:

$$P(D_{pełna} \neq D_{selektywna}) \leq 0{,}01$$

Jest to hipoteza do kwalifikacji w określonym profilu i rozkładzie danych. Nie jest uniwersalną gwarancją i nie mierzy samodzielnie poprawności decyzji względem niezależnej prawdy. Dwie zgodne decyzje mogą być jednocześnie błędne. Wymagamy także osobnej kontroli błędów detekcji, w tym przypadków niebezpiecznych pominięć, z odpowiednimi granicami niepewności.

Certyfikat pominięcia określa pytanie i dziedzinę obowiązywania, użyte świadectwa, wersję modelu i polityki, pominięty zakres, podstawę zbędności, termin lub warunki wygaśnięcia oraz wynik niezależnych kontroli. Świadectwo traci ważność, gdy zmienia się zależność stanowiąca jego podstawę, następuje utrata telemetrii albo występuje nieobsługiwany stan.

![Porównanie obserwacji równomiernej z adaptacyjną koncentracją obserwacji](metamarkery/04-adaptacja.svg)

*Rysunek 4. Ilustracja koncepcyjna zmiennej rozdzielczości: większa intensywność w przestrzeni nierozstrzygniętej. Kolory nie oznaczają zmierzonego rozkładu zagrożeń.*

W koncepcji DO-T współczynnik Ψ odnosi się do koncentracji nierozstrzygnięć, a Λ do synchronizacji poznawczej pomiędzy obserwatorami. Aby można było wykorzystać je jako metryki, trzeba dla danego profilu zdefiniować sposób pomiaru, jednostkę, zakres i warunki walidacji. Nie należy interpretować ilustracji jako pomiaru tych współczynników.

## 6. Przewaga informacyjna i koszt obserwatora

Silniejszy model może mieć większą zdolność kombinatoryczną, większe okno kontekstu lub lepszą trafność wnioskowania. Nie oznacza to automatycznie przewagi informacyjnej. Słabszy model wyposażony w lepsze świadectwa, relacje i mechanizm wyboru dalszego pomiaru może otrzymać lepsze warunki do rozstrzygania danego pytania.

![Hipotetyczny wykres redukcji kosztownych analiz dla miliona zdarzeń](metamarkery/05-redukcja.svg)

*Rysunek 5. Rachunek ilustracyjny: przy jednym milionie zdarzeń i założeniu jednej kosztownej analizy na zdarzenie redukcja 98% pozostawia 20 000 analiz. To nie wynik benchmarku i nie deklaracja 50-krotnego przyspieszenia całego systemu.*

Prawidłowy rachunek obejmuje całkowity koszt instrumentacji, transportu, odczytów, aktualizacji metastruktury, analizy modelu, kontroli, przechowywania i rewalidacji. Odczytanie rekordu i niewysyłanie go do LLM ogranicza kontekst, ale nie oszczędza już wykonanego odczytu. Jeżeli koszt przeniesiono z modelu do indeksu, należy wykazać różnicę całkowitych kosztów, a nie tylko różnicę kosztów modelu.

Przewaga słabszego obserwatora ma charakter zadaniowy i warunkowy. Musi przejawiać się lepszą jakością rozstrzygnięć, wcześniejszą reakcją lub mniejszym całkowitym kosztem przy utrzymaniu wymaganej jakości, a nie wyłącznie zmniejszeniem liczby analiz.

## 7. Kontrola ślepoty obserwacyjnej

Błędna certyfikacja zbędności informacji może uczynić obronę niewrażliwą na naruszenia. Z tego powodu badamy także obszary uznane za spokojne. Niezależny audyt dobiera część pełnych obserwacji z wyprzedzeniem, bez uzależniania ich od pewności predyktora.

![Rekurencyjna pętla świadectwa, metamarkera, decyzji, audytu i rewalidacji](metamarkery/06-petla-rewalidacji.svg)

*Rysunek 6. Kontrola predykcji i powrót do pogłębionej obserwacji. Audyt ma własny budżet oraz niezależną podstawę oceny.*

Wyróżniamy co najmniej trzy stany poznawcze: potwierdzoną zgodność, potwierdzoną niezgodność oraz nierozstrzygnięcie. Brak wykrytego naruszenia nie stanowi dowodu, że system jest bezpieczny.

Decyzja poznawcza nie jest również uprawnieniem wykonawczym. Model może sformułować hipotezę i zaproponować działanie, ale mitygacja wymaga niezależnej autoryzacji, aktualnego związania z obiektem i polityką oraz potwierdzenia rzeczywistego efektu. W badaniu na środowisku produkcyjnym etap obserwacji i etap egzekwowania decyzji muszą być rozdzielone.

## 8. Jak kwalifikować strukturę

Przewagę mierzymy najpierw przez porównanie tego samego obserwatora z metamarkerami i bez nich przy identycznej telemetrii, a następnie przez porównanie słabszego modelu wyposażonego w metastrukturę z silniejszym modelem. Osobne ramiona porównawcze izolują wartość dodatkowej instrumentacji, reprezentacji relacji, predykcji i adaptacji. Mocny punkt odniesienia bez LLM pozwala sprawdzić, czy problem nie ma prostszego rozwiązania.

Badamy pełną zgodność decyzji, trafność względem niezależnej prawdy, rozkład kosztów i opóźnień, pokrycie, dryf oraz zdolność powrotu do pełniejszej obserwacji. Zestaw testowy nie może jednocześnie służyć do dopasowywania progów. Wyniki należy raportować z licznością próby, niepewnością, rozdzieleniem klas i materiałem dowodowym.

W zastosowaniu DO-T punkty odniesienia dla kwalifikacji obejmują FPR ≤ 3%, FNR ≤ 10%, czułość ≥ 90%, BER ≤ 10%, pokrycie 100%, p99 ≤ 5 ms (dla zdefiniowanego etapu), ograniczenie opóźnienia do zadeklarowanego budżetu 0–300 s oraz prawdopodobieństwo zmiany decyzji wskutek pominięcia ≤ 1%. Kryteria te są wymaganiami projektowymi; nie stanowią aktualnego raportu osiągniętej jakości. Znaczenie metryk, dokładny zakres zegarów oraz pozostałe warunki dopuszczenia określa domenowy protokół badania.

Abstrakcję należy wycofać, jeżeli krytyczne pary przebiegów stają się nierozróżnialne, niezależny audyt wykazuje pogorszenie decyzji albo łączny koszt okazuje się większy niż dla prostszego wariantu. Nie liczba abstrakcji, lecz zachowane rozstrzygnięcia i koszt całego układu są miarą postępu.

## 9. Od doskonalenia obserwacji do obserwacji doskonalenia

W rekurencji pierwszego rzędu obserwujemy system. W rekurencji drugiego rzędu obserwujemy sposób, w jaki system obronny poznaje chronione środowisko. W rekurencji trzeciego rzędu doskonalimy mechanizm odpowiedzialny za doskonalenie tego poznania. Jest to sposób organizacji pracy badawczej, nie dowód, że dowolna głębokość rekurencji poprawia wynik.

W tradycyjnym modelu doskonalimy zdolność obserwatora do analizowania zastanej rzeczywistości. W modelu metamarkerowym doskonalimy również strukturę informacyjną rzeczywistości dostępnej obserwatorowi. Tworzymy instrumenty poznawcze, dodatkowe reprezentacje relacji, warstwy abstrakcji i mechanizmy oceny przydatności kolejnych obserwacji.

**Nie budujemy wyłącznie inteligentniejszego obserwatora. Budujemy dla niego lepsze warunki poznania rzeczywistości.** Ich przewagę należy następnie wykazać, a nie postulować jako automatyczną własność architektury.

## Bibliografia i kontekst badawczy

[1] L. P. Kaelbling, M. L. Littman, A. R. Cassandra, *Planning and Acting in Partially Observable Stochastic Domains*, Artificial Intelligence 101 (1998), 99–134. [PDF](https://www.cassandra.org/arc/papers/aij98.pdf).

[2] Microsoft, *About Event Tracing*, dokumentacja Windows ETW. [Microsoft Learn](https://learn.microsoft.com/en-us/windows/win32/ETW/about-event-tracing).

[3] L. Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System*, Communications of the ACM 21 (1978), 558–565. [DOI](https://doi.org/10.1145/359545.359563).

Wspólny kontrakt: [METODOLOGIA.md](METODOLOGIA.md). Proces kwalifikacji i porównania: [KWALIFIKACJA.md](KWALIFIKACJA.md). Potwierdzone wyniki oraz ich zakres: [przewodnik po dowodach](evidence/README.md) i [książka](ksiazka/README.md).

Powiązane projekty: [AI Observability Cyclometer](https://github.com/DonkeyJJLove/ai-observability-cyclometer), [DO-T Log Observatory](https://github.com/DonkeyJJLove/do-t-log-observatory), [DO-T Semantic Cyclometer](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer), [0n](https://github.com/DonkeyJJLove/0n).

Wszystkie sześć rysunków to autorskie ilustracje koncepcyjne przygotowane do tej publikacji, nie zrzuty z testów ani wykresy rzeczywistych pomiarów.


## Sygnał pracy algorytmu jako interfejs kontroli

W systemie, który działa nieprzerwanie i zmienia się wraz z warunkami, log ma być czytelnym śladem decyzji: jaki stan i niezmiennik badano, które dowody uzyskano, co pozostało nieznane, dlaczego wybrano następną obserwację, co mogłoby unieważnić wniosek i jaki skutek zweryfikowano. OpenTelemetry pozostaje ważnym źródłem instrumentacji i nie jest tu celem wyścigu przepustowości. Dodatkowa warstwa semantyczna ma poprawiać możliwość zrozumienia i korekty przez człowieka.

Jako hipotezę należy mierzyć osobno efektywność zasobową, poprawność epistemiczną oraz zdolność operatora do rozumienia niepewności i kontroli działania. Żadna z tych osi nie zastępuje pozostałych. Trzy lustra cyklometru — model, obserwowane relacje i potwierdzony skutek — są roboczym mapowaniem wymagającym walidacji. [Wyniki R20 i granice dowodu](./R20-wyniki-i-koncepcja-kontroli-czlowieka.md).
