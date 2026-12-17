# Metodologia budowy predykcyjnej obserwowalności

Autor koncepcji i projektów: Sebastian Wieremiejczyk / DonkeyJJLove. Identyfikator metody: predictive-observability. Wersja: 1.0. Data: 14 grudnia 2026 r.

**Status: specyfikacja wykonawcza do implementacji i kwalifikacji.** Przykłady w tym dokumencie są konstrukcjami projektowymi. Publikacja metody nie oznacza wykonania opisanej kampanii, dopuszczenia konkretnej wersji produktu ani potwierdzenia uniwersalnej przewagi modelu. Wynik należy zawsze wiązać z kodem, profilem procesu, kanałem obserwacji i materiałem dowodowym.

## 1. Przedmiot metody

Celem jest skonstruowanie takiego śladu informacyjnego, który pozwala ograniczonemu obserwatorowi rozstrzygać ważne pytania o proces dostatecznie wcześnie i przy dopuszczalnym koszcie. Optymalizujemy całość: miejsce powstania świadectwa, czas jego dostępności, organizację relacji, dobór kolejnych obserwacji, pracę modelu oraz sprawdzenie wyniku.

Jednostką pracy jest rozstrzygnięcie zadaniowe. Może nim być ustalenie pochodzenia wyniku, wskazanie rzeczywiście zależnych artefaktów, odróżnienie zmiany procesu od błędu pomiaru, wybór następnego odczytu albo wyznaczenie zakresu ponownego przeliczenia. Decyzja o dopuszczeniu lub wstrzymaniu działania stanowi tylko jedno z możliwych zastosowań.

Metastruktura jest wersjonowaną reprezentacją faktów, relacji, powtarzalnych schematów, ich wystąpień i nierozstrzygnięć. Każdy element ma określone pochodzenie oraz warunki ważności. Liczba warstw nie jest miarą postępu. Warstwa uzasadnia istnienie wtedy, gdy pomaga uzyskać potrzebne rozróżnienie albo zmniejsza koszt wykorzystania informacji.

Metoda rozdziela dwa rodzaje pracy. Instrumentacja zwiększa zakres dostępnej informacji o świecie. Organizacja znanych danych może zmniejszać koszt wnioskowania, lecz sama nie dostarcza nowego pomiaru nieobserwowanego stanu. Ten podział pozwala wskazać rzeczywiste źródło przewagi i wybrać właściwą poprawkę.

## 2. Rozpoczęcie od jednego procesu

Pierwsze zastosowanie obejmuje jeden proces o określonym początku, skutku i właścicielu. Zespół opisuje jego poprawny wynik, używane zasoby, miejsca przekazania odpowiedzialności, wersje wejść oraz etapy, w których informacja staje się dostępna. Osobno zaznacza operacje odwracalne, punkty publikacji i chwile, po których odpowiedź ma już tylko wartość diagnostyczną.

Dla procesu wsadowego opis zawiera rozdzielanie pracy, scalanie wyników, ponowienia, częściowe ukończenie i wznowienie po przerwie. Dla stanowiska pomiarowego obejmuje badany obiekt, czujniki, częstotliwość pomiarów, opóźnienie kanałów i możliwe przyczyny podobnego sygnału. Dla modelu metaprzestrzeni określa, które zależności są definicją modelu, które estymacją, a które zostały potwierdzone poza modelem.

Nie zakładamy, że zastana telemetria wystarcza do rekonstrukcji każdego przebiegu. Zapisujemy także granice: komponent bez wiarygodnego pomiaru, fragment procesu poza instrumentacją albo brak informacji o wersji wejścia. Taka granica staje się zadaniem projektowym i częścią późniejszego zakresu twierdzeń.

Rezultatem etapu jest profil procesu. Pozwala on wskazać dokładnie, jaki układ obserwujemy, do czego służy odpowiedź i jak poznamy, że rzeczywiście pomogła.

## 3. Kontrakt rozstrzygnięć

Dla każdego procesu wybieramy niewielki zestaw pytań, których odpowiedzi zmieniają dalsze postępowanie. Pytanie „czy wystąpiła anomalia?” trzeba doprecyzować: jaka właściwość, jakiego obiektu, w której wersji i w jakiej chwili ma zostać oceniona. Pytanie o pochodzenie raportu wymaga wskazania, czy chodzi o deklarowany plan, faktycznie odczytane wejścia, wynik agregacji czy opublikowany artefakt.

