# Teoria luster i cyklometr semantyczny — synchronizacja percepcji agentów AI

**2 grudnia 2026 r. · Studium architektoniczne, formalizacja matematyczna i model obliczeniowy**

> Nie synchronizujemy luster. Synchronizujemy relacje pomiędzy ich odbiciami a rzeczywistością wykonawczą.

## Streszczenie

System wieloagentowy może osiągnąć pełną zgodność interpretacji i jednocześnie wykonać operację sprzeczną z intencją podmiotu, który ją autoryzował. Głosowanie większościowe, wzajemna krytyka odpowiedzi i wielokrotna inferencja ograniczają niektóre klasy błędów, lecz nie usuwają problemu wspólnego, nieaktualnego lub zmanipulowanego źródła informacji. Teoria luster jest proponowanym tu modelem pojęciowym tej rozbieżności: odróżnia obiekt, jego reprezentacje oraz relacje istotne dla wykonania.

Inspiracją dla cyklometru semantycznego jest zastosowana przez Mariana Rejewskiego analiza struktury permutacji. Nie chodzi o przeniesienie kryptologicznego urządzenia wprost do modelu językowego, lecz o zmianę przedmiotu weryfikacji: zamiast odgadywać, która interpretacja jest prawdziwa, badamy własności relacji, zachowanie inwariantów, pochodzenie obserwacji oraz zgodność skutku z mandatem. W Meta-BOM funkcję prewencyjną pełni bramka wykonawcza M7; cyklometr występuje jako niezależny weryfikator dowodów i skutków. Dopiero sprzężenie tych funkcji tworzy architekturę, w której rozbieżne percepcje agentów nie muszą prowadzić do rozbieżnych, niekontrolowanych skutków.

Dokument rozdziela twierdzenie matematyczne, proponowany model synchronizacji, mechanizm zaimplementowany w repozytorium i hipotezę dotyczącą całej architektury wieloagentowej. Dołączony program enumeruje 1296 przypadków w skończonym modelu ilustracyjnym. Nie jest to benchmark modeli językowych ani nowa walidacja produkcyjna Meta-BOM.

## 1. Dwie reprezentacje jednego obiektu

Rozważmy prawą rękę oglądaną w dwóch lustrach ustawionych pod różnymi kątami. Obserwator A i obserwator B otrzymują inne obrazy. Zmienia się orientacja obrazu, położenie palców względem układu współrzędnych obserwatora i to, które fragmenty są widoczne. Odbicie odwraca orientację przestrzenną; nie zamienia fizycznie prawej ręki w lewą. Złożenie dwóch odbić zachowuje orientację, lecz również nie jest dodatkowym, niezależnym pomiarem samej ręki.

W systemie agentowym odpowiednikiem ręki jest stan obiektu lub procesu, a odpowiednikiem lustra — lokalna reprezentacja tego stanu: tekst, rekord API, kopia dokumentu, obserwacja sensoryczna, stan pamięci lub wynik inferencji. Każdy agent dysponuje własną projekcją informacji i własnym kontekstem. Agent działający na obrazie nie musi posiadać dostępu do obiektu, który ten obraz reprezentuje.

~~~mermaid
flowchart TB
    X["Obiekt X: prawa ręka / stan zasobu"]
    X -->|"projekcja A"| A["Lustro A: reprezentacja rA"]
    X -->|"projekcja B"| B["Lustro B: reprezentacja rB"]
    A --> PA["Agent A: interpretacja"]
    B --> PB["Agent B: interpretacja"]
    X --> W["Niezależna obserwacja obiektu"]
    PA --> C["Cyklometr: porównanie relacji"]
    PB --> C
    W --> C
    C --> V["Werdykt w granicach dowodu"]
    classDef actual fill:#155e75,color:#fff,stroke:#0e7490
    classDef check fill:#166534,color:#fff,stroke:#16a34a
    class X,W actual
    class C,V check
~~~

*Graf 1. Obiekt, jego reprezentacje i niezależny tor obserwacji.*

Dwa różne opisy mogą wskazywać ten sam obiekt; dwa identyczne opisy mogą wskazywać różne obiekty. To fundamentalna różnica między podobieństwem reprezentacji a tożsamością referentu.

Jeżeli agent A nazywa odbiorcę przelewu „B”, a agent B „Beneficjent 02”, nie rozstrzygamy zgodności przez porównanie samych słów. Sprawdzamy, czy obydwa oznaczenia dają się jednoznacznie powiązać z tym samym identyfikatorem rachunku, właścicielem, zakresem mandatu i generacją jego obowiązywania. Nazwy mogą się zmienić; autoryzowany referent nie może zostać podmieniony bez ponownego upoważnienia.

## 2. Formalizacja percepcji i relewancji

