# 14. Obserwatorium logów: kiedy wolno zakończyć czytanie

## 14.1. Dwie odpowiedzi, których nie wolno utożsamiać

Obserwator logów może odpowiedzieć poprawnie na pytanie „czy kolejne wpisy zmienią decyzję mojego modelu?”, a jednocześnie źle rozpoznawać oznaczone anomalie. Studium `do-t-log-observatory` pokazuje tę różnicę wyjątkowo wyraźnie. Zawiera rzeczywistą redukcję poboru wpisów z iteratora, porównanie pełnych i skróconych decyzji oraz niekorzystne wyniki jakościowe. Zachowanie błędnej decyzji pozostaje zachowaniem decyzji; nie staje się poprawną diagnozą.

Analiza dotyczy publicznego commitu `1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a` w repozytorium `DonkeyJJLove/do-t-log-observatory`. Na potrzeby rozdziału niezależnie połączono opublikowane predykcje i osobne klucze HDFS, BGL oraz Hadoop. Ponownie zliczono ich macierze pomyłek, porównania modeli i liczbę odczytów. Nie powtarzano treningu ani przygotowania wielkich archiwów źródłowych. Wyniki OpenSSH sprawdzono na poziomie opublikowanego raportu i jego arytmetyki.

Główne rozróżnienie metodologiczne jest następujące. L1 zachowuje większość trzech głosów po prefiksach 4, 8 i 24 zdarzeń. L2 zachowuje wynik samego modelu z horyzontem 24 zdarzeń albo wcześniejszego końca jednostki. To dwa różne odniesienia. Żadna nazwa „pełny model” nie zwalnia autora z podania, jaka funkcja jest zachowywana. [LOG-PROTOCOL] [LOG-L2]

W praktycznej metodologii trzeba więc ustanowić dwa niezależne warunki: zgodność skrócenia z odniesieniem oraz jakość odniesienia wobec prawdy zadania. Trzeci warunek dotyczy dodatniej oszczędności, czwarty czasu reakcji. Dopiero ich wspólne spełnienie może uzasadnić zastosowanie skracania w danym procesie.

## 14.2. Najpierw jednostka pracy i znaczenie etykiety

HDFS wykorzystuje jednostki powiązane z blokami. BGL wykorzystuje rozłączne okna wpisów w obrębie dnia. Hadoop wykorzystuje aplikacje po połączeniu datowanych wpisów ich kontenerów. Te jednostki mają różną semantykę. Etykieta bloku, obecność alertu w oknie i scenariusz aplikacji nie są wymiennymi obserwacjami tego samego zjawiska. Źródłowy Loghub jest kolekcją różnych zbiorów systemowych, a nie jednolitym eksperymentem ze wspólnym mianownikiem. [LOG-PROTOCOL] [LOGHUB]

Protokół HDFS wybiera bloki deterministycznie i rozdziela role chronologicznie. Jednostki przecinające czasową granicę podziałów są wykluczane. W BGL całe dni otrzymują role treningu, strojenia i testu. Interfejs predykcyjny nie otrzymuje etykiet, identyfikatorów źródłowych, nazw plików ani nazw scenariuszy. W BGL usuwa się również źródłową adnotację alertu i nagłówek ważności. To element zaślepienia wejścia, nie dowód, że cała domena jest dla autorów nowa. [LOG-PROTOCOL]

Przy projektowaniu podobnego badania należy opisać moment powstania jednostki. Czy jej identyfikator jest dostępny przed decyzją? Czy poznanie końca jednostki wymaga oczekiwania? Czy dołączane etykiety dotyczą rzeczywistej awarii, scenariusza testowego czy komunikatu emitowanego przez usługę? Bez tych odpowiedzi nawet poprawna macierz pomyłek może odnosić się do innego zadania, niż sugeruje tytuł raportu.

Konstruktor obserwatora powinien także liczyć jednostki odrzucone podczas przygotowania danych. Pokrycie 100% zakwalifikowanych jednostek testowych nie oznacza 100% pokrycia wszystkich surowych wierszy ani wszystkich procesów źródłowych. W tym badaniu właśnie zakwalifikowana jednostka stanowi mianownik decyzji. [LOG-RESULTS]

## 14.3. Jak działa L1 i skąd bierze się gwarancja