Każde pytanie otrzymuje kontrakt: dziedzinę zastosowania, potrzebną dokładność, termin odpowiedzi, wymagane dowody, dopuszczalne nierozstrzygnięcie oraz konsekwencję pomyłki. Kontrakt określa również, które zmiany unieważniają wcześniejszą odpowiedź. Przykładowo poprawne ustalenie wersji obiektu traci aktualność po nowym zapisie, nawet gdy struktura procesu pozostała niezmienna.

Odpowiedź obserwatora obejmuje ustalenie, zakres, identyfikatory dowodów, brakujące fakty i warunek dalszej ważności. Jeśli danych nie wystarcza, obserwator wskazuje rozstrzygający pomiar. Samo przyznanie niewiedzy jest poprawne poznawczo, ale nie musi spełniać terminu operacyjnego.

Kontrakty mają dwóch odbiorców. Osoba znająca proces zatwierdza znaczenie pytań, a niezależny moduł oceny sprawdza odpowiedzi w badaniu. Nie uznajemy odpowiedzi modelu za wzorzec prawdy tylko dlatego, że brzmi przekonująco.

## 4. Katalog nierozróżnialności

Dla każdego krytycznego pytania szukamy par przebiegów, które pozostawiają takie samo dostępne wejście obserwatora, lecz wymagają różnych odpowiedzi. Porównanie dotyczy całego ujawnionego wejścia: pól, metadanych, czasów dostępności, historii i uprawnień odczytu. Podobieństwo dwóch wybranych komunikatów nie wystarcza.

Przykładem są dwa wykonania raportu z jednakowymi komunikatami o sukcesie. W jednym wszystkie zadania korzystały z zatwierdzonego snapshotu, a w drugim jedna wznowiona próba wykorzystała starszą wersję. Jeżeli obserwator nie otrzymał żadnego faktu odróżniającego te przebiegi, nie może zawsze poprawnie rozstrzygać różnicy. Model probabilistyczny może zgadywać według wcześniejszych częstości; nie otrzymuje przez to dowodu konkretnego wykonania.

Przy parze zapisujemy najmniejszy znany zestaw faktów, który ją rozdziela. Może to być wersja rzeczywiście odczytanego wejścia wraz z powiązaniem tego odczytu z wynikiem. Czasem potrzebny jest zestaw dwóch obserwacji: pojedyncza informacja o wersji bez wskazania jej wykorzystania nie rozstrzyga pochodzenia raportu.

Katalog prowadzi bezpośrednio do instrumentacji. Każdy proponowany nowy pomiar odpowiada na określoną niejednoznaczność i ma termin przydatności. Pomiar, którego nie potrafimy powiązać z żadnym rozstrzygnięciem, nie otrzymuje automatycznie pierwszeństwa tylko dlatego, że jest łatwy do zebrania.

## 5. Projektowanie świadectw w miejscu powstawania faktu

Świadectwo powstaje tam, gdzie komponent może faktycznie znać opisywany fakt. Load balancer może poświadczyć przyjęcie żądania, wybraną trasę i odebraną odpowiedź. Potwierdzenie użytej wersji danych wymaga obserwacji odczytu lub odpowiedniego interfejsu magazynu. Potwierdzenie publikacji wymaga informacji z miejsca rzeczywistego zatwierdzenia.

Projektujemy więc świadectwa przekazania zadania, przyjęcia próby, użycia konkretnego wejścia, wytworzenia wyniku, przyjęcia go do agregacji i publikacji. Nie każdy proces wymaga wszystkich tych pomiarów. Ich wybór wynika z kontraktów pytań i katalogu nierozróżnialności.

Wspólna otoczka świadectwa obejmuje typ zdarzenia, emitenta, wersję schematu, identyfikator procesu, operacji i próby, obiekt i jego wersję, jawne odwołania do zależności oraz granicę obserwacji. Pola domenowe określają znaczenie faktu. Czas zdarzenia i czas dostępności dla obserwatora są odrębne.

