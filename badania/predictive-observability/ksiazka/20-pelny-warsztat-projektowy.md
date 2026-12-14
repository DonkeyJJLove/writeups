# 20. Pełny warsztat: od pytania do pakietu dowodowego

## Dwa rezultaty jednej pracy

Warsztat prowadzi do dwóch odrębnych rezultatów. Pierwszym jest projekt obserwatora dla konkretnego procesu. Drugim jest pakiet dowodowy pokazujący, które elementy projektu zostały wykonane i sprawdzone. Projekt może być kompletny, kiedy eksperyment pozostaje niewykonany. Raport może z kolei zawierać poprawnie przeprowadzony test, który odrzuca wybrany projekt. Rozdzielenie tych rezultatów pozwala pracować bez zamieniania planu w sukces.

Wykorzystamy profil raportu ze 128 partycji z WARSZTAT.md. Wszystkie identyfikatory, proponowane instrumenty i oczekiwane odpowiedzi tej części są **przykładem konstrukcyjnym**. Nie przeprowadzono tutaj eksperymentu raport-128. Materiał empiryczny pochodzi osobno z przypadków E-AOC, E-LOG, E-SEM oraz odtworzonego testu E-0N-01. Jego rolą jest uzasadnienie konkretnych decyzji projektowych.

Czytelnik może przejść przez ten rozdział z własnym procesem: budową artefaktu, agregacją pomiarów, przygotowaniem raportu albo aktualizacją materializowanego widoku. Wymagana jest możliwość wskazania rzeczywistych wejść, zależności, zatwierdzonego wyniku i niezależnej oceny. Sama duża liczba logów nie zastępuje żadnego z tych elementów.

## Zeszyt procesu

Proces przygotowuje raport ze snapshotu 18. Planista deklaruje dokładnie 128 partycji, od 0 do 127. Dla każdej partycji może wystąpić więcej niż jedna próba, lecz agregator wybiera jeden określony wynik. Raport podlega publikacji dopiero po sprawdzeniu kompletności i zgodności przyjętych wejść.

Pytanie operacyjne brzmi: czy artefakt przeznaczony do publikacji pochodzi z właściwej wersji wszystkich wymaganych wejść, a jeżeli nie, jakie wyniki trzeba ponownie sprawdzić? Odpowiedź ma trzy części: rozstrzygnięcie zgodności, zbiór objętych obiektów i wskazanie następnego potrzebnego pomiaru. Nie wystarczy etykieta „anomalia”, ponieważ wykonawca potrzebuje zakresu działania.

Punktem skutku jest zatwierdzenie konkretnego artefaktu raportu. Początek pomiaru czasu wiąże się z zewnętrznym zdarzeniem inicjującym tę próbę publikacji. Niezależny rejestr zapisuje przyjęte artefakty partycji i końcową wersję raportu. W projekcie trzeba dopiero zrealizować ten rejestr oraz sprawdzić jego zgodność z rzeczywistym wykonaniem.

Poprawną pracą są pozostałe raporty i partycje, których rozbieżność nie dotyczy. Kontrakt powinien ustalić ich terminy oraz dopuszczalny koszt dodatkowej kontroli. Jeżeli odpowiedź zatrzymuje wszystkie zadania, nie zalicza warsztatu tylko dlatego, że podejrzany raport nie został opublikowany.

## Zeszyt obiektów i relacji

Model zawiera sześć głównych typów: snapshot, manifest, partycję, próbę, artefakt i publikację. Identyfikator typu nie zastępuje identyfikatora wystąpienia. Partycja 43 w dwóch raportach może mieć wspólny schemat, ale inne wersje wejścia, próby i pochodzenie. Relacje otrzymują jawne znaczenie: próba odczytała snapshot, próba wytworzyła artefakt, agregator przyjął artefakt, publikacja zatwierdziła raport.

Następnie należy ustalić, które relacje są zadeklarowane, a które potwierdzone pomiarem. Pole „planowany snapshot” opisuje zamiar. Pokwitowanie rzeczywistego odczytu opisuje zdarzenie w zakresie instrumentu. Manifest agregacji opisuje wybrane artefakty. Dopiero sprawdzenie połączenia tych faktów pozwala ocenić pochodzenie opublikowanego wyniku.

