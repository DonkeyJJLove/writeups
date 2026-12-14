# 07. Bezpieczne pomijanie

Pominięcie jest zobowiązaniem wobec określonego pytania. Obserwator ogranicza pracę, a jednocześnie zachowuje podstawę odpowiedzi, którą zadeklarował dostarczyć. Dlatego projektowanie zaczyna się od zdania „po tej redukcji nadal potrafimy ustalić…”, uzupełnionego nazwą obiektu, wersją, terminem i wymaganą dokładnością. Dopiero potem wybiera się kompresor, pamięć podręczną lub predyktor.

W tym rozdziale wyniki oznaczone identyfikatorami E-AOC i E-LOG pochodzą z publicznych zapisów wykonanych badań. Odczytaliśmy przypięte raporty i wskazane metadane CI; nie wykonaliśmy nowej kampanii na potrzeby książki. Konstrukcje dydaktyczne mają osobne oznaczenia. Rozdzielenie tych poziomów jest częścią samej metody: przykład dobrze zaprojektowanego testu nie zastępuje jego wyniku.

## 1. Cztery granice pomijania

Najłagodniejsza postać pominięcia dotyczy kontekstu modelu. System pozyskał rekord, sprawdził jego pochodzenie i zachował go w magazynie, lecz zamiast kolejnej kopii szczegółów przesłał analitykowi odwołanie do wspólnej ramki. Korzyść może obejmować rozmiar wejścia modelu i czas jego przetwarzania. Odczyt źródłowy, transport oraz kontrola rekordu zostały już wykonane i pozostają w rachunku.

Druga postać ogranicza ponowne obliczenia. Wynik zależy od określonych wersji danych; po nowym zdarzeniu przeliczamy tylko zależną część. Wymaga to indeksu zależności oraz reguły unieważnienia. Zwrócenie starej odpowiedzi z cache może być szybkie, lecz jego szybkość nie stanowi oszczędności przy zachowanej jakości, jeżeli zmieniło się wejście rozstrzygające.

Trzecia postać rzeczywiście unika odczytu. Zanim system pobierze szczegóły, dostępne świadectwo pozwala ustalić, że nie zmienią zadeklarowanej decyzji. Świadectwo może opisywać aktualną generację lub granice możliwych wartości. Trzeba ustalić, kto je wytwarza, jakie zależności obejmuje i ile kosztuje jego odświeżenie. Pobranie tych samych szczegółów przez pomocniczego obserwatora nie usuwa pracy całego układu.

Czwarta postać ogranicza emisję: szczegółowa telemetria nie powstaje. Powrót do pełnego logu po odkryciu błędu może być wtedy niemożliwy. Potrzebne są wcześniej wybrane przebiegi kontrolne i niezależna podstawa prawdy. Literatura weryfikacji niepełnych śladów opisuje niepewność powstającą przy lukach obserwacji [6]. W naszym kontrakcie uzupełnienie luki prognozą pozostaje prognozą, nawet gdy zwykle okazuje się trafne.

Każdy z czterech mechanizmów otrzymuje własny licznik, warunek poprawności i eksperyment. Wynik dotyczący jednego zakresu nie przenosi się automatycznie na następny.

## 2. Co dokładnie musi zachować świadectwo

Niech pełne dostępne wejście oznacza E, reprezentacja skrócona C(E), zachowane dane resztowe R, a dekoder D. Jeżeli sprawdzono dokładne odtworzenie D(C(E), R) = E, to zastosowanie tej samej deterministycznej funkcji do odtworzonego wejścia daje ten sam wynik. Jest to proste wynikanie z równości argumentów, a nie twierdzenie o dowolnym modelu językowym. Dwie różne prezentacje tej samej informacji mogą wywołać różne odpowiedzi LLM.

Warunek odtworzenia trzeba czytać w całości. Jeżeli R pozostaje w magazynie, sam skrócony prompt nie jest kompletnym archiwum. Koszt rozwinięcia odwołań oraz dostępność tego magazynu należą do kontraktu. Jeśli pytanie można rozstrzygnąć dopiero po odtworzeniu całego E, zachowano informację, lecz nie wykazano jeszcze taniego rozstrzygnięcia.