Identyfikator śladu służy korelacji. W3C Trace Context definiuje propagowanie kontekstu i opisuje ograniczenia zaufania wobec danych przekazywanych przez nadawcę [1]. W tej metodzie wyprowadzamy z tego oddzielny wymóg: identyfikacja, uwierzytelnienie emitenta, prawdziwość treści oraz uprawnienie do działania muszą mieć osobne podstawy.

Podpis lub MAC wiąże zapis z kluczem. Nie dowodzi samodzielnie kompletności dziennika ani zgodności deklaracji z rzeczywistym skutkiem. Rozróżniamy fakt zadeklarowany, pomiar komponentu, niezależne potwierdzenie, wniosek deterministyczny i prognozę. Zgodność dwóch widoków zasilanych jednym błędnym źródłem nie stanowi dwóch niezależnych potwierdzeń.

## 6. Czas, kompletność i dostępność dowodu

Obserwator pracuje na prefiksie informacji rzeczywiście dostępnej do określonej chwili. Zdarzenie o wcześniejszym czasie źródłowym, które dotarło później, nie może zostać dopisane do jego wcześniejszej wiedzy. Rozróżniamy chwilę wystąpienia, odbioru, zweryfikowania i użycia faktu.

Timestamp określa położenie zdarzenia w czasie, ale nie zastępuje relacji przyczynowej. Lamport opisuje porządek częściowy wynikający z przebiegu procesów i komunikacji; samo uporządkowanie wartości zegara nie daje odwrotnej implikacji o przyczynowości [2]. W praktyce znaczniki czasu wykorzystujemy do terminów i opóźnień, a zależności zapisujemy osobno.

Brak zdarzenia może oznaczać brak działania, opóźnienie, utratę telemetrii albo brak instrumentacji. Potwierdzenie kompletności wymaga znajomości oczekiwanego zakresu i wiarygodnego zamknięcia tego zakresu. Przy wsadzie może to być manifest partycji oraz poświadczony zbiór wyników przyjętych przez agregator. Licznik „128 zakończonych zadań” nie rozstrzyga, czy były to właściwe 128 zadań.

Ważność odpowiedzi przed wykonaniem wymaga aktualnego powiązania z wersją zasobu i generacją procesu. Jeżeli między analizą a skutkiem stan może się zmienić, potrzebna jest ponowna walidacja w odpowiednim punkcie wykonania. Świadectwo poprawne kilka sekund wcześniej nie daje bezterminowej zgody ani gwarancji aktualności.

## 7. Graf konkretnych wystąpień

Podstawowy graf wiąże konkretne wykonania i konkretne wersje obiektów. Relacja „używa” wskazuje odczytane wejście; „wytwarza” wiąże wynik z wykonaniem; „agreguje” wskazuje rzeczywisty zbiór użytych wyników; „publikuje” wiąże artefakt z zatwierdzonym skutkiem.

Relacje muszą mieć typ i podstawę dowodową. Deklarowany rodzic, potwierdzone przekazanie danych i rzeczywisty wpływ na wynik są różnymi informacjami. Osiągalność w grafie opisuje możliwy zakres zależności wynikający z modelu; stwierdzenie rzeczywistego skutku wymaga odpowiedniej obserwacji lub weryfikacji domenowej.

Jedno pole rodzica nie wystarcza dla agregacji wielu wejść. OpenTelemetry przewiduje Links między spanami, również między śladami, dla operacji wsadowych, asynchronicznych oraz rozdzielania i scalania pracy [3]. Można wykorzystać ten mechanizm transportowy, a typy zależności i warunki ich prawdziwości zdefiniować w profilu procesu.

Powrót procesu do tej samej usługi nie jest automatycznie błędem. Kolejne iteracje otrzymują osobne wystąpienia. W grafie zależności konkretnych zdarzeń wykrywamy natomiast sprzeczności, brakujące referencje i niemożliwe powiązania wersji. Nie usuwamy ich przez dobieranie „najbliższego czasowo” rodzica.

Przy spóźnionym fakcie aktualizujemy wskazany zakres. Jeśli zmiana podważa wcześniejszą odpowiedź, zapisujemy jej unieważnienie i przyczynę. Poprawiona rekonstrukcja nie zmienia historii tego, co obserwator wiedział w momencie decyzji.

