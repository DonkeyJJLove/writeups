# 19. Eksploatacja, ograniczona reakcja i rewalidacja

## Co właściwie przekazujemy do eksploatacji

Wynikiem badań powinien być obserwator o określonym zakresie, a także sposób rozpoznania chwili, w której ten zakres przestaje obowiązywać. Sam model, skrócony prompt lub biblioteka grafowa nie stanowią jeszcze kompletnego rozwiązania. Potrzebne są źródła pomiarów, zasady wersjonowania, kontrakt decyzji, droga wykonania, audyt oraz procedura powrotu do bardziej szczegółowej obserwacji.

Ten rozdział przedstawia metodę przygotowania eksploatacji. Nie opisuje wdrożenia wykonanego w ramach książki. Publiczne wyniki służą jako sprawdzone przesłanki projektowe, a proponowane stany pracy i kryteria awansu pozostają projektem do zastosowania w konkretnej domenie. Taki rozdział jest potrzebny właśnie dlatego, że poprawność ograniczonego eksperymentu nie wyznacza automatycznie zakresu działania produktu.

Najpierw należy wskazać właściciela kontraktu. Wspólna metodologia w writeups określa język dowodów, sposób budowy testu i reguły interpretacji. Repozytorium domenowe określa obsługiwane wejścia, miary, progi i procedurę wykonania. 0n modeluje obiekty, relacje oraz harmonogramy. Żaden z tych dokumentów nie nadaje modelowi uprawnienia do wykonania dowolnego działania tylko dlatego, że reprezentacja wygląda spójnie.

## Możliwości systemu awansują oddzielnie

Ograniczenie kontekstu jest inną zmianą niż pominięcie odczytu. W pierwszym przypadku szczegół został pozyskany i może być dostępny do audytu. W drugim system świadomie z niego rezygnuje. Ograniczenie emisji jest jeszcze dalszą zmianą: szczegół nie powstaje i późniejsza rekonstrukcja może być niemożliwa. Osobną osią pozostaje zastosowanie reakcji wpływającej na aplikację.

Dlatego zakres wydania warto opisać zestawem niezależnych zdolności. Jedna wersja może kwalifikować skracanie kontekstu i przyrostowe obliczenie grafu, lecz nadal wykonywać wszystkie odczyty. Inna może pozwalać na ograniczone pominięcia w jednej dobrze zbadanej klasie. Reakcja blokująca może pozostawać wyłączona, dopóki nie przejdzie testu zakresu, terminu i użyteczności.

E-AOC-03 jest praktycznym wzorem uczciwego rozdzielenia tych osi. W 24 zapisanych próbach percepcji pełny i wybrany materiał mają po 1 783 889 bajtów, a liczba pominiętych zdarzeń wynosi zero. Nieobecność oszczędności nie unieważnia działania laboratorium. Oznacza, że nie ma podstawy do włączenia funkcji pomijania odczytów na podstawie tego wyniku.

E-LOG-01 potwierdza inny zakres: wcześniejsze zakończenie odczytu zachowuje decyzję wskazanej reguły większościowej. W tym samym raporcie pozostaje 59 FN na 221 przypadków dodatnich. Można wykorzystać wynik do oceny poprawności optymalizacji tego algorytmu, lecz awans do ochrony aplikacji musi uwzględnić jego jakość względem etykiet.

## Stan pracy i stan wiedzy

Obserwator powinien jawnie odróżniać co najmniej trzy sytuacje: ma aktualne świadectwo dla danego pytania; potrzebuje dodatkowej obserwacji; utracił podstawę wcześniejszego świadectwa. Są to stany wiedzy o zakresie, nie etykiety całego środowiska. Jeden podgraf może zachować aktualność, gdy inny wymaga pełnej kontroli.

