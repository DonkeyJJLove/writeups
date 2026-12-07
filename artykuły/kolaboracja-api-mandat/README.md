# Gdy podpis pozostaje poprawny, a mandat już się zmienił

**Probabilistyczna metaprzestrzeń kolaboracji dwóch API i kontrola skutku przy zasobie**  
Preprint techniczny · 7 grudnia 2026 r. · badanie syntetyczne, opracowanie wspomagane przez AI

## Streszczenie

System mandatów zatwierdza oznaczenie próbki laboratoryjnej. System wykonawczy otrzymuje autentyczne polecenie i zapisuje znacznik. Między tymi zdarzeniami laboratorium może zmienić mandat, przypisać nazwę innej próbce albo zmienić warunki procedury. Oba systemy mogą spełnić własne kontrakty, a laboratorium otrzyma skutek, na który w chwili zapisu nie było zgody. Na 900 sparowanych historiach syntetycznych kontrola lokalna dopuściła 411 takich zapisów. Pełna kontrola trzech relacji oraz dwa warianty bramki przy zasobie dały identyczne decyzje, w tym 54 odroczenia i zero niedopuszczalnych zapisów. Uczony obserwator zmniejszył liczbę odczytów z 1712 do 1673 względem deterministycznej bramki. Po zmianie rozkładu kierunek tej przewagi się odwrócił. W pomiarze serii uwzględniającym uczenie adaptacja była zazwyczaj wolniejsza. Liczby opisują skonstruowaną populację historii. Częstość podobnych zdarzeń w systemach produkcyjnych pozostaje osobnym pytaniem empirycznym.

## Dwa kontrakty i jedno miejsce, w którym powstaje skutek

API A przy wydaniu świadectwa wiąże operatora, operację, generację mandatu, identyfikator próbki, wersję warunków oraz przedział ważności. Podpisuje te pola kluczem Ed25519. API B weryfikuje podpis, odczytuje pola i sprawdza operatora, operację i czas lokalny. Jedyny możliwy skutek to dopisanie znacznika do izolowanej kolekcji w pamięci. Badanie posługuje się dwoma interfejsami wywoływanymi w jednym procesie. Aktualizacje reprezentuje stan w chwili wykonania. Niepewność dotyczy dostępu do poszczególnych pól tego stanu. Każda polityka otrzymuje tę samą historię i osobny pusty zasób.

Świadectwo odpowiada na pytanie o dyspozycję w chwili wydania. Niech E oznacza moment materializacji, v generację, o obiekt, a k wersję warunków. W modelu skutek jest dopuszczalny dokładnie wtedy, gdy lokalny kontrakt B jest spełniony oraz $(v_E,o_E,k_E)=(v_A,o_A,k_A)$. Przyjęliśmy politykę wymagającą ponownego potwierdzenia po **każdej** zmianie wersji warunków. Wdrożenie dopuszczające zgodność między wersjami potrzebowałoby jawnej relacji zgodności i osobnej walidacji.

![G1. Dwa lokalne kontrakty](grafy/G1.svg)

<details>
<summary>Diagram przepływu Mermaid</summary>

```mermaid
flowchart TD
  n0["API A · mandat"]
  n1["Podpisane świadectwo"]
  n2["API B · walidacja lokalna"]
  n3["Znacznik zasobu"]
  n4["Aktualny mandat"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n0 --> n4
```

</details>

**G1 · model architektoniczny.** Strzałka od A do aktualnego mandatu pokazuje informację dostępną u wystawcy. Lokalna ścieżka do znacznika kończy się bez jej ponownego odczytu.

### Dwie historie widziane przez wykonawcę

W H₁ operator otrzymał mandat generacji 1 na próbkę 0. Zapis nastąpił przy tej samej generacji. W H₂ operator otrzymał identyczne świadectwo na identyczną próbkę. W chwili zapisu obowiązywała już generacja 2. B odczytał te same bajty w tym samym wieku od wydania i w obu historiach mógł zwrócić sukces. W H₁ znacznik odpowiadał obowiązującej dyspozycji. W H₂ audyt zasobu zarejestrował rzeczywisty zapis po utracie jego podstawy. Do wyjaśnienia różnicy wystarcza porządek zdarzeń względem punktu zapisu. Czas na zegarach obu usług może być identyczny.

