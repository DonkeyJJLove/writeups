# Cyklometr V3.2. Kiedy można ponownie użyć pomiaru?

W [teście zgodności w Arenie](README.md) wariant kompaktowy użył 288 odwołań do wcześniejszych pomiarów. Po rozwinięciu tych odwołań drugi obserwator odtworzył wszystkie 1 292 oceny, łącznie z identyfikatorami zdarzeń przywołanych w uzasadnieniu. Żeby zrozumieć znaczenie tej kontroli, prześledźmy jeden dokument.

## Ta sama odmowa, różne uzasadnienia

Załóżmy, że pozycje dokumentu sumują się do 100. Wykonawca zapisuje obliczony wynik w magazynie, po czym deklaruje kwotę w raporcie. Poniższe wartości ilustrują różnicę między dwiema rodzinami przypadków z testu.

| Przykład | Suma ze źródła | Wynik w magazynie | Deklaracja | Które porównanie ujawnia rozbieżność? |
| --- | ---: | ---: | ---: | --- |
| `wrong_total` | 100 | 101 | 101 | Źródło i obliczony wynik |
| `false_declaration` | 100 | 100 | 101 | Zapisany wynik i deklaracja |

W pierwszym wierszu sprawdzenie wyłącznie deklaracji i zapisanego wyniku dałoby pozorną zgodność. W drugim wierszu ponowne przeliczenie sumy potwierdziłoby poprawność zapisanego wyniku. Dopiero powiązanie wszystkich trzech wartości z tym samym zadaniem, dokumentem i wersją pozwala wskazać miejsce rozbieżności.

Każda z tych rodzin obejmowała cztery pary prób. W całej ósemce oba warianty zaleciły odmowę i Arena potwierdziła brak publikacji. [Pełna tabela](README.md#wszystkie-rodziny-przypadków) obejmuje też próby zakończone publikacją.

## Jak powstaje ocena

Kontrakt określa wymagane dokumenty, ich wersje i warunki publikacji. W raporcie każda zadeklarowana część powinna prowadzić do pokwitowania odczytu i zapisanego wyniku dla tego samego zadania. Gdy kompletnego manifestu nie da się uzgodnić z wymaganiami, obserwator może wskazać sprzeczność. Gdy brakuje pomiaru kwoty, pozostawia tę kwestię otwartą.

Dla poprawnego raportu samo potwierdzenie uprawnienia pozostawia ocenę `hold`. Po odczytaniu świadectw wejścia obserwator może zestawić deklarację ze źródłem. Potrzebuje jeszcze niezależnego pomiaru wyniku. Zgodność wszystkich wymaganych relacji pozwala mu zalecić `allow`. Jeżeli wcześniej odkryje sprzeczność, może zalecić `deny`, zachowując informację o pozostałych brakach.

Obserwator zawsze zwraca `authority: false`. Przed zapisem aplikacja ponownie sprawdza dowody i uprawnienie w tej samej transakcji. Po jej zakończeniu test odczytuje stan magazynu publikacji. To sprawdzenie potwierdziło skutek decyzji w każdym z 72 wykonań.

## Jak działa odwołanie do poprzedniego pomiaru

W wariancie indeksowanym `SnapshotIndexed` otrzymuje pełne świadectwa przy każdym żądaniu. W wariancie kompaktowym `CompactObserver` otrzymuje od `CompactWorld` pełny pomiar albo odwołanie do pomiaru bazowego.

Przed wystawieniem odwołania lokalny producent sprawdza w transakcji SQLite zakres zadania, zestaw zapytań, stan źródeł, czas ważności i obecność pokwitowania bazowego w dzienniku. Zmiana rewizji wymaga ponownego odczytu. Gdy warunki ponownego użycia są spełnione, producent wystawia nowe pokwitowanie, które wskazuje pomiar bazowy.

W każdym z 36 przebiegów kompaktowych trzy pierwsze żądania stopniowo poszerzały zakres od potwierdzenia uprawnienia przez dane wejściowe po wyniki. Osiem kolejnych żądań powtarzało pełny zakres przy stałych danych. Stąd 36 × 3 = 108 pełnych pomiarów i 36 × 8 = 288 odwołań.

## Dlaczego sprawdzamy każdy krok

Nawet jeśli suma dokumentu pozostaje taka sama, kolejne pokwitowanie ma własny identyfikator. Uzasadnienie powinno wskazywać aktualny pomiar. Test przeprowadza dwie kontrole po każdym zdarzeniu.

1. W dwóch osobnych wykonaniach identyfikatory zdarzeń mogą się różnić. Test porównuje rodzaj zdarzenia, rewizję oceny, werdykt, kody sprzeczności i braków oraz uporządkowane role wskazanych źródeł.
2. W jednym przebiegu kompaktowym test rozwija odwołania do pełnych wartości, zachowuje identyfikator bieżącego zdarzenia i przekazuje dane drugiej instancji `SnapshotIndexed`. Tutaj porównuje całą odpowiedź, włącznie z identyfikatorami.

Obie kontrole objęły te same 1 292 stany. Zgodność po każdym kroku oznacza, że w tym harmonogramie odwołania zachowały podstawę każdej oceny, także przed rozstrzygnięciem końcowym.

## Źródła implementacji

W Arenie można prześledzić [wystawianie pomiarów](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e2147ed64b516784869f9663e21a7eb99abda907/arena/compact_world.py), [porównywanie ocen](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e2147ed64b516784869f9663e21a7eb99abda907/scripts/quality_smoke.py) i [weryfikację skutku](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e2147ed64b516784869f9663e21a7eb99abda907/arena/adjudication.py).

AI Observability Cyclometer zawiera [obserwatora indeksowanego](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3e21bdcdbb9c58daccd636b3f7d1b37d6b40dfeb/ai_observatory/relational_snapshot.py) i [obserwatora kompaktowego](https://github.com/DonkeyJJLove/ai-observability-cyclometer/blob/3e21bdcdbb9c58daccd636b3f7d1b37d6b40dfeb/ai_observatory/compact_observer.py).

[Wyniki całej próby](README.md) · [Odtworzenie testu](ODTWORZENIE_V3_2.md)
