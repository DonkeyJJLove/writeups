# 15. Cyklometr sensorowy: dodatkowa obserwacja ma cenę i zakres ważności

## 15.1. Diagnoza składa się z kilku pytań

W układzie hydraulicznym trzeba odróżnić zmianę procesu od zmiany wskazania czujnika. Nie wystarczy wykryć niespójność. Trzeba jeszcze ustalić, czy dotyczy PS1, PS2, innego elementu, czy pozostaje nierozstrzygnięta, a równolegle rozpoznać przeciek. To zadanie dobrze pokazuje, dlaczego struktura analityczna powinna przechowywać osobne hipotezy i osobne dowody dla każdego składnika diagnozy.

Studium wykorzystuje publiczne repozytorium `DonkeyJJLove/do-t-semantic-cyclometer` w commicie `98762b6fcec335c9ca3340ed5956e42c76e6fe48`. Przeczytano protokoły, wyniki A/B/C, kod późnego potwierdzenia, tabele przypadków i raporty zewnętrzne. Niezależnie sprawdzono zgodność głównych wyników C16C pomiędzy JSON, panelami, kohortami i macierzą przypisań. Ponownie zliczono także predykcje Teksasu po połączeniu z osobnym kluczem. Nie wykonywano nowego treningu ani pomiarów fizycznych.

Dane podstawowe pochodzą ze stanowiska hydraulicznego UCI. Źródło opisuje powtarzane cykle obciążenia trwające 60 sekund oraz pomiary ciśnień, przepływów i innych wielkości. W badaniu cyklometru etykiety przecieku pochodzą z danych stanowiska. Rozkalibrowanie pojedynczego czujnika zasymulowano przez zmianę jego wskazań. Tych dwóch rodzajów prawdy nie należy przedstawiać jako identycznych interwencji fizycznych. [UCI] [SEM-REPORT]

Praktyczny cel brzmi więc: dla zadeklarowanego zakresu zmian wskazań i warunków pracy dobrać obserwacje, które pozwolą jednocześnie ograniczyć fałszywe alarmy, wykryć zmianę i poprawnie przypisać źródło. Każde ograniczenie zakresu musi pozostać widoczne w karcie zastosowania.

## 15.2. Kontrakt diagnozy i konstrukcja próby

Podstawowy stan opisuje para: brak dodatkowego błędu albo błąd PS1/PS2 oraz brak przecieku albo przeciek. Daje to sześć stanów głównych. Odpowiedź „alarm, źródło nierozstrzygnięte” ma własne znaczenie. Nie jest poprawnym wskazaniem czujnika, ale pozostaje alarmem przy liczeniu fałszywych powiadomień. Dzięki temu model nie poprawia sztucznie swoistości przez przeniesienie błędów do etykiety niepewności. [SEM-PROTOCOL]

Do modelowania wykorzystano 1207 cykli TRAIN, a do kalibracji również 180 cykli TUNE. Główna ocena rozwojowa obejmuje 419 cykli z dwóch innych nastaw. Dane DEVELOPMENT były znane z wcześniejszego programu badawczego. Nowe losowanie rozmieszczenia zaburzeń po zamrożeniu modelu daje świeży przydział, lecz nie zamienia tych samych fizycznych cykli w nową instalację. Rezerwy CERTIFICATION i FINAL pozostały zamknięte. [SEM-REPORT]

Wejście modelu zawiera dopuszczone pomiary. Kanał zaburzony, znak i wielkość zmiany, czysty odpowiednik oraz klucz pozostają po stronie oceniającej. Predykcje są zapisywane przed połączeniem z kluczem. W C16C późniejsze okno trafia do procesu predykcyjnego dopiero po zgłoszeniu żądania. Ten ostatni element odróżnia realny wybór obserwacji w interfejsie badania od obliczania maski na danych, które model już wcześniej otrzymał. [SEM-PROTOCOL-C] [SEM-WORKER]

Dla nowej instalacji trzeba dodatkowo ustalić, które kanały są pomocnicze, jakie mają częstotliwości i kiedy ich próbki są dostępne. Kanał nazwany „świadkiem” nadal może ulec awarii. Jego rola w modelu nie ustanawia niezależności fizycznej ani gwarantowanej jakości.

## 15.3. Przypadek pierwszy: brak fałszywych alarmów może kosztować czułość

