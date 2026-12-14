# 02. Obiekty, relacje, zdarzenia i pochodzenie

Autor: Sebastian Wieremiejczyk / DonkeyJJLove  
Metoda: predictive-observability, wersja 1.0, 2026-12-14  
Zakres: model informacji i jego wiązanie z dowodami. Przykłady projektowe są odróżnione od wykonanych testów.

## Dlaczego nazwa obiektu nie wystarcza

Po zdefiniowaniu pytania trzeba zbudować język, w którym odpowiedź zachowuje tożsamość rzeczy. „Raport”, „model”, „czujnik” i „zadanie” są dobrymi nazwami kategorii, ale słabymi adresami dowodu. Raport może oznaczać logiczny produkt, jego konkretną rewizję, plik na dysku albo rezultat jednej próby publikacji. Model może oznaczać rodzinę, wersję wag, konfigurację wywołania lub działającą instancję. Połączenie tych znaczeń w jednym węźle szybko produkuje relacje, których nie da się jednoznacznie sprawdzić.

Minimalny porządek obejmuje tożsamość logiczną, niezmienną wersję treści lub semantyki, wystąpienie wykonania oraz zdarzenie obserwacyjne. Nie każda dziedzina potrzebuje tych samych nazw pól. Każda potrzebuje jednak sposobu odróżnienia „to samo zadanie ponowione” od „ten sam zapis dostarczony ponownie”. Pierwsza sytuacja może wytworzyć nowy wynik, druga jest kwestią dostarczenia informacji o istniejącym wyniku.

Projektujemy te identyfikatory pod pytania. Jeśli wymagamy ustalenia, który odczyt wszedł do konkretnego agregatu, musimy adresować próbę odczytu i wynik agregacji. Jeśli interesuje nas jedynie publiczna struktura projektu, lokalny identyfikator procesu wykonawczego może być zbędny. Nadmiar identyfikatorów również kosztuje: trzeba je nadawać, przenosić i rozstrzygać ich konflikty. Kryterium stanowi zachowanie wymaganych rozróżnień, a nie maksymalna liczba pól.

## Obiekt posiada wersję, zdarzenie posiada zakres

Obiekt opisuje coś, do czego odnoszą się relacje. Zdarzenie opisuje zaobserwowane przejście albo czynność. Receipt jest zapisem twierdzenia o tym zdarzeniu, przygotowanym przez określonego producenta. Rozróżnienie jest potrzebne, ponieważ ten sam fakt może zostać dostarczony dwoma kanałami, a dwa różne fakty mogą posiadać identyczną treść.

W konstrukcyjnym procesie raportowym partycja 43 jest obiektem logicznym. Próby 43/2 i 43/3 są różnymi wystąpieniami wykonania. Wynik próby 43/2 oraz wynik próby 43/3 mają własne identyfikatory treści. Zdarzenie włączenia wyniku do agregatu wiąże konkretny wynik z konkretną rewizją agregatu. Dopiero ten ostatni związek odpowiada na pytanie o pochodzenie publikacji.

Warto rozdzielić również wersję semantyczną i skrót bajtów. Dwie serializacje mogą wyrażać ten sam model przy innych bajtach. Ten sam plik może zawierać metadane widoku, których zmiana nie zmienia kontraktu artefaktu. Z drugiej strony identyczny tekst deklaracji nie zapewnia identycznego zachowania, jeśli zmieniły się zewnętrzne zależności. Wersja powinna wskazywać, co obejmuje jej kontrakt niezmienności.

Publiczna specyfikacja FOUNDATION w 0n definiuje odrębne pojęcia identyfikatora logicznego, rewizji, skrótu semantycznego, odwołania do payloadu i stanu instancji [1]. Jest to źródłowy przykład modelu tożsamości, nie dowód, że każda możliwa integracja przestrzega tego modelu. Metodologiczna korzyść polega na tym, że konflikt znaczenia pod istniejącą rewizją można opisać jako konflikt, zamiast cicho zastępować wcześniejszą wiedzę.