Możliwa jest również redukcja wystarczająca tylko dla wskazanej rodziny pytań. Agregat potwierdzający obecność wszystkich oczekiwanych identyfikatorów może wystarczyć do kontroli kompletności, ale nie do analizy treści poszczególnych wyników. Świadectwo powinno wskazywać tę granicę. Nowe pytanie wymaga sprawdzenia, czy mieści się w rodzinie zachowanych rozstrzygnięć.

Praktyczne pokwitowanie pominięcia wiąże pytanie, wersję polityki, granicę dostępnych danych, identyfikatory źródeł, reprezentację, zachowane różnice, wynik kontroli i sposób odzyskania szczegółów. Powinno też wymieniać zdarzenia unieważniające: nową wersję wejścia, zmianę schematu, utratę ciągłości lub brak źródła resztowego. Tak zapisany dokument pozwala zbadać konkretną decyzję bez zaufania do ogólnego zapewnienia, że kompresja jest bezpieczna.

Prognoza zbędności powstaje przed ujawnieniem przewidywanej obserwacji. Kontrola zgodności następuje później. Ich kolejność musi być zapisana. W przeciwnym razie można pomylić rozpoznanie znanego rekordu z przewidzeniem, że jego szczegóły okażą się zbędne.

### Świadectwo obowiązuje w określonym stanie

Załóżmy konstrukcyjnie, że indeks ma poprawną informację o wyniku w generacji g. Obserwator odczytuje indeks, a następnie inny komponent zmienia wejście. Samo zapamiętanie g nie mówi, czy późniejsza odpowiedź nadal dotyczy bieżącego procesu. Projekt powinien określić, czy odpowiadamy o zamkniętej migawce, czy o stanie aktualnym w chwili użycia odpowiedzi. Oba pytania są sensowne, lecz wymagają innych dowodów.

Dla migawki wystarcza zachowanie jej tożsamości i kompletnego zakresu. Dla odpowiedzi wykorzystywanej przy późniejszym zatwierdzeniu trzeba jeszcze sprawdzić aktualność właściwych zależności w punkcie tego zatwierdzenia. Jeżeli takie związanie nie istnieje, zapisujemy ograniczenie czasowe. Nie przedłużamy ważności świadectwa na podstawie samego braku nowego komunikatu.

Podobnie działa odzyskiwanie danych resztowych. Pokwitowanie powinno określać format, lokalizator i skrót konkretnego obiektu, a także zachowanie przy jego niedostępności. Pobranie innego obiektu o tej samej nazwie nie jest odtworzeniem poprzedniego wejścia. Usunięcie reszty po okresie retencji może zakończyć możliwość późniejszego audytu, nawet jeśli dawny test rekonstrukcji był poprawny. Taką zmianę trzeba ujawnić jako zmianę dostępności dowodu. To praktyczna granica między zachowaniem informacji w czasie testu a zobowiązaniem do jej późniejszego udostępnienia.

## 3. Wykonany przykład: skrócenie kontekstu z zachowaniem rekonstrukcji

Przypadek E-AOC-06 pochodzi z AI Observability Cyclometer. Raport ośmiu warunków znajduje się w publicznym archiwum pod przypiętym commitem 3126a7059e9420461f9697f35c01369f6e492d2b, w pliku wskazanym w bibliografii [1]. Wykonany kod miał commit 714aa163a635454c1a1762a7c441ea326d3b04dc. Odczyt metadanych potwierdził zakończenie runu 49176246871 i zadania 151278332487 statusem success, w tym kroku pomiaru ośmiu warunków [2]. Są to zatem zachowane wyniki uruchomienia, nie same definicje testów.