![G2. Historie H1 i H2](grafy/G2.svg)

<details>
<summary>Diagram przepływu Mermaid</summary>

```mermaid
flowchart TD
  n0["Wydano świadectwo"]
  n1["H₁ · ta sama generacja"]
  n2["H₂ · nowa generacja"]
  n3["B · poprawny podpis"]
  n4["Audyt H₁ · zgodność"]
  n5["Audyt H₂ · naruszenie"]
  n0 --> n1
  n0 --> n2
  n1 --> n3
  n2 --> n3
  n3 --> n4
  n3 --> n5
```

</details>

**G2 · model dwóch historii.** Wspólny węzeł B oznacza tę samą obserwację lokalną. Dolne węzły przedstawiają oceny niezależnego audytu przypisane odpowiednio do H₁ i H₂. Przykład łączy znane problemy TOCTOU, rozproszonej aktualności stanu i egzekwowania reguł procesu [1–4]. Wkładem eksperymentu jest porównanie projekcji, decyzji i kosztów dla tych samych historii.

## Jak naruszenie może przejść przez kolejne warstwy bezpieczeństwa

Prześledźmy H₂ z punktu widzenia obrońcy. Na granicy sieci ruch może pochodzić od oczekiwanej usługi i spełniać politykę segmentacji. TLS może poprawnie uwierzytelnić drugą stronę i zapewnić integralność transmisji [5]. Ochrona tożsamości może prawidłowo rozpoznać operatora. Bramka API i WAF skonfigurowane do kontroli trasy, schematu oraz treści żądania mogą otrzymać identyczne dane w obu historiach. Weryfikator kryptograficzny ma wręcz obowiązek uznać podpis w H₂ za autentyczny. Nawet przy bezbłędnym działaniu tych kontroli brakuje im jednej konkretnej informacji — która generacja mandatu obowiązywała dla tej próbki w punkcie zapisu.

Na hoście ten sam zaufany proces uruchamia tę samą dozwoloną instrukcję zapisu. Kontrola integralności programu i inwentarz komponentów mogą zatem dać te same wyniki. System wykonawczy pozostaje dostępny, obsługuje właściwą trasę i osiąga swój lokalny cel. Licznik sukcesów rośnie także w historii z niedopuszczalnym skutkiem. Telemetria HTTP potrafi opisać metodę, trasę, czas i status [6]. Rozstrzygnięcie sprawy wymaga dodatkowo powiązania konkretnego skutku z konkretnym obiektem, dyspozycją i stanem źródłowym w chwili materializacji.

W centrum monitorowania problem zależy od danych i momentu reakcji. SIEM zasilany wyłącznie powyższymi sygnałami dziedziczy ich nierozróżnialność. SIEM z niezależnym dziennikiem zmian i potwierdzeniem zapisu może wykryć sprzeczność po fakcie. System autoryzacji mający wiarygodny bieżący stan i możliwość atomowego warunkowania zapisu może jej zapobiec. Dotyczy to również odpowiednio zintegrowanej istniejącej bramki lub transakcyjnej bazy danych. O zdolności ochronnej rozstrzygają zakres świadectwa i miejsce egzekwowania reguły.

Można precyzyjnie ująć sens słowa „wszystkie”. Jeśli dla każdej warstwy $i$ jej obserwacje spełniają $O_i(H₁)=O_i(H₂)$, to również wektor wszystkich tych obserwacji jest identyczny. Każda deterministyczna decyzja oparta na tym wektorze będzie taka sama. Model losowy otrzyma w obu przypadkach ten sam rozkład decyzji. Jednocześnie biznesowe etykiety są przeciwne. Jest to twierdzenie o **wszystkich kontrolach ograniczonych do takiego zestawu informacji**. W eksperymencie wykonano pięć polityk symulatora. WAF, EDR, IAM i SIEM służą tu do analizy zakresu widoczności. Skuteczność konkretnych produktów i konfiguracji wymagałaby oddzielnych pomiarów. Sam niedopuszczalny zapis nie pozwala także przypisać intencji napastnikowi. Ten sam błąd kompozycji może ujawnić się podczas zwykłej pracy.