Model tworzy trzy widoki prefiksu: rozkład operacji, dynamikę czasu i przejścia między zdarzeniami. Porównuje bezpośrednie cechy z rozszerzeniem o błędy odwzorowań między widokami. Mapy dla klas normalnej i anomalnej są uczone oddzielnie. Wybór rodziny i progu odbywa się na danych TUNE, po czym parametry zostają zamrożone. Pełny obserwator głosuje trzema głowami. [LOG-PROTOCOL] [LOG-OBSERVER]

Reguła skrócenia jest prosta: jeżeli głosy po czwartym i ósmym zdarzeniu są zgodne, trzeci głos nie może zmienić większości. Przy rozbieżności potrzebne jest dalsze czytanie. Dla binarnych głosów `0,0,x` większość zawsze wynosi zero, a dla `1,1,x` zawsze jeden. Gwarancja dotyczy tej funkcji głosowania, niezależnie od tego, czy wszystkie głosy trafnie opisują rzeczywistość.

Implementacja korzysta z iteratora i pobiera tylko wymagany prefiks. Test źródłowy używa dostawcy, który kończy się błędem przy próbie pobrania dziewiątego zdarzenia po dwóch zgodnych głosach. Osobny test sprawdza jednostkę trzyzdarzeniową i odrzucenie pustego wejścia. To dobrze dobrane asercje granicy kosztu: testują faktyczne żądanie danych, a nie samo późniejsze wycięcie już wczytanej listy. W ramach książki przejrzano te testy; nie deklaruje się ich nowego wykonania. [LOG-TEST]

Własne wdrożenie powinno zachować podobną kontrolę na styku selektora i dostawcy. Jeśli dostawca wcześniej pobrał cały dokument lub całe okno sieciowe, mniejsza liczba rekordów przekazana modelowi może ograniczyć koszt obliczeń, ale nie odczyt źródłowy. Oszczędność musi zostać przypisana do konkretnego miejsca przepływu danych.

## 14.4. Przypadek pierwszy: HDFS oszczędza odczyty i zachowuje błędy

**Wejście.** Odłożona próba zawiera 14 312 jednostek: 14 091 normalnych i 221 oznaczonych anomalnych. **Metoda.** L1 porównuje skrócone głosowanie z pełną większością na tych samych wejściach. **Wynik.** Skrócenie pobrało 117 591 z 219 037 dostępnych wpisów, oszczędzając 101 446, czyli około 46,31%. Nie stwierdzono żadnej rozbieżności z pełnym głosowaniem w żadnej klasie. [E-LOG-01]

Jakość klasyfikacji jest jednak osobnym wynikiem: 14 066 prawidłowych decyzji normalnych, 25 fałszywych alarmów, 59 przeoczeń i 162 trafne alarmy. FPR wynosi `25/14091 ≈ 0,177%`, a FNR `59/221 ≈ 26,70%`. Niska liczba fałszywych alarmów nie rekompensuje przekroczenia zadeklarowanego limitu przeoczeń. Zachowanie decyzji jest pełne, lecz wspólna kwalifikacja jakościowa nie następuje. [E-LOG-01]

Warto sprawdzić również różnicę między flagą wcześniejszej ścieżki a dodatnią redukcją. Raport zawiera 13 863 wcześniejsze rozstrzygnięcia i 13 725 jednostek z oszczędnością. Te liczniki nie są identyczne. Samo rozstrzygnięcie po krótkim prefiksie nie musi oznaczać, że w danej jednostce istniały jeszcze niepobrane wpisy. Liczyć należy różnicę `available − read`, nie tylko wybór gałęzi algorytmu. [E-LOG-01]

Praktyczna decyzja po tym wyniku brzmi: mechanizm ograniczania odczytu spełnia lokalny kontrakt zachowania większości, ale większość wymaga dalszej oceny lub poprawy. Nie wolno promować całego obserwatora na podstawie samego wskaźnika oszczędności.

## 14.5. Przypadek drugi: mocniejsze odniesienie może zablokować oszczędność

Po ocenie L1 zbadano wariant L2 zachowujący samą głowę po 24 zdarzeniach. Jest to wtórne badanie rozwojowe na tych samych jednostkach. Nie stanowi niezależnego potwierdzenia hipotezy wybranej przed obejrzeniem wyników L1. [LOG-RESULTS]