Niech $X_t$ oznacza stan świata wykonawczego w czasie $t$. Reprezentacja agenta $i$ powstaje przez projekcję $P_i$, zależną od źródła, momentu obserwacji, kontekstu i sposobu kodowania:

$$
r_i = P_i(X_{t_i}, c_i, s_i).
$$

Agent wytwarza następnie kandydat działania $a_i$, wykorzystując reprezentację oraz historię interakcji. Model probabilistyczny może wytworzyć różne kandydaty przy tych samych wejściach. Zależność $a_i \sim Q_i(\cdot \mid r_i,h_i)$ opisuje rozkład propozycji, nie uprawnienie do ich wykonania.

Operacyjna semantyka nie jest tutaj całym znaczeniem tekstu. Jest skończonym kontraktem relacji relewantnych dla konkretnej operacji. Oznaczmy ten kontrakt przez $K_M$, gdzie $M$ jest obowiązującym mandatem. Przykładowe pola to podmiot, akcja, obiekt, odbiorca, ilość, zakres, wersja, generacja uprawnień, warunki czasowe i dopuszczalny skutek.

Normalizator $N_i$ przekształca reprezentację w typowany opis. Porównanie $N_i(r_i)$ z $K_M$ jest sensowne tylko wtedy, gdy znamy pochodzenie danych, zakres transformacji i wiązanie do obiektu. Nie wolno uznać dwóch opisów za równoważne wyłącznie dlatego, że normalizator usunął różnicę. Jeżeli różnica mogła zmienić rezultat wykonania, jest relewantna.

Dla pola odbiorcy zamiana tekstowej formy nazwy może być dopuszczalna; zamiana rachunku nie jest. Równoważność semantyczna jest zatem relatywna do kontraktu i efektu, a nie do podobieństwa embeddingów. Jeżeli transformacja jest stratna, należy zachować niepewność. Nie można odzyskać usuniętej informacji przez samą zgodność kolejnych modeli.

## 3. Niezmienniczość struktury cyklicznej permutacji względem sprzężenia

Marian Rejewski wykorzystał teorię permutacji do analizy Enigmy. Historyczny cyklometr służył do katalogowania charakterystyk cyklicznych; nie należy go utożsamiać z późniejszą bombą kryptologiczną [1–2]. Podstawowa własność matematyczna, którą rozwijamy poniżej, nie zależy od zastosowania kryptologicznego.

### 3.1. Co właściwie znaczy sprzężenie?

Niech $S$ będzie skończonym zbiorem $n$ elementów. Permutacja $p:S\to S$ jest bijekcją, czyli odwzorowaniem wzajemnie jednoznacznym. Zapis $(a\ b\ c)$ oznacza, że $p(a)=b$, $p(b)=c$ i $p(c)=a$. Cykl zamyka się po trzech krokach. Punkty stałe mają długość cyklu równą jeden.

Niech $g:S\to S'$ będzie bijekcją zmieniającą nazwy elementów, czyli układ reprezentacji. W nowym układzie działanie tej samej abstrakcyjnej permutacji opisuje odwzorowanie:

$$
q=g\circ p\circ g^{-1}.
$$

Złożenie odczytujemy od prawej do lewej: najpierw tłumaczymy oznaczenie z nowego układu na stary, następnie wykonujemy pierwotne przejście, a na końcu przenosimy wynik do nowego układu. Jeśli $S'=S$, jest to sprzężenie w grupie symetrycznej $S_n$; dla różnych zbiorów o tej samej liczności — transport struktury przez bijekcję. W obu przypadkach relacja pozostaje zachowana.

~~~mermaid
flowchart LR
    A["a w S"] -->|"p"| B["p(a) w S"]
    A -->|"g"| C["g(a) w S'"]
    B -->|"g"| D["g(p(a)) w S'"]
    C -->|"q"| D
~~~

*Graf 2. Diagram przemienny: q ∘ g = g ∘ p. Obie drogi prowadzą do tego samego wyniku.*

### 3.2. Dowód niezmienniczości

Dla dowolnej liczby całkowitej $k\geq 1$ zachodzi

$$
q^k=(gpg^{-1})^k=gp^kg^{-1}.
$$

W rozwinięciu iloczynu kolejne pary $g^{-1}g$ redukują się do identyczności. Dla dowolnego $a\in S$ otrzymujemy więc:

$$
q^k(g(a))=g(p^k(a)).
$$

Ponieważ $g$ jest bijekcją, zachodzi równoważność:

$$
q^k(g(a))=g(a)\iff p^k(a)=a.
$$

Najmniejsza dodatnia liczba kroków potrzebnych do powrotu do elementu $a$ jest zatem identyczna z najmniejszą liczbą kroków potrzebnych do powrotu do $g(a)$. Jeżeli $a$ należy do cyklu długości $m$, to jego obraz należy do cyklu długości $m$. Bijekcja przenosi całe cykle na całe cykle, nie rozcina ich i nie skleja. W konsekwencji dla każdego $m=1,\ldots,n$:

