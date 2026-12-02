# Zera zer - Młoty na Czarownice - szara strefa długu technologicznego, poza modelami bezpieczeństwa

**Data:** 2 grudnia 2026 r.  
**Status:** hipoteza badawcza, analiza źródłowa, formalizacja i model syntetyczny; nie audyt infrastruktury ani prognoza liczby rzeczywistych podatności.

## Abstrakt

W tradycyjnym modelu operacyjnym bezpieczeństwo komponentów, poprawność interfejsów, zgodność z normami i brak rozpoznanych podatności stanowiły ekonomicznie uzasadnione przybliżenie bezpieczeństwa całej infrastruktury. Przybliżenie to staje się niebezpieczne, gdy AI zwiększa zdolność eksploracji istniejących systemów albo samodzielnie konstruuje ścieżki wykonania. Nie jest konieczne wprowadzenie nowego błędu do kodu: wystarczy zmiana osiągalności wcześniej istniejącego stanu. Powstaje szara strefa długu bezpieczeństwa — obszar zachowań osiągalnych, lecz nieobjętych adekwatnymi gwarancjami. Praca rozdziela przestrzeń niezweryfikowaną, deficyt obserwowalności i zbiór rzeczywistych naruszeń. Wyprowadza model kosztowy, mapę regionów złożoności oraz skończony kontrprzykład, w którym wszystkie lokalne operacje przechodzą kontrolę, ale część ich kompozycji narusza globalny inwariant.

## 1. Młoty na czarownice: błąd zakresu dowodu

Nie chodzi o to, że mechanizmy bezpieczeństwa przestały działać. Podpis nadal potwierdza autentyczność określonych danych, kontrola dostępu nadal rozstrzyga określone uprawnienie, a test nadal potwierdza wynik konkretnej próby. Problem powstaje, kiedy właściwość lokalna zostaje uznana za właściwość całej infrastruktury. Zero wykrytych błędów nie oznacza zera błędów; jeszcze mniej oznacza zero błędów w obszarze, którego w ogóle nie testowano.

Zaskoczenie technologiczne polega na zmianie warunków eksploatacji. Zewnętrzny agent może szybciej eksplorować istniejące zachowania. Agent wewnętrzny może ponadto zmienić samą przestrzeń zachowań przez dynamiczny dobór narzędzi, pamięci, odbiorców i następnych działań. W pierwszym przypadku zmienia się praktyczna osiągalność, w drugim również relacja przejścia. Nie wolno ich utożsamiać.

~~~mermaid
flowchart LR
    A["System A: kontrola lokalna"] --> I["API: poprawny kontrakt"]
    I --> B["System B: kontrola lokalna"]
    B --> E["Efekt biznesowy lub fizyczny"]
    X["AI: plan i wybór kolejności"] --> I
    X --> H["Ukryty kontekst i historia"]
    H --> B
    B -->|obserwacja| X
    E --> G{"Globalny inwariant?"}
    G -->|tak| S["Skutek dopuszczalny"]
    G -->|nie| F["Naruszenie"]
    classDef good fill:#dcefe9,stroke:#27806e,color:#203b35
    classDef risk fill:#f9e3dd,stroke:#a64f43,color:#572e28
    class A,I,B,S good
    class H,F risk
~~~

*Graf 1. Lokalna poprawność nie implikuje globalnej poprawności. Krawędź sprzężenia zwrotnego powiększa klasę analizowanych trajektorii.*

## 2. Problem znany teorii, niedoszacowany w zastosowaniu

Harrison, Ruzzo i Ullman (1976) wykazali nierozstrzygalność ogólnego problemu bezpieczeństwa w przyjętym przez nich modelu ochrony; nie oznacza to nierozstrzygalności każdego ograniczonego systemu [1]. McCullough (1988) pokazał, że pewne własności bezpieczeństwa, w tym warianty noninterference, nie są domknięte na kompozycję, a zarazem zaproponował własność kompozycyjną [2]. Abadi i Needham (1994, 1996) wskazali konieczność jawnego reprezentowania znaczenia komunikatu i warunków, w których ma on być użyty [3]. Sculley i współautorzy (2015) opisali ukryty dług ML, niejawne zależności oraz koszty utrzymania systemów [4].