L2 wyznacza przedziały możliwych cech dalszego ciągu i sprawdza, czy wszystkie osiągalne liście zamrożonego drzewa dają tę samą decyzję. Obejmuje możliwe typy zdarzeń oraz zakończenie jednostki. Dla czasu stosuje zadeklarowane ograniczenie cechy, a operacje numeryczne poszerzają przedziały. W testach występuje kontrola zawierania przykładowych uzupełnień. Nie jest to osobny formalny dowód poprawności całej arytmetyki maszynowej. [LOG-CERTIFICATE] [LOG-TEST]

Na HDFS odniesienie L2 ma 13 988 prawidłowych decyzji normalnych, 103 fałszywe alarmy, zero przeoczeń i 221 trafnych alarmów. Jego BER wynosi około 0,365%. Jednocześnie certyfikat nie pozwolił opuścić żadnego wpisu: odczytano wszystkie 219 037, liczba certyfikatów wcześniejszego zakończenia wyniosła zero. [E-LOG-06]

To wynik dodatni dla jakości tego odniesienia na tej próbie i ujemny dla celu redukcji. Nie dowodzi, że żadna inna poprawna reguła nie znajdzie oszczędności. Dowodzi, że ta konkretna reguła ich nie znalazła. Nie wolno też raportować empirycznego ryzyka zmiany decyzji „wśród skróconych jednostek” jako zera: takich jednostek na HDFS L2 nie ma, więc mianownik wynosi zero.

## 14.6. Przypadek trzeci: BGL obnaża niewystarczający cel

Na BGL L1 oszczędza 74 480 z 120 048 wpisów, około 62,04%, i zachowuje pełne głosowanie. Jednak na 5002 jednostki otrzymuje 2855 fałszywych alarmów, 374 przeoczenia, 45 trafnych alarmów i 1728 trafnych decyzji normalnych. FPR wynosi około 62,30%, FNR około 89,26%, a BER 75,78%. Stała decyzja „normalne” ma w tym samym raporcie BER równy 50%. [E-LOG-02]

Ten przypadek jest potrzebny w każdym programie kwalifikacji. Zapobiega sytuacji, w której model otrzymuje dobrą ocenę za szybkie i wierne odtwarzanie słabej funkcji. Wymaga jednoczesnego pokazania redukcji, jakości i prostego odniesienia. Samo porównanie z własną pełną wersją ukryłoby najważniejszy problem.

L2 na BGL ogranicza odczyt tylko o 608 wpisów, około 0,51%, zachowując decyzję modelu 24. Ten model ma 327 fałszywych alarmów i 359 przeoczeń. Lepszy BER od większości nie oznacza spełnienia wymagań. Wynik należy rozliczyć względem ustalonych progów, a nie tylko względem wyjątkowo słabego konkurenta. [LOG-BGL-L2]

W projektowaniu struktury analitycznej ten przykład uzasadnia osobne pole `reference_quality`. Certyfikat skrócenia może pozostać ważny technicznie, podczas gdy zastosowanie modelu zostaje wstrzymane z powodu jakości. Rozdzielenie tych statusów umożliwia poprawę klasyfikatora bez udawania, że wcześniej sprawdzony mechanizm iteratora przestał istnieć.

## 14.7. Przypadek czwarty: transfer na Hadoop daje dwie odpowiedzi stałe

Zamrożony model HDFS zastosowano do 55 aplikacji Hadoop bez dopasowania parametrów do ich testowych etykiet. L1 odczytał 440 z 1320 wpisów, oszczędzając 880. Zarazem zgłosił alarm dla każdej aplikacji: 44 trafne alarmy i 11 fałszywych. Czułość wynosi 100%, ale FPR także 100%; BER pozostaje równy 50%. [E-LOG-03]

Głowa 24 daje przeciwną stałą odpowiedź: zero alarmów. W L2 odpowiada to 11 trafnym decyzjom normalnym i 44 przeoczeniom. Oszczędność wynosi 58/1320, około 4,39%. To dobry przykład, dlaczego pełniejszy horyzont ani zerowy FPR nie są samodzielnymi kryteriami powodzenia. [LOG-HADOOP-L2]

Repozytorium zachowuje także analizę wrażliwości na korekty adnotacji. Trzy jednostki zmieniają klasę binarną; dla stałego alarmu liczniki zmieniają się na 43 trafne alarmy i 12 fałszywych. Wniosek o braku zdolności rozróżniania pozostaje ten sam. Tak należy pracować z niepewną etykietą: opublikować oba uzasadnione warianty, zamiast po cichu wybrać ten korzystniejszy. [E-LOG-03]