Praktyczny projekt stanów pracy może obejmować obserwację pełną, obserwację selektywną z audytem, odbudowę po zmianie oraz tryb ograniczonej dostępności. Każde przejście wymaga powodu i identyfikatora wersji kontraktu. Czasowy brak danych nie może samoczynnie przejść w stan „brak naruszenia”. Osiągnięcie limitu kosztu nie dowodzi poprawności pominiętej części.

Wybór reakcji na utratę wiedzy jest domenowy. Można powrócić do pełnego odczytu, odroczyć pojedynczą operację, poprosić o ponowne potwierdzenie wersji lub zwrócić nierozstrzygnięcie. Należy zmierzyć koszt i skutki tego wyboru. Ogólna reguła blokowania wszystkiego może zniszczyć użyteczność, natomiast bezwarunkowa kontynuacja może naruszyć kontrakt. Metoda wymaga wcześniej określonej odpowiedzi dla konkretnego rodzaju braku.

## Świadectwo musi mieć zależności

Świadectwo pominięcia wiąże pytanie z wersją polityki, obserwatora, schematu oraz obiektów. Zapisuje granicę czasu dostępnych danych, źródło rozstrzygającej relacji, zbiór pominiętych szczegółów i warunki unieważnienia. Jeżeli obejmuje tylko zachowanie decyzji algorytmu referencyjnego, dokładnie taki zakres powinien widnieć w jego treści.

Zależności pozwalają wykonać selektywną rewalidację. Zmiana wersji jednego wejścia unieważnia świadectwa, które faktycznie z niego korzystają, oraz wyniki zależne od tych świadectw. Nie musi unieważniać całej niezależnej części przestrzeni. Trzeba jednak sprawdzić, czy graf zależności jest kompletny. Brak krawędzi w indeksie nie stanowi dowodu braku rzeczywistej zależności.

Ponowne użycie świadectwa braku zmiany w dynamicznym procesie wymaga świeżej, wiarygodnej podstawy aktualności, na przykład tokenu generacji obejmującego wszystkie istotne zależności. Jeśli twierdzenie ma obowiązywać przy zatwierdzeniu skutku, sprawdzenie musi być atomowo związane z tym zatwierdzeniem. Ten wymóg dotyczy przenoszenia wiedzy o migawce na późniejszy efekt; nie zmienia statycznego świadectwa zachowania decyzji HDFS w kontrakt wykonania aplikacji.

Model 0n pomaga analizować taką topologię. Testy modelu czasowego E-0N-01 potwierdzają określone obliczenia harmonogramu i ich asercje na przypiętej wersji kodu. Nie potwierdzają, że każdy rzeczywisty proces został poprawnie odwzorowany w grafie. Między konstrukcją modelu a eksploatacją pozostaje obowiązek sprawdzenia powiązania węzłów z rzeczywistymi obiektami i pomiarami.

Skrót kryptograficzny jest użyteczny do związania świadectwa z konkretnymi bajtami. Sam skrót nie dowodzi prawdziwości treści, autentyczności producenta ani kompletności wejścia. Te własności wymagają własnych kontraktów źródła. W dokumentacji odbiorcy nie należy zastępować ich ogólnym określeniem „dowód integralności”.

## Od odtworzenia do obserwacji równoległej

Pierwszy etap przygotowania polega na odtworzeniu opublikowanego wyniku z przypiętych źródeł i wejść. Zapisuje się polecenie, środowisko, wynik procesu, skróty plików oraz różnice względem oczekiwanego raportu. Oddziela się odtworzenie metryk z istniejącego CSV od ponownego wykonania modelu. Obie czynności są przydatne, ale potwierdzają inne fragmenty łańcucha.

Następny etap może pracować na aktualnym strumieniu w trybie obserwacyjnym. Obserwator wyznacza decyzje i zakresy reakcji, lecz aplikacja nadal wykonuje dotychczasową politykę. Pozwala to zmierzyć dostępność danych, rzeczywiste opóźnienia, koszt utrzymania stanu, częstość braków i zgodność proponowanych decyzji z późniejszą oceną.