NIST SP 800-160 (2022) traktuje bezpieczeństwo jako właściwość emergentną systemu [5]. NIST rozwija też pokrycie uporządkowanych sekwencji zdarzeń [6]. Nie można zatem utrzymywać, że problem nie był znany NIST lub nauce. Teza tego artykułu dotyczy **niewystarczającego pokrycia konkretnej klasy dynamicznych zachowań w praktyce wdrożeniowej**, nie braku jakichkolwiek wcześniejszych badań. Projekt NIST SP 2400-102 E2026 z 9 listopada 2026 r. rozszerza taksonomię ataków i mitygacji na systemy agentowe; na dzień publikacji pozostaje projektem konsultowanym do 18 grudnia 2026 r. [7]. Taksonomia jest potrzebna, ale nie jest automatycznie dowodem poprawności konkretnego procesu.

## 3. Formalizacja: zbiory zachowań, dowodu i długu

Niech system będzie opisany jako maszyna przejść z rzeczywistymi stanami $S$, operacjami $A$, relacją przejścia $T \subseteq S \times A \times S$, zbiorem stanów początkowych $S_0$, funkcją obserwacji $O:S\to Y$ i polityką bezpieczeństwa $P$ zdefiniowaną nad trajektoriami. W razie potrzeby stan obejmuje historię, wersje obiektów, mandat, pamięć, graf zależności i stan fizyczny. Horyzont $d$ jest ograniczeniem modelu, nie uniwersalną granicą życia procesu.

Przy ustalonym środowisku i horyzoncie definiujemy:

$$
\Omega_d=\{\tau : \tau \text{ jest dopuszczalna w modelu przejść do głębokości }d\}
$$

$$
R_0,R_{\mathrm{AI}}\subseteq\Omega_d,\qquad V\subseteq\Omega_d,\qquad F=\{\tau\in\Omega_d:P(\tau)=0\}
$$

$R_0$ to trajektorie praktycznie osiągalne przy wcześniejszych zdolnościach i budżecie; $R_{\mathrm{AI}}$ to trajektorie osiągalne przy nowych zdolnościach. $V$ oznacza trajektorie objęte adekwatną, aktualną weryfikacją danej polityki (np. wykonany test z wiarygodnym oraklem lub poprawny dowód), a nie katalog testów uruchomionych bez sprawdzania skutku. $F$ to rzeczywiste naruszenia polityki w modelu. Zakładamy wspólną przestrzeń porównania; przy zmianie architektury trzeba zbudować wspólne osadzenie trajektorii obu wersji. Nie zakładamy automatycznie $R_0\subseteq R_{\mathrm{AI}}$.

$$
D_0=R_0\setminus V,\qquad D_{\mathrm{AI}}=R_{\mathrm{AI}}\setminus V
$$

$$
D_{\mathrm{new}}=(R_{\mathrm{AI}}\setminus R_0)\setminus V,\qquad F_{\mathrm{latent}}=D_{\mathrm{new}}\cap F
$$

Szara strefa to $D_{\mathrm{AI}}$. Jej nowo osiągalną częścią jest $D_{\mathrm{new}}$. Dopiero przecięcie z $F$ wyznacza naruszenia w tej części. Dług oznacza tutaj **deficyt uzasadnionej wiedzy o bezpieczeństwie**, nie liczbę błędów ani wycenę księgową. Weryfikacja może także wykazać naruszenie: $V$ nie musi być podzbiorem trajektorii bezpiecznych. Przy osobnej definicji $V_{\mathrm{safe}}$ i poprawnym dowodzie obowiązuje $V_{\mathrm{safe}}\cap F=\varnothing$.