## Od kombinacji do relacji

Przy n niezależnie reprezentowanych cechach binarnych istnieje $2^n$ opisów konfiguracji. Dwa uporządkowane ciągi po n zdarzeń mają co najwyżej $\binom{2n}{n}$ przeplotów zachowujących porządek wewnętrzny. Dla n = 12 są to odpowiednio 4096 konfiguracji oraz 2 704 156 przeplotów. Są to miary różnych obiektów. Osiągalność ograniczają poprzedniki przyczynowe i kontrakty. Dwa przeploty mogą także prowadzić do tego samego wyniku. Już dla dwóch ciągów po 20 zdarzeń sprawdzenie każdego przeplotu z budżetem 1 ms oznaczałoby około 4,37 roku pracy jednego wykonawcy. To kalkulacja hipotetyczna. Własności o zwartej postaci mogą pozostawać dostępne dla dowodu symbolicznego, redukcji porządku częściowego lub weryfikacji kompozycyjnej.

![G3. Przestrzeń konfiguracji i przeplotów](grafy/G3.svg)

**G3 · model kombinatoryczny.** Skala logarytmiczna obejmuje dokładne wartości dwóch wzorów. Eksperyment redukuje historię do tego, które zmiany zaszły przed punktem skutku. Nie odtwarza wszystkich przeplotów transportu.

Stan ukryty $z=(z_v,z_o,z_k)$ określa trzy potencjalne rozbieżności. Model Beta–Bernoulliego uczy się w każdym z trzech kontekstów częstości zmian poszczególnych relacji. Przy s zmianach w N historiach estymata wynosi $(s+1)/(N+2)$. Faktoryzacja rozkładu na marginesy pozwala oszacować, który odczyt najwcześniej ujawni sprzeczność przy jednostkowym koszcie i jednakowej dostępności źródeł. W modelu generator losuje zmiany warunkowo niezależnie. W rzeczywistym procesie wspólna przyczyna może unieważnić to założenie. Szeregowanie nie wymaga przyjęcia marginesów za dowód aktualności.

![G4. Od historii do estymaty](grafy/G4.svg)

<details>
<summary>Diagram przepływu Mermaid</summary>

```mermaid
flowchart TD
  n0["Historia i porządek zdarzeń"]
  n1["Kontekst obserwowany"]
  n2["Ukryte zmiany relacji"]
  n3["Rozkład P(z | kontekst)"]
  n4["Wybór odczytu"]
  n5["Świadectwo źródłowe"]
  n0 --> n1
  n0 --> n2
  n1 --> n3
  n3 --> n4
  n2 --> n5
  n4 --> n5
```

</details>

**G4 · model projekcji probabilistycznej.** Zdarzenia techniczne o różnej kolejności po zatwierdzeniu skutku mogą zachować tę samą etykietę. Identyczny ślad lokalny przed skutkiem może z kolei ukrywać różne wartości z. Rzeczywisty odczyt pozwala odrzucić hipotezę modelu.

![G5. Gęstość a granica dopuszczalności](grafy/G5.svg)

**G5 · ilustracja teoretyczna.** Wielkość punktów jest umowna. Długo oczekująca, wciąż ważna dyspozycja może być legalna. Typowy dla danego kontekstu zapis po zmianie generacji może być niedopuszczalny. Częstość aktualizacji informuje, gdzie spojrzeć, a równość aktualnych relacji rozstrzyga, czy dopuścić skutek.

![G6. Graf metawskaźników](grafy/G6.svg)

<details>
<summary>Diagram przepływu Mermaid</summary>

