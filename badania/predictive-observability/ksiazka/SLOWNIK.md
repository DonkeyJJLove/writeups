# Słownik operacyjny

Definicje określają użycie pojęć w tej książce. Przy przeniesieniu metody do konkretnej domeny należy dopisać jej obiekty, pytania i źródła. Słownik nie zastępuje kontraktów projektów ani nie nadaje wspólnego znaczenia wszystkim terminom występującym w ich historii.

## Obserwacja i pytanie

**Obiekt.** Byt, do którego odnosi się decyzja: dokument, wersja wejścia, próba zadania, artefakt, czujnik lub publikacja. Obiekt potrzebuje tożsamości i zakresu życia. Sama nazwa tekstowa może być niewystarczająca, gdy różne generacje współdzielą etykietę.

**Wersja.** Rozróżnienie stanów jednego obiektu istotne dla pytania. Dwie wersje mogą mieć taki sam kształt i odmienne znaczenie operacyjne. Reprezentacja zachowująca strukturę nie może usuwać wersji, jeżeli decyzja zależy od aktualności wejścia.

**Wystąpienie.** Konkretne związanie ról wzorca z obiektami, wersjami, czasem i źródłami. Dwie partycje mogą współdzielić wzorzec obliczenia, lecz nadal wymagają osobnych wiązań. Wystąpienie zapobiega utożsamieniu podobieństwa schematu z tożsamością wykonania.

**Próba.** Jedno wykonanie zadania, które może być ponowione. Odrzucona próba i przyjęty wynik mają odmienne znaczenie dla skutku. Analiza powinna wskazać, która próba wytworzyła artefakt rzeczywiście wykorzystany później.

**Zdarzenie.** Zarejestrowana zmiana lub czynność z określonym źródłem i czasem. Zdarzenie opisujące zamiar nie jest zdarzeniem zatwierdzenia. Sposób interpretacji wynika z kontraktu producenta oraz zakresu instrumentu.

**Relacja typowana.** Zależność o jawnym znaczeniu, na przykład „odczytał wersję”, „wytworzył artefakt”, „przyjął do agregatu” albo „zatwierdził publikację”. Krawędź graficzna bez określonej semantyki nie pozwala ustalić skutku jej zmiany.

**Pytanie operacyjne.** Pytanie, którego odpowiedź zmienia dozwolone postępowanie przed użytecznym terminem. Określa dziedzinę odpowiedzi, zakres obiektów, źródło oceny i koszt błędu. „Czy widać anomalię?” zwykle wymaga doprecyzowania, zanim stanie się takim kontraktem.

**Granica obserwowalności.** Ograniczenie wynikające z materiału dostępnego obserwatorowi dla danego pytania i chwili. Jeśli dwa wymagające różnych odpowiedzi przebiegi dają to samo wejście, samo przetwarzanie tego wejścia nie dostarcza brakującego rozróżnienia.

**Para nierozróżnialna.** Dwa przebiegi o identycznych obserwacjach w zadanym punkcie odcięcia, lecz różnych odpowiedziach referencyjnych. Jej zadaniem jest wskazać brak informacji. Podobieństwo dwóch wybranych linii logu nie wystarcza do wykazania równości całego wejścia.

**Włókno obserwacji.** Zbiór stanów lub przebiegów, które odwzorowanie obserwacji przedstawia tak samo. Jeżeli odpowiedź na pytanie jest różna wewnątrz jednego włókna, ta projekcja nie rozstrzyga pytania w całej rozpatrywanej dziedzinie.

## Model, struktura i znaczenie

**Metastruktura.** Wersjonowana organizacja obiektów, relacji, wzorców i zależności między obserwacjami, umożliwiająca odpowiadanie na określone pytania. Może zawierać relacje pomiędzy reprezentacjami. Jej wartość wymaga wskazania zachowanych pytań oraz kosztu utrzymania.

**Metaprzestrzeń.** Przestrzeń modelowania struktur, relacji i ich wariantów. W zastosowaniu 0n pomaga organizować hipotezy oraz analizować konsekwencje modelowe. Położenie elementu w geometrii nie zastępuje źródłowego dowodu zależności wykonawczej.

**Metamapowanie.** Jawne odwzorowanie między strukturami lub poziomami reprezentacji, z określeniem, co zachowuje i co gubi. Powinno umożliwiać powrót od twierdzenia do obiektów źródłowych. Podobny wygląd dwóch map nie ustanawia równoważności semantycznej.

**Abstrakcja.** Reprezentacja pomijająca część szczegółów. Jej poprawność jest względna wobec pytań, które ma zachować. Abstrakcja wystarczająca do sprawdzenia kompletności może być niewystarczająca do odtworzenia kolejności albo wersji wejść.