~~~mermaid
flowchart TD
    O["Ω: przestrzeń trajektorii"] --> R["R_AI: praktycznie osiągalne"]
    O --> NR["Ω minus R_AI: poza aktualną osiągalnością"]
    R --> V["R_AI ∩ V: zweryfikowane"]
    R --> D["D_AI = R_AI minus V: szara strefa"]
    D --> OLD["D_AI ∩ R_0: stary deficyt"]
    D --> NEW["D_new: nowo osiągalny deficyt"]
    NEW --> U["D_new minus F: zachowania bez naruszenia"]
    NEW --> FL["F_latent = D_new ∩ F: naruszenia"]
    classDef debt fill:#f1e2bb,stroke:#9a783b,color:#533d1c
    classDef fault fill:#f6dbd7,stroke:#a64f43,color:#572e28
    class D,OLD,NEW debt
    class FL fault
~~~

*Graf 2. Rozkład zbiorów, a nie proporcjonalny diagram Venna. Niewiedza o bezpieczeństwie nie jest dowodem podatności.*

## 4. Atlas regionów złożoności

Poniższe regiony są klasami diagnostycznymi, które mogą się przecinać. Nie są rankingiem CVSS, nie są listą podatnych produktów i nie stanowią instrukcji eksploatacji. Kontrolowany obszar zależy od implementacji i zakresu faktycznie dostarczonych dowodów.

| Region | Kontrola bazowa | Potencjalnie nieobjęta właściwość | Proponowana kontrola i miara |
|---|---|---|---|
| R1 — kompozycja | CVE, skan komponentu, test API | Łączny skutek poprawnych operacji | Inwariant procesu; pokrycie osiągalnych przejść |
| R2 — mandat | IAM, RBAC, ABAC, Zero Trust | Zachowanie celu przy wieloetapowym delegowaniu | Powiązanie mandatu z efektem; naruszenia zakresu |
| R3 — semantyka | PKI, integralność, podpis | Tożsamość obiektu i znaczenia po transformacji | Kanoniczne wiązanie obiektu, wersji i operacji |
| R4 — czas | Weryfikacja przed operacją | Zmiana stanu między kontrolą i skutkiem | Atomowe wykonanie warunkowe; kontrprzykłady TOCTOU |
| R5 — stan ukryty | Logi, SIEM, SOC | Nierozróżnialne obserwacje o odmiennym znaczeniu | Niezależny odczyt; liczba klas obserwacji niejednorodnych |
| R6 — zależności | SBOM, kontrola pochodzenia | Dynamiczne wywołania, graf pamięci i narzędzi | Rejestr zależności wykonawczych; kontrola zmian grafu |
| R7 — korelacja | Defence in Depth, wielu weryfikatorów | Wspólna przyczyna błędu, wspólny kontekst | Niezależne źródła dowodu; wspólny odsetek błędów |
| R8 — sprzężenie | SOAR, automatyzacja | Reakcja modyfikuje kolejną obserwację | Limity pętli, warunki zatrzymania, stabilność |
| R9 — fizyczność | OT/ICS, poprawność komunikatu | Różnica między stanem cyfrowym i rzeczywistym | Niezależny stan fizyczny; pomiar czasu zatrzymania |
| R10 — zakres | Audyt zgodności, testy t-wise | Zachowanie poza horyzontem i modelem dowodu | Jawny horyzont, założenia, rejestr kontrprzykładów |

~~~mermaid
flowchart LR
    A["Intencja i mandat"] --> B["Plan / reprezentacja"]
    B --> C["Autoryzacja"]
    C --> D["Przygotowanie wykonania"]
    D --> E["Commit / efekt"]
    E --> F["Niezależna obserwacja"]
    F -->|sprzężenie R8| B
    M["Pamięć i graf narzędzi R6"] --> B
    M --> D
    H["Ukryty stan R5"] --> E
    C -. "R4: upływ czasu" .-> E
    A -. "R2–R3: ciągłość znaczenia" .-> E
    E --> G["R9: stan fizyczny"]
    V["R7: niezależny dowód"] --> C
    X["R10: zakres dowodu"] -.-> C
    classDef region fill:#f6e8cd,stroke:#94733c,color:#543b20
    class H,M,V,X region
