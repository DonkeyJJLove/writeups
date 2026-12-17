# R20 — wynik kwalifikacji i kierunek obserwowalności kontrolowanej przez człowieka

**17 grudnia 2026 r.**  
**Status:** wąska kwalifikacja algorytmicznej oszczędności CPU pozytywna; bramka przewagi całego systemu niezaliczona.

## Co rzeczywiście wykazał R20F

W zamrożonym teście kwalifikacyjnym użyto 16 nowych ziaren dla każdej z dwóch syntetycznych domen, 100 000 przypadków na ziarno i 32 sparowane porównania. R20 oraz silny, niekrótkowzroczny planista grupowany wytworzyły identyczne ślady odczytów i decyzje we wszystkich parach. Łączny CPU planowania, kolejek, symulowanych odczytów i weryfikacji wyniósł 3 719,853 ms dla R20 oraz 7 001,282 ms dla referencji, czyli o 46,87% mniej dla R20. Każda z 16 par w każdej domenie przekroczyła próg 25% oszczędności; mediany redukcji wyniosły 49,42% w domenie stress i 44,19% w mixed. Przy założeniu niezależności ziaren w obrębie tego generatora jednostronne p wynosi 2⁻¹⁶ na domenę dla hipotezy, że prawdopodobieństwo osiągnięcia progu nie przekracza 0,5.

W tym teście każda metoda uzyskała 1 040 454 poprawnych rozstrzygnięć, pozostawiła 2 159 546 przypadków nierozstrzygniętych i nie wydała błędnego rozstrzygnięcia względem etykiety symulatora. Nie oznacza to 100% czułości: rozstrzygnięto 32,51% przypadków, a nierozstrzygnięcie pozostaje wynikiem nierozstrzygniętym. Świadectwo symulowane nie jest fizycznym dowodem przyczynowym. Ziarna są jednostkami porównania wydajności; 3,2 mln rekordów nie stanowi 3,2 mln niezależnych eksperymentów. Wynik warunkuje generator, wspólne informacje i środowisko pomiarowe.

To jest konkretny, powtarzalny przełom w koszcie pewnej części planowania przy zachowaniu zachowania silnej referencji. Nie jest to przewaga jakościowa nad tą referencją, dowód wykrywania ukrytej AI w Windows ani dowód wyższości nad pełnym torem OpenTelemetry.

## Wyniki, które ograniczają tezę

W R20D, przy wspólnym limicie CPU i odczytów, certyfikowana kontynuacja poprawiła liczbę rozstrzygnięć względem planisty myopic o około 6,1–10,8 punktu procentowego w badanych seriach. Względem silnego planisty niekrótkowzrocznego liczba decyzji była taka sama. Uwolniony czas CPU nie został jeszcze wykorzystany do pozyskania dodatkowych dowodów przy równym łącznym koszcie.

W R20C indeks dostępności przekaźników poprawił wyniki względem myopic w syntetycznym stresie, ale zużywał więcej CPU. R20B nie osiągnął progu 25% w porównaniu z wzmocnionym, grupowanym kopcem. Te wyniki wykluczają ogólną tezę, że każda nowa metastruktura jest lepsza od mocnej referencji.

Pierwsza próba integracji R20G zakończyła się błędem sesji laboratoryjnej bez wyniku. Osobny późniejszy test przez rzeczywisty OpenTelemetry Collector Contrib v0.167.0 objął osiem sparowanych przypadków na dwóch izolowanych laboratoriach. Skróty danych oraz decyzje były zgodne; analiza planowania zużyła o 30,65% mniej CPU, lecz całkowity CPU spadł o 3,15%, a czas ścienny o 2,97%. To jest mały wynik integracyjny, nie kwalifikacja przewagi całego systemu ani powtórzenie nieudanego R20G.

## Dlaczego obserwowalność musi mieścić człowieka

Model bezpieczeństwa skupiony na długu technologicznym nie opisuje całego ryzyka po jego ograniczeniu. Gdy systemy zmieniają się szybko, pozostają nieznane stany, nowe podatności i działania, dla których nie istnieje jeszcze sygnatura. Redukcja długu nie usuwa tej niepewności; zmienia to, co trzeba umieć obserwować. Odpowiedzią powinno być wcześniejsze wykrywanie zmian i jawne zachowanie niepewności, a nie dopisywanie pewności do brakujących sygnałów.