W warunku stabilnego powtórzenia użyto 120 syntetycznych zdarzeń. Pełny kontekst zajmował 38 969 bajtów, a kontekst predykcyjny 9471 bajtów. Wskaźnik redukcji około 75,70% jest przeliczeniem tych rozmiarów. Raport wykazuje 114 prognoz zgodnych z ramką i sześć abstencji. Jednocześnie pokazano osiem zdarzeń w pełnej postaci, a szczegóły 112 pominięto w kontekście. Liczba prognoz nie jest więc liczbą pominięć.

Kod wiąże ramki z dokładną treścią oraz zachowuje wystąpienia, sekwencje i dane resztowe. Zapisuje prognozę przed aktualizacją historii. Dopiero po sprawdzeniu rzeczywistego rekordu rozstrzyga, czy zachodzi certyfikowane powtórzenie [3]. Taka kolejność chroni przed sytuacją, w której deklarowana skuteczność predyktora pochodzi z obejrzenia bieżącego zdarzenia przed wydaniem prognozy.

Zakres wyniku jest wąski i użyteczny. Testy integralności ośmiu warunków przeszły; dotyczyły rzeczywistych funkcji percepcji pracujących na syntetycznych zdarzeniach. Nie wykonano w tej macierzy wywołań LLM. Zmierzono rozmiar serializowanego kontekstu, a nie tokeny modelu, koszt energii czy skuteczność operacyjną analityka.

W tym samym raporcie dokładna deduplikacja stabilnego przypadku zajmowała 8679 bajtów. Dawała zatem mniejszą reprezentację niż wariant predykcyjny. Zachowanie danych i redukcja względem pełnego kontekstu nie wystarczają do ogłoszenia przewagi nad mocnym prostym konkurentem. To rozróżnienie powinno znaleźć się w pokwitowaniu, zanim wynik trafi do opisu produktu.

## 4. Dlaczego zero pominięć może być poprawnym wynikiem

W warunku zmieniającej się wersji pełny i wybrany kontekst miały po 40 539 bajtów. Wszystkie 120 zdarzeń zachowano, nie wykonano prognoz, a powodem powrotu do pełnego kontekstu był brak certyfikowanego powtórzenia. Podobny wynik wystąpił przy zmiennym identyfikatorze śladu i nieregularnych odstępach czasu [1].

Nie należy poprawiać takiego wyniku przez usunięcie wersji z definicji ramki bez ponownego zbadania kontraktu pytań. Wersja może stanowić właśnie różnicę, którą obserwator ma wykrywać. Obniżenie kosztu przez usunięcie rozstrzygającego pola zmienia zadanie.

Dodatkowy sprawdzony przypadek E-AOC-03 obejmował 24 przepływy z rzeczywistymi zmianami w laboratoryjnym silniku. Pełny i wybrany kontekst miały łącznie po 1 783 889 bajtów; liczby prognoz i pominiętych zdarzeń wynosiły zero [4]. Integralność przeszła kontrolę, oszczędność nie wystąpiła. Kontrakt powinien dopuszczać taki rozdzielony werdykt zamiast wymagać jednego korzystnego słowa dla całego eksperymentu.

## 5. Kontrprzykład: zgodność z pełnym wariantem nie oznacza poprawności

W E-LOG-01, publicznym raporcie HDFS, wariant redukujący pracę i pełna decyzja referencyjna zgodziły się na wszystkich 14 312 ocenianych jednostkach. W klasach referencyjnych zapisano odpowiednio zero rozbieżności na 14 091 i na 221 jednostkach. Licznik odczytów dostawcy zmalał z 219 037 do 117 591 [5].

Ten sam raport zawiera jednak 59 wyników fałszywie ujemnych wśród 221 dodatnich etykiet. Redukcja zachowała również błędy pełnego wariantu. Nie ma tu sprzeczności: porównanie sposobów obliczania odpowiedzi oraz porównanie odpowiedzi z etykietą badają inne własności.

W praktyce potrzebujemy dwóch tablic. Pierwsza opisuje rozbieżności między kandydatem a pełnym przeliczeniem. Druga opisuje jakość obu względem niezależnej prawdy. Dopiero ich wspólna interpretacja pozwala powiedzieć, czy zaoszczędzono pracę przy akceptowalnym wyniku. Także jednostka kosztu wymaga uwagi: odczyt liczony przez dostawcę benchmarku nie jest automatycznie operacją dyskową ani pomiarem ograniczonej emisji logów produkcyjnych.