~~~

*Graf 3. Regiony koncentracji potencjalnego długu w dynamicznej ścieżce wykonania. R1 obejmuje kompozycję całego grafu.*

## 5. Geometria kosztu: gdzie zaczyna się szara strefa

Przyjmijmy alfabet 12 legalnych operacji, $d$ etapów procesu i $h$ niezależnych binarnych parametrów początkowego stanu ukrytego. Przy założeniu pełnej osiągalności i liczeniu sekwencji o dokładnie $d$ krokach:

$$
N(d,h)=2^h12^d,\qquad C_{\mathrm{enum}}(d,h)=cN(d,h)
$$

W modelu budżet $B=1\,000\,000$ PLN i koszt $c=0{,}01$ PLN za scenariusz oznaczają maksymalnie $M=\lfloor B/c\rfloor=100\,000\,000$ unikalnych prób. Są to parametry hipotetyczne, bez kosztów infrastruktury, resetu, modelu AI, weryfikacji i pracy człowieka. Gdy stanów nie da się ustawiać lub obserwować, faktyczne pokrycie może być niższe. Gdy część ścieżek jest niemożliwa albo dowód obejmuje klasy trajektorii, enumeracja nie jest konieczna.

$$
g=\frac{N}{M},\quad q_{\max}=\min(1,M/N),\quad L_{\mathrm{enum}}=\max(0,N-M)
$$

Region $g>1$ oznacza niewystarczający budżet pełnej enumeracji, a nie automatyczną podatność. Granica regionu ma postać $h+d\log_2(12)=\log_2(M)$. Każdy krok mnoży przestrzeń przez 12, każdy dodatkowy bit przez 2. Osiem dalszych kroków mnoży ją przez 429 981 696, bez zmiany alfabetu operacji. Sam wzrost wydajności nie rozwiązuje tego problemu: dodatkowy krok wymaga około 3,585 podwojenia przepustowości, jeśli nie zmieniamy sposobu analizy.

![Mapa regionów złożoności oraz krzywe kosztów](mapa-zlozonosci.svg)

*Wykresy 1–2. Mapa logarytmiczna relacji liczby scenariuszy do budżetu; krzywe kosztu enumeracji. Kolory nie oznaczają prawdopodobieństwa incydentu.*

| Długość $d$ | Ukryte bity $h$ | Liczba scenariuszy | Koszt enumeracji |
|---:|---:|---:|---:|
| 4 | 0 | 20 736 | 207,36 PLN |
| 4 | 8 | 5 308 416 | 53 084,16 PLN |
| 8 | 8 | 110 075 314 176 | 1 100 753 141,76 PLN |
| 12 | 0 | 8 916 100 448 256 | 89 161 004 482,56 PLN |
| 12 | 8 | 2 282 521 714 753 536 | 22 825 217 147 535,36 PLN |

Dla ostatniego wiersza budżet umożliwia enumerację najwyżej około 0,000004381% przestrzeni. Przy milionie testów na sekundę pełna enumeracja trwałaby około 72,3 roku (365,25 dnia na rok). Przepustowość jest hipotetyczna; realne testy wykonawcze są zwykle ograniczone znacznie innymi warunkami niż prosta symulacja.

Dynamiczna topologia ma odrębną złożoność. Jeżeli $n$ węzłów może dowolnie łączyć się skierowanymi krawędziami bez pętli własnych, istnieje $2^{n(n-1)}$ grafów: dla pięciu węzłów 1 048 576, dla dziesięciu około $1{,}238\times10^{27}$. To górna przestrzeń topologii, nie liczba stanów faktycznie osiągalnych w danym wdrożeniu. Nie mnożymy jej bezwarunkowo przez $N$, bo topologia może zależeć od stanu i historii.

## 6. Stan ukryty: bariera informacyjna, nie tylko obliczeniowa