**Niezmiennik.** Własność zachowana przez określoną klasę dopuszczonych transformacji lub przebiegów. Trzeba podać tę klasę i warunki. Powtarzalny wzór w danych może być kandydatem na niezmiennik, lecz nie otrzymuje tego statusu bez sprawdzenia zakresu.

**Cyklometr.** W kontekście projektów książki mechanizm porównujący struktury i niezmienniki relacji, a w określonych implementacjach wspierający reprezentację lub selekcję obserwacji. Nazwa nie oznacza jednego uniwersalnego algorytmu ani automatycznego dowodu redukcji pracy.

**Wzorzec.** Wspólny opis ról i zależności wielu wystąpień. Pozwala ograniczyć powtarzanie schematu. Nie usuwa potrzeby zachowania indywidualnych identyfikatorów, wersji i faktów, od których zależy odpowiedź.

**Delta.** Zmiana względem wskazanej wersji stanu lub wzorca. Bez referencji do bazy nie wiadomo, co oznacza. Delta może być mała tekstowo i mieć duży zakres zależnych skutków.

**Osiągalność.** Istnienie drogi w zadanym grafie. Pomaga wyznaczać możliwy zakres wpływu, lecz nie dowodzi wykonania wszystkich osiągalnych skutków. Rzeczywisty wpływ wymaga informacji o aktywnych zależnościach i przebiegu wykonania.

**Kontrfakt.** Odpowiedź dotycząca kontrolowanej zmiany warunku lub interwencji. W modelu jest wynikiem tego modelu. W badaniu wykonawczym wymaga porównywalnego przebiegu kontrolnego. Hipotetyczny komentarz modelu językowego nie zastępuje takiego porównania.

## Dowód i czas

**Deklaracja.** Twierdzenie źródła o zamiarze, stanie lub wykonaniu. Może mieć potwierdzone pochodzenie, a nadal niepotwierdzoną treść. Podpisana deklaracja nie staje się pomiarem rzeczywistego skutku.

**Pomiar.** Wynik określonego instrumentu wraz z jego zakresem. Powinien wskazywać, co i kiedy instrument mógł zaobserwować. Błąd czujnika, parsera lub synchronizacji należy do modelu pomiaru.

**Pochodzenie.** Łańcuch powiązań pomiędzy źródłami, przetworzeniami i wynikiem. Obejmuje wersje oraz rzeczywiście wybrane wejścia. Lista plików o podobnych nazwach nie dowodzi, że dany artefakt z nich powstał.

**Aktualność.** Ważność twierdzenia względem bieżących zależności i chwili zastosowania. Stary, poprawnie uwierzytelniony pomiar może być nieaktualny. Aktualność wymaga określenia zdarzeń unieważniających i granicy między obserwacją a skutkiem.

**Kompletność.** Zgodność dostępnego zakresu z niezależnie określonym zakresem oczekiwanym. W procesie partycyjnym dotyczy tożsamości elementów, nie tylko liczby rekordów. Manifest utworzony wyłącznie z dostarczonych danych może ukryć brakujące elementy.

**Punkt odcięcia obserwacji.** Chwila wyznaczająca, które informacje mogły wejść do decyzji. Późniejsze dane mogą poprawić ocenę historyczną, lecz nie dowodzą, że obserwator dysponował nimi wcześniej.

**Czas dostępności.** Chwila, w której informacja faktycznie stała się dostępna badanemu obserwatorowi. Może różnić się od czasu zdarzenia i zapisu w źródle. Różnica obciąża end-to-end czas reakcji.

**Świadectwo.** Artefakt wiążący twierdzenie z warunkami, źródłami i procedurą weryfikacji. Musi mieć nazwany zakres. Świadectwo zachowania decyzji nie jest automatycznie świadectwem jej prawdziwości.

**Receipt / pokwitowanie.** Zapis konkretnego wykonania albo etapu procedury. Zawiera tożsamość wejść, wersję, komendę lub działanie, wynik i referencje do pomiarów. Sam poprawny kod wyjścia nie ustanawia kwalifikacji wszystkich hipotez projektu.

## Selekcja i adaptacja

**Redukcja kontekstu.** Przekazanie modelowi krótszej reprezentacji wcześniej pozyskanej informacji. Mierzy się rzeczywisty kontekst i wynik zadania. Nie wynika z niej pominięcie odczytu źródła.

**Pominięcie odczytu.** Rzeczywiste niepobranie części danych. Wymaga aktualnej podstawy decyzji o zbędności oraz rozliczenia kosztu świadectwa i powrotu do pełnego odczytu. Odczyt wykonany przez pomocniczy komponent nadal jest pracą całego układu.