## Relacja musi mieć czasownik i argumenty

Strzałka „A → B” jest niepełnym zdaniem. Może oznaczać użycie danych, zawieranie, zależność wykonania, zgodność kontraktu, opis dokumentacyjny albo następstwo w czasie. Każdy z tych typów ma inne reguły. Zawieranie może wymagać acykliczności. Wiedza może zawierać uzasadnione cykle odniesień. Zależność wykonania wymaga osobnego sprawdzenia, czy cykl jest dopuszczalny w danym modelu.

Relacja powinna wskazywać typ, oba końce z wersjami, zakres obowiązywania i pochodzenie. Gdy relację wywnioskowano, potrzebna jest reguła oraz przesłanki. Gdy ją zadeklarowano, potrzebny jest podmiot deklarujący. Gdy pochodzi z pomiaru, potrzebny jest instrument i jego warunki. Węzeł źródłowy nie jest automatycznie podmiotem potwierdzającym relację.

Agregacja szczególnie dobrze pokazuje ograniczenie pojedynczych strzałek. Wynik może zależeć od zestawu 128 wejść, przy czym znaczenie ma cała kolekcja oraz reguła łączenia. Można reprezentować ją hiperkrawędzią albo osobnym obiektem operacji z wieloma wejściami. W drugim rozwiązaniu węzeł operacji zachowuje identyfikator próby, kontrakt, manifest rodziców i rezultat. Pozwala to odróżnić wspólne pochodzenie od przypadkowego współwystąpienia.

Relację „wyprodukował” należy odróżnić od „był rozważanym kandydatem”. System może wyliczyć trzy możliwe wyniki, wybrać jeden i opublikować jego następcę. Graf obejmujący wyłącznie wszystkie potencjalne zależności zawyża rzeczywisty wpływ. Graf obejmujący tylko publikację traci wiedzę o odrzuconych próbach. Potrzebne są różne typy krawędzi oraz pytanie określające, który z nich ma zostać prześledzony.

## Pochodzenie twierdzenia i pochodzenie produktu

Pochodzenie produktu opisuje, z czego coś powstało. Pochodzenie twierdzenia opisuje, skąd wiadomo, że tak było. Te dwa grafy stykają się, lecz nie są tożsame. Plik wynikowy może zawierać deklarację własnych rodziców. Nadal trzeba wiedzieć, czy twórca pliku rzeczywiście obserwował te zależności, czy tylko przepisał plan.

Dobry zapis zachowuje oba wymiary. Dla twierdzenia „agregat A używa wyniku R” wskazuje dokładne A i R, producenta potwierdzenia, sposób pozyskania informacji, moment obserwacji oraz granicę odpowiedzialności producenta. Router może wiarygodnie wiedzieć, dokąd przekazał żądanie. Czytnik może wiedzieć, którą wersję odczytał. Punkt publikacji może wiedzieć, co faktycznie zatwierdził. Żaden z tych podmiotów nie zyskuje automatycznie wiedzy pozostałych.

Łańcuch skrótów wiąże kolejne rekordy z określonymi bajtami. Podpis może wiązać bajty z kluczem. Sprawdzenie roli może ustalać, jakie twierdzenia wolno danemu producentowi potwierdzać. Dopiero zestaw takich warunków tworzy kontrakt zaufania. Nie należy przechowywać wyłącznie końcowego pola „verified”, ponieważ po zmianie założeń nie da się odtworzyć, co właściwie zweryfikowano.

## Przypadek potwierdzony: pochodzenie w skończonym raporcie AOC

Raport E-AOC-01 zawiera oddzielne kontrole pochodzenia produktów i odpowiedzi na pytania, a także świadków różnic niewidocznych w zwykłym kanale [2]. W opublikowanym przykładzie identyczne zwykłe zapisy współistnieją z różnymi zadeklarowanymi wersjami komponentów. Osobne pola opisują routing, powiązania rodziców i weryfikację producenta. Samo zachowanie w logu kodu powodzenia nie zachowuje wszystkich tych relacji.