Następny eksperyment powinien osobno zbadać reprezentację zdarzeń, znaczenie jednostki i zmianę procesu. Nie wolno automatycznie uznać, że problem rozwiąże większy klasyfikator. Jeżeli etykieta dotyczy scenariusza całej aplikacji, a wejście obejmuje jedynie wczesny prefiks, ograniczenie może dotyczyć dostępnej informacji o zadaniu.

## 14.8. Przypadek piąty: utrata wpisów i lokalne niepowodzenie

W kontrolowanym teście usunięcia co piątego wpisu z dostępnego horyzontu HDFS liczba fałszywych alarmów L1 wzrosła z 25 do 298, a przeoczeń z 59 do 71. Zdarzeń nie uzupełniano późniejszymi rekordami. To jedno konkretne obciążenie testowe pokazujące wrażliwość na ubytek danych. Nie jest pełną analizą wszystkich mechanizmów utraty, opóźnień i zmiany kolejności. [E-LOG-04] [LOG-PROTOCOL]

Równie ważna jest ocena lokalna. W kohorcie HDFS `340663` wystąpiło 40 oznaczonych anomalii, z których 31 przeoczono. FNR tej kohorty wynosi 77,5%, mimo znacznie lepszego wyniku zbiorczego. Nie trzeba wymyślać dodatkowego scenariusza, aby znaleźć ograniczenie: jest zapisane w rozkładzie istniejącej próby. [E-LOG-04]

Własny obserwator powinien więc przechowywać rozliczenie pokrycia i jakości według z góry uzasadnionych grup: czasu, instalacji, typu zadania lub wersji. Grupy definiowane dopiero po obejrzeniu błędów są przydatne diagnostycznie, lecz wymagają nowego potwierdzenia. Krytyczna lokalna porażka nie znika po dodaniu do średniej wielu łatwych jednostek.

Dla brakujących logów należy zachować jawny status dostępności. Brak wiadomości może oznaczać brak zdarzenia, błąd transportu albo brak objęcia granicą obserwacji. Te trzy przypadki wymagają różnych wniosków. Model uczony na pełnych prefiksach powinien być sprawdzany również na brakach zgodnych z rzeczywistym mechanizmem zbierania danych.

## 14.9. Przypadek szósty: OpenSSH przewiduje werdykt, nie intencję

Osobny eksperyment OpenSSH wyodrębnia jawne werdykty demona z 655 147 wierszy. Podział obejmuje 15 dni treningu, pięć strojenia i pięć testu. Model widzi maksymalnie cztery wcześniejsze typy komunikatów po zastosowaniu zasad zerowania kontekstu. Etykieta oznacza późniejszą akceptację lub odrzucenie próby; identyfikator procesu służy grupowaniu. [E-LOG-05] [LOG-RESULTS]

Na 49 964 jednostkach testowych odrzucono 49 884 próby, a zaakceptowano tylko 80. Model przewidział 49 854 odrzucenia i 75 akceptacji poprawnie. Pięć akceptacji przewidział jako odrzucenia, a 30 odrzuceń jako akceptacje. FPR wynosi więc 5/80 = 6,25%, mimo bardzo wysokiej ogólnej trafności. BER wynosi około 3,16%. Przewidywanie odrzucenia zawsze również dawałoby wysoką trafność ogólną przy tej nierównowadze klas. [E-LOG-05]

Identyczny prefiks bywa połączony z różnymi etykietami. Raport wyznacza górną liczbę poprawnych decyzji stałych dla takich prefiksów: 49 934. Oznacza to co najmniej 30 nieuniknionych błędów w tej reprezentacji na znanym teście. Model popełnia 35. Ta granica jest opisem skończonego zbioru po poznaniu klucza, a nie obietnicą jakości dla nowego serwera. [E-LOG-05]

Nie należy utożsamiać przewidywanego odrzucenia z rozpoznaniem osoby, szkodliwego zamiaru czy skutku bezpieczeństwa. Wcześniejszy komunikat może już opisywać błąd uwierzytelnienia. Badanie nie rozlicza prób bez jawnego rozstrzygnięcia ani redukcji odczytów dla tego zadania. Uczciwa nazwa celu jest częścią metodologii, ponieważ decyduje, jakie etykiety i błędy są istotne.

## 14.10. Czas, koszt i kompletność ścieżki