Tryb obserwacyjny nie mierzy pełnego skutku interwencji. Gdy system faktycznie zatrzyma operację, może zmienić późniejszą kolejkę i zachowanie innych uczestników. Dlatego do oceny zapobiegania potrzebne jest kontrolowane wykonanie z rzeczywistą reakcją, takie jak opisane w rozdziale 17. Obserwacja równoległa i test działania uzupełniają się, zamiast pełnić rolę zamienników.

Przed przejściem do ograniczonego zastosowania należy porównać obciążenie i rodziny zadań z zakresem kwalifikacji. Jeśli w eksploatacji pojawia się nowa topologia zależności, inny schemat albo nieznany mechanizm ponowień, nie należy po cichu przypisywać mu wyników starej próby. Nowa klasa otrzymuje własny zakres pomiaru i zasadę ostrożniejszej obserwacji.

## Zakres reakcji jest mierzalnym wynikiem

W przypadku materializowanego podsumowania poprawna reakcja może dotyczyć jednego zatwierdzenia, konkretnej wersji wejścia i ograniczonego czasu. Jej jakość można porównać z niezależnym zbiorem obiektów rzeczywiście objętych zmianą. Zbyt wąski zakres pozostawia niepoprawne skutki, a zbyt szeroki zatrzymuje poprawną pracę.

Ocena obejmuje zgodność identyfikatorów, wersji i dzierżawy czasowej, a także faktyczne zastosowanie odpowiedzi. Sam plan modelu nie jest wykonaniem. Pokwitowanie walidatora nie jest jeszcze dowodem stanu końcowego, jeśli wykonawca może odmówić lub nie zdążyć. Łańcuch kończy się obserwacją realnego efektu.

Wynik nierozstrzygnięty również wymaga rozliczenia. E-SEM-03 zachowuje trzy nierozstrzygnięte przypisania źródła. Ukrycie tych przypadków w mianowniku wyłącznie rozstrzygniętych odpowiedzi poprawiłoby obraz raportu bez poprawy urządzenia. W aplikacji taki przypadek może prowadzić do dodatkowej obserwacji; koszt oraz czas oczekiwania pozostają częścią działania całego systemu.

## Dryf nie jest jedną liczbą

Zmiana rozkładu cech może mieć wiele przyczyn. Inne nazwy pól naruszają kontrakt parsera, zmiana wersji źródła narusza aktualność świadectwa, zmiana topologii narusza model zależności, a zmiana częstości klas wpływa na wartość wskaźników zbiorczych. Jeden detektor odległości rozkładów nie zastępuje rozpoznania tych rodzajów utraty ważności.

W badaniu rozwojowym należy przygotować kontrolowane zmiany każdego z tych zakresów. Mierzy się chwilę rozpoznania utraty ważności, liczbę decyzji opartych na starym świadectwie, rozszerzenie obserwacji, koszt odbudowy i czas odzyskania jakości. Sukces polega na poprawnym przejściu przez zmianę. Sama kontynuacja generowania odpowiedzi nie jest odpornością.

E-LOG-04 pokazuje, dlaczego kompletność wejścia zasługuje na osobny test. Po zadanym usunięciu części zdarzeń w HDFS liczba FP rośnie z 25 do 298, a FN z 59 do 71. Wynik dotyczy konkretnego testu usunięcia, nie dowolnej utraty telemetrii. Dostarcza jednak bezpośredniego uzasadnienia dla kontrolowania braków oraz wygaszania świadectw zależnych od kompletnej sekwencji.

E-SEM-05 pokazuje inny problem. Przeniesienie metody do Texas daje w głównej ocenie 6 FP na 16 konfiguracji ujemnych oraz 9 detekcji na 24 dodatnie. Taki wynik wymaga zatrzymania twierdzenia o transferze i analizy różnic między domenami. Nie naprawia go wybór bardziej korzystnego procentu z macierzystego stanowiska.

