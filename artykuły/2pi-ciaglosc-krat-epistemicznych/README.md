# 2PI: ciągłość relacyjna w ewoluujących kratach epistemicznych

**2PI: Relational continuity in evolving epistemic lattices**

Sebastian Wieremiejczyk (DonkeyJJLove) · 6 grudnia 2026 r. · wersja 1.0

**Preprint matematyczno-metodologiczny, bez zewnętrznej recenzji.** Opracowanie i eksperyment enumeracyjny wspomagane przez AI. Symbol 2PI oznacza roboczą heurystykę pełnego obiegu transformacji, nie ustalone prawo okresowości języka.

## Streszczenie

Praca rekonstruuje wspólny aparat dla teorii luster, cyklometru semantycznego, selektywnej obserwacji i bezpieczeństwa procesowego Meta-SBOM. Rozróżnia porządek informacyjny kraty partycji, działanie grupy automorfizmów na tej kracie, ewolucję dziedziny hipotez oraz uwarunkowania czasowe świadectwa. Wykazano, że wystarczalność obserwacji względem decyzji jest równoważna uszczegółowieniu partycji decyzyjnej przez partycję obserwacyjną i pozostaje niezmienna przy jednoczesnym transporcie obu partycji przez bijekcję. Nowa enumeracja 15 partycji czteroelementowej dziedziny i 24 permutacji obejmuje 360 par: zachowanie wystarczalności wystąpiło w 360/360 przypadków. Bez transportu partycji decyzyjnej wystarczalność utracono w 48 z 96 początkowo wystarczających par. Domknięcie cyklu nie implikuje poprawności obserwacji, co ilustruje wcześniejszy kontrprzykład MIR-CYC, ani tożsamości historii, co pokazuje test generacji mandatu A → B → A. Zaproponowano definicję ciągłości relacyjnej względem ustalonego celu oraz falsyfikowalną hipotezę o otwartości metareprezentacyjnej języka naturalnego w warunkach odwróconego porządku epistemicznego AI. Wkład stanowi synteza i operacjonalizacja heurystyki oraz nowy mały eksperyment kontrolny; twierdzenia o partycjach są elementarnymi konsekwencjami znanej teorii krat, a nie deklaracją odkrycia nowej algebry.

## Abstract

We distinguish the information order of observation partitions, group actions on representations, expansion of hypothesis domains, and evidence currentness. Decision sufficiency is invariant under simultaneous bijective transport of observation and decision partitions. An exhaustive enumeration over 15 partitions and 24 permutations of a four-element set confirms the equivalence in all 360 cases. Holding the decision partition fixed instead causes failure in 48 of 96 initially sufficient cases. Previously reported MIR-CYC and mandate-generation experiments illustrate why cycle closure neither establishes external truth nor preserves process identity. We formulate a testable hypothesis on natural language as a medium for extending representations when AI-generated solutions precede human understanding. No universal 2π periodicity or continuity of semantic space is claimed.

**Słowa kluczowe:** krata partycji, automorfizm, relewancja, rozróżnialność, niezmienniki relacyjne, 2PI, obserwowalność, Meta-SBOM, epistemologia AI.

## 1. Problem badawczy i pochodzenie heurystyki

W badaniach luster punktem wyjścia jest możliwość uzyskania wielu opisów tego samego stanu. W Meta-SBOM pytanie przesuwa się ku zachowaniu znaczenia dyspozycji pomiędzy kolejnymi komponentami i momentami wykonania. W badaniach selektywnej obserwacji kryterium staje się zachowanie rozróżnień potrzebnych do przyszłego werdyktu, a nie zachowanie wszystkich dostępnych danych. Wspólny motyw można zatem opisać jako poszukiwanie relacji, która nie traci znaczenia podczas transformacji reprezentacji.

Podstawę źródłową stanowią artykuły i indeks badań z 3–6 grudnia 2026 r. [1–3]. Wcześniejsza geneza oznaczenia 2PI wymaga osobnego, datowanego archiwum tekstów heurystycznych; nie przypisujemy tutaj niezweryfikowanej chronologii konkretnym dniom. Nie twierdzimy również, że wcześniejsze prace już zawierały poniższą konstrukcję kratową. Jest ona rekonstrukcją interpretacyjną ich wspólnych własności.