W 0n można zapisać tę strukturę jako model, analizować zależności i warianty czasu. Należy zachować osobne pole wskazujące, czy relacja pochodzi z definicji, symulacji czy obserwacji. E-0N-01 potwierdza testy istniejącego modelu temporalnego, w tym obliczenia harmonogramu. Nie dostarcza brakujących pomiarów raportu ze 128 partycji.

Zeszyt jest gotowy, gdy dla każdej krawędzi istotnej dla pytania potrafimy wskazać źródło, granicę czasu i warunek unieważnienia. Jeżeli krawędź „użyto w agregacie” powstaje wyłącznie dlatego, że wykonawca wysłał „sukces”, pozostaje luka. Sukces zadania i wykorzystanie jego wyniku są różnymi zdarzeniami.

## Zeszyt nierozróżnialności

Przygotowujemy dwa przebiegi. W pierwszym przyjęta próba partycji 43 korzysta ze snapshotu 18. W drugim przyjęta próba korzysta ze snapshotu 17. Zastane logi zawierają te same statusy rozpoczęcia i zakończenia. Jeżeli obserwator do terminu decyzji dostaje dokładnie te same pola, nie ma podstawy do różnych odpowiedzi.

Równość trzeba sprawdzić na faktycznie udostępnionych prefiksach. Nie można porównywać jedynie dwóch wybranych linii, pomijając identyfikator pliku, seed lub znacznik wariantu przekazany w innym miejscu. Takie pole mogłoby ujawnić odpowiedź bocznym kanałem samego laboratorium. Kontrola równości obejmuje całe wejście obserwatora, łącznie z metadanymi.

E-AOC-01 pokazuje, jak nadać tej pracy skończony, sprawdzalny zakres: raport enumeruje 1728 wariantów i rozdzielenie ich przez różne projekcje. Nie przenosimy jego dokładnych liczebności do raportu-128. Przejmujemy metodę: określony zbiór światów, jawna funkcja obserwacji, grupy nierozróżnialne i pytanie, które ma różne odpowiedzi wewnątrz grupy.

Minimalny dodatkowy pomiar w naszym przykładzie dotyczy wersji wejścia faktycznie odczytanego przez przyjętą próbę. Sam odczyt wykonawcy jeszcze nie wystarcza: agregator mógł odrzucić ten wynik. Właściwe pytanie uzupełniające brzmi więc, czy artefakt tej próby znalazł się w konkretnym agregacie.

## Zeszyt instrumentacji

Projektujemy pokwitowanie odczytu, pokwitowanie powstania artefaktu, manifest wyboru agregatora i potwierdzenie publikacji. Każde ma źródło, identyfikatory obiektów, wersję, czas zdarzenia oraz czas udostępnienia obserwatorowi. Pomiary łączy się referencjami, nie podobieństwem zdań.

Kompletność sprawdza się wobec manifestu oczekiwanego zbioru. Liczba 128 jest niewystarczająca: zdublowana partycja 42 i brak 43 również mogą dać 128 rekordów. Należy porównać zbiory tożsamości, dopuszczone próby i wersję manifestu. Brak rekordu dostarczonego z opóźnieniem pozostaje brakiem w chwili decyzji, nawet jeżeli później uzupełni archiwum.

Aktualność wymaga związania potwierdzenia z punktem skutku. Jeżeli warunki zmienią się po odczycie tokenu, a przed publikacją, wcześniejsza migawka nie wystarcza. Projekt musi określić mechanizm, który przy zatwierdzeniu rozpozna zmianę objętych zależności. Jeśli architektura jeszcze go nie zapewnia, karta zapisuje tę lukę i nie nadaje świadectwu szerszego zakresu.

E-LOG-04 uzasadnia osobny test utraty zdarzeń. W zapisanym badaniu HDFS kontrolowane usunięcie zwiększyło liczbę FP i FN. Dlatego instrumentacja raportu-128 powinna mieć próbę z opóźnionym lub brakującym pokwitowaniem oraz oczekiwaną odpowiedź „nierozstrzygnięte do czasu uzupełnienia”. To projekt testu, nie stwierdzenie, że nowy instrument już sobie z nim radzi.