## Pamięć adaptacyjna ma cykl życia

Pamięć potrzebuje wersji, punktu odtworzenia i reguły dozwolonej aktualizacji. Wpis powinien wskazywać, z jakiej obserwacji pochodzi, w jakim zakresie ma znaczenie i kiedy staje się nieaktualny. Zapis prognozy poprzedza ujawnienie przewidywanego wyniku. Informacja referencyjna wykorzystywana wyłącznie przez oceniającego nie może przypadkiem stać się darmowym kanałem uczenia.

W eksploatacji aktualizacja powinna być rozliczana oddzielnie od decyzji. Można zaakceptować operację, a jednocześnie odrzucić propozycję zmiany pamięci jako niepopartą danymi. Można też przyjąć wiarygodny nowy fakt bez natychmiastowego rozszerzenia zakresu dopuszczonych pominięć. To oddzielenie pozwala badać trwałą adaptację bez niejawnej zmiany kontraktu.

Wynik E-AOC-04 uzasadnia przechowywanie kosztu uczenia razem z krzywą jakości. Dwa zapisane strumienie pokazują poprawę prognoz po ekspozycji, lecz bajty pozostają niezmienione. System eksploatacyjny powinien umieć powiedzieć „lepiej przewiduję przy większym koszcie”, jeśli taki jest wynik. Dopiero dalsza selekcja lub wcześniejsze rozstrzygnięcie może przekształcić wiedzę w oszczędność.

## Jakie dane powinien widzieć operator

Widok operacyjny zaczyna się od pytania, zakresu i terminu. Operator powinien rozpoznać, czy system ma aktualne świadectwo, na jakich pomiarach je opiera, które obiekty obejmuje reakcja i jaki jest koszt dalszej obserwacji. Rozbudowana wizualizacja grafu nie zastępuje tych odpowiedzi. Jeżeli liczba węzłów jest duża, ważniejsze staje się wskazanie nierozstrzygniętej zależności niż wyświetlenie całej topologii.

Obok jakości decyzji należy pokazać kompletność źródeł, opóźnienie dostępności danych, wiek pamięci, częstość powrotów do pełnej obserwacji i wynik losowego audytu. Parametry te wyjaśniają, dlaczego system zmienia tryb. Brak pomiaru ma odrębną wartość „niezmierzone”; nie staje się zerem kosztu ani zerem błędu.

Własne komunikaty obserwatora powinny oddzielać fakt, wyprowadzenie i propozycję. „Wersja wejścia uległa zmianie” wymaga źródła. „Podsumowanie jest zależne od tej wersji” wymaga relacji. „Wstrzymać publikację” jest propozycją działania, którą walidator ocenia według kontraktu. Użytkownik może wtedy zakwestionować właściwy element bez odrzucania całego opisu.

## Rewalidacja proporcjonalna do zmiany

Nie każda korekta redakcyjna wymaga nowej kampanii modelowej. Zmiana znaczenia pola, reguły pominięcia, źródła etykiety lub modelu może jej jednak wymagać. Wydanie powinno mieć mapę zależności między komponentami a twierdzeniami. Na jej podstawie określa się, które wyniki zachowują ważność, które trzeba odtworzyć, a które ponownie zbadać na świeżych danych.

Zmiana parsera wymaga sprawdzenia mapowania obiektów i czasu. Zmiana reprezentacji wymaga porównania zachowania informacji oraz decyzji. Zmiana modelu wymaga ponownego sprawdzenia zadaniowej kalibracji, formatu, opóźnienia i jakości. Zmiana środowiska wymaga pomiaru dostępności źródeł oraz kosztu. Rozszerzenie emisji lub dopuszczonej reakcji otwiera dodatkowy zakres kwalifikacji.