W sensie operacyjnym należy oddzielić przynajmniej trzy pytania: czy przedstawienia wracają do punktu wyjścia, czy zachowują relacje potrzebne do decyzji i czy ich zgodność jest zakotwiczona w stanie rzeczywistym. Zlanie tych warunków prowadzi do błędnego utożsamienia spójności reprezentacji z prawdziwością i tożsamością procesu.

## 2. Krata epistemiczna i wystarczalność obserwacji

Niech $W$ będzie skończonym niepustym zbiorem dopuszczalnych historii. Obserwacja $O:W\to Y$ indukuje partycję $P_O$ przez relację $w\sim_O v\iff O(w)=O(v)$. Analogicznie funkcja właściwego rozstrzygnięcia $A:W\to D$ indukuje partycję $P_A$. Zbiór wszystkich partycji $\Pi(W)$ jest kratą [4]. Przyjmujemy porządek $P\preceq Q$, gdy każdy blok $P$ zawiera się w bloku $Q$. Mniejszy element jest więc bardziej informacyjny. Kres dolny $P\wedge Q$ tworzą niepuste przecięcia bloków; kres górny otrzymuje się z przechodniego domknięcia sumy obu relacji równoważności. Na rycinie 1 użyto odwróconej orientacji pionowej względem tego porządku, aby większa informacyjność była u góry.

**Twierdzenie 1 (wystarczalność).** Istnieje deterministyczna funkcja $f:O(W)\to D$ spełniająca $A=f\circ O$ wtedy i tylko wtedy, gdy $P_O\preceq P_A$.

**Dowód.** Jeśli $A=f\circ O$, równość wartości $O$ pociąga równość wartości $A$, a każdy blok $P_O$ zawiera się w bloku $P_A$. W przeciwnym kierunku definiujemy $f(y)$ jako wspólną wartość $A$ na włóknie $O^{-1}(y)$. Uszczegółowienie gwarantuje jednoznaczność tej definicji. ∎

Zbiór partycji wystarczających względem danej decyzji jest ideałem głównym $\downarrow P_A$. Nie trzeba rekonstruować wszystkich historii: wystarczy rozdzielić historie o różnych wymaganych decyzjach. To formalizuje podstawowe kryterium z [2]. Dla ustalonej dziedziny kolejny deterministyczny pomiar bez utraty dotychczasowego śladu odpowiada przejściu $P_O\mapsto P_O\wedge P_M$. Nie może pogorszyć rozróżnialności w tym modelu. Jeżeli jednak pomiar zmienia proces, założenie stałego $W$ i wspólnego znaczenia historii wymaga ponownego uzasadnienia.

## 3. Cykliczność a ciągłość relacyjna

Każda bijekcja $g:W\to W$ indukuje automorfizm kraty: $gP=\{g(B):B\in P\}$. Zachowuje relację porządku oraz oba działania kratowe, ponieważ bijekcja zachowuje przecięcia i relacje zawierania. Działanie to pozwala badać cykle reprezentacji bez błędnego utożsamiania ich z cyklami monotonicznego przyrostu informacji.

![Krata pięciu partycji trzech elementów i cykl automorfizmu r](figury/01-krata-cykl.svg)

*Rycina 1. Diagram Hassego kraty partycji trzech elementów (uszczegółowienie skierowane ku górze); fioletowe łuki oznaczają cykl działania permutacji, nie krawędzie porządku.*

**Twierdzenie 2 (kowariancja wystarczalności).** Dla dowolnej bijekcji $g$ zachodzi $P_O\preceq P_A\iff gP_O\preceq gP_A$.

**Dowód.** Zawieranie bloków zachowuje się po zastosowaniu bijekcji; kierunek odwrotny wynika z zastosowania $g^{-1}$. ∎

Dla sekwencji bijekcji $g_1,\dots,g_k$ oznaczmy $G_j=g_j\circ\dots\circ g_1$. Domknięcie reprezentacji oznacza $G_k=\mathrm{id}$ albo słabszy warunek $G_k P_O=P_O$. Definiujemy **2PI jako pełny obieg dyskretny**: etapowi $j$ przypisujemy fazę $2\pi j/k$. Faza jest parametrem indeksującym, a nie twierdzeniem o istnieniu ciągłego kąta w języku lub rzeczywistości. W skończonej przestrzeni dyskretnej każda ciągła mapa z przedziału spójnego jest stała; nietrywialne ciągłe działanie wymagałoby innego modelu topologicznego.