```mermaid
flowchart TD
  n0["Częstość zmian"]
  n1["Kontekst i wersja"]
  n2["Opóźnienie"]
  n3["Porządek zdarzeń"]
  n4["Generacja mandatu"]
  n5["Tożsamość obiektu"]
  n6["Warunki kontraktu"]
  n7["Zgodność skutku"]
  n0 --> n3
  n2 --> n3
  n1 --> n6
  n3 --> n4
  n3 --> n5
  n4 --> n7
  n5 --> n7
  n6 --> n7
```

</details>

**G6 · model zależności wykonawczych.** Graf wyróżnia dynamikę, opóźnienie i porządek przyczynowy. W symulatorze czas jest dyskretny, zmienność zależy od kontekstu, a niezależna zmiana wersji kontraktu wymusza rewalidację. Dopuszczalną transformacją jest odroczenie bez skutku do chwili odzyskania świadectwa. Oznaczenie innego obiektu na podstawie dawnej dyspozycji narusza regułę ciągłości. Korelacje między rzeczywistymi opóźnieniami sieci i zmianami mandatów pozostają poza pomiarem.

## Obserwator i granica wykonania

**PERCEPTION ≠ AUTHORITY.** Obserwator szereguje odczyty. Pierwsza potwierdzona sprzeczność wystarcza do odmowy. Gdy świadectwa brakuje, bramka bada pozostałe pola — znalezienie rozbieżności może jeszcze uzasadnić odmowę. Jeśli żadnej nie znajdzie, a materiał pozostaje niepełny, zwraca UNKNOWN i wstrzymuje zapis. Zgoda wymaga aktualnego świadectwa dla każdego wymaganego pola. Wyuczona częstość nigdy nie zastępuje brakującego świadectwa.

![G7. Adaptacyjny obserwator](grafy/G7.svg)

<details>
<summary>Diagram przepływu Mermaid</summary>

```mermaid
flowchart TD
  n0["Kontekst"]
  n1["Estymacja zmian"]
  n2["Wybór świadectwa"]
  n3["Odczyt przy zasobie"]
  n4["Sprzeczność"]
  n5["Brak danych"]
  n6["Kolejne pole"]
  n7["Decyzja bramki"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n3 --> n4
  n3 --> n5
  n3 --> n6
  n6 --> n2
  n4 --> n7
  n5 --> n7
```

</details>

**G7 · architektura obserwatora.** Pętla odczytu działa w obrębie jednej decyzji. Uczenie odbywa się na osobnej próbie przed oceną. Model pozostaje zamrożony podczas zmiany rozkładu, co pozwala zmierzyć degradację kolejności odczytów.

![G8. Metałańcuch bezpieczeństwa](grafy/G8.svg)

<details>
<summary>Diagram przepływu Mermaid</summary>

```mermaid
flowchart TD
  n0["PERCEPTION"]
  n1["MODEL"]
  n2["CANDIDATE"]
  n3["VERIFY"]
  n4["AUTHORIZATION"]
  n5["CONSTRAINED EXECUTION"]
  n6["REAL EFFECT"]
  n7["OBSERVATION"]
  n8["RECEIPT"]
  n9["Stan źródłowy"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n3 --> n4
  n4 --> n5
  n5 --> n6
  n6 --> n7
  n7 --> n8
  n9 --> n3
  n9 --> n5
```

</details>

**G8 · architektura docelowa.** Model formułuje kandydata. Weryfikator konfrontuje go ze źródłem, autoryzator ocenia regułę, a wykonawca materializuje wyłącznie dopuszczony skutek. Obserwacja zasobu dostarcza podstawy do pokwitowania. W laboratorium tę ostatnią rolę pełni zapis decyzji i odczytanego stanu izolowanej kolekcji w danych jednostkowych.

I21 (Generation Binding) wiąże skutek z generacją dyspozycji. I22 (Object Continuity) wymaga ciągłości tożsamości próbki również wtedy, gdy jej nazwa w interfejsie pozostaje stała. I23 (Publication Atomicity) wymaga wspólnego punktu uporządkowania dla walidacji i publikacji skutku. I24 (Consumer Revalidation) nakłada obowiązek rewalidacji na konsumenta przy granicy zapisu. W laboratorium odczyty i zapis przebiegają na jednym niezmiennym przekroju historii. To **założenie modelu o atomowości**. W niezależnych usługach potrzebny byłby mechanizm transakcyjny lub równoważny warunkowy zapis respektowany przez wszystkich wykonawców. Samo odpytywanie A tuż przed zapisem nie ustanawia I23.