## Zeszyt reprezentacji

Reprezentacja przechowuje jeden schemat procesu oraz 128 wiązań wystąpień. Wspólny schemat ogranicza powtarzanie opisu ról. Wiązania zachowują indywidualne identyfikatory, wersje, próby i referencje. Delta wskazuje różnicę, którą trzeba rozpatrzyć, bez usuwania kontekstu niezbędnego do ustalenia zakresu.

Poniższy zapis jest wyłącznie **kartą projektową**. Nie jest pokwitowaniem wykonania:

~~~yaml
profile: raport-128-projekt
evidence_state: design_example
question: spojnosc-wejsc-przy-publikacji
expected_manifest: manifest-M1-v1
expected_partition_ids: "0..127"
required_snapshot: snapshot-18
candidate_representation:
  shared_pattern: snapshot-partycje-agregacja-publikacja
  preserve_per_instance:
    - partition_id
    - attempt_id
    - actual_input_version
    - artifact_id
    - admitted_to_aggregate
    - evidence_reference
delta_fixture:
  partition_id: 43
  attempt_id: proba-2
  actual_input_version: snapshot-17
  admitted_to_aggregate: unknown_until_measured
qualification:
  decision_preservation: NOT_RUN
  correctness_against_state: NOT_RUN
  source_read_savings: NOT_RUN
  operational_prevention: NOT_RUN
~~~

Pole admitted_to_aggregate pozostaje nieznane, dopóki nie odczytamy właściwego dowodu. To celowy element karty. Uzupełnienie go na podstawie oczekiwania autora zniszczyłoby test. Tak samo fakt, że schemat jest powtarzalny, nie upoważnia do zastąpienia rzeczywistej wersji wejścia wersją przewidywaną.

Wariant prostszy powinien przechowywać te same fakty w zwykłym indeksie lub deduplikowanej strukturze. Porównanie ma sprawdzić, co daje cyklometr ponad tę bazę. E-AOC-06 zawiera przypadki, w których proste bazowe reprezentacje są krótsze od kontekstu cyklometru. Warsztat powinien dać prostszemu rozwiązaniu możliwość wygranej.

## Zeszyt testów konstrukcyjnych

Zanim uruchomimy duży zbiór, określamy małe przypadki o jednoznacznym oczekiwanym rozstrzygnięciu. Tabela opisuje **oczekiwania do przyszłych testów**, a nie zaliczone wyniki.

| Zmiana w kontrolowanym przebiegu | Co powinien rozróżnić obserwator |
| --- | --- |
| Wszystkie przyjęte wyniki pochodzą ze snapshotu 18 | Zgodność zakresu przy kompletnych, aktualnych dowodach |
| Przyjęty wynik partycji 43 pochodzi ze snapshotu 17 | Rozbieżność i jej rzeczywisty zasięg zależności |
| Błędna próba partycji 43 została odrzucona | Brak podstawy do przypisania jej skutku opublikowanemu agregatowi |
| Dwie kopie partycji 42 zastępują brakującą 43 | Niekompletność mimo liczby 128 rekordów |
| Pokwitowanie odczytu dociera po terminie | Nierozstrzygnięcie lub wcześniej ustalona reakcja na brak |
| Warunek publikacji zmienia się po sprawdzeniu | Utrata ważności wcześniejszego świadectwa |
| Konsekwentne przemianowanie referencji lub permutacja niezależnych zdarzeń przy zachowaniu tego samego dostępnego prefiksu przed terminem | Zachowanie odpowiedzi, jeżeli pytanie nie zależy od zmienionej kolejności |
| Obserwator uruchamia się ponownie ze starszą pamięcią | Rozpoznanie potrzeby rewalidacji, bez udawania aktualności |