Opublikowane p99 L1 dla HDFS wynosi około 0,613 ms. Zegar obejmuje iterator przygotowanej jednostki, ekstrakcję cech i wnioskowanie. Wyłącza dekodowanie surowego archiwum oraz opóźnienie po stronie producenta. Takiego wyniku nie wolno opisywać jako reakcji całego systemu w czasie krótszym od jednej milisekundy. [LOG-TIMING]

Praktyczny budżet musi uwzględniać oczekiwanie na zdarzenia, transport, kolejkę, normalizację, decyzję i zastosowanie ewentualnej reakcji. Skrócenie z 24 do ośmiu wpisów może mieć bardzo różną wartość czasową przy różnych intensywnościach emisji. Bez informacji o dostępności rekordów nie da się przeliczyć zaoszczędzonych odczytów na zaoszczędzone sekundy.

Podobnie redukcja liczby wpisów pobranych z iteratora nie dowodzi redukcji produkcji logów, transferu sieciowego ani zajętości dysku. W archiwalnym badaniu pełne dane już istnieją. Przeniesienie selekcji bliżej źródła jest nową decyzją konstrukcyjną, która może zmienić możliwości późniejszego audytu. Powinna otrzymać własny eksperyment i własny rachunek ryzyka, zamiast dziedziczyć procent redukcji z innej granicy kosztowej. [LOG-RESULTS]

Raport źródłowy rozlicza wymagania R01–R15 i nie ogłasza wspólnej kwalifikacji. Między innymi nie przeprowadzono badania adaptacji z opóźnioną informacją zwrotną ani prospektywnej walidacji na nowej instalacji. Dla praktycznego zespołu oznacza to mapę kolejnych pomiarów, a nie konieczność odrzucenia wszystkich lokalnie poprawnych mechanizmów. [LOG-RESULTS]

## 14.11. Procedura dla nowego zbioru logów

Najpierw należy utrwalić definicję jednostki, etykiety i dostępnego prefiksu. Następnie zamrozić podział danych, słownik zdarzeń, parametry modelu oraz regułę wyboru wariantu. Dopiero potem można oceniać skracanie. Dziennik decyzji powinien zawierać niezależny identyfikator jednostki, werdykt pełny, skrócony, liczbę dostępnych wpisów oraz liczbę rzeczywiście pobranych.

Przed dołączeniem etykiet trzeba sprawdzić kompletność dziennika: brak duplikatów, zgodność zbioru identyfikatorów i brak niejawnych braków odpowiedzi. Po dołączeniu klucza należy policzyć zarówno macierz pomyłek, jak i rozbieżności wobec własnego odniesienia w każdej klasie. Kontrola jakości nie powinna korzystać wyłącznie z ogólnej trafności. Powinna obejmować przynajmniej FPR, FNR oraz liczebności ich mianowników.

Osobny rachunek dotyczy kosztu. Należy zsumować `available`, `read` i dodatnie różnice na jednostkach, a nie uśredniać procenty w sposób, który nadaje jednakową wagę bardzo krótkim i długim śladom bez uzasadnienia. Warto równolegle podać liczbę jednostek z oszczędnością. Zestaw HDFS pokazuje, że wcześniejsze rozstrzygnięcia i jednostki realnie skrócone nie muszą mieć tej samej liczebności.

Na końcu trzeba zachować przypadki niekorzystne. Nowy zbiór, usunięcie wpisów i lokalny przedział czasu mogą wskazać różne klasy ograniczeń. Każda wymaga innego następnego pomiaru: poprawy reprezentacji, kontroli pokrycia albo ponownego ustalenia domeny. Nie należy zmieniać etykiety sukcesu tak, aby po każdej porażce obejmowała wyłącznie ten parametr, który pozostał korzystny.

Taką kontrolę można przeprowadzić bez uruchamiania modelu. Plik predykcji HDFS ma identyfikator `unit`, decyzje kilku odniesień i liczniki `read` oraz `available`. Osobny klucz zawiera etykietę oraz kohortę. Najpierw należy sprawdzić, czy oba zbiory identyfikatorów są równe i unikatowe. Dopiero wtedy wykonuje się złączenie. Łączenie po numerze wiersza byłoby słabsze: przypadkowe przestawienie jednego pliku zmieniłoby ocenę, chociaż wszystkie lokalne wartości nadal wyglądałyby poprawnie. [LOG-CSV] [LOG-KEY]