Ciągłość relacyjna w znaczeniu przyjętym tutaj oznacza zachowanie prawdziwości warunku wystarczalności na każdym dyskretnym etapie przy poprawnym transporcie celu, a nie ciągłość analityczną. Jeśli $G_k=\mathrm{id}$, zamknięcie nie wymaga jeszcze żadnej wiedzy o świecie. Jeśli natomiast $P_O\preceq P_A$ w stanie początkowym i na każdym etapie poprawnie transportujemy obie partycje, twierdzenie 2 daje zachowanie wystarczalności.

**Lemat (brak nietrywialnego cyklu monotonicznego).** Jeżeli $P_0\preceq P_1\preceq\dots\preceq P_k=P_0$, wszystkie $P_i=P_0$, na mocy antysymetrii. Dlatego ruch po kracie i działanie automorfizmu należy modelować oddzielnie. Niezmienność przy zmianie współrzędnych nie jest tożsama z nabywaniem informacji.

## 4. Eksperyment E-2PI-01: transport reprezentacji i celu

Zdefiniowano $W=\{1,2,3,4\}$ i decyzję o partycji $P_A=12|34$. Enumeracja obejmuje wszystkie 15 partycji $W$ i wszystkie 24 permutacje $W$, bez próbkowania. Dla każdej pary $(P,g)$ porównano trzy predykaty: $P\preceq P_A$, $gP\preceq gP_A$ i $gP\preceq P_A$. Ostatni reprezentuje niepoprawne utożsamienie zmienionych oznaczeń ze starym kryterium. W kodzie permutacja jest indeksowaniem przez bijekcję odwrotną do transportu; enumeracja całej grupy sprawia, że wynik jest identyczny.

Wyniki zapisano w pliku [wyniki.json](wyniki.json). W 360/360 parach zachowana została wartość logiczna wystarczalności przy równoczesnym transporcie. Początkowo wystarczające były 96 par (cztery partycje uszczegóławiające decyzję, każda w 24 permutacjach). Bez transportu celu 48 z 96 par utraciło wystarczalność. W 120/360 parach partycja była stała przy danej permutacji. Ostatnia liczba mierzy stabilizatory partycji, nie trafność rozstrzygnięcia.

Niezależna kontrola kombinatoryczna liczby 48: partycja dyskretna zachowuje wystarczalność dla wszystkich 24 permutacji; partycja $12|34$ tylko dla ośmiu, a każda z dwóch partycji z jednym blokiem dwuelementowym również tylko dla ośmiu. Zatem 24+8+8+8=48 par pozostaje wystarczających bez transportu, a pozostałe 48 traci tę własność. Równość 360/360 jest potwierdzeniem implementacji twierdzenia 2, a nie estymacją statystyczną ani dowodem empirycznym własności języka.

Enumerację wykonano w JavaScript podczas przygotowania pracy. Plik [eksperyment.py](eksperyment.py) jest równoważną implementacją w standardowej bibliotece Pythona 3. Odtworzenie: polecenie **python3 eksperyment.py**. Oczekiwane wartości zawiera wyniki.json. Weryfikacja Pythonem stanowi oddzielny krok reprodukcji.

## 5. Granice cyklu: MIR-CYC i historia procesu

MIR-CYC [1] obejmował 216 konfiguracji permutacji trzech luster i sześć scenariuszy, czyli 1296 prób. Według opublikowanego raportu wszystkie cykle się domknęły. W scenariuszu fałszywej kotwicy deklarującej aktualną epokę bramka przepuściła 216/216 błędnych zgód. Te wyniki są przytoczone z raportu, nie z nowego uruchomienia. Zgodność jest warunkiem wewnętrznym, prawdziwość wymaga adekwatnej relacji ze stanem niezależnym od wspólnego błędu obserwatorów.

W eksperymencie generacji mandatu właściciel zmieniał konfigurację A na B, a następnie ponownie na A. Projekcja na nazwę polityki wracała do stanu początkowego, jednak identyfikator generacji ulegał zmianie. Stary mandat nie odzyskiwał ważności. Model minimalny to przestrzeń stanów $X=\{A,B\}\times\mathbb N$, projekcja $\pi(p,n)=p$ i przebieg $(A,1)\to(B,2)\to(A,3)$. Zachodzi $\pi(x_0)=\pi(x_2)$, ale $x_0\ne x_2$.

![Powrót reprezentacji A nie oznacza powrotu generacji](figury/02-powrot-reprezentacji.svg)