Raport potwierdza w swoim skończonym zakresie między innymi wiązanie producenta z komponentem oraz fakt, że poprawność częściowego łańcucha nie ustanawia pokrycia. Kontrola nazwy roli i kontrola integralności nie są tam traktowane jako wymienne. To wartościowy przykład projektowania typów dowodu: każdy mechanizm odpowiada na węższe pytanie, a ich połączenie nadal pozostaje zależne od założeń o zaufanym źródle.

Nie wyciągamy z tego ogólnego wniosku, że dowolny zapis o „AI” pozwala zidentyfikować naturę procesu. Raport jawnie ogranicza rozpoznanie do implementowanego kanału i skonfigurowanego zaufania. W książce wykorzystujemy potwierdzony rezultat strukturalnego sprawdzenia. Nie przeprowadzamy na jego podstawie nowej klasyfikacji rzeczywistych usług ani nie zamieniamy roli deklarowanej w uniwersalną własność zachowania.

## Wzorzec, wystąpienie i delta

Duże procesy mają powtarzalność, którą warto wykorzystywać. Schemat „odczytaj partycję, przelicz, oddaj wynik” można zapisać raz. Każde wystąpienie nadal wymaga parametrów: identyfikatora partycji, wersji danych, próby, tożsamości wykonawcy i powiązania z rezultatem. Delta opisuje odstępstwo konkretnego wystąpienia od przypiętego wzorca. Taki podział może ograniczać koszt reprezentacji bez gubienia wyjątków.

Słowo „delta” wymaga wskazania podstawy. Zapis „snapshot zmienił się na 18” nie mówi, czy punktem wyjścia była wersja 17, czy inna konfiguracja. Nie mówi także, których instancji zmiana dotyczyła. Każda delta potrzebuje wersji bazowej, zakresu i reguły zastosowania. Gdy baza nie pasuje, wynikiem powinien być konflikt albo żądanie kontekstu, a nie zgadywanie.

W 0n plik src/lion_polyhedral/protocol.py implementuje lokalny OfflineReducer, którego kontrakt rozdziela identyfikator wiadomości, bazową rewizję, nową rewizję, skrót zmian oraz powiązania kontekstu [3]. Powtórzenie tej samej zakończonej wiadomości nie ma ponownie zmieniać kandydata. Ten sam identyfikator z inną treścią oznacza kolizję. Brak wymaganego kontekstu daje needs_context, a zgodny kontekst pozwala ponowić tę samą wiadomość [4].

To nadal lokalny kontrakt prototypu. Nie ustanawia trwałego wykonania dokładnie raz w rozproszonym środowisku. Przypadek pokazuje natomiast, jak zapobiec nieuprawnionemu sklejeniu kilku znaczeń: duplikat dostarczenia, nowa próba, konflikt treści i uzupełnienie wiedzy otrzymują odmienne stany. Taki sam rozdział przydaje się przy analizie długich wsadów.

## Dwa konteksty, których nie wolno zamieniać

Kontekst współdzielony i jego projekcja odpowiadają na inne pytania. Pierwszy identyfikuje uzgodnioną podstawę. Druga identyfikuje to, co przedstawiono konkretnemu odbiorcy. Dwie projekcje tego samego zasobu mogą zawierać inne pola. Identyczny skrót projekcji nie dowodzi kompletności względem podstawy, jeśli nie określono funkcji projekcji.

Źródłowy test test_projection_is_not_interchangeable_with_shared_context w 0n sprawdza właśnie rozróżnienie tych powiązań [4]. Opisujemy asercję w kodzie; nie przypisujemy jej wykonania w pakiecie testów czasu opisanym dalej. Jest to celowe ograniczenie dowodowe. Wynik jednego zestawu testów nie powinien rozlewać się na sąsiednie moduły dlatego, że występują w tym samym repozytorium.