## 8. Semantyka procesu i jej granice

Schemat semantyczny opisuje znaczenie przejścia: wymagane wejścia, dopuszczalny zakres, oczekiwany efekt i warunki potwierdzenia. Jego źródłem może być kontrakt aplikacji, kod, specyfikacja zadania, zatwierdzona polityka lub model fizyczny. Źródło i wersja pozostają jawne.

LLM może pomóc zaproponować typy relacji, znaleźć brakujący przypadek albo sformułować pytanie. Kandydat wymaga porównania z rzeczywistym procesem. Zgodność kilku odpowiedzi modeli nie zastępuje weryfikacji przejścia i skutku.

Częstość wzorca nie jest regułą poprawności. Rzadkie legalne ponowienie pozostaje legalne, a często powtarzany błąd nie staje się dopuszczalny. Oddzielamy kontrakt normatywny od statystycznego opisu tego, co zwykle zachodzi.

W modelowaniu metaprzestrzeni relacja może być elementem konstrukcji badawczej. Musi mieć wskazane odwzorowanie na obserwowalne zmienne, zanim stanie się podstawą twierdzenia o działającym systemie. Wynik modelu służy tworzeniu hipotez, par nierozróżnialnych i planów pomiaru; status obserwacji otrzymuje dopiero materiał rzeczywiście zebrany.

## 9. Szkielet, wystąpienie i różnica

Po ustaleniu znaczenia relacji wydzielamy wspólne schematy. Schemat „pobierz snapshot, przetwórz partycje, połącz aktualne wyniki, opublikuj” jest współdzielony. Konkretne wystąpienie zachowuje identyfikator zlecenia, tenant, wersje, zakres partycji, próby wykonania i dowody. Delta opisuje zmianę względem wskazanego, ważnego stanu.

OpenLineage rozdziela definicję zadania Job, wykonanie Run oraz wejściowe i wyjściowe Dataset; rozróżnia również metadane projektowe i obserwacje wykonania [4]. To użyteczny punkt integracji. Sam zapis planu workflow nie poświadcza jednak wejść faktycznie użytych przez określony Run.

Każda abstrakcja otrzymuje kontrakt zachowanych pytań. Agregat może wystarczać do sprawdzenia kompletności partycji, lecz nie odpowiadać na nowe pytanie o treść każdej partycji. Wtedy potrzebne jest rozwinięcie właściwego zakresu, nowy agregat albo jawne ograniczenie odpowiedzi.

Podstawowy test wystarczalności jest konkretny: jeżeli dwa wejścia stają się identyczne po redukcji, a wymagają różnych odpowiedzi na zadeklarowane pytanie, redukcja jest za szeroka. Trzeba zachować dodatkową różnicę lub zawęzić jej zakres zastosowania. Podobieństwo kształtu nie upoważnia do zgubienia wersji, tożsamości, uprawnienia albo granicy czasu.

Dokładna rekonstrukcja wszystkich danych jest jedną z możliwych gwarancji wierności. Nie jest gwarancją taniej decyzji. Dlatego obok odwołań do źródeł utrzymujemy sprawdzalne agregaty potrzebne pytaniom operacyjnym. Koszt ich przygotowania, aktualizacji i kontroli wchodzi do całkowitego rachunku.

## 10. Aktualizacja przyrostowa i pamięć

Pamięć dzielimy na wiedzę o strukturze, bieżące wiązania i statystyki. Schemat procesu może pozostawać użyteczny przez miesiące, lecz aktualna wersja obiektu lub stan uprawnienia ma krótszy czas ważności. Nie wolno przenosić ich znaczenia jednym bezwarunkowym statusem „zapamiętane”.

Każda aktualizacja obejmuje zależności dotknięte nowym faktem. Utrzymujemy indeks od źródła i wersji do korzystających z nich wystąpień, odpowiedzi i świadectw pominięcia. Zmiana wspólnej polityki może unieważnić szeroki zakres; koszt takiej odbudowy jest rzeczywistą własnością metody.