OpenTelemetry wnosi istotną semantykę i obserwowalność. Celem tego kierunku nie jest pobicie go przepustowością. Pytanie badawcze brzmi, czy sam algorytm może emitować w trakcie pracy warstwę sygnałów zrozumiałą dla operatora, innego systemu deterministycznego i AI. Ma ona pokazywać, jaki stan algorytm ocenia, który niezmiennik lub cel sprawdza, jaki dowód odczytał, czego nie udało się odczytać, jakie hipotezy pozostają, dlaczego wykonał następny krok, jak pewny jest wyniku i jaki skutek został niezależnie potwierdzony.

Koszt obliczeniowy takiej semantyki może być uzasadniony, jeśli poprawia kontrolę człowieka i pozwala AI doskonalić samą procedurę analizy. Człowiek nie musi reagować na każdy sygnał: obserwator może redukować zbędne odczyty i kierować uwagę ku dowodom rozstrzygającym. Brak odczytu musi jednak pozostać luką, a nie dowodem braku zagrożenia. Predykcja pominięcia wymaga zachowania warunków, w których pominięcie jest bezpieczne, oraz odwrócenia decyzji po zmianie warunków.

Trzy perspektywy przyszłej oceny należy raportować oddzielnie: koszt i opóźnienie obliczeń; poprawność epistemiczną, pokrycie i kalibrację; oraz to, czy człowiek potrafi zrozumieć podstawę decyzji, rozpoznać niepewność i właściwie zareagować. Trzecia perspektywa jest postulatem metodycznym — nie została jeszcze zmierzona w R20.

## Cyklometr jako trzy lustra — hipoteza projektowa

Robocza mapa trzech luster może zestawiać: model i niezmienniki, z którymi system rozpoczyna ocenę; aktualne obserwacje, relacje i pozostałe hipotezy; oraz rzeczywisty skutek z jego potwierdzeniem i sprzężeniem zwrotnym. Rekurencja ma wykrywać rozbieżności między tymi perspektywami i doprowadzać decyzję do stanu równowagi albo wstrzymywać ją, gdy nie ma uzgodnienia. Nazwy i granice luster są propozycją projektową do walidacji, nie wynikiem R20.

Warstwa sygnalizacyjna powinna być audytowalna i percepcyjnie oszczędna: każda informacja widoczna dla człowieka ma wskazywać źródło, czas, wersję, status kompletności, stopień niepewności i związek z podjętą czynnością. Pętla AI–AI może przyspieszać selekcję dowodów, ale nie może przejmować autoryzacji działań. W R20 nie testowano zrozumiałości interfejsu ani biometrycznego obciążenia operatora; potrzebny jest odrębny pomiar z użytkownikami.

## Następny etap

R21 powinien porównać R20 bez reinwestycji zaoszczędzonego budżetu z R20, który wykorzystuje go na dodatkowe, niezależne dowody, oraz z najsilniejszym adekwatnym planistą adaptacyjnym przy tym samym rzeczywistym koszcie CPU, czasu, odczytów i retencji. Protokół należy zamrozić przed holdoutem. Nierozstrzygnięcia trzeba liczyć jawnie, a jakość, koszt, dryf, opóźnienie, odporność na zmianę warunków i kontrolę operatora oceniać osobno.

W kierunku przyjętym dla kolejnej próby MOON ograniczenie 72 godzin ma zostać zastąpione ciągłym, wyłącznie obserwacyjnym trybem. Do czasu przygotowania i uruchomienia tej wersji stan bieżącej aplikacji pozostaje osobnym faktem. Pauzy, restarty, luki i zmiany wersji są osobnymi zdarzeniami w historii; brakujących okresów nie uzupełnia się wstecz. Wskazania nie wykonują automatycznych napraw ani nie zmieniają konfiguracji zabezpieczeń. Dane operacyjne konkretnego hosta pozostają prywatne. Wynik pilota nie zastępuje niezależnej kwalifikacji.