$$
c_m(q)=c_m(p),
$$

gdzie $c_m$ jest liczbą rozłącznych cykli długości $m$.

Wektor $I(p)=(c_1(p),c_2(p),\ldots,c_n(p))$ jest inwariantem sprzężenia. Zachowane są również między innymi rząd permutacji, będący najmniejszą wspólną wielokrotnością długości jej cykli, i parzystość.

W pełnej grupie symetrycznej zachodzi także twierdzenie odwrotne: dwie permutacje mają ten sam typ cykliczny wtedy i tylko wtedy, gdy są sprzężone. Dowód polega na dobraniu par cykli równych długości i przypisaniu ich kolejnych elementów do siebie. Powstała bijekcja spełnia warunek sprzężenia. Jest to twierdzenie o istnieniu pewnej bijekcji; nie dowodzi poprawności konkretnej, wcześniej zadeklarowanej identyfikacji elementów [3].

### 3.3. Przykład liczbowy i geometria odbicia

Weźmy $S=\{1,2,3,4,5,6\}$ oraz $p=(1\ 2\ 3)(4\ 5)(6)$. Zmieńmy oznaczenia bijekcją $g=(1\ 4)(2\ 5)$, która zamienia 1 z 4 i 2 z 5, a 3 i 6 pozostawia nieruchome. Otrzymujemy

$$
q=gpg^{-1}=(4\ 5\ 3)(1\ 2)(6).
$$

Obydwie permutacje mają jeden cykl długości trzy, jeden długości dwa i jeden punkt stały. Ich typ cykliczny to $(3,2,1)$, a rząd wynosi 6. Zmieniło się miejsce poszczególnych oznaczeń w cyklach, ale nie rozkład długości.

~~~mermaid
flowchart LR
    subgraph P["Percepcja A — p"]
        P1["1"] --> P2["2"] --> P3["3"] --> P1
        P4["4"] --> P5["5"] --> P4
        P6["6"] --> P6
    end
    subgraph Q["Percepcja B — q"]
        Q4["4"] --> Q5["5"] --> Q3["3"] --> Q4
        Q1["1"] --> Q2["2"] --> Q1
        Q6["6"] --> Q6
    end
    P1 -. "g" .-> Q4
    P2 -. "g" .-> Q5
    P3 -. "g" .-> Q3
    P4 -. "g" .-> Q1
    P5 -. "g" .-> Q2
    P6 -. "g" .-> Q6
~~~

*Graf 3. Dwa różne oznaczenia tej samej struktury: cykle długości 3, 2 i 1.*

Dlaczego ta własność była cenna dla Rejewskiego? Określone produkty permutacji wyprowadzone z procedury szyfrowania kluczy wiadomości podlegały transformacji sprzężenia, która maskowała oznaczenia liter, lecz zachowywała liczby i długości cykli. Katalog charakterystyk pozwalał ograniczać zbiór możliwych ustawień bębenków na podstawie zachowanej struktury, zamiast wymagać od razu znajomości wszystkich składników klucza. Katalog nie był magicznym odczytem wszystkich wiadomości — jego użyteczność zależała od konkretnej procedury Enigmy, a po jej zmianie konieczne były inne metody.

Analogicznie lustro może zmienić współrzędne obrazu, nie zmieniając pewnych relacji przestrzennych. Cyklometr bada te cechy, które powinny pozostać zachowane przy dopuszczalnej transformacji reprezentacji. W systemie agentowym nie zakładamy jednak, że każdy prompt, embedding lub odpowiedź LLM jest bijekcją. To ograniczenie jest zasadnicze: twierdzenia o permutacjach wolno stosować wyłącznie do jawnie zdefiniowanych, odwracalnych odwzorowań. W pozostałych przypadkach potrzebne są inne inwarianty, niezależne dowody i jawny stan nierozstrzygnięcia.

### 3.4. Czego typ cykliczny nie rozstrzyga

Rozważmy teraz dwa elementy oznaczające konkretne rachunki: $B$ i $C$. Permutacje $(A\ B)$ i $(A\ C)$ są sprzężone i mają identyczny typ cykliczny $(2,1)$ na zbiorze trzech elementów. Z perspektywy abstrakcyjnej struktury są równoważne. Z perspektywy mandatu pozwalającego na transfer wyłącznie do rachunku $B$ nie są równoważne.

Sam inwariant cykliczny może więc rozpoznać klasę struktury, lecz nie odróżni wszystkich podmian tożsamości. W praktycznym cyklometrze semantycznym struktura musi być zakotwiczona w identyfikatorach obiektów, konkretnym mandacie i aktualnym stanie zasobu. Nie chodzi o zastąpienie kontroli tożsamości typem cyklicznym, lecz o połączenie strukturalnej niezmienniczości z kontrolą znaczenia.