Jeżeli $O(s_1)=O(s_2)$, ale polityka dla tego samego działania nakazuje $P(s_1,a)\neq P(s_2,a)$, żaden deterministyczny mechanizm oparty wyłącznie na $O$ nie może podjąć poprawnej decyzji dla obu stanów. Losowanie nie daje gwarancji; przy równych prawdopodobieństwach obu stanów błąd minimalny wynosi 1/2. Bez rozróżnienia stanów konserwatywne zatrzymanie może zagwarantować brak błędnej akceptacji w tej klasie, lecz kosztem odrzucenia dopuszczalnych działań.

~~~mermaid
flowchart TD
    S1["Stan s₁: operacja dopuszczalna"] --> O["Ta sama obserwacja y"]
    S2["Stan s₂: operacja niedopuszczalna"] --> O
    O --> C{"Decyzja oparta tylko na y"}
    C -->|zezwól| F["Ryzyko błędnej akceptacji"]
    C -->|odrzuć| N["Ryzyko błędnego odrzucenia"]
    O --> I["Niezależna obserwacja / wiarygodny dowód"]
    I --> R["Rozdzielenie klas istotnych dla polityki"]
    classDef fault fill:#f6dbd7,stroke:#a64f43,color:#572e28
    class F,N fault
~~~

*Graf 4. Granica obserwowalności. Więcej agentów analizujących dokładnie ten sam niepełny obraz nie tworzy brakującej informacji.*

## 7. Skończony kontrprzykład: od szarej strefy do rzeczywistego naruszenia

Żeby nie utożsamiać miliardów potencjalnych zachowań z miliardami błędów, wprowadzamy kompletny, abstrakcyjny model. Cztery operacje symboliczne A, B, C, D są lokalnie dozwolone. Długość sekwencji wynosi cztery. Początkowy stan ma cztery bity, z których jeden jest ukryty dla kontrolera. Globalny inwariant definiujemy umownie: trajektoria zakończona parą A,B jest niedozwolona wyłącznie przy ustawionym ukrytym bicie. Nie jest to model konkretnego produktu ani instrukcja ataku.

$$
|\Omega|=2^4\cdot4^4=4096,\qquad |F|=2^3\cdot4^2=128
$$

Wcześniejszy profil $R_0$ ograniczamy do trajektorii z ukrytym bitem 0, a nowy profil $R_{\mathrm{AI}}=\Omega$. Przyjmujemy, że $V=R_0$ zostało rzeczywiście sprawdzone przez orakel. Wówczas $|D_{\mathrm{new}}|=2048$, $|F_{\mathrm{latent}}|=128$. Pozostałe 1920 nowo osiągalnych scenariuszy nie narusza polityki. W tym modelu etykieta AI oznacza zmianę zbioru osiągalności, nie uruchomiony model językowy.

~~~mermaid
flowchart LR
    S["4096 trajektorii"] --> OLD["2048: stary profil; zweryfikowane"]
    S --> NEW["2048: nowy niezweryfikowany region"]
    NEW --> GOOD["1920: bez naruszenia"]
    NEW --> BAD["128: naruszenie polityki"]
    classDef good fill:#dcefe9,stroke:#27806e,color:#203b35
    classDef fault fill:#f6dbd7,stroke:#a64f43,color:#572e28
    class GOOD,OLD good
    class BAD fault
~~~

| Kontroler | Błędne akceptacje | Błędne odrzucenia | Poprawne decyzje |
|---|---:|---:|---:|
| Lokalny: każda operacja legalna | 128 | 0 | 3968 |
| Obserwacja niepełna: blokuj całą niejednoznaczną klasę końcówki | 0 | 128 | 3968 |
| Orakel pełnego stanu i historii | 0 | 0 | 4096 |

Załączony skrypt wykonuje pełną enumerację i sprawdza te liczby asercjami. Jest to **dowód przez konstrukcję istnienia takiej pułapki**, przy zadanej polityce i funkcji obserwacji; nie jest empirycznym wynikiem z produkcji ani pomiarem skuteczności Meta-SBOM. W nowym regionie 6,25% scenariuszy jest niedozwolonych, lecz wartość wynika wyłącznie z konstrukcji modelu.