Wariant A potwierdza zmianę poprzez zgodność relacji w jednym oknie. Na własnej głównej próbie nie zgłasza fałszywego alarmu w 140 przypadkach bez dodatkowego błędu czujnika. Jednocześnie pomija 50 z 279 przypadków zmienionych wskazań. Pełną diagnozę uzyskuje w 363/419 cykli, około 86,63%. [E-SEM-01]

Ten wynik pokazuje, dlaczego samo spełnienie limitu FPR nie kończy kwalifikacji. Konserwatywne wymaganie zgodności kilku sygnałów może odrzucać zarówno fałszywe podejrzenia, jak i rzeczywiste zmiany mieszczące się słabo w wybranych relacjach. Próg należy więc oceniać równocześnie przez liczniki fałszywych alarmów, przeoczeń i poprawnej pełnej diagnozy.

Własne badanie powinno zachować taki wariant jako kontrolę. Usunięcie go z publikacji po powstaniu lepszego następcy ukryłoby koszt pierwszej decyzji konstrukcyjnej. Pozostawienie wyniku pozwala sprawdzić, czy następny etap rzeczywiście pozyskał nową informację, czy jedynie przesunął równowagę między dwoma rodzajami błędów.

W cyklometrze główne próby A, B i C mają różne świeże przydziały. Nie wolno odejmować ich wyników i nazywać różnicy w pełni sparowanym efektem. Wspólne porównanie zapewniają osobno zachowane panele historyczne i powtórzenia przydziałów. To ważne szczególnie wtedy, gdy główny licznik błędów jest niewielki. [SEM-REPORT]

## 15.4. Przypadek drugi: nowe kanały poprawiają wykrywanie, lecz nie kończą pracy

Wariant B dodaje PS3 i FS1 do konstrukcji obserwacyjnej. Oddzielny detektor przecieku nie korzysta ze wskazań podejrzanych PS1/PS2. Na własnej próbie B wykrywa wszystkie 279 zmian, ale zgłasza pięć fałszywych alarmów na 140 nominalnych przypadków. To FPR około 3,57%, powyżej ustalonego limitu 3%. Pełna diagnoza jest poprawna w 411/419 cykli. [E-SEM-02] [SEM-REPORT]

Wynik jest wyraźnie lepszy w pewnych wymiarach, lecz nie spełnia wszystkich warunków. Nie należy zaokrąglać 3,57% do korzystnego opisu „około 3%”. Z punktu widzenia zamrożonej bramki pięć pomyłek ma konkretne znaczenie. Jednocześnie brak przeoczeń pozostaje obserwowanym wynikiem, który warto zachować jako punkt wyjścia dla kolejnego eksperymentu.

Dalsza konstrukcja nie polega na dobieraniu kolejnego progu do znanych niekorzystnych wierszy. Hipoteza C wykorzystuje nową fazę pracy: trwały błąd wzmocnienia powinien zachować kierunek również w późniejszym oknie. Późniejsze próbki dostarczają innej informacji o tym samym cyklu. To zmienia zarówno przestrzeń dowodu, jak i dostępny czas decyzji. [SEM-PROTOCOL-C]

W praktycznej analizie taka decyzja powinna być zapisana wprost: „kupujemy późniejszą obserwację, aby rozstrzygnąć wczesne podejrzenie”. Bez tego łatwo przypisać całą poprawę nowemu algorytmowi, pomijając fakt, że otrzymał więcej danych i dłuższy termin.

## 15.5. Przypadek trzeci: potwierdzenie C16C

C16C zachowuje wczesną regułę B i jej rozstrzygnięcie o przecieku. Jeśli po 12 sekundach nie ma podejrzenia ciśnieniowego, kończy obserwację. Jeśli podejrzenie istnieje, pobiera okno [12,24) s. Późne odwzorowania uczono oddzielnie. Końcowe wskazanie pojedynczego czujnika wymaga zgodności kierunku utrzymującej się zmiany; potwierdzona niespójność bez jednoznacznego źródła może dać alarm nierozstrzygnięty. [SEM-PROTOCOL-C] [SEM-CONFIRMATION]

Na głównej próbie C16C uzyskuje zero fałszywych alarmów ciśnienia na 140 nominalnych cykli i zero przeoczeń na 279 zmienionych. Prawidłowo przypisuje zmieniony czujnik w 276 przypadkach. Trzy razy alarm pozostaje nierozstrzygnięty, a ani razu nie zamienia PS1 z PS2. Pole `right_source=416` obejmuje także 140 nominalnych przypadków; nie wolno interpretować go jako 416 poprawnie zlokalizowanych uszkodzeń. [E-SEM-03]