## 6. Procedura kwalifikowania konkretnego pominięcia

Zespół najpierw zamraża pytanie i pełny wariant referencyjny. Ustala, które fakty mogą zmienić odpowiedź i skąd pochodzi prawda do oceny. Następnie wybiera jeden rodzaj oszczędności. Łączenie od razu skrócenia promptu, cache i wyłączania telemetrii utrudnia rozpoznanie przyczyny ewentualnego błędu.

Kolejny krok buduje kontrprzykłady. Dwa podobne przebiegi powinny różnić się rozstrzygającym polem, brakującym elementem lub wersją. Kandydat ma zachować różnicę albo jawnie przejść do pełnej obserwacji. Sprawdzamy również przypadek bez redundancji, aby system mógł odmówić pominięcia bez utraty danych.

Potem porównujemy dokładne odpowiedzi na tym samym prefiksie informacji. Pełny wariant nie może korzystać z późniejszego dowodu, którego kandydat jeszcze nie otrzymał. Osobno oceniamy wszystkie odpowiedzi względem prawdy referencyjnej. Zapisujemy także awarie odtwarzania, brakujące reszty, przekroczenia budżetu i odpowiedzi wydane po terminie.

Audyt obejmuje pominięcia bez alarmu. Wybór przypadków do pełnej kontroli następuje przed poznaniem wyniku i niezależnie od pewności predyktora. Inaczej badanie oglądałoby przede wszystkim błędy już zauważone przez system. Przy nierównym losowaniu zachowujemy informację, z jakim prawdopodobieństwem kontrolowano poszczególne klasy.

Na końcu sumujemy koszt świadectw, reprezentacji, niezależnej kontroli i powrotów do pełnego przetwarzania. Weryfikator może być mały, ale jego praca nie jest bezkosztowa. Kwalifikacja dotyczy konkretnej polityki pomijania, wersji danych i zakresu pytań, a nie ogólnej zdolności programu do kompresji.

Warto rozdzielić również przyczyny odmowy. Brak powtórzenia oznacza, że nie znaleziono podstawy redukcji. Uszkodzone świadectwo oznacza, że nie można zaufać sprawdzeniu. Przekroczony limit oznacza brak zasobu potrzebnego do kontynuacji. Te trzy zdarzenia mogą prowadzić do podobnego zachowania, lecz wymagają innych poprawek. Większy cache nie naprawi niepoprawnego źródła, a dokładniejszy predyktor nie przywróci utraconego obiektu resztowego.

W raporcie pozostawiamy także przypadki, w których uruchomiono odtwarzanie, lecz nie ukończono go przed terminem. Inaczej mechanizm wydaje się tani dlatego, że pominięto koszt jego najtrudniejszych odpowiedzi. Zestawienie powinno pozwolić przejść od zbiorczego licznika do pojedynczego pokwitowania, a następnie do danych i wersji algorytmu, które wyjaśniają rezultat.

## 7. Warunek rozstrzygnięcia

Wynik PASS wymaga spełnienia uprzednio ustalonego kontraktu zachowania odpowiedzi, jakości względem prawdy, aktualności i budżetu. Dla dokładnej redukcji pojedynczy potwierdzony przypadek utraty wymaganej różnicy obala deklarowaną gwarancję. Wynik FAIL powinien wskazywać naruszone pytanie i świadectwo, nie tylko liczbę błędów.

Wynik INCONCLUSIVE stosujemy, gdy brakuje podstawy prawdy, nie można odzyskać pominiętego zakresu, nie zmierzono obowiązkowego składnika kosztu albo zebrane dane nie rozstrzygają przyjętego kryterium. Brak ujawnionego błędu w nigdy niekontrolowanej klasie nie zmienia tego statusu na PASS.