## 8. Dług korelacji i koszt ryzyka

Niezależność zabezpieczeń musi być uzasadniona, nie założona. Dla trzech mechanizmów o marginalnym prawdopodobieństwie błędu $p=0{,}01$ niezależność daje $p^3=10^{-6}$. Jeżeli istnieje wspólna przyczyna błędu o prawdopodobieństwie $q=0{,}005$, a poza nią błędy są warunkowo niezależne z prawdopodobieństwem $r=(p-q)/(1-q)$, marginalne $p$ pozostaje niezmienione.

$$
P(F_1\cap F_2\cap F_3)=q+(1-q)r^3\approx0{,}005000126
$$

To około 5000 razy więcej niż przy niezależności. Badanie Kim i współautorów z ICML 2025 na ponad 350 LLM wykazało znaczną korelację błędów nawet między modelami różnych dostawców [8]. Nie dostarcza jednak wprost parametrów $p,q$ dla mechanizmów cyberbezpieczeństwa; przyjęte wartości służą wyłącznie analizie wrażliwości.

~~~mermaid
flowchart TD
    X["Wspólna przyczyna / błędny kontekst"] --> A["Weryfikator 1"]
    X --> B["Weryfikator 2"]
    X --> C["Weryfikator 3"]
    A --> J["Zgodność decyzji"]
    B --> J
    C --> J
    J --> E["Wspólny błąd może przetrwać głosowanie"]
    I["Niezależne źródło stanu"] --> K["Weryfikacja inwariantu"]
    classDef fault fill:#f6dbd7,stroke:#a64f43,color:#572e28
    class X,E fault
~~~

Ekonomicznie odróżniamy koszt pełnej enumeracji $C_{\mathrm{enum}}$, koszt mitygacji $C_{\mathrm{mit}}$, koszt weryfikacji po zmianie $C_{\mathrm{verify}}$ i oczekiwaną stratę resztkową $\mathbb E[L]$. Porównanie architektur powinno uwzględniać $C_{\mathrm{mit}}+C_{\mathrm{verify}}+\mathbb E[L]$ oraz utratę funkcjonalności i koszt opóźnień. Z samych rozmiarów zbiorów nie da się wyprowadzić $\mathbb E[L]$; potrzebny jest rozkład prawdopodobieństwa ekspozycji i skutków. Koszt enumeracji nie jest wyceną szkody ani realnym długiem księgowym.

## 9. Mitygacja: zmiana architektury przed eskalacją

Nie próbujmy wykrywać wszystkich możliwych błędów poprzez ich osobne odtwarzanie. Ograniczmy dopuszczalną relację przejścia, rozdzielmy percepcję od autorytetu, zapewnijmy jawne znaczenie dyspozycji i wykorzystajmy niezależną obserwację. Jeżeli istnieje inwariant indukcyjny $I$, można wykazać, że stan początkowy go spełnia, a każde dopuszczone przejście go zachowuje:

$$
S_0\subseteq I,\qquad \forall s,a,s':(s\in I\land T_{\mathrm{allowed}}(s,a,s'))\Rightarrow s'\in I
$$

$$
\operatorname{Reach}(T_{\mathrm{allowed}},S_0)\subseteq I
$$

Dla własności zależnych od historii rozszerzamy stan o odpowiedni monitor. Wniosek jest prawdziwy przy poprawnym modelu, pełnym pośrednictwie i rzeczywistej egzekucji wszystkich efektów przez kontrolę. Nie dowodzi dostępności, poprawności modelowania ani wszystkich pozostałych własności. Jeżeli stosujemy klasy równoważności, muszą zachowywać politykę i przejścia istotne dla weryfikowanej własności; nie wolno po prostu scalać stanów dlatego, że są podobne.