| Stan w głównej próbie | Cykle | Poprawny stan czujnika | Poprawna pełna diagnoza |
| --- | ---: | ---: | ---: |
| Bez błędu wskazania, bez przecieku | 98 | 98 | 97 |
| Bez błędu wskazania, z przeciekiem | 42 | 42 | 42 |
| PS1, bez przecieku | 98 | 95 | 94 |
| PS1, z przeciekiem | 42 | 42 | 42 |
| PS2, bez przecieku | 97 | 97 | 96 |
| PS2, z przeciekiem | 42 | 42 | 42 |

Źródło: główne stany w [E-SEM-03].

Detektor przecieku wykrywa wszystkie 126 dodatnich przypadków, ale zgłasza trzy fałszywe przecieki na 293 przypadki bez przecieku, około 1,02%. To inny mianownik i inny rodzaj błędu niż 0/140 dla alarmu ciśnieniowego. Łącznie pełny stan rozpoznano w 413/419 cykli, około 98,57%; najniższy wynik wśród sześciu stanów wynosi 94/98, około 95,92%. [E-SEM-03]

Rozwinięta struktura analityczna powinna zachować wszystkie te składniki. Jedna etykieta „poprawna diagnoza” utrudniałaby ustalenie, czy błąd dotyczy alarmu, lokalizacji czy przecieku. Rozdzielenie wyników pozwala również zachować uzasadnioną abstencję bez zaliczania jej jako sukcesu lokalizacji.

## 15.6. Przypadek czwarty: czas pozyskania informacji

Późniejsze okno zamówiono w 283/419 cykli. Obejmowało ono wszystkie 279 zmienionych przypadków i cztery nominalne. Te cztery podejrzenia nie stały się końcowymi alarmami. Pozostałe 136 cykli zakończyło obserwację ciśnienia po 12 sekundach. Średni czas dostępności potrzebnych sygnałów wynosi `(136×12 + 283×24)/419 ≈ 20,105 s`. [E-SEM-04]

Wynik 0% FPR opisuje powiadomienia końcowe. Gdyby samo żądanie drugiego okna uruchamiało alarm operatora, wczesny FPR wyniósłby 4/140, około 2,86%. Na historycznej próbie takie wczesne podejrzenia występują w 6/139 przypadków. Interfejs użytkownika jest więc częścią kontraktu: trzeba ustalić, czy pokazuje podejrzenie, żądanie pomiaru, czy dopiero rozstrzygnięcie. [E-SEM-04] [SEM-REPORT]

Nie należy nazywać 20,105 s zmierzoną latencją instalacji produkcyjnej. To czas wynikający z dostępności wycinków istniejącego nagrania. Nie obejmuje pełnego opóźnienia urządzenia, komunikacji, kolejki i reakcji. Źródłowe nagrania już zawierały późniejsze próbki, więc nie dowiedziono oszczędności fizycznej energii pomiarowej ani kosztu archiwizacji. [SEM-PROTOCOL-C]

Dla projektowania nowej instalacji wynik jest jednak konkretny: pokazuje częstotliwość żądania dodatkowej informacji i rozkład czasu jej potrzebnego horyzontu. Można na tej podstawie zaplanować osobny pomiar całego toru oraz kosztu rzeczywistego włączania kanału. Nie trzeba utożsamiać tych przyszłych kosztów z już zmierzonym selektywnym interfejsem danych.

## 15.7. Przypadek piąty: trwałość potwierdzenia ogranicza krótkie zdarzenia

Reguła C wymaga utrzymującego się dowodu. Gdy zmiana ±5% obejmuje wyłącznie pierwsze okno, końcowy alarm występuje w 91/1676 prezentacji, a źródło zostaje wskazane poprawnie w 31/1676. Gdy zmiana obejmuje wyłącznie drugie okno, alarm występuje w 44/1676 prezentacji, a poprawna atrybucja w 11/1676. To odpowiednio około 5,43% i 2,63% wykryć w tych panelach. [E-SEM-07]

Pierwszy wynik jest kosztem reguły wymagającej trwałości. Drugi dodatkowo ujawnia granicę selekcji: wiele prezentacji zakończyło obserwację przed pojawieniem się późnego zaburzenia. Brak żądania danych może być poprawny dla jednego kontraktu i niewystarczający dla innego. Nie istnieje bezwarunkowa korzyść z kończenia obserwacji wcześniej.

