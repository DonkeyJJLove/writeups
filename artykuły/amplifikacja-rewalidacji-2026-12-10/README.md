# Jedna zmiana uprawnień, tysiące sprawdzeń: co pokazał uruchomiony PoC

Uruchomiony lokalnie PoC pokazał, jak pojedyncza, zaufana zmiana członkostwa w grupie może uruchomić 12 288 ponownych ocen uprawnień i zmienić 8192 decyzje o dostępie. Model obejmował 65 536 dokumentów, z których 16 384 odwoływały się do zmienianej grupy. Wynik dotyczy metody EAGER_INDEXED, która aktualizuje zapamiętane decyzje od razu. Eksperyment mierzy wykonaną pracę wewnętrzną i rzeczywisty czas CPU. [D1]

## Dlaczego mała zmiana może mieć wiele następstw

Wyobraźmy sobie wspólną grupę pracowników uprawnionych do czytania dokumentów. Usunięcie członkostwa zmienia jeden fakt, ale wiele wcześniejszych odpowiedzi „czy można otworzyć ten dokument?” mogło od niego zależeć. System musi ustalić, które odpowiedzi zachowują ważność. Może wykonać tę pracę podczas aktualizacji albo odłożyć ją do chwili, gdy ktoś rzeczywiście zapyta o dokument.

W eksperymencie rozdzielono trzy wielkości: liczbę dokumentów odwołujących się do grupy, liczbę ponownych ocen oraz liczbę decyzji, których wartość się zmieniła. To istotne rozróżnienie. Część dokumentów miała bezpośrednią zgodę lub lokalny zakaz, więc indeks pomijał je podczas aktualizacji grupy. Inne pozostały w indeksie kandydatów i były ponownie oceniane, lecz zachowywały wcześniejszy wynik dzięki pozostałym uprawnieniom. Stąd 16 384 zależne dokumenty, 12 288 ocen i 8192 zmienione decyzje. Proporcje te wynikają z zadeklarowanej konstrukcji danych; nie są statystycznym prawem rzeczywistych systemów. [D1]

Przy mniejszym zakresie zależności również malała praca. Dla 64 dokumentów zależnych wykonano 48 rewalidacji, zmieniając 32 decyzje; mediana czasu CPU aktualizacji wyniosła 0,641 mikrosekundy. Dla 1024 dokumentów było to odpowiednio 768 ocen, 512 zmian i 4,636 mikrosekundy. Kontrole uzupełniają obraz: w EAGER_INDEXED zmiana lokalnego zakazu powodowała jedną ocenę podczas aktualizacji, zmiana nieużywanej grupy nie powodowała żadnej, a zapis niezmieniający stanu także nie powodował rewalidacji. [D1]

## Trzy sposoby zapłacenia za poprawny wynik

EAGER_INDEXED przechowuje gotowe decyzje i odwrotny indeks wskazujący dokumenty zależne od grupy. Dzięki temu omija dokumenty niezwiązane ze zmianą, ale od razu przelicza wskazany zbiór. DIRECT_FACTORED zapisuje aktualny fakt i oblicza odpowiedź przy każdym odczycie. VERSION_LAZY zachowuje wynik wraz z dokładnymi wersjami jego zależności. Przy odczycie sprawdza te wersje, a nieaktualny wynik przelicza. Odroczenie pracy nie oznacza zatem zgody na użycie starego uprawnienia. [D2]

Przy największym zakresie zależności i bez późniejszych zapytań mediana czasu CPU aktualizacji EAGER_INDEXED wyniosła 43,414 mikrosekundy, a mediana czasu rzeczywistego 43,184 mikrosekundy. Było to 51 pomiarów połączonych z trzech ziaren generatora. Raportowany p99 czasu rzeczywistego wyniósł 62,233 mikrosekundy i przy tej liczebności oraz przyjętym sposobie wyznaczania percentyla był równy maksimum. Nie należy traktować go jako stabilnego oszacowania rzadkich opóźnień produkcyjnych. [D1]

Najciekawsze porównanie obejmuje jednak aktualizację razem z późniejszymi odczytami. Po 64 zapytaniach mediana łącznego czasu CPU wyniosła 42,964 mikrosekundy dla EAGER_INDEXED, 0,581 dla DIRECT_FACTORED i 1,403 dla VERSION_LAZY. W tym krótkim horyzoncie natychmiastowe przeliczenie wielu odpowiedzi kosztowało więcej niż praca potrzebna do obsługi odczytów. Ścieżka 64 zapytań była kontrolowana: obejmowała 32 dokumenty zależne i 32 pozostałe. Nie odtwarzała zmierzonego ruchu użytkowników. [D1] [D2]