~~~mermaid
flowchart TD
    A["Percepcja modelu AI"] --> B["Kandydat operacji"]
    B --> C["Jawny mandat: obiekt, wersja, zakres, cel"]
    C --> D["Niezależna weryfikacja stanu"]
    D --> G{"Inwariant i aktualny mandat?"}
    G -->|brak dowodu| H["Wstrzymanie wykonania"]
    G -->|tak| E["Warunkowy commit / ograniczone wykonanie"]
    E --> F["Rzeczywisty efekt"]
    F --> J["Niezależny odczyt i pokwitowanie"]
    classDef good fill:#dcefe9,stroke:#27806e,color:#203b35
    classDef fault fill:#f6dbd7,stroke:#a64f43,color:#572e28
    class G,E,J good
    class H fault
~~~

*Graf 5. Granica egzekucji. Kontrola musi poprzedzać nieodwracalny skutek; pokwitowanie służy wykrywaniu rozbieżności, a nie cofaniu czasu.*

W nomenklaturze powiązanych badań SPECTRA służy generowaniu kontrolowanych mutacji, TIGER modelowaniu geometrii zależności, LION falsyfikacji i niezależnej adjudykacji, a Meta-BOM/Meta-SBOM mają reprezentować i egzekwować relacje istotne dla wykonania. Cyklometr porównuje niezmienniki relacji przy zmianie reprezentacji, ale sama zgodność struktury cyklicznej nie gwarantuje identyczności obiektu ani polityki: konieczne jest zakotwiczenie w niezależnie obserwowanym stanie i wykazanie adekwatności inwariantów.

Istnieją pokrewne podejścia. AgentDojo (NeurIPS 2024) obejmuje 97 realistycznych zadań i 629 przypadków bezpieczeństwa [9]. CaMeL proponuje warstwę ochronną wokół LLM wykorzystującą kontrolę przepływu danych i sterowania oraz capabilities [10]. To przesłanki, że architektura jest właściwym kierunkiem, a nie dowód równoważności tych rozwiązań czy uniwersalnej skuteczności Meta-SBOM.

## 10. Program falsyfikacji hipotezy

Hipoteza H1: przy stałym kodzie i interfejsach zwiększenie praktycznej osiągalności przez AI ujawnia wcześniej niewymodelowane naruszenia globalnych własności. H2: kontrola przed skutkiem oparta na adekwatnym inwariancie może ograniczyć zbiór osiągalnych niedozwolonych efektów niezależnie od sposobu generowania kandydatów. H3: wspólny kontekst weryfikatorów może powodować skorelowane błędy akceptacji, które nie znikają przy zwiększaniu ich liczby.

Badanie powinno porównać generator klasyczny, losowy, kombinatoryczny i agentowy przy równym budżecie oraz tej samej wersji badanego systemu, z oddzielnym niezależnym oraklem. Scenariusze testowe muszą być rozłączne z danymi strojenia zabezpieczenia. Rejestr obejmuje liczbę unikalnych trajektorii, pokrycie klas istotnych dla polityki, odsetek poprawnych operacji, błędne akceptacje, błędne odrzucenia, zatrzymania przed efektem, rozbieżności wykryte po efekcie, opóźnienie i koszt. Należy odnotować warunki resetu, wersję kodu, topologię, zakres uprawnień, seed, awarie i niespełnione założenia. Należy prowadzić próby wyłącznie w kontrolowanych środowiskach z uprawnieniami.

Jeżeli przy porównywalnym budżecie AI nie zwiększy odkrywania unikalnych naruszeń, H1 nie otrzymuje potwierdzenia w danym środowisku. Jeżeli mechanizm pre-commit dopuści niezgodny efekt, deklarowana gwarancja H2 jest sfalsyfikowana dla zakresu, który miał obejmować ten przypadek. Zero zdarzeń w $n$ niezależnych, reprezentatywnych próbach nie jest dowodem zerowego ryzyka; przy założeniu stałej częstości jednostronna granica 95% wynosi $1-0{,}05^{1/n}$, w przybliżeniu $3/n$. Przy adaptacyjnych lub zależnych próbach ta interpretacja może być nieuprawniona.

## 11. Konkluzja