W panelu zmian 0,1–1% pominięto 1966/3352 prezentacji. Pełny wynik dla trwałych zmian 1–12% nie obejmuje więc małych amplitud. Odpowiednia karta zastosowania powinna rozdzielać obszar sprawdzony, obszar stresowy i obszar bez pomiaru. Nie można rozszerzyć progu dolnego tylko dlatego, że oba przypadki nazwano rozkalibrowaniem. [E-SEM-07] [SEM-REPORT]

Liczebności paneli również wymagają ostrożności. Warianty powstają z tych samych 419 fizycznych cykli. Panel 5447 prezentacji zawiera 5028 trwałych zmian i trzy przeoczenia, lecz nie dostarcza 5447 niezależnych maszyn. Zwiększenie liczby przekształceń rozszerza badane parametry, nie liczbę niezależnych źródeł. [E-SEM-07]

## 15.8. Przypadek szósty: źródła pomocnicze i alarm bez lokalizacji

Przy jednoczesnych jednakowych albo przeciwnych zmianach obu ciśnień C16C zgłasza po 838/838 alarmów bez wskazania pojedynczego źródła. Nie zamienia to modelu w poprawny lokalizator każdej wielokrotnej awarii. Pokazuje, że w tych panelach wykryta niespójność nie została zamaskowana wymuszonym wskazaniem jednego czujnika. [E-SEM-07]

Gdy zmieniono wyłącznie kanał PS3, wystąpiły trzy niespecyficzne alarmy na 838 prezentacji. Dla samego FS1 było ich 22/838. Model nie został zaprojektowany jako pełny klasyfikator awarii kanałów pomocniczych; pozostałych przypadków nie wolno automatycznie interpretować jako dowodu ich poprawnego rozpoznania. Rozpoznanie własnego ograniczenia i odporność na dowolną awarię świadka są odrębnymi wymaganiami. [E-SEM-07] [SEM-REPORT]

W nowej strukturze warto przypisać każdemu kanałowi rolę oraz zależności: do jakiej hipotezy wnosi informację i która część decyzji traci uzasadnienie po jego degradacji. Reguła powinna wtedy zwrócić ograniczony status albo zażądać innego pomiaru. Nie należy „potwierdzać” uszkodzenia dwóch czujników dwiema funkcjami zależnymi od tego samego wadliwego wejścia.

Opis zależności pomiarowych nie jest jeszcze dowodem niezależności błędów. Taką niezależność trzeba uzasadnić konstrukcją stanowiska albo osobnym badaniem. Odczyty różnych kanałów tego samego cyklu mogą współdzielić zakłócenia, obciążenie i błędy synchronizacji. To założenia projektowe, które należy zamieścić obok reguły potwierdzania.

## 15.9. Przypadek siódmy: wynik zbiorczy i mała kohorta

W dwóch grupach głównej próby odnotowano zero fałszywych alarmów ciśnienia: 0/110 oraz 0/30. Przy założeniu niezależnych prób Bernoulliego górna jednostronna granica 95% dla mniejszej grupy wynosi około 9,50%. Dla całego mianownika 140 raport podaje około 2,12%. Nie można zastąpić lokalnego wyniku 0/30 korzystniejszą granicą policzoną dla połączonej próby. [E-SEM-08] [E-SEM-03]

Nawet te granice są warunkowe: niezależności cykli jednej maszyny nie udowodniono. Wynik C16C spełnia zadeklarowane kryteria punktowe w rozwojowej próbie. Nie ustanawia populacyjnego limitu dla każdej nastawy ani gwarancji dla nowego stanowiska. Zerowy licznik obserwowanych błędów ma wartość, lecz nie usuwa niepewności.

Praktyczna konsekwencja jest prosta. Plan następnego badania powinien uwzględniać liczebności w każdej istotnej nastawie, nie tylko łączną liczbę cykli. Dobór próby powinien odpowiadać deklaracji, którą zamierzamy złożyć. Jeżeli deklaracja dotyczy osobno każdego trybu pracy, wspólna średnia nie stanowi wystarczającego rozliczenia.

## 15.10. Przypadki ósmy i dziewiąty: zewnętrzne stanowiska

Teksas sprawdza przenośność mechanizmu, a nie użycie identycznego zamrożonego modelu UCI. Nowe modele uczono na jednej topologii sieci wodnej i oceniano na drugiej, zamieniając role BR i LO. Wykorzystano ciśnienia i akcelerometry nowego stanowiska; nie tworzono fikcyjnego dodatkowego niezależnego pomiaru. Źródłowy zbiór Aghashahiego, Seli i Banks obejmuje kontrolowane pomiary sieci o topologii pętlowej i rozgałęzionej. [SEM-EXTERNAL] [TEXAS-DATA]