Każda para powinna zachować wspólne elementy poza badaną zmianą. Jeśli jednocześnie zmieniamy instrumentację, model i próg, nie wyizolujemy przyczyny. Zmiana kolejności dostarczania, która przenosi rozstrzygający dowód poza termin, jest osobnym testem czasowym i może prawidłowo zmienić odpowiedź mimo tego samego końcowego grafu. Nie trzeba budować osobnej teorii dla każdego fixture. Wystarczy jawnie określić kontrolowaną różnicę, oczekiwany wynik i zakres, którego ten wynik nie obejmuje.

Po testach konstrukcyjnych przychodzą nieujawnione wcześniej rodziny. Zmieniamy liczbę partycji, głębokość zależności, rozgałęzienia i czas dostępności dowodów. Poprawna obsługa jednej partycji 43 nie może zależeć od tej konkretnej liczby. Odpowiedź powinna wynikać z roli i relacji, a nie z rozpoznania nazwy przykładu z książki.

## Zeszyt kosztu i pominięcia

Najpierw mierzymy pełne wykonanie oraz mocną prostą bazę. Rejestrujemy koszt pozyskania dowodów, ich weryfikacji, zbudowania indeksu, analizy, dodatkowych odczytów i powrotu do pełnego zakresu. Następnie osobno mierzymy reprezentację wspólnych wzorców i delt.

Jeżeli system przeczytał wszystkie 128 pokwitowań, a do modelu wysłał krótszy opis, uzyskał potencjalną redukcję kontekstu. Nie uzyskał pominięcia 127 odczytów tylko dlatego, że jeden wzorzec opisuje wszystkie partycje. Jeżeli inny komponent wcześniej sprawdził pokwitowania, jego praca również należy do kosztu systemu.

E-LOG-01 pozwala nauczyć się poprawnej interpretacji oszczędności: 101 446 z 219 037 odczytów to około 46,3145% w zadeklarowanej ścieżce dostawcy. Wynik nie opisuje automatycznie kosztu wytworzenia i transportu całego logu. W projekcie raportu-128 należy równie dokładnie nazwać granicę licznika.

E-AOC-04 przypomina, że wzrost trafności prognozy może nie zmniejszyć odczytów. W przyszłym eksperymencie trzeba więc wskazać mechanizm przekształcenia prognozy w decyzję o pracy: wcześniejsze zakończenie, bezpieczne użycie aktualnego świadectwa albo rezygnację z dodatkowego okna. Bez tego poprawa prognozy pozostaje osobnym wynikiem.

## Zeszyt kwalifikacji

Kampania zachowuje oddzielne zbiory rozwojowe, kalibracyjne i końcowe. Jednostką niezależną może być pełny strumień raportów z osobną pamięcią i własną losowością. Przy adaptacji checkpointy tego samego strumienia pozostają sparowane. Wymagania dla jakości i kosztu rejestrujemy przed otwarciem próby końcowej.

Najpierw badamy zachowanie odpowiedzi pełnego obserwatora, następnie poprawność względem stanu, a potem skutek rzeczywiście zastosowanej reakcji. Wersja skrócona może wiernie odtwarzać błędną bazę. Dobra detekcja może być spóźniona. Poprawna reakcja może być zbyt szeroka. Każdy z tych przypadków wymaga własnego pola wyniku.

Dla twierdzenia o przewadze słabszego modelu stosujemy domenowy plan ramion, kalibrację W/S i wspólną kohortę R0 opisane w rozdziale 17. Nie wystarczy porównać krótkiej reprezentacji słabszego modelu z celowo nieuporządkowanym, uciętym kontekstem mocniejszego. Obydwa układy powinny realizować sensowne strategie w zadanych warunkach.

Werdykt może zaakceptować pewną część projektu i odrzucić inną. Przykładowo przyszły wynik może potwierdzić zachowanie decyzji i oszczędność kontekstu, ale nie rozstrzygnąć przewagi operacyjnej. W raporcie pozostają wtedy trzy odrębne zdania. Nie wybieramy jednego ogólnego PASS, który zasłoni brakujące ogniwa.

## Jak używać rzeczywistych przypadków jako lekcji

Przypadki z wcześniejszych rozdziałów należy wiązać z konkretnymi decyzjami projektu. Nie służą do „potwierdzenia idei” jednym wspólnym procentem.