*Rycina 2. Kontrprzykład dla wnioskowania o tożsamości pełnego stanu z domknięcia projekcji.*

Zjawisko przypomina zależność transportu od drogi. Użycie terminu holonomia w ścisłym sensie wymagałoby jednak zdefiniowania przestrzeni bazowej, włókien i transportu; model licznika generacji sam tego nie ustanawia. Wniosek dla Meta-SBOM jest prostszy: kontrola musi dotyczyć relacji obowiązującej w chwili skutku, nie tylko powracającej wartości reprezentacji.

## 6. Selektywna obserwacja i rozszerzanie reprezentacji

Badanie MIR-XXVII [2] raportuje 456/456 zachowanych rozróżnialnych par wymagających różnych decyzji dla polityki adaptacyjnej, wobec 304/456 dla zachłannej. Ważony koszt adaptacji w deklarowanej mieszaninie rodzin był o 40,91% niższy od optimum statycznego. Nie jest to pomiar ogólnej oszczędności czasu ani dowód działania tej polityki na dowolnej kracie. Raport źródłowy wskazuje również brak pełnych pierwotnych tablic i kodu w wydaniu preprintu.

![Zachowanie przyszłych rozróżnień w MIR-XXVII](figury/03-rozroznialnosc.svg)

*Rycina 3. Dane wtórne z [2]; 304 wynika z 456 minus 152 utracone pary.*

MIR-23 wykazał według tego samego preprintu redukcję odczytów pochodzenia ze 128 do 8 w dwóch rodzinach po 384 sprawy, przy zachowaniu porównywanych decyzji i stanów końcowych. W seriach GNFS rekurencyjna polityka zmniejszyła liczbę checkpointów o 27,2%, lecz przedział bootstrapowy dla oszczędności czasu obejmował zero. Te obserwacje wspierają rozdzielenie kosztu obserwacji od kosztu całego zadania.

W ustalonym $W$ można rozszerzyć zbiór dostępnych obserwacji o pomiar $M$; uzyskuje się partycję $P_O\wedge P_M$. To rozszerzenie repertuaru obserwacji nie powiększa całej kraty $\Pi(W)$, lecz zmienia dostępne rozróżnienia. W przypadku rzeczywiście nowych hipotez należy zmienić dziedzinę na $W'$ i jawnie określić jej relację z $W$. Dla surjekcji $\rho:W'\to W$ podciągnięcie partycji $\rho^*P$ zachowuje porządek i oba działania kratowe: niepuste przecięcia zachowują się przez przeciwobrazy, a surjekcja umożliwia przeniesienie łańcuchów relacji w obie strony. Nowe rozróżnienia we włóknach $\rho$ nie muszą należeć do obrazu tego zanurzenia.

![Kolejne dostępne uszczegółowienia partycji](figury/04-ewolucja-reprezentacji.svg)

*Rycina 4. Schemat wybranych łańcuchów partycji, nie pełne kraty. Kierunek wzrostu informacji w dół odwrócono względem ryciny 1 dla czytania procesu od góry. Dla celu $1|2|34$ pierwszy pomiar jest niewystarczający, dodanie świadka rozstrzyga, ostatnie rozróżnienie jest zbędne względem tego celu. Jeżeli zmieni się cel, jego zbędność wymaga ponownej oceny.*

## 7. Odwrócenie porządku epistemicznego i język naturalny

W klasycznej organizacji pracy rozpoznanie problemu i ustalenie formalizacji poprzedza skonstruowanie rozwiązania. AI może dostarczyć artefakt formalny, zanim człowiek zdobędzie pojęcia pozwalające odczytać znaczenie jego struktury. Z tego względu krata dostępnych rozróżnień człowieka i przestrzeń konstrukcji maszyny nie muszą być na tym samym poziomie abstrakcji. Zrozumienie polega wówczas również na budowie kolejnych reprezentacji, nie tylko na przeszukiwaniu istniejącej.

Proponujemy hipotezę H-NL: adaptacyjna komunikacja w języku naturalnym może zmniejszać koszt odkrycia brakującego rozróżnienia lub brakującego wymiaru hipotez w stosunku do interfejsu ograniczonego do z góry ustalonej ontologii. Otwartość pragmatyczna pozwala wskazać nieznaną relację bez dostarczenia od razu jej kompletnej definicji. Formalizacja następnie sprawdza skutki takiej sugestii. Nie oznacza to nieograniczonej mocy obliczeniowej języka naturalnego ani jego bezwzględnej przewagi nad rozszerzalnym metajęzykiem formalnym. Modele językowe również mają ograniczenia kontekstu i mogą wytwarzać fałszywe wyjaśnienia.