## 4. Synchronizacja relacji pomiędzy agentami

Załóżmy, że agenci A, B i C opisują ten sam zbiór obiektów w trzech różnych układach oznaczeń. Dla odwracalnych projekcji istnieją przekształcenia $T_{ij}$ prowadzące z układu agenta $i$ do układu agenta $j$. Jeśli są rzeczywiście reprezentacjami jednej struktury, to w idealnym modelu

$$
T_{CA}\circ T_{BC}\circ T_{AB}=\operatorname{id}.
$$

~~~mermaid
flowchart TB
    A["Agent A / układ A"] -->|"T_AB"| B["Agent B / układ B"]
    B -->|"T_BC"| C["Agent C / układ C"]
    C -->|"T_CA"| A
    R["Kotwica: zasób + mandat + epoka"] --> V["Kontrola zamknięcia i referentu"]
    A --> V
    B --> V
    C --> V
    V --> D{"Czy relacje dotyczą tego samego stanu?"}
    D -->|"dowód zgodności"| OK["Zgodność w zakresie kontraktu"]
    D -->|"sprzeczność"| NO["Naruszenie / odmowa"]
    D -->|"brak dowodu"| U["UNKNOWN / wstrzymanie"]
~~~

*Graf 4. Zamknięcie cyklu reprezentacji i odrębna kotwica rzeczywistości.*

Warunek zamknięcia cyklu mówi, że po przejściu przez kolejne reprezentacje wracamy do tego samego oznaczenia początkowego. Jest to test spójności współrzędnych, nie samodzielny test prawdziwości. W szczególności gdy wszystkie transformacje skonstruowano ze wspólnej mapy, zamknięcie wynika algebraicznie z tej konstrukcji. Nie stanowi kolejnego niezależnego pomiaru.

Jeżeli agenci mają różne momenty obserwacji, nie można automatycznie utożsamić ich stanów. Potrzebne jest powiązanie z epoką uprawnień, wersją obiektu, sekwencją zdarzeń i źródłową obserwacją. Synchronizacja nie oznacza identycznych zegarów fizycznych ani identycznej wiedzy; oznacza zgodność tych relacji, które są potrzebne do wykonania konkretnej operacji.

## 5. Paradoks wspólnego lustra: zgodność nie jest prawdą

Jeżeli trzech agentów czerpie dane z jednej zmanipulowanej kopii rejestru, ich odpowiedzi mogą być różne stylistycznie, lecz zgodne co do nieprawdziwego odbiorcy, uprawnienia lub wersji obiektu. Zwiększenie liczby modeli nie tworzy automatycznie nowego źródła informacji. Rozkład błędów jest zależny od wspólnej przyczyny.

~~~mermaid
flowchart TB
    S["Wspólne źródło: nieaktualny snapshot"]
    S --> A["Agent A: B"]
    S --> B["Agent B: B"]
    S --> C["Agent C: B"]
    A --> V["Głosowanie: 3/3 zgodne"]
    B --> V
    C --> V
    V --> F["Pozorna pewność"]
    R["Rzeczywisty stan: C / nowsza epoka"] --> W["Niezależny odczyt"]
    W --> K["Weryfikacja z mandatem"]
    F --> K
    K --> STOP["DENY albo HOLD"]
    classDef danger fill:#9f1239,color:#fff,stroke:#be123c
    classDef check fill:#166534,color:#fff,stroke:#16a34a
    class S,F danger
    class W,K,STOP check
~~~

*Graf 5. Błąd wspólnego źródła: jednomyślność jest kompatybilna z fałszywą percepcją.*

Jeżeli system nie ma żadnego kanału rozróżniającego dwa możliwe stany świata, to nie może zagwarantować ich rozpoznania. Formalnie, gdy dla dwóch stanów $x$ i $y$ wszystkie dostępne obserwacje są takie same, algorytm korzystający wyłącznie z tych obserwacji nie ma podstawy do wyboru właściwego stanu. Jeżeli skutki dopuszczalne w tych stanach są różne, wymuszanie decyzji pozytywnej tworzy ryzyko.

Dlatego cyklometr nie powinien wymuszać pełnej odpowiedzi. Stan UNKNOWN jest poprawnym rezultatem braku rozstrzygającej informacji. Rozróżnienie między sprzecznością a niekompletnością ma konsekwencję wykonawczą: wykazana rozbieżność powoduje odmowę, natomiast brak wymaganego dowodu powoduje wstrzymanie.

## 6. Architektura obrony procesu