**Ograniczenie emisji.** Rezygnacja z wytworzenia części szczegółowej telemetrii. Ma inny zakres ryzyka niż skrócenie istniejącego zapisu, ponieważ materiał może nie być później odzyskiwalny. Wymaga odrębnego planu audytu.

**Prognoza.** Wynik zapisany przed ujawnieniem przewidywanej obserwacji. Ocenia się go po udostępnieniu niezależnej odpowiedzi. Prognoza trafna po aktualizacji nie dowodzi, że wcześniejsza decyzja korzystała z tej samej wiedzy.

**Adaptacja.** Dozwolona, wersjonowana zmiana pamięci lub polityki na podstawie dostępnych doświadczeń. Zakres aktualizacji jest częścią kontraktu. Zmiana progów lub etykiet po zobaczeniu wyniku wymaga jawnego rozliczenia.

**Checkpoint.** Migawka stanu obserwatora po określonej ekspozycji. Pozwala porównać rozwój na równych próbach. Checkpointy jednego strumienia są powiązane i nie tworzą samodzielnych niezależnych replik.

**Dryf.** Zmiana warunków istotnych dla ważności modelu, świadectwa albo kwalifikacji. Może dotyczyć schematu, topologii, źródła, czasu lub rozkładu przypadków. Skuteczna obsługa wymaga rozpoznania właściwego rodzaju zmiany.

**Rewalidacja.** Ponowne sprawdzenie twierdzeń, których zależności uległy zmianie. Może być lokalna, jeśli zakres zależności jest kompletny i wiarygodny. Sam brak wpisu w indeksie nie dowodzi, że twierdzenie jest niezależne od zmiany.

**Fallback.** Zarejestrowana odpowiedź na utratę warunków selekcji lub rozstrzygnięcia: dodatkowy odczyt, pełna obserwacja, ograniczone wstrzymanie albo nierozstrzygnięcie. Jego koszt, czas i skutki wchodzą do oceny systemu.

## Ocena i publikacja

**Prawda referencyjna.** Niezależna podstawa oceny odpowiedzi, odpowiednia dla zadania. Może pochodzić z wykonania, pomiaru albo jawnego modelu. Zgodność z prawdą modelową nie przenosi się automatycznie na środowisko zewnętrzne.

**Jednostka niezależna.** Jednostka, na której plan opiera niezależne powtórzenie i wnioskowanie. Może być całym strumieniem, sesją lub konfiguracją. Liczba zdarzeń wewnątrz jednostki opisuje jej rozmiar, nie liczbę niezależnych eksperymentów.

**Zachowanie decyzji.** Zgodność odpowiedzi reprezentacji skróconej z nazwanym obserwatorem pełnym. Może być dokładna w zadeklarowanej dziedzinie, mimo że oba obserwatory popełniają te same błędy wobec etykiety.

**Przewaga operacyjna.** Spełnienie zarejestrowanej reguły porównania rzeczywistych skutków, terminów, zakresu i użyteczności względem określonego konkurenta. Nie oznacza jedynie lepszego komentarza po zdarzeniu.

**Przewaga kosztowa.** Niższy zmierzony koszt przy wymaganej jakości, terminie i zakresie. Wymaga pełnej granicy rachunku oraz właściwej bramki niegorszości. Krótszy prompt może współistnieć z wyższym całkowitym kosztem.

**Kwalifikacja.** Werdykt dla określonej wersji, populacji, warunków i twierdzenia, uzyskany według wcześniej ustalonej reguły. Może wygasnąć po zmianie zależności. Nie jest uniwersalnym certyfikatem nazwy projektu.

**Odtworzenie.** Ponowne wykonanie wskazanej procedury na przypiętych źródłach i wejściach. Trzeba rozróżniać ponowne policzenie raportu, wykonanie testu kodu i powtórzenie eksperymentu domenowego. Każde ma inny zakres.

**Transfer.** Zastosowanie metody poza zakresem, na którym ją rozwijano lub kwalifikowano. Wymaga jawnego mapowania obiektów, etykiet, instrumentacji i kosztów oraz nowego sprawdzenia. Negatywny transfer jest wynikiem, który ogranicza dopuszczalne twierdzenie.

## Źródła definicji

[Metodologia wspólna](../METODOLOGIA.md), [karty warsztatu](../WARSZTAT.md) i [kontrakt kwalifikacji](../KWALIFIKACJA.md) określają lokalne użycie pojęć. Rozdziały 01–20 podają zastosowania i źródła domenowe. [Katalog dowodów](../evidence/catalog.json) wiąże definicje użyte przy wynikach z konkretnymi artefaktami.

[Spis treści książki](README.md).