Checkpoint zawiera wersję schematu, pamięć, granicę przetworzenia, konfigurację zaufania i reguły wygaszania. Odtworzenie starego checkpointu wymaga dojścia do bieżącej granicy dziennika. Cofnięcie pamięci nie cofa procesu, który był obserwowany.

Dla każdego mechanizmu przyrostowego istnieje punkt odniesienia: pełne przeliczenie tego samego dostępnego prefiksu. Sprawdzamy zgodność zadeklarowanych odpowiedzi i ich dowodów. Następnie osobno mierzymy czas, pamięć i koszt. Niekorzystna aktualizacja przyrostowa zostaje zastąpiona prostszym rozwiązaniem, nawet jeśli jej konstrukcja jest bardziej rozbudowana.

## 11. Predykcja użyteczności obserwacji

Predykcja dotyczy pytania, czy następny szczegół zmieni potrzebne rozstrzygnięcie lub zakres dalszej pracy. Trafne przewidywanie następnego typu komunikatu jest metryką pomocniczą. Może rosnąć, mimo że obserwator nadal musi odczytywać wszystko i nie podejmuje lepszych decyzji.

Prognozę wraz ze stanem pamięci zapisujemy przed poznaniem odpowiedniego wyniku. Dopiero po ujawnieniu obserwacji wolno ocenić trafność i zaktualizować statystyki. Późniejsze zdarzenia nie mogą zmieniać wcześniejszych prognoz w zapisanym śladzie.

Rozróżniamy ograniczenie kontekstu LLM, uniknięcie ponownego obliczenia, uniknięcie pełnego odczytu oraz ograniczenie emisji szczegółów. Każda oszczędność ma własną granicę pomiaru. Jeśli system odczytał i sprawdził rekord, a następnie nie wysłał go do modelu, uzyskał redukcję kontekstu. Koszt odczytu pozostaje poniesiony.

Pominięcie pełnego odczytu wymaga dostępnego świadectwa, że wymagany fakt pozostaje ważny, albo jawnie przyjętej aproksymacji. Token generacji pomaga tylko wtedy, gdy jego źródło jest wiarygodne, aktualność obejmuje potrzebny zakres, a zmiana stanu jest z nim prawidłowo powiązana. Stara wartość z lokalnego cache nie dowodzi braku zmiany.

Monitor, który odczytuje wszystko, aby pozwolić drugiemu komponentowi nie czytać, może poprawić interfejs i czas modelu. Nie uzasadnia jednak oszczędności odczytów całego układu. Rachunek obejmuje pracę obu komponentów.

## 12. Dobór następnego pomiaru

Obserwator utrzymuje jawne nierozstrzygnięcia i dostępne, typowane odczyty. Dla każdego odczytu zna zakres, podstawę dostępu, przewidywane opóźnienie, koszt oraz pytania, którym może pomóc. Fakty obowiązkowe dla decyzji mają pierwszeństwo przed rankingiem ekonomicznym.

Ranking ocenia spodziewaną poprawę konkretnego rozstrzygnięcia w pozostałym czasie. Samo zmniejszenie liczby hipotez nie wystarcza. Dokładniejsze poznanie mało istotnej właściwości może nie zmienić żadnego działania.

Badamy również małe pakiety pomiarów. Literatura active feature acquisition wskazuje ograniczenie zachłannego wyboru pojedynczej cechy: część informacji staje się użyteczna dopiero łącznie [5]. W naszym przykładzie numer snapshotu i świadectwo wykorzystania go przez właściwą próbę mogą rozstrzygać dopiero jako para.

Zatrzymujemy dalsze pozyskiwanie, gdy dostępne fakty wystarczają dla kontraktu, wyczerpano budżet lub żaden dostępny odczyt nie zmieści się w terminie. W dwóch ostatnich przypadkach zakres niewiedzy pozostaje jawny. Odczyty puste, spóźnione i nieprzydatne są częścią oceny polityki wyboru.

## 13. Interfejs ograniczonego modelu

Model otrzymuje cel bieżącej analizy, zweryfikowany stan istotnego fragmentu procesu, zmiany względem ważnej podstawy, nierozstrzygnięcia oraz katalog możliwych odczytów. Wspólny słownik musi być rzeczywiście dostępny w danej sesji lub wiadomości; nie zakładamy darmowej pamięci między niezależnymi wywołaniami.