Najpoważniejszą konsekwencją AI może być nie tyle produkcja nowych podatności, ile ujawnienie obszaru długu bezpieczeństwa, który istniał od początku w relacjach pomiędzy systemami, ale nie był efektywnie eksplorowany ani objęty dowodem. Obszar ten może rosnąć wykładniczo z długością procesu i liczbą ukrytych parametrów. Przy nieograniczonym horyzoncie liczba możliwych sekwencji może być nieskończona nawet dla skończonego alfabetu; nie wynika z tego nieskończona liczba różnych stanów ani błędów.

Zera w raportach bezpieczeństwa nie dowodzą bezpieczeństwa poza zakresem obserwacji. Młot na czarownice to metafora poszukiwania winnych przy pomocy narzędzi, które nie są w stanie rozpoznać właściwej klasy zagrożenia. Nie należy rezygnować z klasycznych kontroli, lecz przestać utożsamiać je z dowodem bezpieczeństwa globalnego. Redukcja złożoności musi nastąpić na poziomie architektury, a zakres gwarancji trzeba weryfikować niezależnie od modelu generującego działanie.

**Ograniczenia:** brak pomiaru rzeczywistych instalacji, kosztów przedsiębiorstw i rozkładu błędów; brak dowodu, że dowolny standard nie może zostać wdrożony z adekwatną kontrolą procesu; brak przypisywania incydentów konkretnej przyczynie bez danych technicznych. Wykresy i enumeracja są syntetyczne. Aktualny projekt NIST oceniono na podstawie oficjalnego opisu publikacji, nie pełnego audytu treści PDF.

## Reprodukcja i materiały

Skrypt: [model.py](model.py) (Python 3, biblioteka standardowa; bez sieci, bez modelu AI). Uruchom w katalogu artykułu: 

~~~sh
python3 model.py
~~~

Skrypt wypisuje tabelę wszystkich punktów mapy jako CSV, koszt w groszach przeliczany dokładnie i wyniki enumeracji 4096 trajektorii. Grafiki: [mapa-zlozonosci.svg](mapa-zlozonosci.svg). Wykresy generowane z tych samych wzorów, nie z obserwacji empirycznych.

## Bibliografia

1. Harrison, M. A.; Ruzzo, W. L.; Ullman, J. D. (1976). Protection in Operating Systems. https://doi.org/10.1145/360303.360333
2. McCullough, D. (1988). Noninterference and the Composability of Security Properties. https://doi.org/10.1109/SECPRI.1988.8110
3. Abadi, M.; Needham, R. (1994). Prudent Engineering Practice for Cryptographic Protocols. https://doi.org/10.1109/RISP.1994.296587
4. Sculley, D. i in. (2015). Hidden Technical Debt in Machine Learning Systems. https://research.google/pubs/hidden-technical-debt-in-machine-learning-systems/
5. NIST (2022). SP 800-160 Vol. 1 Rev. 1, Engineering Trustworthy Secure Systems. https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final
6. Raunak, M. S.; Kuhn, D.; Kacker, R. (2025). Ensuring Reliability through Combinatorial Sequence Coverage. https://www.nist.gov/publications/ensuring-reliability-through-combinatorial-sequence-coverage
7. NIST (2026). SP 2400-102 E2026, Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations, Initial Public Draft. https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd
8. Kim, E. M. i in. (2025). Correlated Errors in Large Language Models. https://proceedings.mlr.press/v267/kim25e.html
9. Debenedetti, E. i in. (2024). AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents. https://arxiv.org/abs/2406.13352
10. Debenedetti, E. i in. (2025). Defeating Prompt Injections by Design. https://arxiv.org/abs/2503.18813
11. NIST (2020). SP 800-207, Zero Trust Architecture. https://csrc.nist.gov/pubs/sp/800/207/final

Materiały powiązane z autorską koncepcją: [Teoria luster i cyklometr semantyczny](../teoria-luster-cyklometr/README.md), [Meta-BOM AI Transactions](https://github.com/DonkeyJJLove/meta-bom-ai-transactions).