Główna próba zawiera 40 konfiguracji fizycznych. Otrzymano 6/16 fałszywych alarmów ciśnienia, 9/24 wykrycia zmiany, 3/24 poprawne przypisania oraz 9/40 pełnych diagnoz. To wynik negatywny. Panel sparowany zawiera 360 prezentacji, lecz są to warianty tych samych konfiguracji, a nie 360 niezależnych instalacji. W niezależnym przeliczeniu CSV liczby te odtworzono dokładnie. [E-SEM-05]

Praktyczny wniosek nie polega na odrzuceniu samej idei potwierdzania. Należy sprawdzić, jakie relacje przenoszą się między topologiami, jakie wejścia są dostępne i czy źródło zmiany pozostaje identyfikowalne. Zmiana stanowiska może wymagać nowego modelu zadania, a nie wyłącznie ponownego dopasowania tej samej formuły.

Żylina odpowiada na jeszcze węższe pytanie. Dla pięciu gazów porównano po dwa profile spadku ciśnienia, w przedziałach 0–450 i 450–900 s. We wszystkich pięciu parach kierunek różnicy między kapilarami był zgodny w obu przedziałach. Brak zdrowego przebiegu kontrolnego oraz odpowiedniego układu czujników uniemożliwia wyliczenie FPR i atrybucji. Wynik 5/5 potwierdza zadany porządek w tych danych, a nie skuteczność detektora C16C. [E-SEM-09] [SEM-EXTERNAL]

## 15.11. Reprodukcja i analiza błędu jako część metody

Repozytorium zawiera historyczne potwierdzenie pełnej reprodukcji z publicznego klonu commitu `d17c0b8c135792fd0627672f36ed386b016bf8de`, z kodem wyjścia zero i pustą listą niezgodnych plików. Podaje wersje bibliotek i sumy wyników. W czasie pisania książki sprawdzono zgodność dziesięciu dostępnych plików z tymi sumami. Jest to kontrola zachowanych artefaktów, nie ponowne wykonanie tamtego polecenia. [E-SEM-06]

Nowa reprodukcja wymagałaby zamrożonych źródeł, odpowiednich danych, modeli, środowiska oraz wykonania właściwego procesu od przygotowania do oceny. Powinna zachować także przypadki negatywne i czasy zmienne między maszynami. Sama zgodność `scores.json` z raportem usuwa ryzyko błędnego przepisywania liczników, ale nie rozstrzyga poprawności całej procedury pomiarowej.

Własny dziennik diagnostyczny powinien wiązać każdą decyzję z oknem danych, maską żądania późniejszego pomiaru, wersją regresji, przekroczoną relacją i końcowym statusem. Późniejszy audyt może wtedy oddzielić brak informacji od niewłaściwej reguły i od błędu wykonania. Należy zachować również cofnięte podejrzenie; usunięcie go z historii ukryłoby koszt dodatkowej obserwacji.

Przed przeniesieniem konstrukcji na inną maszynę potrzebna jest mapa zgodności kanałów. Dla każdej wielkości trzeba opisać jednostkę fizyczną, częstotliwość próbkowania, sposób agregacji i dopuszczalne opóźnienie. Nazwa kolumny nie gwarantuje równoważności pomiaru. Przepływ w jednej gałęzi układu może nie zastępować przepływu całego obiegu. Dwa pomiary ciśnienia mogą odnosić się do innych faz lub punktów pracy. Takie różnice powinny zatrzymać automatyczne przenoszenie interpretacji, nawet jeżeli formaty plików są zgodne.

Kolejnym elementem jest procedura obsługi niepełnego okna. Oryginalny kontrakt badania wykorzystuje określone próbki. W instalacji należy z góry ustalić, czy brak próbki powoduje wydłużenie oczekiwania, zmianę modelu czy nierozstrzygnięcie. Uzupełnienie brakującej wartości może być uzasadnione, ale wtedy jest osobną transformacją z własną niepewnością. Nie wolno przedstawiać imputowanej wartości jako nowego niezależnego pomiaru potwierdzającego hipotezę.

Wreszcie należy zaplanować kontrolę po naprawie lub zmianie sensora. Nowa kalibracja może zmienić rozkład reszt używany do progowania. Zmiana progu i zmiana źródła danych powinny tworzyć nowe wersje kontraktu, z możliwością odtworzenia dawnych decyzji. Zachowanie starych raportów pomaga wtedy ocenić, czy poprawił się proces fizyczny, jakość pomiaru, czy jedynie sposób interpretacji tego samego sygnału.