Następnie każdy wiersz trafia do jednej z czterech komórek macierzy pomyłek. Suma komórek musi odpowiadać liczbie jednostek, a sumy klas muszą zgadzać się z kluczem. Równolegle sprawdza się, czy skrócona decyzja jest równa pełnej i czy pobór nie przekracza dostępnych danych. Taki audyt jest ograniczony, lecz konkretny: sprawdza, czy opublikowane podsumowanie odpowiada zachowanym decyzjom. Nie udowadnia poprawności źródłowej etykiety ani nie odtwarza treningu, dlatego powinien mieć osobny status w rejestrze dowodów.

## 14.12. Ćwiczenie z rozwiązaniem

**Zadanie.** Zespół ma wybrać wersję HDFS na podstawie dwóch kart. L1 oszczędza 101 446/219 037 odczytów, ma 25 fałszywych alarmów i 59 przeoczeń. L2 ma 103 fałszywe alarmy, zero przeoczeń oraz zero oszczędzonych odczytów. Wymagania obejmują FPR ≤3%, FNR ≤10% i redukcję co najmniej 5%. Czy któraś karta spełnia wszystkie warunki?

**Rozwiązanie.** W obu kartach mianowniki klas wynoszą 14 091 oraz 221. L1 ma bardzo niski FPR, ale FNR `59/221 ≈ 26,70%`, więc nie spełnia jakości mimo redukcji około 46,31%. L2 ma FPR `103/14091 ≈ 0,731%` i FNR zero, lecz nie spełnia celu redukcji. Żadna karta nie daje łącznego zaliczenia. Można zachować oba wyniki jako wskazówki do następnego projektu. [E-LOG-01] [E-LOG-06]

**Dodatkowe pytanie.** Czy na podstawie zera rozbieżności wolno zadeklarować ryzyko zmiany decyzji po redukcji poniżej 1% w dowolnej przyszłej instalacji? Nie. Trzeba odróżnić lokalną regułę zachowania konkretnej funkcji, obserwowane zera na znanym zbiorze i ryzyko populacyjne. Dla jednostek rzeczywiście skróconych w HDFS L2 nie istnieje nawet niezerowy mianownik empiryczny. Dla innych wariantów znaczenie mają liczebności klas, zależność jednostek i zakres modelu przyszłych zdarzeń.

## Bibliografia i źródła

- [LOG-PROTOCOL] — przedocenowy protokół L1; [LOG-RESULTS] — pełne rozliczenie wymagań i ograniczeń.
- [E-LOG-01] — HDFS L1; [E-LOG-02] — BGL L1; [E-LOG-03] — transfer Hadoop; [E-LOG-04] — kohorty i ubytek wpisów HDFS.
- [E-LOG-05] — OpenSSH: liczebności, macierz pomyłek i kolizja prefiksów.
- [E-LOG-06], [LOG-BGL-L2], [LOG-HADOOP-L2] — osobne raporty zachowania modelu 24.
- [LOG-OBSERVER], [LOG-CERTIFICATE], [LOG-TEST] — źródła obserwatora, certyfikatu przedziałowego i testów granic.
- [LOG-TIMING] — zakres pomiaru latencji HDFS.
- [LOG-CSV] — dziennik predykcji HDFS; [LOG-KEY] — jego osobny klucz oceny.
- [LOGHUB] — LogPAI, źródłowe repozytorium zbiorów Loghub.

[LOG-PROTOCOL]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/PROTOKOL.md
[LOG-RESULTS]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/docs/wyniki.md
[LOG-L2]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/docs/protokol-l2.md
[E-LOG-01]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-scores.json
[E-LOG-02]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/bgl-scores.json
[E-LOG-03]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hadoop-scores.json
[E-LOG-04]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-scores.json
[E-LOG-05]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/ssh/scores.json
[E-LOG-06]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/certificate/hdfs.json
[LOG-BGL-L2]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/certificate/bgl.json
[LOG-HADOOP-L2]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/certificate/hadoop.json
[LOG-OBSERVER]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/observer.py
[LOG-CERTIFICATE]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/certificate.py
[LOG-TEST]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/test_observer.py
[LOG-TIMING]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-timing.json
[LOG-CSV]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-predictions.csv.gz
[LOG-KEY]: https://github.com/DonkeyJJLove/do-t-log-observatory/blob/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a/evidence/hdfs-key.csv.gz
[LOGHUB]: https://github.com/logpai/loghub