Próba H-NL powinna porównać co najmniej trzy interfejsy przy tym samym modelu AI, budżecie i zadaniach: zamknięty formalny, rozszerzalny formalny oraz adaptacyjny język naturalny z możliwością weryfikacji. Zadania powinny zawierać zarówno brakujące rozróżnienia w znanej dziedzinie, jak i nieprzewidziane kategorie stanów. Pierwotnym wynikiem byłaby liczba poprawnie odkrytych relewantnych rozróżnień na zadanych przypadkach kontrolnych; wtórnymi czas, koszt obliczeń i błędne rozszerzenia ontologii. Za kryterium falsyfikacji przewagi należy przyjąć brak poprawy lub pogorszenie względem rozszerzalnego interfejsu formalnego przy porównywalnym koszcie. Nie przeprowadzono tego badania w niniejszej pracy.

Badania nad wspomaganiem intuicji matematycznej przez AI [6] uzasadniają zainteresowanie procesem przechodzenia od maszynowo rozpoznanej zależności do ludzkiej hipotezy. Nie dowodzą jednak H-NL. Interpretacja abstrakcyjna [5] dostarcza ważnego kontrapunktu: hierarchie abstrakcji i operatory na kratach są znanym aparatem formalnym. Wartość proponowanej syntezy polega na powiązaniu ich z transportem relewancji i aktualnością świadectwa w konkretnym programie badań.

## 8. Wnioski i zakres nowości

2PI można rygorystycznie interpretować jako heurystykę sprawdzania niezmienników podczas pełnego obiegu transformacji. Krata porządkuje rozróżnienia; automorfizm transportuje reprezentację; kotwica zewnętrzna weryfikuje związek z rzeczywistością; historia określa aktualność świadectwa. Żaden z tych mechanizmów nie zastępuje pozostałych. Nowa enumeracja wykazała w konkretnym modelu koszt niespójnego transportu celu: utratę wystarczalności w połowie początkowo wystarczających par. Jest to rezultat dokładny dla tego katalogu, nie uogólnienie na wszystkie systemy.

Proponowany program badawczy dotyczy zachowania relewantnych relacji w ewoluującej przestrzeni poznawczej. Jego następnym etapem powinno być zbadanie zmian dziedziny, kryterium decyzji i źródła odniesienia oraz eksperymentalna ocena H-NL. Dotychczas nie wykazano uniwersalnej okresowości 2π, ciągłej geometrii semantycznej, matematycznej holonomii ani przewagi języka naturalnego nad wszystkimi formalizmami. Te ograniczenia są częścią wyniku, a nie przeszkodą do dalszej formalizacji.

## Bibliografia i dostępność materiałów

[1] S. Wieremiejczyk (2026), [Od trzech zgodnych luster do jednego zapisu w księdze](../m7-od-luster-do-ksiegi/README.md), 3 grudnia.

[2] S. Wieremiejczyk (2026), [Selektywna obserwacja w ewoluujących procesach: koszt rozstrzygnięcia i aktualność świadectwa](../rekurencyjna-certyfikacja-zbednosci-obserwacji/README.md), 6 grudnia.

[3] S. Wieremiejczyk (2026), [Meta-BOM. Od obserwacji do zweryfikowanego skutku](../../badania/meta-bom/README.md), indeks eksperymentów i pokwitowań.

[4] E. R. Canfield (2001), [Meet and Join within the Lattice of Set Partitions](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v8i1r15/pdf/), Electronic Journal of Combinatorics 8, R15.

[5] P. Cousot, R. Cousot (1977), [Abstract Interpretation: A Unified Lattice Model for Static Analysis of Programs by Construction or Approximation of Fixpoints](https://doi.org/10.1145/512950.512973), POPL, 238–252.

[6] A. Davies et al. (2021), [Advancing Mathematics by Guiding Human Intuition with AI](https://doi.org/10.1038/s41586-021-04086-x), Nature 600, 70–74.

Materiał E-2PI-01: [kod](eksperyment.py), [wyniki](wyniki.json), cztery autorskie ryciny wektorowe w katalogu figury. Wcześniejsze wyniki MIR i M7 pochodzą z [1–3]; nie wykonano ich ponownej replikacji na potrzeby niniejszego tekstu.