Odpowiedź modelu wskazuje obiekty, wersje, relacje i dowody. Proponowany dalszy pomiar ma typ i zakres. Wnioski odróżniają informacje zmierzone od przewidywanych. Do sprawdzenia potrzebna jest audytowalna podstawa zadaniowa, a nie zapis wewnętrznego toku rozumowania modelu.

Deterministyczny weryfikator kontroluje istnienie cytowanych świadectw, zgodność zakresu, aktualność i wymagane relacje. Weryfikacja strukturalna odpowiedzi nie oznacza automatycznie prawdziwości każdej interpretacji w języku naturalnym. Pytania o znaczenie wymagają własnej funkcji oceny lub odpowiedniego przeglądu domenowego.

Gdy indeks lub reguła rozwiązuje pytanie w pełni, wynik może powstać bez wywołania LLM. Model zachowuje rolę tam, gdzie potrzebny jest dobór dalszej obserwacji, zestawienie niejednoznacznych kontekstów albo wyjaśnienie sprawdzonych ustaleń.

## 14. Kontrola pominięć i obserwatora

Pokwitowanie analizy zapisuje wersję metody, profil, prefiks danych, checkpoint, zadane pytania, użyte dowody, pominięty zakres, niewiadome, wynik i koszt. Pokwitowanie pominięcia wskazuje dodatkowo podstawę zbędności oraz zdarzenia, które ją unieważniają.

Ograniczanie obserwacji wprowadza luki wymagające jawnego traktowania niepewności. Badania nad runtime verification niepełnych śladów opisują szacowanie naruszeń przy brakujących zdarzeniach [6]. W tej metodzie prognoza może wspierać wybór pracy, lecz nie otrzymuje statusu zaobserwowanego faktu.

Audyt obejmuje także obszary uznane przez system za spokojne. Wybór części pełnych kontroli następuje niezależnie od pewności predyktora i przed poznaniem wyniku. Inaczej system kontrolowałby przede wszystkim miejsca, w których już zauważył problem, pomijając pewne, lecz błędne odpowiedzi.

Rekurencja jest ograniczona. Bieżące pokwitowania sprawdza mały weryfikator; pełniejsze kontrole obejmują ustaloną próbę i mają budżet. Nie budujemy nieskończonego łańcucha równie kosztownych obserwatorów. Jawny fundament zaufania, niezależny stan referencyjny w badaniu i rozdzielenie źródeł stanowią granicę całego układu.

## 15. Siedem metawarstw i ich produkty

M0 odpowiada za instrumenty: świadectwa powstające w właściwych miejscach procesu. Jej produktem jest rozróżnienie dostępne wcześniej niż przy zastanej telemetrii oraz zmierzony koszt jego pozyskania.

M1 opisuje epistemiczne właściwości informacji: źródło, integralność, zakres potwierdzenia, aktualność i kompletność. Jej produktem jest możliwość odróżnienia faktu od deklaracji, wniosku i prognozy.

M2 przechowuje relacje wykonania i wersji. Jej produktem jest odpowiedź o zależnościach, brakach, sprzecznościach i zakresie wpływu, oparta na określonych świadectwach.

M3 przechowuje schematy, wystąpienia i różnice. Jej produktem jest reprezentacja wystarczająca dla zadeklarowanych pytań, z zachowaniem rozstrzygających wartości.

M4 przewiduje zbędność dalszej pracy. Jej produktem jest wcześniejsza, sprawdzalna decyzja o zakresie obliczenia, kontekstu lub odczytu, z osobną kwalifikacją każdego rodzaju oszczędności.

M5 kieruje rozdzielczością obserwacji. Jej produktem jest wybór pomiaru albo zestawu pomiarów, który pomaga rozstrzygnąć właściwe pytanie w dostępnym budżecie i czasie.

M6 obserwuje jakość i koszt wcześniejszych warstw. Jej produktem jest uzasadniona decyzja o utrzymaniu, poprawie albo wycofaniu określonej konstrukcji. Nie zmienia samodzielnie znaczenia polityki ani progu zaliczenia.