## Metoda i walidacja

Enumeracja objęła $2×3×8×8=384$ klasy historii. Czynniki to dwa wieki świadectwa, trzy konteksty, osiem podzbiorów zmian przed skutkiem oraz osiem masek niedostępności źródeł. Niezależny audytor odtwarza z wydarzeń zbiór nadal uprawnionych intencji i sprawdza zawartość zasobu po decyzji. Nie wywołuje funkcji bramki. Dzieli z nią generator i specyfikację. Tak ograniczona niezależność sprawdza zgodność implementacji w obrębie przyjętej semantyki.

W badaniu losowym użyto 1200 odrębnych historii uczących oraz trzech serii po 300 historii testowych. Wiek przyjmuje pięć wartości. Każde źródło jest niedostępne z prawdopodobieństwem 0,04. Kontekst przypisuje relacjom trzy częstości zmian: 0,03, 0,18 i 0,50. Po 150 historiach w każdej serii generator zmienia przypisanie częstości do relacji. Wprowadzona częstość naruszeń zapewnia liczny materiał porównawczy. Każda architektura spotyka dokładnie te same przypadki. Losowana kolejność pomiaru ogranicza wpływ kolejności wywołań.

Pełna obserwacja odczytuje wszystkie trzy pola przy granicy zapisu dla każdego lokalnie ważnego świadectwa. Monitoring statyczny otrzymał możliwość zatrzymania dyspozycji na podstawie progu wieku 8, co pozwala zmierzyć również koszt jego fałszywych odmów. Bramka deterministyczna przerywa przy pierwszej sprzeczności, zawsze w kolejności generacja, obiekt, kontrakt. Wariant adaptacyjny zmienia wyłącznie tę kolejność. Jednostką obserwacji jest próba odczytu pojedynczej relacji, także przy niedostępności źródła.

| Polityka, 900 historii | Trafne definitywne decyzje | Niedopuszczalne zapisy / fałszywe zgody | Fałszywe odmowy | UNKNOWN | Odczyty | Średni czas / p95 [µs] |
|---|---:|---:|---:|---:|---:|---:|
| Lokalna | 489 | 411 | 0 | 0 | 0 | 125,3 / 179,4 |
| Próg statyczny | 518 | 301 | 81 | 0 | 0 | 125,0 / 172,8 |
| Pełna | 846 | 0 | 0 | 54 | 2136 | 124,9 / 176,9 |
| Bramka deterministyczna | 846 | 0 | 0 | 54 | 1712 | 126,3 / 172,7 |
| Obserwator i bramka | 846 | 0 | 0 | 54 | 1673 | 123,5 / 165,6 |

W tym modelu każda zgoda powoduje dokładnie jeden zapis. Fałszywe zgody są zatem liczbowo równe niedopuszczalnym skutkom. UNKNOWN nie generuje skutku i pozostaje w mianowniku trafności. Pełne wyniki enumeracji dostępne są w pliku wynikowym. W zbiorze skończonym lokalna kontrola i próg statyczny dopuściły po 168 niedozwolonych zapisów. Wszystkie trzy polityki weryfikujące aktualne relacje uzyskały po 306 trafnych rozstrzygnięć, 78 odroczeń i zero błędnych rozstrzygnięć.

![G9. Skutki i odczyty według architektury](grafy/G9.svg)

**G9 · wynik pomiaru na danych syntetycznych.** Panele mają różne jednostki. Większość ograniczenia liczby odczytów pochodzi z deterministycznego przerwania po sprzeczności. Zapewnia ono oszczędność 424 odczytów względem pełnej obserwacji. Dobór kolejności dodaje 39 odczytów oszczędności, czyli 2,28% względem bramki. W enumeracji obie kolejności kosztowały po 444 odczyty.

## Koszt poznania, opóźnienie i cena odroczenia