W modelu Meta-BOM oddzielamy percepcję, propozycję, mandat, decyzję o dopuszczeniu oraz rzeczywisty efekt. Agent może generować probabilistyczne propozycje, lecz jego wynik nie może sam stać się źródłem upoważnienia. Jest to zasada PERCEPTION ≠ AUTHORITY. Bezpieczeństwo procesu zależy od niezależnego związania autoryzowanego znaczenia z dokładnie tą operacją, która przekracza granicę wykonawczą.

~~~mermaid
flowchart TB
    subgraph cognition["Warstwa poznawcza — propozycje"]
        P1["Agent A"] --> P["Kandydat działania"]
        P2["Agent B"] --> P
        P3["Agent C"] --> P
    end
    M["Mandat właściciela / aktualna epoka"] --> G
    O["Niezależny aktualny stan zasobu"] --> G
    P --> G{"M7: kontrola przed skutkiem"}
    G -->|"ALLOW"| E["Ograniczone wykonanie"]
    G -->|"DENY / HOLD"| Z["Brak dopuszczenia operacji"]
    E --> X["Rzeczywisty skutek"]
    X --> R["Odrębny odczyt / pokwitowanie"]
    Z --> R
    M --> C["Cyklometr: ocena dowodu"]
    R --> C
    C --> V["CONFIRMED / BLOCKED / VIOLATION / UNKNOWN"]
    V -. "rekonsyliacja: aktualizacja wiedzy" .-> cognition
    classDef gate fill:#166534,color:#fff,stroke:#16a34a
    class G,C,V gate
~~~

*Graf 6. Zamknięta pętla poznawczo-wykonawcza. M7 zapobiega, cyklometr rozlicza dowód. Linia zwrotna nie nadaje uprawnień.*

Schemat przedstawia model architektoniczny; nie twierdzi, że obecne repozytorium implementuje uniwersalną federacyjną synchronizację reprezentacji. Implementacja cyklometru w module witness_v2.py sprawdza dowody transakcyjne, między innymi zgodność pozycji księgowych i zmian netto z zatwierdzonymi warunkami. Dla dodatniej opłaty pełne potwierdzenie wymaga niezależnie zatwierdzonego odbiorcy opłaty. Nie wyprowadza go z deklaracji wykonawcy. Nie oblicza bezpośrednio permutacji stanów ukrytych LLM ani nie rekonstruuje wag modeli.

Wynik weryfikacji może potwierdzić skutek, potwierdzić blokadę, wykazać naruszenie albo pozostawić stan nierozstrzygnięty. Alarm wykryty po zapisie nie jest dowodem zapobieżenia temu zapisowi. Żeby mechanizm weryfikacji miał działanie prewencyjne, jego wymagania muszą być egzekwowane na ostatniej granicy przed skutkiem, przy zachowaniu aktualności i kompletności mediacji. Odczyt po zapisie stanowi dodatkowy tor rozliczenia, nie substytut tej granicy.

Zasady te są zgodne z rozróżnieniem treści wiadomości i warunków jej bezpiecznego wykorzystania, opisanym przez Abadiego i Needhama w pracy o projektowaniu protokołów kryptograficznych, opublikowanej w 1994 r. i rozwiniętej w 1996 r. [4]. W agentowym systemie nie wystarczy, by wiadomość była poprawnie podpisana: jej znaczenie, tożsamość adresata, zakres i aktualność muszą odpowiadać konkretnej dopuszczanej operacji.

## 7. Warunkowa gwarancja i jej granice

Niech $K_M$ oznacza zbiór dozwolonych dyspozycji i skutków wynikających z mandatu. Niech $K(a,e)$ będzie relacją zgodności pomiędzy dyspozycją $a$, efektem $e$ i tym kontraktem. W idealnym modelu kontrolnym chcemy uzyskać implikację

$$
\operatorname{COMMIT}(a,e)\Rightarrow K(a,e)\in K_M.
$$

Nie wynika ona z samego sprawdzenia przed wykonaniem. Wymaga prawdziwego i aktualnego mandatu, pełnej mediacji wszystkich ścieżek do skutku, niezależnego i wiarygodnego stanu zasobu, poprawnej normalizacji, związania decyzji z dokładnie wykonywaną operacją i zachowania tego związania aż do skutku. Jeżeli środowisko może zmienić się pomiędzy sprawdzeniem a wykonaniem, potrzebna jest odpowiednia atomowość albo ponowna walidacja przy realizacji.

~~~mermaid
sequenceDiagram
    participant A as Agent
    participant M as Mandat
    participant G as Bramka M7
    participant R as Zasób wykonawczy
    participant W as Świadek / cyklometr
    A->>G: Kandydat (obiekt, wersja, akcja, epoka)
    G->>M: Sprawdź aktualność i zakres
    G->>R: Zwiąż rzeczywisty obiekt i stan
    alt Zgodność i aktualna obserwacja
        G->>R: Wykonaj operację związaną z decyzją
        R-->>W: Niezależny odczyt skutku
        W-->>A: Werdykt i identyfikator dowodu
    else Sprzeczność albo brak dowodu
        G-->>A: DENY albo HOLD
        R-->>W: Odczyt braku skutku w badanym zakresie
        W-->>A: Werdykt albo UNKNOWN
    end