W modelu obserwowalności podobny problem powstaje przy streszczeniach. Skrót dokumentu źródłowego identyfikuje źródło, a skrót streszczenia identyfikuje jego konkretną treść. Aby użyć streszczenia jako dowodu zachowania odpowiedzi, trzeba znać pytania, dla których projekcję zakwalifikowano. Jedna ogólna etykieta „context verified” ukrywałaby ten warunek.

## Kontrprzykład: porządek pliku jako domniemana przyczyna

Załóżmy, że dwie próby kończą się w tej samej sekundzie, a kolektor zapisuje najpierw B, potem A. Jeśli agregator użył A, kolejność dostarczenia B→A nie dowodzi, że B spowodowało A ani że B weszło do wyniku. Dodanie dokładniejszych timestampów może zmniejszyć niepewność kolejności. Nie ustanawia relacji użycia.

Poprawne rozwiązanie dodaje dowód przyczynowy w miejscu, które zna wybór. Agregator wskazuje identyfikatory faktycznie przyjętych wyników. Czytnik wiąże wynik z wersją odczytu. Kolektor zachowuje oddzielnie czas odbioru. Relacje te można później wizualizować w porządku czasu, ale ich istnienie nie wynika z położenia na osi.

Potwierdzony test E-0N-01 obejmuje między innymi rozróżnienie deklarowanych zależności czasowych od relacji semantycznych i zawierania [5][6]. Wykonano 24 istniejące testy modułu temporal na dokładnym publicznym źródle; wszystkie zakończyły się powodzeniem. Wynik potwierdza zakres tych testów modelu. Wspiera dyscyplinę oddzielania typów relacji, nie dowodzi poprawności przyczynowego odtwarzania dowolnego procesu produkcyjnego.

## Co zachować przy zmianie słownika

Schemat relacji również ewoluuje. Wersja pierwsza może rozróżniać tylko „używa”, a druga rozdzielać odczyt, obliczenie i włączenie do agregatu. Migracja nie powinna udawać, że historyczny ogólny wpis zawiera wszystkie nowe szczegóły. Można zachować go jako relację o ograniczonej precyzji i wskazać, których pytań nie rozstrzyga.

Nowy schemat wymaga jawnego mapowania. Dla każdej migrowanej relacji zapisujemy źródłową wersję, regułę przekształcenia oraz informację, czy wynik jest dokładnym przeniesieniem, czy hipotezą. Jeżeli transformacja jest stratna, zachowujemy odwołanie do materiału pierwotnego. Zmiana nazwy pola nie może po cichu rozszerzać znaczenia wcześniejszego dowodu.

Podobnie łączenie tożsamości wymaga uzasadnienia. Dwa lokalne identyfikatory mogą opisywać ten sam logiczny obiekt, ale podobna nazwa nie ustanawia ich równoważności. Wprowadzamy odrębną relację mapowania, jej źródło i zakres obowiązywania. Jeśli później okaże się błędna, można wycofać mapowanie i przeliczyć zależne odpowiedzi, zachowując obie pierwotne historie.

Tak zaprojektowana ewolucja pozwala stopniowo zwiększać szczegółowość metastruktury bez przepisywania przeszłości. Starsze dane nadal mogą odpowiadać na węższe pytania. Nowsze zapewniają dodatkowe rozróżnienia, ale nie przenoszą swojej precyzji wstecz. To użyteczna zasada szczególnie wtedy, gdy instrumentację wdraża się etapami w istniejącym systemie.

## Warunek rozstrzygnięcia i aktualizacja wiedzy

Pytanie o pochodzenie jest rozstrzygnięte dopiero wtedy, gdy wymagany łańcuch relacji ma dokładne końce, odpowiednie wersje, akceptowalne źródła i właściwy zakres pokrycia. Trzeba także sprawdzić, czy nie istnieją nierozstrzygnięte konflikty istotne dla pytania. Dwa receipty wskazujące różne wersje tej samej próby nie powinny zostać arbitralnie uporządkowane regułą „ostatni wygrywa”.

