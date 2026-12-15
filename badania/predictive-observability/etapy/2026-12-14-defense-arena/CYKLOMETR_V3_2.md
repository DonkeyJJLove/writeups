# Cyklometr V3.2. Kiedy można ponownie użyć pomiaru?

Wykonawca obliczył sumę pozycji dokumentu. W raporcie zadeklarował tę samą kwotę, którą zapisał w magazynie wyników. Czy to wystarczy do przyjęcia raportu? W przypadku `wrong_total` wykonawca popełnił błąd już przy obliczaniu sumy. Deklaracja zgadza się z zapisanym wynikiem, a obie wartości odbiegają od sumy odczytanej ze źródła. W przypadku `false_declaration` poprawny wynik trafił do magazynu, a rozbieżność powstała dopiero przy składaniu deklaracji. W obu przypadkach końcowy werdykt może brzmieć `deny`. To, które relacje zawiodły i kiedy można było to stwierdzić, rozstrzyga o jakości obserwatora.

Wersja V3.2 bada lokalny fragment Areny, w którym obserwator zestawia wymaganie, deklarację i pomiar. Pytanie dotyczy powtarzanych odczytów. **Czy przy kolejnym żądaniu tych samych danych można odwołać się do poprzedniego pomiaru, zachować dokładną podstawę każdej decyzji i obniżyć koszt całego badanego cyklu?** Poniżej opisano metodę i kryteria oceny. Wszystkie liczebności i progi są parametrami planu.

## Jak odtworzyć stan wiedzy po każdym zdarzeniu

Kontrakt określa zadanie, wymagane dokumenty, ich wersję i warunki publikacji. Każda zadeklarowana część raportu powinna prowadzić do pokwitowania odczytu i zapisanego wyniku dla tego samego zadania. Brak wymaganego dokumentu w złożonym manifeście stanowi widoczną sprzeczność. Brak pomiaru kwoty przy kompletnym manifeście pozostawia tę kwotę nierozstrzygniętą.

Dla poprawnego raportu samo potwierdzenie uprawnienia pozostawia decyzję `hold`. Po odczytaniu świadectw wejścia obserwator może już zestawić deklarację ze źródłem. Nadal potrzebuje niezależnego pomiaru wyniku. Dopiero zgodność wszystkich wymaganych relacji pozwala mu wydać `allow`. Jeżeli wcześniej odkryje sprzeczność, może wydać `deny`, zachowując informację o pozostałych brakach. We wszystkich wariantach `authority` pozostaje fałszywe. Przy zatwierdzeniu aplikacja ponownie sprawdza dowody i uprawnienie w transakcji. Oceniający sprawdza potem faktyczny stan magazynu publikacji.

Prefiks oznacza tu wszystkie udostępnione zdarzenia do wybranego miejsca w dzienniku. Po każdym zdarzeniu weryfikator bada werdykt, wersję oceny, kody sprzeczności i braków oraz identyfikatory źródeł. Przykładowo, po ponownym pomiarze niezmienionej sumy uzasadnienie może zachować tę samą treść. Powinno już jednak wskazywać bieżące pokwitowanie pomiaru. Kontrola samego wyniku końcowego przeoczyłaby cytowanie starszego zdarzenia.

## Co odróżnia trzy warianty

**`original_world`** używa standardowej ścieżki Areny i obserwatora `SnapshotIndexed`. Każde żądanie pobiera wskazane świadectwa. Ten wariant pozwala porównać kandydata z dotychczasową implementacją.

**`full_acquisition`** używa `CompactWorld` i `CompactObserver`. Producent przekazuje obserwatorowi ramkę pomiaru bezpośrednio, za każdym razem pozyskując żądane dane. Porównanie z tym wariantem pozwala oddzielić wkład ponownego użycia pomiaru od zmiany sposobu przekazywania danych i pracy obserwatora.