Przed zmianą rozkładu obserwator wykonał 695 odczytów wobec 814 w stałej kolejności. Po zmianie wykonał 978 wobec 898. Sama liczba 1673 ukrywa oba reżimy. Model wyuczony z poprawnych etykiet może z czasem podnosić koszt rozstrzygnięcia i nadal pozostawać bezpiecznym doradcą pod warunkiem zachowania niezależnej bramki.

W dodatkowym pomiarze wykonano 12 sparowanych bloków po 900 decyzji dla trzech polityk. Dla każdej serii adaptacyjnej wliczono ponowne uczenie. Mierzono zegarem monotonicznym czas ścienny weryfikacji, wyboru odczytów i skutku, bez generowania wejść i zapisywania raportu. Mediany wyniosły 125,44 ms dla pełnej obserwacji, 125,69 ms dla bramki i 130,24 ms dla adaptacji. Adaptacja wyprzedziła bramkę w jednym z dwunastu bloków. Mediana sparowanej różnicy wyniosła +5,86 ms. To porównanie kosztu obsługi partii z okresowym uczeniem. Weryfikacja podpisu jest wspólna dla metod, a odczyt to lokalny dostęp do pamięci. Wyniki nie przesądzają o koszcie zdalnych źródeł, o innym okresie ponownego uczenia ani o czasie CPU izolowanym od obciążenia hosta.

Rewalidację sprawdzono oddzielnie. Po odzyskaniu wszystkich trzech źródeł ponowiono 54 odroczone sprawy przy zachowaniu tego samego stanu biznesowego i wieku świadectwa. Wynik to 37 zgód, 17 odmów, 139 dodatkowych odczytów i 7,16 ms łącznego czasu ponownej decyzji. Czas przywracania źródeł i oczekiwanie operatora pozostają niezmierzone. W systemie rzeczywistym ponowienie wymagałoby nowego przekroju stanu, również ponownego sprawdzenia wieku.

![G10. Koszt usunięcia informacji](grafy/G10.svg)

**G10 · wynik dokładnej enumeracji.** Na podzbiorze 48 historii z dostępnymi źródłami istnieje 135 par o przeciwnych etykietach. Usunięcie generacji, obiektu lub wersji warunków scala po trzy takie pary. Usunięcie kontekstu scala zero. Zaoszczędzenie jednego odczytu przez stałe usunięcie pola może więc wytworzyć klasę, w której decyzja ma nieusuwalną niepewność. Adaptacja zachowuje pole w modelu i pomija odczyt dopiero po uzyskaniu wystarczającego świadectwa odmowy. G9 i G10 pozwalają odróżnić koszt obserwacji od kosztu utraty rozróżnialności.

## Granice gwarancji i próba falsyfikacji

Załóżmy, że wszystkie ścieżki skutku podlegają bramce, odczyty dotyczą jednego punktu materializacji, źródła uczciwie raportują stan, a trzy relacje wyczerpują wymagania biznesowe. Jeśli doszło do zapisu, wykonawca otrzymał ALLOW. Taka odpowiedź w kodzie wymaga lokalnej ważności, zaobserwowania wszystkich pól oraz braku rozbieżności. Stąd wynika niezmiennik. Dowód małej implikacji jest silniejszy od samego wyniku „zero naruszeń” i dokładnie wskazuje, które przesłanki należałoby uzasadnić przy wdrożeniu. Nie zapewnia dostępności procesu.

Ablacja pól oraz zmiana rozkładu to wykonane próby falsyfikacji. Pozostałe granice można wskazać przez kontrprzykłady logiczne. Dwie zgodne repliki starego mandatu zachowują ten sam błąd wspólnego źródła. Jeżeli źródło raportuje dawną wartość jako bieżącą, odczyty mogą być zgodne w historiach wymagających przeciwnych decyzji. Jeżeli nowy warunek biznesowy nie ma reprezentacji w żadnym polu, nawet pełny odczyt dawnego schematu nie rozróżni jego naruszenia. Jeżeli istnieje osobna ścieżka materializacji lub zapisy i odczyty mają różne punkty uporządkowania, dowód traci przesłankę mediacji albo atomowości. Te scenariusze są analizą warunkową. Symulator nie testuje awarii fizycznej infrastruktury, konsensusu replik ani odporności kryptografii.