Po 65 536 zapytaniach, obejmujących wszystkie dokumenty, kolejność się odwróciła. Łączna mediana CPU wyniosła 0,442916 milisekundy dla EAGER_INDEXED, 0,617564 dla DIRECT_FACTORED i 1,668059 dla VERSION_LAZY. Gotowe decyzje pozwoliły odrobić wcześniejszy koszt aktualizacji. Metoda leniwa ponosiła dodatkowy koszt sprawdzania wersji i odświeżania certyfikatów. Wyniki pokazują kompromis zależny od liczby odczytów i konstrukcji reprezentacji, a nie uniwersalną przewagę jednej metody. [D1]

## Co rzeczywiście sprawdzono

Każda metoda obsłużyła w mierzonych powtórzeniach 40 147 200 zapytań: 21 932 856 zakończyło się zgodą, a 18 214 344 odmową. Nie stwierdzono rozbieżności. Niezależny walidator w Pythonie uzyskał PASS dla dziewięciu zestawów danych i 36 stanów po zdarzeniach, porównując 7 077 888 rzeczywistych decyzji metod i tyle samo wyników odczytu. Odtwarzał wyeksportowane stany; nie uruchamiał ponownie prób czasowych. Zgodność potwierdza zachowanie w sprawdzonym protokole, nie dowodzi poprawności dowolnych przyszłych sekwencji zmian. [D2]

Pomiary mają też ograniczenia rozdzielczości. Mediany kalibracji wyniosły 170 nanosekund dla CPU i 20 nanosekund dla czasu rzeczywistego. Dlatego nie wyciągamy spektakularnych mnożników przyspieszenia z dzielenia przez niemal zerowy koszt prostej aktualizacji. Liczby rewalidacji opisują strukturę pracy, natomiast czasy są obserwacjami z konkretnego uruchomienia. [D1]

## Znany mechanizm, przydatny eksperyment

Podobna zależność między pojedynczą zmianą a wieloma aktualizacjami jest opisana w Zanzibarze. Publikacja z 2019 roku podaje, że jedna zmiana relacji może prowadzić do dziesiątek tysięcy zdarzeń w indeksie Leopard. Jednocześnie przedstawia zabezpieczenia produkcyjne: wersjonowanie kluczy cache, współdzielenie obliczeń i izolację zużycia zasobów. Nasz model nie ujawnia luki w Zanzibarze. Pokazuje uproszczony fragment problemu, który autorzy tego systemu już rozpoznali. [1]

Szersze podstawy daje praca Umuta Acara o obliczeniach samodostosowujących się: śledzeniu zależności i propagowaniu zmian zamiast powtarzania całych obliczeń. Google SRE uzupełnia tę perspektywę praktycznie: liczba żądań jest słabym zastępnikiem rzeczywistego zużycia zasobów, a limity przypisane klientom pomagają izolować przeciążenie. Wartość tego PoC leży w rozdzieleniu skutku logicznego, wykonanej pracy i kosztu czasowego oraz w sprawdzeniu, kiedy koszt aktualizacji wraca jako oszczędność przy odczytach. [2] [3]

Zakres wyniku jest określony: wykazano amplifikację pracy w materializowanej implementacji i porównano ją z równoważnymi metodami. Nie mierzono utraty dostępności usługi, dlatego tego doświadczenia nie nazywamy wykonanym DDoS. [D2]

## Źródła i dane

[D1] Dane własne eksperymentu z 10 grudnia 2026 r.: [WYNIKI_KLUCZOWE.json](../../badania/2026-12-10-amplifikacja/WYNIKI_KLUCZOWE.json). Agregaty: [configuration_summary.csv](analysis/configuration_summary.csv).

[D2] Dane własne: [measurements.csv](results/measurements.csv), [counters.csv](results/counters.csv), [validation_main.json](validation_main.json) oraz opis protokołu i metod w [README_ENGINE.md](README_ENGINE.md).

[1] Ruoming Pang i in., „Zanzibar: Google’s Consistent, Global Authorization System”, USENIX ATC 2019, s. 33–46, szczególnie §3.2.4–3.2.6. [Pełna publikacja](https://www.usenix.org/system/files/atc19-pang.pdf).

[2] Umut A. Acar, „Self-Adjusting Computation”, rozprawa doktorska, Carnegie Mellon University, 2005, CMU-CS-05-129. Wykorzystano instytucjonalny abstrakt: [rekord CMU](https://csd.cs.cmu.edu/academics/doctoral/degrees-conferred/umut-a-acar).

[3] Alejandro Forero Cuervo, „Handling Overload”, rozdział 21 w „Site Reliability Engineering: How Google Runs Production Systems”, 2016, szczególnie „The Pitfalls of Queries per Second” i „Per-Customer Limits”. [Pełny rozdział Google SRE](https://sre.google/sre-book/handling-overload/).

**Status dowodu:** amplifikacja pracy potwierdzona; utrata dostępności i DDoS nie zostały wykazane. [Raport](../../badania/2026-12-10-amplifikacja/Raport_POC_amplifikacji_2026-12-10.md). Surowe dane i kod nie są jeszcze dostępne w repozytorium.