Te warstwy są funkcjami metody. Nie narzucają liczby procesów, baz danych, kontenerów ani implementacyjnej numeracji istniejących projektów. Można je realizować prostym programem, jeżeli zachowuje odpowiednie kontrakty i przechodzi kwalifikację.

## 16. Przykład projektowy: raport ze 128 partycji

Własny proces przygotowuje raport z zatwierdzonego snapshotu 18. Planista tworzy 128 partycji, wykonawcy mogą ponawiać zadania, a agregator publikuje jeden wynik. Obserwator ma ustalić pochodzenie raportu, kompletność zakresu oraz zbiór wyników wymagających ponownego obliczenia po wykryciu niezgodnego wejścia.

Dwa kontrolowane przebiegi pozostawiają identyczne dotychczasowe komunikaty sukcesu. W jednym partycja 43 korzysta ze snapshotu 18, a w drugim jej wznowiona próba korzysta ze snapshotu 17. To projekt pary nierozróżnialnej, a nie relacja z wykonanego eksperymentu.

Dodajemy manifest zlecenia, świadectwo rzeczywistego odczytu wejścia, wiązanie wyniku z próbą oraz manifest wyników rzeczywiście przyjętych do agregacji. Punkt publikacji poświadcza tożsamość końcowego artefaktu. Każde świadectwo ma czas dostępności i opis źródła.

Metastruktura przechowuje wspólny schemat i oddzielne wiązania 128 partycji. Agregaty kontrolne odpowiadają na pytania o pokrycie oczekiwanego zakresu, użyte snapshoty i aktualne generacje. Gdy pojawia się różnica partycji 43, obserwator rozwija właściwą gałąź i sprawdza, czy wynik tej próby rzeczywiście zasilił agregat.

Poprawna odpowiedź może wskazać zakres ponownego przeliczenia i uzasadnić, które pozostałe wyniki nadal są ważne. Jeśli nie ma dowodu wykorzystania spornego wyniku, obserwator rozdziela potencjalny zakres zależności od potwierdzonego wpływu i wybiera pomiar, który je rozróżnia.

Korzyść musi obejmować cały proces. Mniejszy prompt jest jednym składnikiem. Liczymy koszt nowych świadectw, ich transportu, aktualizacji indeksów, analizy, audytu i ewentualnego ponownego przeliczenia. Za przewagę uznajemy dopiero poprawę określonego wyniku operacyjnego albo kosztu przy zachowanej jakości.

## 17. Rozwój struktury i reguła awansu

Każdy kandydat opisuje jedną istotną zmianę: nowy pomiar, inną klasę wzorców, agregat, indeks, politykę pamięci lub wybór odczytów. Przed próbą wskazuje oczekiwaną korzyść, zachowany kontrakt i warunek porażki.

Wersja przechodzi ocenę na nieujawnionych wcześniej procesach, po zamrożeniu kodu, modelu, budżetów i progów. Porównujemy ją z dotychczasową konstrukcją oraz z mocną prostą bazą: dobrym indeksem, pełnym tracingiem, deduplikacją lub regułą deterministyczną, stosownie do zadania.

Awans wymaga poprawy operacyjnej przy zachowanych ograniczeniach albo oszczędności przy wykazanej niegorszości jakości. Margines pogorszenia obowiązuje również względem wspólnej wersji początkowej. Kolejne dopuszczenia nie mogą ukrywać narastającej utraty jakości.

Nowość, dryf albo zmiana logiki procesu może zwiększać zakres obserwacji. To prawidłowe zachowanie, jeśli zapobiega używaniu nieważnej abstrakcji. Progresja jest twierdzeniem o porównywalnych, niezależnie ocenionych próbach, a nie wymaganiem monotonicznego spadku kosztu po każdym zdarzeniu.

## 18. Wprowadzenie do środowiska i granica twierdzenia

Pierwsze wdrożenie działa obserwacyjnie dla jednego procesu. Zachowuje pełną podstawę oceny i zbiera koszt wszystkich warstw. Następnie kwalifikuje ograniczenie kontekstu i powtórnych obliczeń. Pomijanie odczytów lub emisji szczegółów wymaga osobnego świadectwa i osobnej kampanii.