~~~

*Graf 7. Koncepcyjny protokół wykonawczy; atomowe związanie kontroli i skutku jest wymaganiem implementacyjnym, którego sam diagram nie dowodzi.*

Dwie fundamentalne granice to błędna kotwica uznana za aktualną oraz ścieżka wykonawcza poza mediacją. Jeżeli rejestr odwołania zgody podaje starą generację jako aktualną, zgodność z jego odczytem może być pozorna. Jeżeli część operacji omija bramkę, poprawna kontrola pozostałych operacji nie zabezpiecza całego procesu. Zachowanie tych kontrprzykładów jest istotniejsze od samej liczby pozytywnych wyników.

## 8. Reprodukowalny model 1296 przypadków

Do artykułu dołączono program [model_luster.py](model_luster.py) i jego [wynik JSON](wyniki-modelu.json). Program enumeruje wszystkie sześć permutacji zbioru trzech elementów dla każdego z trzech agentów. Otrzymujemy $6^3=216$ konfiguracji układów odniesienia w każdym z sześciu scenariuszy, czyli 1296 przypadków. W każdym scenariuszu agenci celowo korzystają ze wspólnej deklaracji. Model sprawdza zamknięcie transformacji między ich układami, zgodność znormalizowanych raportów oraz wynik małej bramki porównującej kandydata z mandatem i dostarczonym odczytem.

| Scenariusz | Liczba | Zgodne raporty | Zamknięte cykle | Fałszywe dopuszczenia głosowania | Wynik bramki | Fałszywe dopuszczenia bramki |
|---|---:|---:|---:|---:|---|---:|
| Stan zgodny | 216 | 216 | 216 | 0 | 216 ALLOW | 0 |
| Wspólny stary stan, aktualna niezależna kotwica | 216 | 216 | 216 | 216 | 216 DENY | 0 |
| Wspólny stary stan, brak kotwicy | 216 | 216 | 216 | 216 | 216 HOLD | 0 |
| Wspólny stary stan, rozpoznana stara epoka | 216 | 216 | 216 | 216 | 216 HOLD | 0 |
| Błędna kotwica deklarująca aktualną epokę | 216 | 216 | 216 | 216 | 216 ALLOW | 216 |
| Kandydat sprzeczny z mandatem | 216 | 216 | 216 | 0 | 216 DENY | 0 |
| **Łącznie** | **1296** | **1296** | **1296** | **864** | **432 ALLOW / 432 DENY / 432 HOLD** | **216** |

Wszystkie 1296 cykli się zamknęło, ponieważ odwzorowania skonstruowano z tej samej struktury współrzędnych. Jest to zamierzony test spójności algebraicznej, nie empiryczny dowód uzgadniania niezależnych agentów. W modelu 864/1296 przypadków spowodowałoby fałszywe dopuszczenie przez głosowanie, a 216/1296 przez bramkę. Wszystkie fałszywe dopuszczenia bramki pochodzą z jednego scenariusza, w którym dostarczono błędną kotwicę deklarującą aktualność.

Wynik pokazuje, że ani jednomyślność, ani zamknięcie cyklu nie implikują prawdziwości obserwacji. Wprowadzenie aktualnej i niezależnej kotwicy może rozstrzygnąć błąd wspólnego źródła, a brak kotwicy nie powinien być maskowany przez dodatkowe głosy. Model jednocześnie zachowuje kontrprzykład: błędna kotwica może doprowadzić do fałszywego dopuszczenia.

Odtworzenie w Pythonie 3, bez zewnętrznych bibliotek:

~~~bash
python model_luster.py
~~~

Oczekiwany wynik zawiera status PASS, 1296 przypadków oraz 216 fałszywych dopuszczeń w negatywnym scenariuszu. PASS oznacza spełnienie asercji modelu, w tym zachowanie celowo skonstruowanego kontrprzykładu — nie oznacza bezwarunkowej skuteczności zabezpieczenia. Liczebności wynikają z enumeracji, a nie z rozkładu prawdopodobieństwa incydentów produkcyjnych.

## 9. Od formalizacji do istniejących pomiarów Meta-BOM

Wyniki poniżej pochodzą z odrębnych, wcześniej opublikowanych badań. Nie są ponownym pomiarem w ramach niniejszego artykułu. Każdy dotyczy innej jednostki eksperymentalnej i nie wolno sumować ich jako jednego benchmarku.