## 15.12. Ćwiczenie z rozwiązaniem

**Zadanie.** Raport prezentuje 0/140 końcowych fałszywych alarmów, 283 żądania drugiego okna, trzy nierozstrzygnięte lokalizacje i 413/419 pełnych trafień. Operator proponuje komunikat „bezbłędna diagnoza po 12 sekundach”. Wskaż cztery poprawki i oblicz średni horyzont obserwacji.

**Rozwiązanie.** Po pierwsze, zero dotyczy końcowych alarmów ciśnienia, a nie wszystkich składników diagnozy. Po drugie, trzy nierozstrzygnięte lokalizacje są nietrafieniami atrybucji. Po trzecie, dla 283 przypadków potrzebne były próbki do 24. sekundy. Po czwarte, wynik pochodzi z rozwojowych danych jednej instalacji i zadeklarowanego zakresu trwałych zmian. Poprawny opis brzmi: „na tej próbie końcowy FPR ciśnienia wyniósł 0/140, pełna diagnoza 413/419, a dodatkowe okno pobrano w 283/419 przypadków”. [E-SEM-03] [E-SEM-04]

Średnia wynosi `12 + 12×283/419 ≈ 20,105 s`. To średni horyzont potrzebnych danych. Nie jest to latencja produkcyjna. Jeżeli wymaganie użytkownika obejmuje krótkie zmiany tylko w jednym oknie, trzeba przywołać osobne słabe wyniki paneli przejściowych i zaprojektować kolejną regułę obserwacji. Nie można rozszerzyć deklaracji wyłącznie przez zmianę tekstu na ekranie. [E-SEM-07]

## Bibliografia i źródła

- [SEM-PROTOCOL], [SEM-PROTOCOL-C] — zamrożone reguły oceny i potwierdzania; [SEM-REPORT] — pełny raport A/B/C.
- [E-SEM-01], [E-SEM-02], [E-SEM-03] — wyniki główne A, B i C, wraz ze stanami i kontrolami.
- [E-SEM-04] — żądania okien i horyzont obserwacji; [E-SEM-07] — panele graniczne; [E-SEM-08] — kohorty.
- [SEM-CONFIRMATION], [SEM-WORKER] — kod reguły późnego potwierdzenia i granicy dostępu do danych.
- [E-SEM-05], [SEM-EXTERNAL] — wyniki i protokół transferu; [E-SEM-09] — porządek spadków ciśnienia w Żylinie.
- [E-SEM-06] — historyczne potwierdzenie reprodukcji i sumy artefaktów.
- [UCI] — N. Helwig, E. Pignanelli, A. Schütze, *Condition monitoring of hydraulic systems*, UCI, 2018, DOI: 10.24432/C5CW21.
- [TEXAS-DATA] — M. Aghashahi, L. Sela, M. K. Banks, *Dataset of Leak Simulations in Experimental Testbed Water Distribution System*, Mendeley Data, v1, 2022, DOI: 10.17632/tbrnp6vrnj.1.
- [SEM-SOURCES] — autorstwo, wersje i przekształcenia źródeł, w tym M. Mičian i R. Koňár, *Leak test, Temeratures and Pressure*, Zenodo, DOI: 10.5281/zenodo.20582921.

[SEM-PROTOCOL]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/PROTOKOL.md
[SEM-PROTOCOL-C]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/PROTOKOL_C.md
[SEM-REPORT]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/RAPORT.md
[E-SEM-01]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results/scores.json
[E-SEM-02]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_B/scores.json
[E-SEM-03]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/scores.json
[E-SEM-04]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/timing_and_audit.json
[E-SEM-07]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/panels.csv
[E-SEM-08]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/results_C/groups.csv
[SEM-CONFIRMATION]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/observer16c.py
[SEM-WORKER]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/cycle16/worker_c.py
[E-SEM-05]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence/texas/scores.json
[SEM-EXTERNAL]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/docs/protokol-zewnetrzny.md
[E-SEM-09]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence/zilina.json
[E-SEM-06]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/evidence/reprodukcja-publiczna.json
[SEM-SOURCES]: https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/blob/98762b6fcec335c9ca3340ed5956e42c76e6fe48/docs/zrodla.md
[UCI]: https://doi.org/10.24432/C5CW21
[TEXAS-DATA]: https://doi.org/10.17632/tbrnp6vrnj.1