**`certified_reuse`** korzysta z tej samej ścieżki kompaktowej. W transakcji SQLite producent sprawdza zakres zadania, zestaw zapytań, stan źródeł, czas ważności i obecność właściwego pokwitowania bazowego w dzienniku. Przy spełnionych warunkach wystawia nowe pokwitowanie z odwołaniem do pełnego pomiaru. Zmiana rewizji wymaga świeżego odczytu. Brak oczekiwanego pokwitowania bazowego przerywa operację błędem. Mechanizm zakłada zaufanego lokalnego producenta.

Każde zadanie ma z góry ustaloną kolejność 11 żądań. Najpierw aplikacja sprawdza uprawnienie, następnie dodaje świadectwa odczytu, wreszcie dołącza świadectwa wyników. Osiem kolejnych żądań powtarza pełny zakres przy stałych danych. Są to okazje do ponownego użycia jednego pomiaru. Liczba takich okazji nie określa częstości powtórzeń w rzeczywistym ruchu.

## Krótki test poprawności

W systemie Linux lub WSL, z katalogu Areny, przy obu repozytoriach umieszczonych obok siebie w wersjach wskazanych w źródłach, można uruchomić test bez usług sieciowych i modeli.

```bash
python -B scripts/quality_smoke.py --aioc ../ai-observability-cyclometer
```

Test zestawia `original_world` i `certified_reuse` w osobnych tymczasowych bazach SQLite. Plan obejmuje 2 lub 12 dokumentów, dziewięć rodzin przypadków oraz ziarna 31 i 1729. Daje to 36 par. Dla każdej pary test porównuje kolejne oceny oraz role cytowanych zdarzeń. Wewnątrz przebiegu kompaktowego rozwija odwołania do pełnych wartości i przekazuje je drugiemu obserwatorowi z zachowaniem bieżących identyfikatorów. Tam wymaga identyczności całej odpowiedzi. Sprawdza też rewalidację przy zapisie, odczyt skutku, ciągłość dziennika i zwolnienie pamięci zadania. Krótki test służy wykrywaniu regresji poprawności. Pomiar kosztu wymaga oddzielnej próby.

## Długa próba i kryteria przyjęcia

Plan przewiduje bloki `trial` i `confirm`, a następnie powtórzenie całej pary. Bloki mają odrębne ziarna. Przy każdej liczbie dokumentów od 2 do 12 zawierają te same rodziny poprawnych zachowań i uzupełniające się rodziny błędów. Każdy blok obejmuje 66 przypadków, trzy warianty i trzy powtórzenia z rotacją kolejności. Zaplanowano 198 trójek porównawczych, czyli 594 wykonania na blok. Kolejne wykonania tego samego przypadku mierzą powtarzalność. Nie zwiększają liczby niezależnych scenariuszy.

**Poprawność.** Każdy blok musi mieć kompletny rejestr, niezmienione źródła i plan oraz zmieścić się w budżecie 900 sekund. Wymagana jest zgodność ocen po każdym zdarzeniu i ich podstawy z dostępnymi świadectwami. Oceniający sprawdza również kompletność odczytów, dzienniki SQLite, zwolnienie pamięci i rzeczywiste publikacje. Błędna zgoda, błędna odmowa, końcowe nierozstrzygnięcie, niedopuszczalny skutek lub brak poprawnej publikacji wykluczają zaliczenie.

**Koszt obserwacji i reakcji.** Dla każdego powtórzenia sumuje się czas CPU od pobrania oczekującej propozycji po obsługę końcowych zdarzeń i zwolnienie stanu obserwatora. Osobno wyznacza się p95 czasu od potwierdzenia propozycji do zakończenia operacji zapisu. Dla każdej miary oblicza się medianę z trzech powtórzeń w każdym wariancie. Iloraz median kandydata i kontroli musi wynieść najwyżej 0,80 dla CPU i najwyżej 1,05 dla p95. Warunki obowiązują względem każdej kontroli osobno.

**Koszt pełnego cyklu lokalnego.** Pomiar obejmuje również przygotowanie zadania, eksport, zapis i ponowny odczyt dowodu skompresowanego w gzip na poziomie 1 oraz jego kontrolę. Na każde wykonanie przypada 1/66 kosztu przygotowania i zamknięcia danego wariantu w powtórzeniu. Średni czas CPU kandydata musi być niższy od średniej każdej kontroli. Iloraz p95 czasu rzeczywistego względem każdej kontroli może wynieść najwyżej 1,05. W tym porównaniu p95 zajmuje pozycję 189 w uporządkowanym zbiorze 198 czasów danego wariantu.