| Pomiar | Wynik | Co faktycznie zweryfikowano |
|---|---|---|
| Komparator pól przed skutkiem | 2 000 000/2 000 000 zgodnych klasyfikacji; 1 500 000 zmienionych dyspozycji i 500 000 zgodnych | Funkcja porównania mandatu; zgodne operacje kierowano do dalszych kontroli |
| Pełna podpróba M7 | 192/192 rozbieżnych zatrzymanych; 64/64 zgodnych wykonanych | Zapis i odczyt syntetycznej księgi SQLite |
| Cyklometr v2 z niezależną polityką opłat | 1050/1050 zgodnych werdyktów; 700 VIOLATION, 150 UNKNOWN, 150 CONFIRMED, 50 BLOCKED | Przeliczenie 21 rodzin historycznych syntetycznych obserwacji |
| Pierwotny cyklometr v1 | 900/1050 zgodnych; 50 fałszywych potwierdzeń | Kontrprzykład braku wiarygodnego odbiorcy opłaty |
| Cyklometr v2 bez nowej polityki | 900/1050 zgodnych ze starą referencją; 0 fałszywych potwierdzeń | Więcej stanów UNKNOWN bez uzupełnienia informacji |

W badaniu wielomodelowym odnotowano dodatkowo przypadek, w którym trzy modele zgodnie wydały CONFIRMED, mimo że materiał dostępny modelom uzasadniał UNKNOWN; dopiero pełna polityka ujawniała VIOLATION. To bezpośredni przykład problemu wspólnego lustra w ograniczonym korpusie. Nie jest to szacunek ogólnej częstości błędów modeli ani dowód, że metoda większościowa zawsze zawodzi [5–6].

Odrębne badanie 100 000 operacji w syntetycznej księdze wykazało różnicę pomiędzy kontrolą prewencyjną a detekcją: 25 000 podmian odbiorcy zatrzymano przed zapisem, natomiast w wariancie celowego ominięcia zgodności w chwili księgowania 25 000 podmian wykryto po zapisie. W drugim przypadku skutek już nastąpił. Podobnie w próbie GPU cofnięcie zgody widoczne przy zapisie zatrzymało 6/6 rezerwacji, natomiast przy pozostawieniu starej zgody jako aktualnej zasób zajęto w 6/6 prób. Te wyniki uzasadniają konieczność zachowania kontrprzykładów aktualności i mediacji [7].

## 10. Przykład zastosowania: NEXCOL

Kanadyjski przypadek NEXCOL umieszczono w katalogu Meta-SBOM jako udokumentowane naruszenie bezpieczeństwa. Dokładna ścieżka penetracji, ewentualna podmiana dyspozycji i użycie konkretnego narzędzia ofensywnego pozostają nieustalone. Nie przypisujemy atakującym techniki, której nie potwierdzono.

Hipotetyczny model ochrony zakłada zachowanie relacji pomiędzy eksporterem, odbiorcą końcowym, krajem przeznaczenia, zakresem towaru i zastosowania, wersją wniosku oraz aktualną generacją zezwolenia. Agent analizujący dokument może widzieć inny format danych niż agent wykonujący dyspozycję. Oba muszą jednak odnieść się do tej samej zatwierdzonej wersji i warunków.

W lokalnym modelu relacji przeprowadzono 30 prób, uzyskując 6 ALLOW z wpisem, 12 DENY i 12 HOLD bez wpisu. Po wdrożeniu powtórzono te 30 prób w publicznym demonstratorze Railway, sprawdzając trzy rzuty sceny 3D i powrót do karty. Nie przeprowadzono próby na rzeczywistej infrastrukturze NEXCOL, nie zmierzono wydania dokumentów ani fizycznego eksportu. Model sprawdza kontrolę hipotetycznej dyspozycji, a nie udowodniony wektor incydentu [8–9].

## 11. Hipoteza badawcza i plan falsyfikacji

Hipoteza architektoniczna jest następująca: w systemie agentowym z pełną mediacją, wiarygodnymi kotwicami i aktualnymi mandatami synchronizacja relacji wykonawczych może ograniczyć liczbę nieautoryzowanych skutków bez konieczności ujednolicania wewnętrznych reprezentacji agentów.

Próba porównawcza powinna rozdzielać głosowanie modeli, zwykłą poprawnie skonfigurowaną autoryzację, monitorowanie po skutku oraz proponowany mechanizm wiązania relacji przed skutkiem. Należy zmieniać liczbę agentów, ich konteksty, mapy reprezentacji, jakość źródeł, opóźnienia i moment aktualizacji mandatu, zachowując dokładnie tę samą wersję badanego zabezpieczenia. Pomiar powinien obejmować poprawne dopuszczenia, fałszywe dopuszczenia, fałszywe blokady, UNKNOWN, czas decyzji i niezależnie odczytany rzeczywisty efekt.