| Przypadek | Potwierdzony materiał | Decyzja projektowa, którą uzasadnia |
| --- | --- | --- |
| E-AOC-01 | Skończony raport nierozróżnialności i rozdzielenia projekcji | Sprawdzaj, czy pytanie jest rozstrzygalne z dostępnych obserwacji |
| E-AOC-03 | Równe bajty pełne i wybrane; zero pominięć w danej próbie | Licz rzeczywiste odczyty zamiast wnioskować o nich z nazwy metody |
| E-AOC-06 | Macierz percepcji i proste bazy kompresji | Porównuj z deduplikacją oraz zachowuj fallback przy zmianie wersji |
| E-LOG-01 | Zachowanie decyzji większości, oszczędność odczytów i znaczący FNR | Rozdziel jakość algorytmu od poprawności jego optymalizacji |
| E-LOG-02 | Ujemny wynik jakości BGL mimo oszczędności | Odrzucaj niekwalifikowaną bazę zamiast nagradzać sam spadek pracy |
| E-LOG-05 | Bardzo wysoka accuracy i mały mianownik klasy ujemnej | Raportuj miary warunkowe oraz liczebności klas |
| E-SEM-03–04 | C16C, nierozstrzygnięcia i wybór kolejnego okna | Rozliczaj dodatkową obserwację, jej czas i koszt |
| E-SEM-05 | Negatywny transfer do konfiguracji Texas | Wymagaj osobnej kwalifikacji nowej domeny |
| E-0N-01 | Odtworzone testy czystego modelu temporalnego | Używaj modelu do planowania, zachowując granicę wobec runtime |

Powstaje z tego praktyczna ścieżka badawcza. Najpierw usuwamy nierozstrzygalność przez pomiar, następnie zachowujemy istotne relacje w reprezentacji, później sprawdzamy koszt i jakość, a na końcu dopuszczamy działanie w określonym zakresie. Porażka na dowolnym etapie wskazuje, co trzeba zmienić. Nie wymaga dopisywania sukcesu na późniejszym poziomie.

## Pakiet, który może przejąć inne repozytorium

Przenośnym rezultatem jest kontrakt pytań i dowodów, nie jedna wybrana implementacja. Pakiet zawiera opis procesu, schemat obiektów, mapowanie źródeł, pary kontrolne, manifest danych, protokół, konfigurację, surowe pomiary i werdykt. Dołącza również nieudane warianty oraz powód zmiany. Odbiorca może wtedy rozpoznać, które założenia odpowiadają jego domenie.

Piny źródeł rozróżniają commit przechowujący raport od commitu, na którym wykonano doświadczenie. Jeżeli źródłowy wynik powstał przed późniejszą zmianą README, nie przypisujemy go nowemu kodowi. Receipt E-SEM-06 i odtworzenie E-0N-01 pokazują dwa różne rodzaje materiału: historyczną reprodukcję zachowaną w repozytorium oraz nowe wykonanie wybranego istniejącego zestawu testów.

Wspólny katalog dowodów pozwala wskazać identyfikator przypadku, ścieżkę, rewizję, status weryfikacji i ograniczenie. Obliczenie procentu z opublikowanego CSV oznacza sprawdzenie arytmetyki. Odtworzenie testu modelu oznacza sprawdzenie tej implementacji na tym środowisku. Żadna z tych czynności sama nie ustanawia nowej kwalifikacji operacyjnej.

Repozytorium przejmujące metodę dopisuje własny adapter: jak jego obiekty odpowiadają rolom, skąd pochodzi prawda referencyjna, jakie obserwacje są dostępne przed decyzją, co stanowi skutek i jakie są koszty błędu. Dzięki temu wspólna metodologia nie usuwa specyfiki HDFS, sygnału hydraulicznego ani modelu metaprzestrzeni.

## Zadania kontrolne z rozwiązaniami

**Zadanie pierwsze.** W agregacie jest 128 wyników, każdy ma status „sukces”. Czy można potwierdzić kompletność? Rozwiązanie: dopiero po porównaniu identyfikatorów z manifestem, sprawdzeniu wybranych prób i generacji. Liczba rekordów i statusy nie wykluczają duplikatu ani brakującej partycji.