Historia wyników pozostaje niezmienna. Nowy raport może zastępować poprzednią kwalifikację w określonym zakresie, lecz nie zmienia daty, źródeł ani statusu starego wykonania. Dzięki temu negatywny wynik nadal wyjaśnia, dlaczego powstała poprawka. Książka i repozytorium stają się w ten sposób wspólnym korpusem wiedzy, a nie kolekcją samych korzystnych podsumowań.

## Publikacja i granice współdzielenia

Wspólny korpus powinien zawierać kontrakt, publiczne wejścia lub ich dostępne identyfikatory, źródła, liczniki, metodę oceny i jawne ograniczenia. Materiał z innej domeny przechodzi przez mapowanie pojęć. Relacja wersji dokumentu, zależność etapu procesu i sprzężenie sygnałów fizycznych nie są automatycznie tą samą relacją tylko dlatego, że wszystkie można narysować jako krawędź.

Publiczna książka korzysta z publicznych źródeł wymienionych w katalogu dowodów. Raport lokalny, dane prywatne lub wiedza o wewnętrznej instalacji nie stają się przez samą obecność w środowisku roboczym materiałem publikacyjnym. Jest to również warunek odtwarzalności: czytelnik musi wiedzieć, które źródła może sprawdzić i które twierdzenia mają jedynie ograniczony zakres dostępu.

Aktualność publikacji i aktualność globalnej architektury to różne stany. Nowy rozdział może poprawić metodę badawczą, nie dowodząc, że każda projekcja w innych repozytoriach została ponownie uzgodniona. Manifest lokalny wskazuje eksportowane dokumenty, a właściciele zależnych kontraktów osobno rozstrzygają skutki zmiany. Dokumentacja nie przejmuje ich uprawnień.

## Ćwiczenie z rozwiązaniem

Zespół wdraża selekcję na podstawie HDFS i chce natychmiast wyłączyć emisję pominiętych szczegółów. Uzasadnia to zerową różnicą decyzji względem pełnej większości. Jakiej części dowodu brakuje?

Brakuje kwalifikacji innego rodzaju pominięcia. Historyczny wynik dotyczy odczytu istniejącego materiału w określonym algorytmie. Po ograniczeniu emisji materiał nie powstaje, więc zwykły powrót do źródła nie odtworzy audytu. Potrzebny jest wcześniej zaprojektowany niezależny punkt odniesienia, próby kontrolne z pełną emisją, zasady doboru oraz pomiar prawdziwej jakości i kosztu. Ponadto sam klasyfikator HDFS zachowuje znaczący FNR. Poprawną decyzją projektową jest zachowanie osobnego statusu dla emisji i wykonanie właściwego badania.

Drugie zadanie: nowy schemat usuwa identyfikator wersji, lecz model nadal zwraca pewne odpowiedzi. Czy można zachować kwalifikację? Nie w zakresie zależnym od ciągłości wersji. Należy unieważnić odpowiednie świadectwa, przejść do ustalonego trybu dodatkowej obserwacji lub ograniczonej reakcji i ponownie sprawdzić mapowanie. Płynność języka modelu nie zastępuje brakującego pomiaru.

## Źródła i dalsza lektura

[E-AOC-03: rzeczywiście odczytany materiał](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/summary.json).

[E-AOC-04: progresja i koszt pamięci](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/metastructure-20261214/development/progression-dev-3/metrics.json).

[E-LOG-01 oraz E-LOG-04: HDFS i kontrolowane usunięcia zdarzeń](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-scores.json).

[E-SEM-03: nierozstrzygnięcia i zakres oceny C16C](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/scores.json).

[E-SEM-05: negatywny wynik transferu](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence/texas/scores.json).

[E-0N-01: receipt wykonania testów modelu](../evidence/0n-temporal/receipt.json). [Źródło testów 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/tests/test_studio_temporal.py).

[Kontrakt kwalifikacji wspólnej metody](../KWALIFIKACJA.md). [Spis treści książki](README.md).
