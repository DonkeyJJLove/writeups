# MOON ŁOŚ 16.0.13 DEV — od sygnału do częściowej rekonstrukcji

**28 grudnia 2026 r. · R27.010-K5C · aktualizacja techniczna DEV, nie kwalifikacja R21.**

Aplikacja Windows łączy deterministyczne przetwarzanie śladów, niezależną implementację algorytmu referencyjnego, lokalne modele Bielik i GPT-OSS oraz kontrolę kompletności. Raport ma umożliwić operatorowi oddzielenie faktu jednostkowego od hipotezy o całym zdarzeniu. Osobne algorytmy mogą sprawdzać ten sam materiał; ich zgodność nie jest niezależnością źródeł.

## Mechanizm

K3 prezentuje fakty, brakujące obserwacje i możliwe dalsze sprawdzenia. K4 może warunkowo odczytać bieżący stan obiektu BITS, którego nie wolno mylić z historycznym stanem. K5A zachowuje poprawną lokalną tożsamość zadania mimo nierozliczenia pozostałych kanałów. K5B rozdziela oryginalną migawkę pomiarową od odczytu rekonstrukcyjnego. K5C integruje wyniki, zachowując oddzielne liczniki kandydatów deterministycznych, potwierdzonych ustaleń lokalnych oraz krawędzi L2 po bramce. Modele mogą proponować hipotezę i test, lecz wynik pozostaje doradczy.

## Przykład odtwarzalny (syntetyczny)

Publiczny test `test_k5c_synthesis.py` na sześciu syntetycznych rekordach modeluje zmianę trybu usługi oraz odrębne identyfikatory zadania i transferu. Algorytm może rozpoznać dwie relacje kandydackie i jedną lokalną tożsamość zadania. Brak rozliczenia podstawy Security (1 oczekiwany, 0 dopasowanych) blokuje pełne rozstrzygnięcie: 0 zaakceptowanych krawędzi L2, HOLD. Bez dowodu wspólnej generacji i identyfikatora nie wolno składać zadania i transferu w jeden łańcuch skutku. Nazwa programu nie poświadcza wykonawcy. Planer jest w teście zastąpiony kontrolowanym wynikiem ADVISORY; nie jest to pomiar jakości AI.

## Odbiór i ograniczenia

Kod po scaleniu: `77ede0d6a35bf0019318a37ffd8b63681306e305`. Regresja Windows 737 wykrytych, 720 zaliczonych, 17 pominiętych, 0 błędów; 35/35 testów ukierunkowanych, 5/5 nowych metod K5C. Kontrolowany build, kontrola pakietu i izolowany self-check PASS, CI 4/4. Przed poprawką 4/5 metod K5C niezaliczonych po naprawie fixture; ujawniono i naprawiono regresję K4. Szczegóły w checkpointcie. Nie powstał niezależny ślepy holdout, porównanie czterech ramion o pełnym koszcie ani test operatora. Nie twierdzimy, że system wykrywa dowolny udział AI, potwierdza złośliwość, sprawcę, intencję lub przewagę nad pełnym torem OpenTelemetry.

Następny proponowany falsyfikator K5D (DESIGN_NOT_EXECUTED): jawne wiązanie zadania, transferu i niezależnej informacji o generacji obiektu, konsumencie i skutku. Odrzucić niejednoznaczne, podstawione, zduplikowane i brakujące powiązania. Nie zmieniać zamrożonych progów ani nie traktować syntetyki jako niezależnej obserwacji środowiska. Oddzielny [protokół R21](R21-protokol.md) pozostaje w mocy.

## Dowody publiczne

- [Rewizja skonsolidowana](https://github.com/DonkeyJJLove/moon-los/commit/77ede0d6a35bf0019318a37ffd8b63681306e305)
- [Test K5C](https://github.com/DonkeyJJLove/moon-los/blob/77ede0d6a35bf0019318a37ffd8b63681306e305/test_k5c_synthesis.py)
- [CI #408](https://github.com/DonkeyJJLove/moon-los/actions/runs/52294375308)
- [Checkpoint](https://github.com/DonkeyJJLove/moon-los/blob/main/research/r27/evidence/R27.010-K5C-CHECKPOINT.md)
- [Karta wydania](https://github.com/DonkeyJJLove/moon-los/blob/main/R27-RELEASE-16.0.13-DEV.md)
