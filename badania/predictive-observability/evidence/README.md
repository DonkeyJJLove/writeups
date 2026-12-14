# Dowody, źródła i odtwarzanie książki

Ten katalog wiąże liczby oraz przypadki opisane w książce z konkretnymi publicznymi artefaktami. Obejmuje 23 identyfikatory źródeł i przypadków. Nie są to 23 niezależne kampanie: kilka wpisów dotyczy różnych pytań zadanych temu samemu raportowi, a E-AOC-07 jest projektem przyszłego badania.

[catalog.json](catalog.json) zawiera repozytorium, przypięty commit, ścieżkę, Git blob SHA, poziom weryfikacji, fakty liczbowe i ograniczenia każdego wpisu. [verification.json](verification.json) dokumentuje niezależne przeliczenie publicznych danych. [aoc-historical-ci.json](aoc-historical-ci.json) zachowuje odczyt stanu historycznego wykonania AOC. [0n-temporal/receipt.json](0n-temporal/receipt.json) dokumentuje nowe wykonanie istniejących testów czystego modelu 0n.

## Cztery publiczne migawki

| Repozytorium | Commit przechowujący źródła książki | Rola |
| --- | --- | --- |
| AI Observability Cyclometer | [3126a7059e9420461f9697f35c01369f6e492d2b](https://github.com/DonkeyJJLove/ai-observability-cyclometer/commit/3126a7059e9420461f9697f35c01369f6e492d2b) | Strukturalna rozróżnialność, laboratorium, percepcja, progresja, kalibracja i projekt pojedynku |
| DO-T Log Observatory | [1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a](https://github.com/DonkeyJJLove/do-t-log-observatory/commit/1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a) | HDFS, BGL, Hadoop, SSH i świadectwa redukcji |
| DO-T Semantic Cyclometer | [98762b6fcec335c9ca3340ed5956e42c76e6fe48](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer/commit/98762b6fcec335c9ca3340ed5956e42c76e6fe48) | Warianty C16, dodatkowe okna, transfer i historyczna reprodukcja |
| 0n | [09e12648928c26bdfd46d57862b8f630b7c89d5d](https://github.com/DonkeyJJLove/0n/commit/09e12648928c26bdfd46d57862b8f630b7c89d5d) | Model metaprzestrzeni i odtworzone testy temporalne |

Commit przechowujący raport nie musi być commitem wykonania doświadczenia. Na przykład historyczny run AOC 49176246871 ma własną tożsamość źródeł, zachowaną w odczycie CI. Historyczna reprodukcja sensorowa E-SEM-06 wskazuje source commit d17c0b8c135792fd0627672f36ed386b016bf8de. Późniejsze zmiany dokumentacji nie zamieniają tych wyników w nową kampanię.

## Mapa przypadków

| ID | Co czytać w wyniku | Granica wniosku |
| --- | --- | --- |
| E-AOC-01 | 1728 wariantów i rozdzielenie projekcji obserwacji | Skończony deklarowany model, nie porównanie zdolności modeli |
| E-AOC-02 | 600 seedów, 30 trajektorii i kontrole laboratorium | Inżynierski przebieg bez rzeczywistych wywołań modeli |
| E-AOC-03 | 24 próby percepcji, równe bajty pełne i wybrane | W tej próbie nie wykazano pominięcia odczytów |
| E-AOC-04 | Dwa strumienie i checkpointy progresji | Rozwój prognozy bez zmniejszenia bajtów; mały zbiór rozwojowy |
| E-AOC-05 | Cztery wywołania, trzy poprawne formaty i jedno ucięcie | FORMAT_CALIBRATION_ONLY; ranking zdolności nieustalony |
| E-AOC-06 | Macierz percepcji i konwencjonalne bazy kompresji | Skrócenie serializowanego kontekstu nie jest pominięciem źródła |
| E-AOC-07 | Protokół dwunastu ramion | DESIGN_NOT_EXECUTED; wymagania, a nie wynik pojedynku |
| E-LOG-01 | HDFS: zachowanie większości, jakość i odczyty | Zachowanie odpowiedzi współistnieje z błędami wobec etykiet |
| E-LOG-02 | BGL: oszczędność i zły wynik klasyfikacji | Redukcja pracy nie kwalifikuje niepoprawnej bazy |
| E-LOG-03 | Hadoop: stały alarm i warianty etykiet | Brak dyskryminacji mimo wysokiej oszczędności |
| E-LOG-04 | HDFS: usunięcia zdarzeń i kohorta czasowa | Konkretne próby odporności, nie ogólna gwarancja |
| E-LOG-05 | Wynik z prefiksów SSH | Prognoza wyniku; mała klasa zaakceptowanych logowań |
| E-LOG-06 | Alternatywny certyfikat L2 i zmiana bazowej decyzji | Inny punkt odniesienia; wynik nie zastępuje eksperymentu L1 |
| E-SEM-01 | Wariant C16 | Rozwojowy kompromis między czułością a fałszywymi alarmami |
| E-SEM-02 | Wariant C16B | Zmiana kompromisu i niespełniony punktowy próg FPR |
| E-SEM-03 | Wariant C16C, źródło i nierozstrzygnięcia | Jedno stanowisko i rozwojowy zakres; brak uniwersalnego transferu |
| E-SEM-04 | Dodatkowe okno i czas obserwacji | Czas dostępności sygnału, nie latencja całego produktu |
| E-SEM-05 | Główna ocena Texas | Negatywny wynik transferu na 40 konfiguracjach fizycznych |
| E-SEM-06 | Zachowane pokwitowanie reprodukcji | Historyczne wykonanie, nie nowy eksperyment dla książki |
| E-SEM-07 | Przejściowe i małe zaburzenia | Wyniki warunkowe dla nazwanych paneli |
| E-SEM-08 | Mała kohorta | Ograniczony mianownik i ograniczona siła uogólnienia |
| E-SEM-09 | Materiał Żylina | Zakres określony w tym źródle; odrębny od UCI i Texas |
| E-0N-01 | 24 istniejące testy temporalne, odtworzone 14 grudnia 2026 | Czysty model; bez uruchamiania usług, agentów i wykonania produkcyjnego |

Źródłowe ścieżki, liczby i dokładne ograniczenia są w katalogu maszynowym. Tabela służy nawigacji. Rozwinięcie interpretacji znajduje się w rozdziałach 13–16, a zastosowanie wyników do projektu w rozdziale 20.

## Co sprawdzono podczas przygotowania wydania

Sprawdzono tożsamość pobranych publicznych plików względem identyfikatorów Git. Następnie niezależnie przeliczono dziewięć grup kontroli: dane logów, liczniki i siatkę progresji AOC, jego kalibrację i macierz percepcji, spójność agregatów C16C, główną ocenę Texas oraz zgodność określonych materiałów reprodukcyjnych. Dokładny zakres każdej grupy jest zapisany w verification.json. Kontrola ta nie importuje kodu modeli ani nie uruchamia ich doświadczeń.

Odtworzono też istniejący zestaw test_studio_temporal.py z 0n. Wszystkie 24 testy zakończyły się poprawnie; unittest podał 0,349 s. Użyto siedmiu plików dokładnie zgodnych z przypiętym publicznym źródłem i Pythona 3.12.16. Pliki źródłowe pozostały niezmienione. Ten czas dotyczy wykonania testów w opisanym środowisku, nie latencji modelowanych procesów.

Pokwitowanie 0n zawiera czasy rozpoczęcia i zakończenia, wersję środowiska, komendę, skróty źródeł i wynik procesu. [stderr.txt](0n-temporal/stderr.txt) zawiera wynik unittest, [stdout.txt](0n-temporal/stdout.txt) jest pustym standardowym wyjściem, a [source-manifest.json](0n-temporal/source-manifest.json) opisuje tożsamość źródeł. Nie publikujemy kopii całego 0n; kod pozostaje w jego repozytorium.

Przegląd treści sprawdzał zgodność liczb, mianowników i statusów z katalogiem. Kwalifikacja pojedynku, pomiar produkcji i transfer między domenami nie zostały dopisane na podstawie tych kontroli. Każdy zachowuje status wynikający z właściwego źródła.

## Odtworzenie przeliczenia publicznych danych

Weryfikator korzysta z lokalnych kopii trzech publicznych repozytoriów. Katalog nadrzędny powinien zawierać podkatalogi ai-observability-cyclometer, do-t-log-observatory i do-t-semantic-cyclometer, każdy ustawiony na commit z tabeli. Można przygotować pełne checkouty albo pobrać dokładnie pliki wymienione w manifeście weryfikacji. Przed rachunkiem narzędzie sprawdza tożsamość wymaganych plików.

Uruchom z katalogu predictive-observability:

~~~bash
python tools/verify_public_evidence.py --source-root /path/to/snapshots --output /path/to/recount.json
~~~

Narzędzie wykonuje wyłącznie odczyt i rachunek na CSV, gzip i JSON oraz kontrolę skrótów. Nie ma połączenia sieciowego, wywołań modelu ani wykonania kodu pobranych projektów. Ścieżkę wyniku dobierz tak, aby zachować pierwotny opublikowany receipt; nowe uruchomienie jest osobnym artefaktem. Różnica bajtów albo liczników wymaga wyjaśnienia przed wykorzystaniem wyniku.

Do odtworzenia testów 0n użyj przypiętego checkoutu 0n i wykonaj w jego katalogu:

~~~bash
PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python -B -m unittest discover -s tests -p test_studio_temporal.py -v
~~~

Zapisz własną wersję Pythona, środowisko, polecenie i wynik. Porównanie dotyczy asercji testów; czas wykonania może się różnić. Ta komenda wybiera konkretny istniejący zestaw modelowy, nie uruchamia całego projektu ani kampanii operacyjnej.

## Składanie i kontrola książki

Poszczególne rozdziały są źródłami redakcyjnymi. Wersję ciągłą oraz manifest plików odtwarza narzędzie standardowej biblioteki Pythona:

~~~bash
python tools/build_book.py
python tools/build_book.py --check
~~~

Kontrola wymaga kompletnej sekwencji 01–20, rozpoznawalnych identyfikatorów przypadków, prawidłowych pinów katalogu i istniejących lokalnych odnośników. Sprawdza też, czy KSIAZKA.md oraz publication-manifest.json odpowiadają bieżącym źródłom. Manifest zachowuje SHA-256 plików oraz liczby słów liczone podziałem po białych znakach; jest to jawna miara objętości, nie oszacowanie liczby stron druku.

PASS tej kontroli oznacza spójność publikacji. Nie oznacza akceptacji hipotezy o przewadze metastruktury. Tak samo zakończenie procesu CI bez błędu nie zastępuje odczytu jego zakresu. Książka zachowuje tę granicę również w swoich narzędziach.

[Spis treści książki](../ksiazka/README.md) · [Książka ciągła](../KSIAZKA.md) · [Manifest wydania](../publication-manifest.json)