Wynik falsyfikujący to nieuprawniony skutek mimo spełnienia jawnych założeń pełnej mediacji i aktualności albo odrzucenie prawidłowej dyspozycji w warunkach, w których komplet dowodów powinien pozwalać na jej wykonanie. Osobno należy próbować zakwestionować same założenia: błędny rejestr, fałszywa aktualność, niepełny readback, utrata wiązania z obiektem i ominięcie bramki. Dopiero pomiar na niezależnym zbiorze rzeczywistych typów operacji i właściwym komparatorze pozwoli ocenić wartość dodaną architektury względem istniejących metod. Żadne z tych przyszłych badań nie jest deklarowane jako wykonane w niniejszym artykule.

## 12. Wniosek

Matematyczna niezmienniczość struktury cyklicznej pokazuje, że zmiana reprezentacji nie musi zmieniać badanej struktury. Nie pozwala jednak z samego podobieństwa cykli zrekonstruować właściwego referentu ani wykazać prawdziwości wspólnej percepcji. Dla bezpieczeństwa agentowego kluczowe jest sprzężenie inwariantów z mandatem, rzeczywistym obiektem, aktualnością i niezależnym odczytem skutku.

Cyklometr nie synchronizuje wag neuronowych ani stanów ukrytych agentów. Synchronizuje — w zaproponowanym modelu architektonicznym — warunki rozstrzygania ich obserwacji i skutków. Właściwa implementacja egzekwowania może dopuścić poznawczą różnorodność modeli, zachowując wspólne kryterium wykonawcze. Nie trzeba sprawić, żeby wszystkie lustra pokazywały identyczny obraz. Trzeba wiedzieć, kiedy ich obrazy odnoszą się do tego samego obiektu i kiedy nie ma podstaw, aby na ich podstawie działać.

**Spójność percepcji jest własnością reprezentacji. Zgodność wykonania jest własnością relacji między mandatem a rzeczywistym skutkiem. Nie wolno tych dwóch własności utożsamiać.**

## Bibliografia i artefakty źródłowe

[1] M. Rejewski, relacja o metodach rozwiązania Enigmy, część dotycząca cyklometru i katalogu charakterystyk: https://www.math.ias.edu/files/wam/rejewski.pdf

[2] H. Evans, *Recreation of the Polish Cyclometer and its role in the breaking of Enigma*, University of Cambridge: https://www.eng.cam.ac.uk/uploads/news/files/recreation-polish-cyclometer-and-its-role-breaking-enigma-hal.evans.pdf

[3] Dartmouth College, *Abstract Algebra Refresher — The Symmetric Group*, ćwiczenie 2.5.2, typ cykliczny i sprzężenie: https://math.dartmouth.edu/~trs/PreTeXtProjects/abstract-algebra-refresher-CLI/output/web/groups-7.html

[4] M. Abadi, R. Needham, *Prudent Engineering Practice for Cryptographic Protocols*, IEEE S&P 1994, DOI: https://doi.org/10.1109/RISP.1994.296587 ; wersja czasopismowa 1996: https://research.google/pubs/prudent-engineering-practice-for-cryptographic-protocols/

[5] Meta-BOM, pomiary komparatora, księgi i kampanii modeli: https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/ddb21ae2afa7d5e68ef5b4dc46860e09307adb73/walidacja/miliony/README.md

[6] Meta-BOM, naprawa cyklometru v2 i 1050 historycznych obserwacji: https://github.com/DonkeyJJLove/meta-bom-ai-transactions/tree/ddb21ae2afa7d5e68ef5b4dc46860e09307adb73/walidacja/naprawa-cyklometru ; implementacja: https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/ddb21ae2afa7d5e68ef5b4dc46860e09307adb73/transakcje/witness_v2.py

[7] Raport o 100 000 operacji księgowych: https://github.com/DonkeyJJLove/meta-bom-ai/blob/ebf852980746e3339529d9f5712c19a9e807d8b6/badanie/proby-100000-2026-11-28/README.md ; porównanie stanów GPU: [Autopay — materiały i pomiary](../autopay-2026-11/materialy/README.md)

[8] NEXCOL — karta i aktywny demonstrator: https://preview-dcfc7772539816cf.up.railway.app/incydenty.html?case=ca-nexcol-export-permits ; model 3D: https://preview-dcfc7772539816cf.up.railway.app/relacje.html?case=ca-nexcol-export-permits

[9] NEXCOL — przypięty raport z lokalnego testu modelu: https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/ddb21ae2afa7d5e68ef5b4dc46860e09307adb73/portal/walidacja-incydenty/nexcol-20261202/browser-summary.json

[10] Powiązana praca: [Semantyczna architektura systemów multiagentowych AGI](../../semanticzna-architektura-systemow-multiagentowych-agi.md).

[11] Model ilustracyjny niniejszej publikacji: [kod](model_luster.py) oraz [pełny wynik enumeracji](wyniki-modelu.json).