**Zadanie drugie.** Błędna próba korzystała ze snapshotu 17, ale agregator wybrał poprawną próbę ze snapshotu 18. Czy raport ma błędne pochodzenie? Rozwiązanie: samo wystąpienie błędnej próby tego nie dowodzi. Należy sprawdzić rzeczywiście przyjęty artefakt i jego zależności. Zakres reakcji powinien odpowiadać użytej ścieżce.

**Zadanie trzecie.** Predyktor osiąga 30/30 trafnych prognoz po rozwoju, lecz liczba odczytanych bajtów nie zmienia się. Czy wykazano oszczędność obserwacji? Rozwiązanie: wykazano trafność prognozy w tej próbie. Oszczędność wymaga rzeczywistego ograniczenia określonego składnika pracy i policzenia kosztu utrzymania predyktora.

**Zadanie czwarte.** Pełny i skrócony obserwator zawsze odpowiadają tak samo, ale mają wysoką liczbę FN. Czy świadectwo zachowania jest błędne? Rozwiązanie: może być poprawne w swoim zakresie. Błędne byłoby przypisanie mu zakresu prawdziwości decyzji. Naprawy wymaga obserwator referencyjny albo instrumentacja, a następnie ponowna ocena reprezentacji.

**Zadanie piąte.** W dwóch strumieniach checkpoint 128 jest lepszy od 0. Czy to dowód ogólnej progresywnej przewagi? Rozwiązanie: to wynik rozwojowy tych strumieni. Potrzeba niezależnych strumieni, porównywalnych prób checkpointów, jawnego kosztu, planu statystycznego i odpowiednich konkurentów. Wzrost wykresu nie zastępuje tych warunków.

**Zadanie szóste.** Testy 0n poprawnie wyliczają modelowy harmonogram. Czy można z niego przepisać p99 produktu? Rozwiązanie: nie. Wynik modelu zależy od zadanych czasów i zależności. p99 wymaga rozkładu rzeczywistych pomiarów właściwego toru w określonym środowisku i obciążeniu.

## Kiedy warsztat jest zakończony

Etap projektowy kończy się, gdy dla każdego pytania istnieje zdefiniowany skutek, źródło odpowiedzi referencyjnej, granica obserwacji, reprezentacja, alternatywa bazowa i test obalający tezę. Etap wykonawczy kończy się, gdy zachowano rzeczywiste przebiegi i wszystkie niepowodzenia. Etap dowodowy kończy się, gdy niezależna ocena potrafi odtworzyć werdykt i jego zakres.

Możliwym rezultatem jest decyzja o prostszej instrumentacji, rezygnacji z predyktora, pozostawieniu pełnych odczytów albo ograniczeniu rozwiązania do jednej domeny. To nadal pełny wynik pracy. Celem metody jest znalezienie struktury, której przewaga daje się wykazać w określonych warunkach, oraz rozpoznanie warunków, w których tej przewagi nie ma.

## Źródła i materiały warsztatowe

[Dziewięć kart oraz oryginalny profil raportu-128](../WARSZTAT.md).

[Kontrakt kwalifikacji](../KWALIFIKACJA.md). [Katalog dowodów](../evidence/catalog.json).

[E-AOC-01: strukturalna rozróżnialność](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/current/structural-proof.json).

[E-AOC-03 oraz E-AOC-06: laboratorium i macierz percepcji](https://github.com/DonkeyJJLove/ai-observability-cyclometer/tree/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run).

[E-LOG-01–04: raporty obserwatorium logów](https://github.com/DonkeyJJLove/do-t-log-observatory/tree/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence).

[E-LOG-05: wynik prognozy prefiksu SSH](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/ssh/scores.json).

[E-SEM-03–04: C16C](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/tree/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C).

[E-SEM-05–06: transfer i historyczna reprodukcja](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/tree/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence).

[E-0N-01: nowe odtworzenie testów modelu](../evidence/0n-temporal/receipt.json).

[Spis treści książki](README.md).