Aktualizacja metastruktury zachowuje poprzednie wersje wiedzy. Nowy receipt może uzupełnić brak, podważyć wcześniejsze założenie albo ograniczyć zakres twierdzenia. W każdym przypadku zapisujemy, co się zmieniło i jakie odpowiedzi zależały od poprzedniego stanu. Historia umożliwia wtedy zarówno aktualne rozstrzygnięcie, jak i ocenę tego, co obserwator mógł wiedzieć wcześniej.

Produktem etapu jest mały słownik obiektów i relacji, przykładowy przebieg ze wszystkimi kluczami oraz reguły konfliktów, powtórzeń i unieważnień. Dobrze jest ręcznie odtworzyć z tego słownika odpowiedź na jedno rzeczywiste pytanie. Jeśli analityk musi dopowiadać, której wersji lub próby dotyczy krawędź, model nie jest jeszcze gotowy do automatyzacji.

## Ćwiczenie z rozwiązaniem

**Zadanie.** Partycja 43 ma dwie udane próby. Próba A czyta snapshot 17 i produkuje wynik R₁. Próba B czyta snapshot 18 i produkuje R₂. Agregat G deklaruje snapshot 18. Zaproponuj najmniejszy zestaw identyfikatorów i relacji pozwalający ustalić pochodzenie G. Następnie rozważ przypadek, w którym receipt B został dostarczony dwa razy.

**Rozwiązanie.** Potrzebujemy identyfikatora logicznej partycji, osobnych identyfikatorów A i B, dokładnych wersji snapshotów, identyfikatorów R₁ i R₂ oraz wersji G. Relacje odczytu łączą każdą próbę z rzeczywistym snapshotem; relacje produkcji łączą próby z wynikami. Manifest agregacji wskazuje, czy G użył R₁, R₂ czy obu wyników. Deklaracja snapshotu G pozostaje osobnym twierdzeniem, które można porównać z pochodzeniem.

Dwa dostarczenia receiptu B nie oznaczają dwóch odczytów. Zachowujemy jeden identyfikator zdarzenia i dwa zdarzenia dostarczenia albo deduplikujemy je według jawnego kontraktu. Gdy ta sama tożsamość receiptu ma różne bajty, zapisujemy konflikt. Warunek rozstrzygnięcia jest spełniony dopiero po ustaleniu faktycznego wejścia agregacji; sam wybór najnowszej próby byłby nieuzasadnionym wnioskiem. Przykład jest konstrukcją służącą sprawdzeniu schematu.

## Źródła przypięte do wersji

1. [Model artefaktu i tożsamości: specs/FOUNDATION.md, 0n@09e12648928c26bdfd46d57862b8f630b7c89d5d](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/specs/FOUNDATION.md).
2. [E-AOC-01: structural-proof.json, ai-observability-cyclometer@3126a7059e9420461f9697f35c01369f6e492d2b](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/current/structural-proof.json).
3. [OfflineReducer: src/lion_polyhedral/protocol.py, przypięty commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/src/lion_polyhedral/protocol.py).
4. [Kontrakty rewizji i kontekstu: tests/test_candidate.py, przypięty commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/tests/test_candidate.py).
5. [E-0N-01: wykonany zakres tests/test_studio_temporal.py, przypięty commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/tests/test_studio_temporal.py).
6. [Implementacja analizowanego modelu: src/lion_studio/temporal.py, przypięty commit 0n](https://github.com/DonkeyJJLove/0n/blob/09e12648928c26bdfd46d57862b8f630b7c89d5d/src/lion_studio/temporal.py). [Receipt wykonania E-0N-01](../evidence/0n-temporal/receipt.json) zapisuje polecenie, środowisko, skróty siedmiu plików, wynik 24/24 i niezmienność źródeł.