Możliwe są wyniki częściowe: integralność PASS, koszt FAIL; zgodność z referencją PASS, jakość zadania FAIL. Takie pokwitowanie lepiej prowadzi dalszą pracę niż zbiorcza etykieta sukcesu. Pokazuje, czy trzeba poprawić obserwację, klasyfikator, reprezentację, czy sam rachunek kosztów.

## 8. Ćwiczenie z rozwiązaniem

**Konstrukcja dydaktyczna, bez wykonanego pomiaru.** Obserwator ma potwierdzić, że agregator przyjął dokładnie wyniki z zatwierdzonego manifestu. W pamięci zachowuje liczbę wyników, wspólny schemat i token generacji. Chce pominąć szczegółowe identyfikatory. Rozważ dwa zbiory o tej samej liczebności: w pierwszym każdy wymagany wynik występuje raz; w drugim jeden wynik jest powtórzony, a innego brakuje. Czy proponowany agregat wystarcza?

Rozwiązanie zaczyna się od pytania, a nie od rozmiaru danych. Oba zbiory dają tę samą liczebność, lecz wymagają różnych odpowiedzi. Redukcja nie zachowuje więc zadeklarowanego rozstrzygnięcia. Wspólny schemat nie naprawia luki, a token bez powiązania z właściwym zakresem jedynie wersjonuje niepełną informację.

Poprawka może zachować dokładny zbiór identyfikatorów z kontrolą unikalności albo wiarygodne świadectwo porównania z wersjonowanym manifestem. Trzeba powiązać je z rzeczywiście przyjętymi wynikami. Jeżeli świadectwo wymaga pełnego odczytu przy każdej analizie, uzyskamy być może mniejszy prompt, ale nie uniknięcie odczytów.

Druga część ćwiczenia wykorzystuje już opublikowane liczby E-AOC-06. Oblicz różnicę między kontekstem predykcyjnym 9471 bajtów a deduplikacją 8679 bajtów. Wynosi ona 792 bajty, czyli około 9,13% rozmiaru deduplikacji. Jest to arytmetyka z pomiarów, nie nowy eksperyment. Odpowiedź „predykcja zmniejszyła kontekst o około trzy czwarte” pozostaje prawdziwa względem pełnego wariantu, ale nie rozstrzyga porównania z deduplikacją. Pełne pokwitowanie musi zachować obie podstawy porównania.

## Bibliografia i przypięte źródła

1. **E-AOC-06.** DonkeyJJLove/ai-observability-cyclometer, commit **3126a7059e9420461f9697f35c01369f6e492d2b**, [validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json). Publiczny zapis ośmiu prób, nie nowa reprodukcja.
2. To samo repozytorium, [run 49176246871, job 151278332487](https://github.com/DonkeyJJLove/ai-observability-cyclometer/actions/runs/49176246871/job/151278332487); head **714aa163a635454c1a1762a7c441ea326d3b04dc**, completed/success. [Przypięte pokwitowanie CI](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/ci-verification.json).
3. Kod wykonanego stanowiska, commit **714aa163a635454c1a1762a7c441ea326d3b04dc**, [ai_observatory/perception.py](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/714aa163a635454c1a1762a7c441ea326d3b04dc/ai_observatory/perception.py).
4. **E-AOC-03.** To samo publiczne archiwum, commit **3126a7059e9420461f9697f35c01369f6e492d2b**, [validation/evidence/adaptive-lab/docker-49176246871/run/summary.json](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3126a7059e9420461f9697f35c01369f6e492d2b/validation/evidence/adaptive-lab/docker-49176246871/run/summary.json).
5. **E-LOG-01.** DonkeyJJLove/do-t-log-observatory, commit **1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a**, [evidence/hdfs-scores.json](https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-scores.json).
6. Ezio Bartocci, Radu Grosu, [Monitoring with uncertainty, wersja v1](https://arxiv.org/abs/1308.5329v1), EPTCS 124, 2013, s. 1–4. Źródło teoretyczne dotyczące luk obserwacji; nie kwalifikacja opisywanego produktu.