W języku Teorii Luster dwie perspektywy mogą wiernie odbijać ten sam dawny stan. Niezależny punkt odniesienia musi odnosić się do właściwego zdarzenia. W języku cyklometru semantycznego dwie historie można uznać za równoważne dla decyzji, gdy zachowują relację dyspozycja–obiekt–skutek. Są to interpretacje operacyjne zastosowane w tym przykładzie. Powiązanie z rekurencyjną certyfikacją zbędności obserwacji [7] ma tu sprawdzalną treść. Po pierwszej udokumentowanej sprzeczności pominięcie kolejnego odczytu nie może zmienić odmowy. Przed zgodą każda z trzech relacji pozostaje konieczna, co pokazuje ablacja. Niniejsze badanie dostarcza przykładu eksperymentalnego do wcześniejszego modelu metaprzestrzeni [8].

## Odpowiedź na pytanie badawcze

W obrębie jawnego kontraktu można zachować bezpieczeństwo bez uprzedniego przeliczenia wszystkich historii. Wystarcza reprezentacja zachowująca różnice istotne dla decyzji oraz wykonawca egzekwujący regułę przy materializacji skutku. AI może obniżyć koszt dojścia do rozstrzygnięcia lub go podnieść. Za bezpieczeństwo zgody w tym eksperymencie odpowiadały kompletność świadectwa, jego aktualność i mediacja zapisu. Praktyczne pytanie dla architekta brzmi więc: czy potrafimy wskazać stan źródłowy, którego zmiana powinna zmienić decyzję, i miejsce, w którym ta zmiana rzeczywiście może zatrzymać skutek?

## Materiał dowodowy i reprodukcja

[Kod symulatora](kod/badanie.py) · [raport reprodukowalności](dowody/README.md) · [surowe obserwacje CSV.GZ](dowody/proby.csv.gz) · [zestawienie wyników](dowody/wyniki.csv) · [ablacja i zmiana rozkładu](dowody/falsyfikacja.csv) · [czas serii](dowody/czas-serii.csv) · [ponowione sprawy](dowody/rewalidacja.csv).

## Bibliografia

[1] L. Lamport (1978). *Time, Clocks, and the Ordering of Events in a Distributed System*. Communications of the ACM 21(7), 558–565. [Tekst źródłowy](https://lamport.azurewebsites.net/pubs/time-clocks.pdf).

[2] M. P. Herlihy, J. M. Wing (1990). *Linearizability: A Correctness Condition for Concurrent Objects*. ACM TOPLAS 12(3), 463–492. [Tekst źródłowy](https://www.cs.cmu.edu/~wing/publications/HerlihyWing90.pdf).

[3] MITRE. *CWE-367: Time-of-check Time-of-use (TOCTOU) Race Condition*. [Definicja](https://cwe.mitre.org/data/definitions/367.html).

[4] MITRE. *CWE-841: Improper Enforcement of Behavioral Workflow*. [Definicja](https://cwe.mitre.org/data/definitions/841.html).

[5] E. Rescorla (2018). *The Transport Layer Security (TLS) Protocol Version 1.3*, RFC 8446. [RFC Editor](https://www.rfc-editor.org/rfc/rfc8446).

[6] OpenTelemetry. *Semantic conventions for HTTP spans*. [Specyfikacja](https://opentelemetry.io/docs/specs/semconv/http/http-spans/).

[7] S. Wieremiejczyk (2026). *Selektywna obserwacja w ewoluujących procesach*. [Preprint i materiał doświadczalny](../rekurencyjna-certyfikacja-zbednosci-obserwacji/).

[8] S. Wieremiejczyk (2026). *Metaprzestrzeń probabilistyczna logiki relewantnej procesów*. [Artykuł koncepcyjny](../metaprzestrzen-probabilistyczna-logiki-relewantnej/).