Operator otrzymuje wyjaśnione ustalenia, nierozstrzygnięcia i zakres ważności. Reakcje wykonawcze wynikają z istniejących uprawnień oraz kontraktu procesu. Metodyka badawcza ani wynik LLM nie tworzą uprawnienia do działania.

Ostateczne twierdzenie podaje klasę procesów, pytania, modele, kanały danych, horyzont pamięci, koszty, terminy i niepewność. Porównanie słabszego analizatora z mocniejszym wymaga kalibracji zadaniowej i rzeczywistych budżetów. Skuteczne śledzenie procesu sterowanego innym modelem jest odrębnym wynikiem od przewagi nad mocniejszym analizatorem.

Praktycznym wynikiem pracy jest wersjonowany profil obserwacji, katalog nierozróżnialności, instrumentacja brakujących faktów, kontrakty metastruktury, polityka wyboru odczytów, pokwitowania oraz kwalifikacja całego układu. Szczegóły wypełnienia znajdują się w warsztacie, a zasady rozstrzygnięcia przewagi w protokole kwalifikacji.

## Bibliografia i dokumenty powiązane

[1] W3C. [Trace Context](https://www.w3.org/TR/trace-context/). Rekomendacja, 2021. Podstawa interoperacyjnej korelacji i opisu granic zaufania do kontekstu.

[2] Leslie Lamport. [Time, Clocks, and the Ordering of Events in a Distributed System](https://lamport.azurewebsites.net/pubs/time-clocks.pdf). Communications of the ACM 21(7), 1978, 558–565. Porządek częściowy zdarzeń i ograniczenia wnioskowania z zegarów.

[3] OpenTelemetry. [Overview: Links between spans](https://opentelemetry.io/docs/specs/otel/overview/#links-between-spans). Oficjalna specyfikacja śladów i powiązań dla przetwarzania wsadowego i asynchronicznego.

[4] OpenLineage. [Object Model](https://openlineage.io/docs/spec/object-model/). Rozdzielenie Job, Run, Dataset oraz metadanych projektu i obserwacji wykonania.

[5] Michael Valancius, Maxwell Lennon, Junier Oliva. [Acquisition Conditioned Oracle for Nongreedy Active Feature Acquisition](https://proceedings.mlr.press/v235/valancius24a.html). ICML 2024, PMLR 235, 48957–48975. Aktywne pozyskiwanie cech, koszt oraz łączna wartość informacji.

[6] Ezio Bartocci, Radu Grosu. [Monitoring with uncertainty](https://arxiv.org/abs/1308.5329). EPTCS 124, 2013, 1–4. Weryfikacja niepełnych śladów i niepewność wywołana lukami obserwacji.

Źródła techniczne sprawdzono 14 grudnia 2026 r. Wspierają wskazane elementy projektu; nie są dowodem skuteczności całej proponowanej metody.

[Warsztat i szablony](WARSZTAT.md) · [Kwalifikacja](KWALIFIKACJA.md) · [Mapa zastosowań i wersjonowanie](README.md).


## Semantyka pracy czytelna dla człowieka

Metastruktura obserwacji powinna być emitowana w trakcie działania algorytmu i wiązać stan, niezmiennik, odczytane dowody, luki, nierozstrzygnięte hipotezy, uzasadnienie następnej obserwacji, niepewność oraz potwierdzony skutek. To hipoteza projektowa do zweryfikowania z operatorem; R20 nie mierzył zrozumiałości ani obciążenia poznawczego. Przewidywane pominięcie nie jest dowodem nieobecności sygnału: warunki ważności muszą być jawne, a zmiana warunków ma unieważniać certyfikat.

Trzy lustra mogą roboczo zestawiać model i niezmienniki, faktyczne obserwacje z pozostałymi hipotezami oraz skutek z jego potwierdzeniem i sprzężeniem zwrotnym. Ich granice wymagają badań. Oceny raportuj w trzech osiach: koszt i opóźnienie obliczeń; poprawność, pokrycie i kalibracja; oraz zrozumienie, rozpoznanie niepewności i możliwość działania przez człowieka. Osi trzeciej nie zalicza się na podstawie benchmarku CPU.

Dla aktualnego wyniku i jego ograniczeń zobacz [R20](./R20-wyniki-i-koncepcja-kontroli-czlowieka.md).