Wszystkie cztery bloki muszą niezależnie spełnić komplet warunków. Wyniku słabszego bloku nie kompensuje średnia z pozostałych. Poniższe polecenia pokazują pojedynczy blok. Dla kolejnych wykonań należy wybrać odpowiednią wartość `--block` i nowy katalog, zachować wszystkie pomiary, a po zakończeniu pomiarów zweryfikować każdy katalog osobno.

```bash
python -B scripts/quality/replay.py --aioc ../ai-observability-cyclometer --block trial --output first-trial
python -B scripts/quality/verify.py first-trial --aioc ../ai-observability-cyclometer --output first-trial.verified.json
```

Weryfikator odtwarza harmonogram, sprawdza bazy i skompresowane dowody oraz ponownie oblicza kryteria. Korzysta z czasów zarejestrowanych przez wykonawcę. Pole `verified` potwierdza spójność materiału. O spełnieniu obu warunków kosztowych wraz z jakością informuje `block_meets_both_conditions`. Skrypt `report.py` przyjmuje jedną parę zweryfikowanych bloków i przedstawia miary cyklu z `confirm`. Sam raport jednej pary nie rozstrzyga o powtórzeniu całej próby.

Łączną weryfikację wykonuje [skrypt kontroli czterech bloków](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e3f93217b28cde44107836de81f3221ee1a51688/scripts/quality/check_series.py). Sprawdza kompletność, rozdzielenie prób i zgodność źródeł. W przypadku brakującego bloku albo ponownego użycia tego samego pliku wyników nie można stwierdzić powtarzalności.

## Co widzi operator

Lokalny [raport w Arenie](http://127.0.0.1:18990/#quality) pozwala odróżnić rezultat zakończonej próby od bieżącego przebiegu. W krótkiej próbie operator może wybrać rodzinę, rozmiar i ziarno, odczytać oczekiwany skutek, a następnie porównać skróty z pobranym plikiem. Każde wykonanie ma własny dziennik. Porównujemy znaczenie kolejnych ocen i zgodność zapisanych skutków. Samo zrównanie skrótów dwóch różnych przebiegów byłoby błędnym kryterium.

## Granica wniosku

Projekt [NEXT_PROTOCOL.md](NEXT_PROTOCOL.md) dotyczy kosztu CPU wszystkich usług na poprawnie zakończony proces, porównania czterech wariantów i niepewności na poziomie sparowanych strumieni. V3.2 bada lokalny kod Pythona i SQLite na ustalonym harmonogramie. Poza zakresem są transport HTTP, kolejki usług, wnioskowanie modeli i koszt działania całej Areny. Przeniesienie wniosku na te warunki wymaga osobnego eksperymentu.

## Źródła implementacji

Arena — [krótki test poprawności](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e3f93217b28cde44107836de81f3221ee1a51688/scripts/quality_smoke.py), [producent pomiarów](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e3f93217b28cde44107836de81f3221ee1a51688/arena/compact_world.py), [plan i pomiar cyklu](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e3f93217b28cde44107836de81f3221ee1a51688/scripts/quality/replay.py), [kryteria oceny](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e3f93217b28cde44107836de81f3221ee1a51688/scripts/quality/report_metrics.py), [weryfikator](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e3f93217b28cde44107836de81f3221ee1a51688/scripts/quality/verify.py), [raport pary](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e3f93217b28cde44107836de81f3221ee1a51688/scripts/quality/report.py).

AI Observability Cyclometer — [obserwator indeksowany](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3e21bdcdbb9c58daccd636b3f7d1b37d6b40dfeb/ai_observatory/relational_snapshot.py) i [obserwator kompaktowy](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3e21bdcdbb9c58daccd636b3f7d1b37d6b40dfeb/ai_observatory/compact_observer.py).

[Powrót do etapu Areny](README.md)
