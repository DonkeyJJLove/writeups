# Metaprzestrzeń probabilistyczna logiki relewantnej procesów

**Od eksplozji kombinatorycznej do adaptacyjnej kontroli wykonania i optymalizacji epistemicznego kosztu rozstrzygnięcia**

*Probabilistic process metaspaces: from combinatorial explosion to adaptive observation and enforcement of decision-relevant relations*

Sebastian Wieremiejczyk (DonkeyJJLove) · 7 grudnia 2026 r. · wersja 1.0

**Status: artykuł badawczo-koncepcyjny z formalizacją, diagramami i wtórnym odniesieniem do wcześniejszych badań. Opracowanie wspomagane przez AI. Bez zewnętrznej recenzji.** Nie jest raportem nowego eksperymentu, dowodem bezpieczeństwa kompletnego wdrożenia ani analizą forensic LG Energy Solution.

## Streszczenie

Systemy gospodarcze i administracyjne składają się z heterogenicznych procesów, których bezpieczeństwo zależy nie tylko od poprawności komponentów, lecz także od znaczenia i aktualności relacji między nimi. Manipulacja może zachować lokalną poprawność operacji i ciągłość procesu, jednocześnie zmieniając jego skutek. W pracy przedstawiono model metaprzestrzeni probabilistycznej, w którym obserwacje czasu, częstotliwości, kolejności, korelacji, warunków współpracy i skutków fizycznych tworzą reprezentację latentną historii wykonania. Rozkład prawdopodobieństwa kieruje selekcją obserwacji, lecz nie nadaje uprawnień. Dopuszczalność rozstrzygana jest osobno przez niezależne, wersjonowane niezmienniki i kontrolę przy granicy materializacji skutku. Formalizujemy problem utraty rozróżnialności przy kompresji obserwacji, ograniczenia rekonstrukcji stanów ukrytych oraz optymalizację kosztu pozyskania świadectwa przy zachowaniu wymaganej wiarygodności. Pięć grafów odtwarza koncepcję z dyskusji, szósty przedstawia ryzyko systemowe, a siódmy ilustruje eksplozję przestrzeni stanów. Wcześniejsze wyniki MIR-XXVII, MIR-23 i GNFS dostarczają ograniczonego, empirycznego uzasadnienia badań nad selektywnością, nie potwierdzają natomiast skuteczności proponowanego modelu latentnego w dowolnej infrastrukturze. Incydent LG z 6 grudnia 2026 r. jest motywacją do analizy zależności wykonawczych, nie dowodem manipulacji przemysłowym procesem.

**Słowa kluczowe:** Meta-SBOM, metaprzestrzeń, relewancja decyzyjna, przestrzeń latentna, obserwowalność, niezmienniki, runtime verification, bezpieczeństwo kompozycyjne, IT/OT, selektywna obserwacja, ryzyko systemowe.

## 1. Problem: bezpieczeństwo relacji, nie tylko komponentów

Dobrze skoordynowane działania ofensywne mogą kumulować skutki na wspólnych zależnościach gospodarczych. Przerwa w świadczeniu pojedynczej usługi nie jest tym samym co utrata możliwości realizacji misji przez jej konsumentów. Współdzielone usługi tożsamości, komunikacji i weryfikacji, zależności od dostawców oraz sprzężenia operacyjne mogą powodować skorelowane zakłócenia. W skrajnym przypadku znaczenie takiego ryzyka wykracza poza przedsiębiorstwo i obejmuje usługi publiczne oraz ciągłość gospodarczą. To hipoteza dotycząca rozprzestrzeniania się skutków, nie twierdzenie o nieuchronności ani o konkretnym planie przeciwnika.

System gospodarczy nie jest jednolitą maszyną o wspólnej logice biznesowej. Przewaga konkurencyjna może wynikać właśnie z różnicowania sposobów realizacji procesów. Zmiany modeli dostaw, organizacji pracy i warunków transakcji są naturalnym elementem rozwoju. Zabezpieczenie polegające wyłącznie na zamrożeniu implementacji albo enumeracji wszystkich legalnych ścieżek może więc kolidować z ewolucją biznesu. Nie wynika z tego, że modernizacja platformy, standaryzacja czy patchowanie są niemożliwe; wynika, że nie zastępują one modelowania lokalnego znaczenia operacji i ich skutków.

Konspekt pracy używa retorycznego odniesienia do „Code Red” w Microsofcie. Nie przypisujemy temu określeniu konkretnego programu, statusu prac ani rezultatu, których nie ustalono. Pytanie techniczne pozostaje niezależne od dostawcy: jak narzucić sprawdzalne warunki bezpieczeństwa na zmieniające się procesy bez wymagania, aby wszystkie podmioty miały identyczną logikę biznesową? Odpowiedź proponowana w pracy dotyczy standardu relacji i świadectw, a nie ujednolicenia wszystkich implementacji.

Przez **logikę relewantną procesu** rozumiemy w tej pracy zbiór zależnych od kontekstu warunków określających dopuszczalność decyzji i materialnego skutku. Nie utożsamiamy tej nazwy z formalnymi systemami relevance logic Andersona i Belnapa. Przykładowe warunki obejmują tożsamość obiektu, zakres aktualnego mandatu, uprawnienie do skutku, jego limit i pochodzenie. Poprawność składniowa komunikatu, autentyczność jego nadawcy i integralność pakietu są istotne, ale nie rozstrzygają samodzielnie, czy zamierzona operacja jest dozwolona w danym stanie.

Atak semantyczny w przyjętym sensie jest naruszeniem tej relacji przez działanie, które może pozostawać poprawne względem lokalnego interfejsu. Nie każde naruszenie kontraktu jest atakiem; błąd, awaria i zmiana obciążenia mogą generować podobne obserwacje. Nie każdy atak zachowuje ciągłość procesu. Te rozróżnienia są potrzebne, aby nie pomylić klasyfikacji anomalii z dowodem intencji.

![G6. Systemowe zależności i domeny zaufania](grafy/G6-ryzyko-systemowe.svg)

*G6. Abstrakcyjny graf domen zależności: współdzielone usługi, procesy, odbiorcy i konsekwencje społeczne. Krawędzie oznaczają zależności funkcjonalne, nie potwierdzone ścieżki penetracji. Segmentacja, niezależne świadectwa oraz lokalne tryby bezpieczne mają ograniczać skorelowany zasięg utraty zaufania.*

## 2. Eksplozja kombinatoryczna i granica ekonomiczna obserwacji

Niech $n$ komponentów ma po $m$ możliwych stanów lokalnych. W najprostszym modelu iloczynowym istnieje $m^n$ potencjalnych konfiguracji. Nawet przy dwóch stanach na komponent 80 komponentów daje $2^{80}\approx1{,}21\cdot10^{24}$ konfiguracji. Nie oznacza to, że wszystkie konfiguracje są osiągalne. Ograniczenia przyczynowe, kontrakty, redundancja i niezależność redukują faktycznie osiągalny zbiór. Dla $n$ zdarzeń zachodzących dokładnie raz i bez ograniczeń kolejności istnieje $n!$ możliwych uporządkowań. W systemie realnym porządek częściowy ogranicza ten wynik; współbieżność nadal może powodować bardzo szybki wzrost liczby historii.

Jeżeli hipotetyczne sprawdzenie każdej konfiguracji $2^{80}$ kosztowałoby tylko jedną nanosekundę, sekwencyjna enumeracja trwałaby około 38,3 mln lat (rok 365,25 doby). Jest to przykład arytmetyczny, nie benchmark. Nie obejmuje kosztu generowania stanów, pamięci ani przetwarzania danych. Ilustruje, dlaczego samo zwiększenie szybkości nie zawsze rozwiązuje problem.

![G7. Wzrost liczby konfiguracji](grafy/G7-eksplozja-kombinatoryczna.svg)

*G7. Dokładna krzywa $\log_{10}(2^n)$ dla abstrakcyjnego modelu binarnego; oś pionowa jest logarytmiczna. Nie przedstawia zmierzonej złożoności LG ani żadnego wdrożenia.*

Nie wszystkie zadania o ogromnej liczbie stanów są trudne obliczeniowo. Symboliczne sprawdzanie modeli, abstrahowanie, redukcje porządku częściowego, rozkłady grafowe, analiza kontraktów i weryfikacja kompozycyjna mogą eliminować wielkie rodziny stanów bez enumeracji. Probabilistyka nie zastępuje formalnych metod: uzupełnia je tam, gdzie rozstrzygnięcie zależy od niepełnej obserwacji, niepewnej dynamiki albo ograniczeń kosztu. Rozmiar przestrzeni stanów sam w sobie nie jest dowodem dolnego ograniczenia złożoności danego problemu.

Strumień diagnostyczny jest kosztowny nie tylko przy generowaniu, lecz także przy transmisji, indeksowaniu, przechowywaniu i weryfikacji. W eksperymencie można odrzucić nadmiarowy kanał diagnostyczny przez przekierowanie do /dev/null, jeżeli pozostawiono obserwację referencyjną, krytyczne świadectwa, materiał audytowy i możliwość odtworzenia rozstrzygnięcia. Nie należy w ten sposób wyłączać obowiązkowych logów bezpieczeństwa ani dowodów forensic. Odrzucenie strumienia bez uprzedniego sprawdzenia jego relewancji może uniemożliwić późniejszą falsyfikację modelu.

Przechodzimy zatem od pytania „ile danych posiadamy?” do pytania „czy dostępna obserwacja zachowuje rozróżnienia konieczne do decyzji i wykrycia naruszeń założeń?”. **Probabilistyka zamiast wyczerpującej kombinatoryki jako strategii domyślnej, nie zamiast dowodu i kontroli formalnej.**

## 3. Czas, niezależny wzorzec i granice percepcji

Zegar realizuje jednostkę czasu za pomocą fizycznego zjawiska. W układzie SI sekunda jest zdefiniowana przez ustalenie częstotliwości niezakłóconego przejścia nadsubtelnego stanu podstawowego cezu-133 na dokładnie 9 192 631 770 Hz [1]. Odczyt zegara jest reprezentacją pomiarową. Nie rozstrzyga ontologicznego statusu czasu ani nie umożliwia obserwacji wszystkich zdarzeń, które zaszły między kolejnymi odczytami.

W procesach rozproszonych rozdzielamy czas lokalny, czas odniesienia, niepewność synchronizacji i porządek przyczynowy. Dwie operacje o identycznym znaczniku mogą mieć odmienną relację przyczynową. Gdy rozdzielczość pomiaru wynosi nanosekundę, układ może w tym przedziale mieć wiele współbieżnych przejść. Nie istnieje uniwersalna implikacja z rozdzielczości zegara na maksymalną liczbę stanów systemu. Porządek logiczny zdarzeń może być istotniejszy niż porównanie samych znaczników czasu [2].

Kamera, fotodioda, niezależny licznik, enkoder albo odczyt zasobu mogą dostarczyć świadectwa efektu niepochodzącego z tego samego kanału, który deklarował wykonanie. Warunek jest silniejszy od posiadania dwóch czujników: niezależność domen awarii i zaufania, znana rozdzielczość, kalibracja, identyfikacja obserwowanego obiektu, ograniczenie opóźnień i wiarygodna synchronizacja muszą być jawne. Próbkowanie zbyt wolne wobec dynamiki może prowadzić do aliasingu; dla sygnałów pasmowo ograniczonych klasyczna granica Nyquista wymaga częstotliwości próbkowania większej od dwukrotności najwyższej częstotliwości składowej. Zdarzenia impulsowe i współbieżne nie muszą spełniać tego modelu. Kamera nie obserwuje bezpośrednio mandatu biznesowego ani znaczenia zaszyfrowanej dyspozycji.

**Rozdzielczość obserwacji nie jest rozdzielczością rzeczywistości.** Obserwacja pośrednia uzyskuje wartość wtedy, kiedy zmiany mierzalnej wielkości są związane z badaną cechą stanu w sposób identyfikowalny. Zależność statystyczna nie ustanawia przyczynowości. Dwa różne mechanizmy mogą produkować ten sam sygnał; wówczas bez dodatkowego świadectwa ich rozróżnienie nie jest możliwe.

## 4. Formalny model metaprzestrzeni probabilistycznej

Niech $G_t=(V_t,E_t)$ będzie czasowym, typowanym grafem procesów. Wierzchołki reprezentują komponenty, podmioty, zasoby lub operacje, a krawędzie zależności danych, mandatów, kolejności, skutku i zaufania. Dla kontekstu biznesowego $c_t$ układ ma stan $x_t$ i przejście $x_{t+1}=F_t(x_t,u_t,w_t)$, gdzie $u_t$ jest dopuszczoną operacją, a $w_t$ zakłóceniem lub nieobserwowanym czynnikiem. Nie zakładamy znajomości pełnej funkcji $F_t$.

Obserwator pozyskuje ślad $h_t=(y_0,\dots,y_t)$, gdzie $y_t=H_t(x_t,G_t)+\eta_t$ oraz $\eta_t$ reprezentuje błędy pomiaru. Ekstraktor $\phi_t$ buduje wektor cech $\phi_t(h_t,c_t)$, a enkoder $q_\theta$ rozkład reprezentacji latentnej $q_\theta(z_t\mid h_t,c_t,G_t)$. Stan latentny $z_t$ nie jest tożsamy ze stanem rzeczywistym i nie musi być jednoznacznie odwracalny. Może być rozkładem przekonań, wektorem cech lub modelem grafowym. W modelu liniowym analogiczną rolę estymacji pełni filtracja stanów [3]; w ogólnym przypadku można rozważyć modele przestrzeni stanów, filtry cząsteczkowe i grafowe reprezentacje probabilistyczne. Żadna z tych technik nie jest sama w sobie dowodem ochrony.

![G1. Projekcja procesu na metaprzestrzeń](grafy/G1-projekcja-latentna.svg)

*G1. Przestrzeń wykonania zawiera wiele zależności. Ekstrakcja cech przenosi wybrane relacje do przestrzeni latentnej. Zielona trajektoria przedstawia modelowo dopuszczalne przejścia, czerwona – odchylenie relacji. Kształty i punkty są ilustracją, nie rozkładem estymowanym z danych.*

Metaprzestrzeń definiujemy operacyjnie jako warstwę łączącą reprezentację probabilistyczną, graf zależności, jawne kontrakty oraz niepewność obserwatora. Wersjonowane odwzorowanie $q_\theta$ może się zmieniać z kontekstem, lecz warunki dopuszczalności $I_v$ nie mogą stać się automatycznym produktem dopasowania statystycznego. Niech $\mathcal{S}_v(c)$ będzie zbiorem historii spełniających kontrakty w wersji $v$. Granice tego zbioru są niezależne od obszaru wysokiej gęstości modelu probabilistycznego.

![G2. Rozkład i granice dopuszczalności](grafy/G2-geometria-probabilistyczna.svg)

*G2. Dwa wymiary latentne są przekrojem schematycznym. Niebieskie kontury obrazują gęstość, zielony obrys z wyłączonym czerwonym obszarem – odrębny zbiór dopuszczalności. Czerwony punkt wewnątrz gęstego obszaru przypomina, że typowy statystycznie stan może być niedopuszczalny. Żółty stan rzadki może być legalny, ale wymagać dodatkowego świadectwa. Obrys jest rysunkowy; nie zakładamy ogólnej możliwości dokładnego przeniesienia kontraktu do latentnej przestrzeni.*

W szczególności niech $W$ oznacza zbiór historii, $O:W\to Y$ dostępny ślad, $Z:W\to\mathcal{Z}$ deterministyczną reprezentację zredukowaną, a $A:W\to D$ wymagane rozstrzygnięcie. Poprawny dekoder $d$ taki, że $A=d\circ Z$, istnieje wtedy i tylko wtedy, gdy $Z(w_1)=Z(w_2)\Rightarrow A(w_1)=A(w_2)$ dla wszystkich historii w deklarowanym modelu. Dowód jest prosty: równe wejścia funkcji $d$ muszą dawać równy wynik; w drugą stronę definiujemy $d$ jako wspólną decyzję każdej klasy równoważności. Jest to znane kryterium faktoryzacji przez klasy obserwacyjne [4], nie nowe twierdzenie matematyczne.

Jeżeli $Z$ jest losowy, nie można wnioskować o zachowaniu decyzji z równości samych średnich wektorów. Należy badać rozkłady, niepewność i empiryczny błąd decyzji; gwarancja bezbłędności wymaga, aby reprezentacje dostępne dla przeciwnych decyzji były rozróżnialne prawie na pewno w deklarowanym modelu. Dodatkowo stan skompresowany powinien zachować zdolność do planowania przyszłych obserwacji. Stan, który pozwala zdecydować teraz, może utracić informację potrzebną do wyboru późniejszego świadectwa.

Modelowanie latentne jest więc formą abstrakcji, której jakość oceniamy nie tylko za pomocą błędu rekonstrukcji, ale przede wszystkim za pomocą zachowania relewantnych rozróżnień, poprawnej kalibracji, zdolności rozpoznania niepewności oraz falsyfikacji modelu. Metoda information bottleneck formalizuje zachowanie informacji istotnej dla zmiennej docelowej przy kompresji [5]; w bezpieczeństwie sama maksymalizacja informacji średniej nie gwarantuje zachowania rzadkich klas krytycznych.

## 5. Metawskaźniki i geometria kolaboracji

Metawskaźnik jest funkcją obserwacji opisującą zachowanie relacji, a niekoniecznie samą treść zdarzenia. Wektor przykładowy to $M_t=(f_t,\ell_t,r_t,d_t,k_t,s_t)$, gdzie $f_t$ to liczba zdarzeń w jednostce czasu, $\ell_t$ rozkład opóźnień, $r_t$ zależności między strumieniami, $d_t$ kierunek i tempo zmiany, $k_t$ warunki kolaboracji, a $s_t$ zgodność mandatu z obserwowanym skutkiem. Cechy wymagają określenia okna, jednostki, źródła, obiektu, kontekstu i niepewności.

![G3. Graf metawskaźników kolaboracji](grafy/G3-metawskazniki.svg)

*G3. Typowane metawskaźniki zasilają model latentny. Krawędzie pomiędzy nimi są kandydatami na zależności, nie wykazanymi relacjami przyczynowymi. Model musi uwzględniać wspólne przyczyny i zależności źródeł.*

Faktoryzacja zależności może ograniczyć liczbę zmiennych i koszt wnioskowania: przykładowo $p(m\mid c)=\prod_i p(m_i\mid m_{\mathrm{pa}(i)},c)$ jest faktoryzacją względem ustalonego grafu skierowanego acyklicznego, jeżeli założona niezależność warunkowa jest uzasadniona. Nie każdy proces daje się opisać taką strukturą bez rozwinięcia w czasie. Pętle sprzężeń, ukryte wspólne przyczyny i zmianę topologii trzeba uwzględnić jawnie. Wzajemne uzgodnienie dwóch modeli opartych na tym samym źródle nie stanowi niezależnego potwierdzenia.

W syntetycznym przykładzie kolejne operacje zachowują poprawny format i są przyjmowane przez lokalny interfejs. Obserwator wykrywa natomiast zmianę dynamiki częstotliwości. Wynik może oznaczać sezonowy wzrost legalnego obciążenia, błąd konfiguracji lub potencjalne naruszenie. W zależności od ryzyka wymaga się odczytu aktualnego mandatu, potwierdzenia limitu oraz skutku przy właściwym zasobie. O zmianie decyzji stanowi ten kontrakt, a nie wyłącznie przekroczenie progu anomalii.

![G5. Proces działa, metawskaźnik się zmienia](grafy/G5-ciaglosc-i-dynamika.svg)

*G5. Syntetyczny przebieg jakościowy: impulsy oznaczają lokalnie poprawne operacje, niższy wykres – rosnący wskaźnik dynamiki. Nie są to dane z incydentu. Zmiana częstotliwości jest przesłanką do rewalidacji, nie dowodem manipulacji ani jej sprawcy.*

Ochrona przed manipulacją niewidoczną dla wskaźnika częstotliwości wymaga innego źródła świadectwa: obiektu, tożsamości, autoryzacji lub skutku. Jeżeli nie istnieje dostępna obserwacja rozróżniająca dozwolone i niedozwolone historie, zwiększanie liczby odczytów tego samego kanału nie naprawi tej luki.

## 6. Metałańcuch: model nie jest autorytetem

Meta-SBOM rozszerza perspektywę inwentaryzacji komponentów o relacje wykonawcze i warunki ich aktualności. Tutaj proponujemy **metałańcuch** jako warstwę kontroli łączącą obserwację, model, kandydatów decyzji, niezależne świadectwa, autoryzację, wykonanie przy zasobie oraz pokwitowanie rzeczywistego skutku. Nie zakładamy, że metałańcuch jest blockchainem ani że wymaga konkretnego algorytmu uczenia. Jest to wzorzec architektoniczny; rzeczywiste zdolności poszczególnych implementacji należy weryfikować w ich wersjonowanych artefaktach.

![G4. Adaptacyjny metałańcuch](grafy/G4-metalancuch.svg)

*G4. Zamknięta pętla wykonania. Warstwa probabilistyczna sugeruje obserwacje i kandydatów. Niezależna bramka autoryzacji jest obowiązkowa przed materializacją; świadectwo skutku wraca do obserwatora. Brak danych, konflikt lub utrata aktualności nie oznacza automatycznej zgody.*

Zasada PERCEPTION ≠ AUTHORITY oddziela model stanu od uprawnienia do działania. Polityka podejmuje decyzję na podstawie kontraktu i aktualnych świadectw, nie przez utożsamienie wysokiej pewności predykcji z zezwoleniem. Niech $B(h)$ będzie zbiorem historii zgodnych z obserwacją i przyjętymi założeniami. Trójwartościowa decyzja przyjmuje ALLOW, gdy wszystkie historie z niepustego $B(h)$ spełniają właściwe warunki, DENY, gdy wszystkie je naruszają, i UNKNOWN, gdy nie można rozstrzygnąć lub model jest niespójny. Zbiór pusty jest sygnałem błędu założeń, nie przyzwoleniem z pustej kwantyfikacji. Jest to odmiana monitorowania niepełnych śladów [6].

W praktyce rozstrzygnięcie uniwersalne może być nieobliczalne lub zbyt kosztowne. Bezpieczna abstrakcja powinna nadaproksymować istotne historie albo opierać się na niezależnym kontrakcie sprawdzanym przy zasobie. Próbka Monte Carlo nie stanowi takiej nadaproksymacji i nie może samodzielnie certyfikować braku niedozwolonej historii.

Cztery warunki projektowe są szczególnie istotne: związanie świadectwa z generacją (generation binding), ciągłość identyfikacji obiektu (object continuity), atomowość publikacji i efektu w granicach deklarowanego kontraktu (publication atomicity) oraz rewalidacja przy konsumencie (consumer revalidation). Własność wymagająca aktualności powinna być sprawdzana w momencie materializacji, w tej samej granicy transakcyjnej albo poprzez mechanizm o udokumentowanej równoważnej gwarancji. Sprawdzenie zbyt wcześnie nie wyklucza zmiany między kontrolą i wykonaniem. Dla procesów fizycznych, których nie da się cofnąć transakcyjnie, konieczne są właściwe dla OT interlocki, ograniczenia skutku i zwalidowany tryb bezpieczny.

**Warunkowa własność bezpieczeństwa.** Jeżeli każde kontrolowane przejście jest mediowane, stan początkowy spełnia kontrakt, bramka jest poprawna, a dopuszczone przejścia zachowują niezmiennik, to indukcyjnie niezmiennik obowiązuje dla wszystkich skończonych prefiksów kontrolowanego wykonania. Założenia obejmują pełną mediację, zaufany pomiar, aktualność i odpowiedni model zagrożeń. Nie dowodzą ich samo istnienie enkodera ani statystyczna zgodność przewidywań. Nie jest to dowód liveness ani bezpieczeństwa całego świata poza granicą mediacji.

W przypadku UNKNOWN należy wybrać przewidziany dla danej domeny tryb: dodatkowe świadectwo, ograniczenie zakresu działania, eskalację albo bezpieczny stan zastępczy. W systemie przemysłowym nagłe zatrzymanie także może być niebezpieczne. NIST podkreśla odrębne wymagania bezpieczeństwa fizycznego, niezawodności i dostępności OT [7]. Model nie powinien uzyskiwać bezpośredniego, niekontrolowanego prawa do sterowania urządzeniem.

## 7. Adaptacyjna optymalizacja epistemicznego kosztu rozstrzygnięcia

Rozważmy politykę $\pi$ wybierającą obserwacje $a$ o koszcie $c(a,h)$, prowadzącą do decyzji $\widehat{A}$ i skutku. Łączny koszt $C_\pi$ obejmuje pomiary, transmisję, magazynowanie, estymację, planowanie, opóźnienia, rewalidację i bezpieczne wstrzymania. Jeden z możliwych problemów optymalizacyjnych to $\min_\pi \mathbb{E}[C_\pi]$ przy ograniczeniach $\Pr(\widehat{A}=\mathrm{ALLOW}, A\ne\mathrm{ALLOW})\le\varepsilon$ oraz wymaganego poziomu dostępności i czasu reakcji. Miara ryzyka musi określać populację, horyzont i warunki rozkładu; przy atakującym adaptacyjnym średnia częstość błędów nie zastępuje ograniczeń najgorszego przypadku. Dla właściwości krytycznych nie wolno utożsamiać dopuszczalnego błędu detektora z tolerowaniem niedozwolonego skutku.

Kolejny pomiar powinien być wybierany z uwzględnieniem oczekiwanej redukcji straty decyzyjnej i kosztu. Dla posterioru $b$ i funkcji straty $L$ ryzyko decyzji to $R(b)=\min_d \mathbb{E}_b[L(d,A)]$. Wartość informacji jednego pomiaru to $\mathrm{VOI}(a)=R(b)-\mathbb{E}_{y\mid a}[R(b_{a,y})]$. Jest to kryterium jednokrokowe, nie dowód optymalności całego harmonogramu. Pomiar bez natychmiastowej wartości może być konieczny, aby później znaleźć właściwego świadka. Wymaga to planowania na horyzoncie i zachowania relewancji falsyfikacyjnej.

Niech $O_F$ oznacza pełny dostępny ślad, a $O_R$ ślad zredukowany. Warunkiem zachowania wszystkich dostępnych rozróżnień decyzyjnych jest $A(w_1)\ne A(w_2)\land O_F(w_1)\ne O_F(w_2)\Rightarrow O_R(w_1)\ne O_R(w_2)$. Nie mówi on nic o historiach, których nie rozróżnia już pełny obserwator. Certyfikat zbędności dotyczy określonej rodziny historii, wersji modelu, źródeł i budżetu; wygasa po zmianie warunków istotnych dla gwarancji. Obserwacje kontrolujące samo założenie o zbędności nie mogą zostać automatycznie uznane za zbędne wyłącznie dlatego, że model dotąd ich nie potrzebował.

Adaptacja dotyczy zatem sposobu pozyskiwania informacji, estymacji rozkładu i priorytetyzacji. Nie może samodzielnie rozszerzać mandatu ani redefiniować chronionych niezmienników. Zmiana modelu musi być wersjonowana, testowana poza ścieżką wykonania, porównana z niezależnym odniesieniem i podlegać kontrolowanej promocji oraz wycofaniu.

## 8. Dotychczasowy materiał badawczy: co naprawdę wynika z pomiarów

Poprzedni artykuł z 6 grudnia [4] dokumentuje trzy klasy badań. MIR-XXVII obejmował pięć skończonych rodzin, 88 światów i 464 pary wymagające różnych decyzji, z czego 456 było rozróżnialnych przez pełnego obserwatora. Adaptacyjny i optymalny statyczny harmonogram zachowały 456/456 rozróżnień; polityka zachłanna straciła 152. W 200 000 losowań ze znanego katalogu koszt ważony adaptacji był o 40,91% niższy niż optimum statycznego. Losowania nie zwiększają liczby niezależnych mechanizmów poza ten katalog. W doświadczeniu z wymianą źródła na stare świadectwo wystąpiły także nowe błędne decyzje: kontrprzykład dla założenia o aktualności modelu.

W MIR-23 dwa zbiory syntetyczne po 384 sprawy dawały te same decyzje i stany końcowe przy 8 zamiast 128 odczytów pochodzenia (93,75% mniej). Trzeci zbiór 144 spraw wymagał 6 zamiast 72 odczytów. Komparator oparty na prostej regule z tymi samymi świadectwami dawał identyczne rozstrzygnięcia. Nie ma więc podstaw do przypisywania tej oszczędności samej architekturze wielomodelowej lub uczeniu latentnemu. Wynik wskazuje wartość rozpoznania brakującego świadectwa i warunku jego aktualności.

W dwóch wcześniejszych laboratoryjnych seriach GNFS na 24 własnych modułach 200- i 220-bitowych raportowano 72 zweryfikowane wykonania. Liczba checkpointów spadła ze 125 do 91 (27,2%), lecz geometryczna średnia oszczędności czasu wyniosła zaledwie 0,720%; retrospektywny 95% przedział bootstrapowy rozciągał się od −0,043% do 1,442%. Nie wykazano w tym porównaniu jednoznacznej oszczędności czasu całkowitego. Wynik dotyczy harmonogramu sprawdzania gotowości na stanowisku badawczym, nie złamania produkcyjnego RSA ani dowodu asymptotycznego przyspieszenia.

Są to wyniki odczytane z opublikowanego raportu i jego odnośników, nie ponownie wykonane w ramach tej pracy. Uzasadniają rozdzielenie kosztu pomiaru, kosztu całkowitego, poprawności i aktualności świadectwa. Nie są walidacją zaproponowanej tu metaprzestrzeni probabilistycznej, jej odporności na ataki AI ani przeniesienia wyników do infrastruktury przemysłowej.

## 9. Studium motywacyjne: LG Energy Solution, 6–7 grudnia 2026 r.

LG Energy Solution potwierdził wykrycie zewnętrznego cyberataku 6 grudnia i prewencyjne zatrzymanie produkcji. Według komunikatu przytoczonego przez Yonhap 7 grudnia, do godziny 15:00 czasu koreańskiego (07:00 CET) siedem z piętnastu zakładów zakończyło kontrole i wznowiło pracę. LG CNS zgłosił oznaki podejrzanego naruszenia środowisk Cloud PC obsługiwanych dla części grupy. Money Today poinformował również o odrębnym incydencie z 27 listopada dotyczącym danych pracowników w VARS oraz badaniu ewentualnego związku między zdarzeniami [8–11].

To potwierdza znaczenie zależności między funkcjonowaniem informatyki a możliwością prowadzenia produkcji w sposób uznany przez organizację za bezpieczny. Nie dowodzi bezpośredniego przejęcia OT, manipulacji parametrami produkcyjnymi, użycia AI, wykorzystania zero-day ani wspólnego łańcucha obu incydentów. Ransomware pozostawało podejrzeniem w cytowanych doniesieniach. Brakuje niezależnego materiału forensic ustalającego wektor, czas życia naruszonego mandatu oraz związek przyczynowy między wspomnianymi zdarzeniami.

Wnioskiem architektonicznym jest potrzeba modelowania domen współdzielonego zaufania, zależności jakości i autoryzacji wznowienia oraz posiadania niezależnych źródeł świadectwa. G1–G7 nie opisują topologii produkcyjnej LG. Nie rozstrzygamy, czy Meta-SBOM zatrzymałby ten konkretny incydent; taki wniosek wymagałby znajomości rzeczywistej architektury, zakresu mediacji i prób kontrolowanych.

## 10. Projekt falsyfikacji i kryteria odbioru

Przedmiotem przyszłej walidacji powinien być izolowany, syntetyczny proces z niezależnym oraklem, w którym każdy krok posiada lokalny kontrakt, a skutki i mandaty mają jednoznaczne wersje. Oceniany mechanizm należy porównać co najmniej z pełną obserwacją, statycznym harmonogramem, regułą progową, kontrolą wyłącznie deterministyczną przy zasobie i adaptacyjną strategią o porównywalnym budżecie. Porównanie ma oddzielić wkład modelu probabilistycznego od wkładu bramki i dostępności danych. Wspólne wejścia, zamrożone wersje, identyczne definicje skutku i ustalone z góry miary są warunkiem interpretacji.

Hipoteza H1: adaptacyjna obserwacja zmniejsza koszt całkowity przy zachowaniu nie gorszej poprawności decyzji w ustalonej klasie problemów. Falsyfikacja następuje, jeśli oszczędność netto zanika po doliczeniu kosztu obserwatora albo występuje niedopuszczalny wzrost ryzyka. Hipoteza H2: metawskaźniki relacyjne pozwalają rozpoznawać część naruszeń niedostrzegalnych przez kontrolę pojedynczej operacji. Kontrprzykład stanowią historie o odmiennym wymaganym rozstrzygnięciu, których nie rozróżniają dostępne świadectwa. Hipoteza H3: kontrola aktualności świadectwa zapobiega materializacji niedozwolonego skutku w badanym kontrakcie. Jeden nieautoryzowany skutek w zdefiniowanym zakresie obala bezwarunkową tezę o skuteczności tego wdrożenia.

Test powinien obejmować legalne zmiany obciążenia, współbieżność, opóźnienia, brak danych, utratę synchronizacji, błędy pomiarowe, niespójność świadków, zmianę wersji kontraktu i nieznane wcześniej rodziny zachowań. Podział danych musi zapobiegać przenikaniu identycznych historii do treningu i walidacji. Osobno raportujemy wyniki w znanym rozkładzie, przy przesunięciu rozkładu i w wyodrębnionych scenariuszach krytycznych. Dla testów OT używamy zatwierdzonego stanowiska i właściwych zabezpieczeń fizycznych; nie przeprowadzamy eksperymentów na produkcyjnych usługach krytycznych.

Należy mierzyć fałszywe zgody, fałszywe odmowy, UNKNOWN, skutki nieodwracalne, czas reakcji i rewalidacji, koszt netto na zakończony proces, liczbę obserwacji, kalibrację prawdopodobieństw oraz zasięg izolacji. Raportowanie wyłącznie accuracy albo liczby wykrytych anomalii jest niewystarczające, zwłaszcza dla rzadkich naruszeń. Dla zerowej liczby błędów w $N$ niezależnych próbach Bernoulliego jednostronne dokładne 95% ograniczenie częstości błędu wynosi $1-0{,}05^{1/N}\approx3/N$. Współzależne próby lub wielokrotne losowania tego samego mechanizmu nie spełniają automatycznie założenia niezależności. Nawet brak błędów w milionie prób nie dowodzi bezpieczeństwa poza badanym rozkładem.

Warunkiem odbioru nie jest wizualnie atrakcyjna przestrzeń latentna, lecz udokumentowana rozróżnialność, niezależne świadectwo, bezpieczna mediacja skutku i zmierzony koszt całkowity. Brak pokrycia kontraktu lub nieznany stan powinny być jawnie reprezentowane, a nie ukrywane za wysoką pewnością modelu.

## 11. Dyskusja i ograniczenia

Proponowana architektura łączy znane narzędzia estymacji stanów, kompresji relewantnej, weryfikacji śladów i inżynierii odporności [3,5–7,12]. Potencjalny wkład polega na ich integracji wokół aktualnego świadectwa relacji i materializacji skutku w ewoluujących procesach. Samo nazwanie kombinacji metaprzestrzenią nie ustanawia nowości naukowej. Wymagane są porównania z istniejącymi architekturami reference monitor, runtime assurance, adaptacyjnym monitoringiem i formalną weryfikacją kompozycyjną. Nie przeprowadzono w tym artykule systematycznego przeglądu literatury ani benchmarku tych architektur.

Najważniejszą granicą jest nieobserwowalność: żaden model nie odtworzy wiarygodnie informacji nieobecnej w świadectwach bez dodatkowych założeń. Drugą jest fałszywa niezależność: różne reprezentacje mogą reprodukować ten sam błąd źródła. Trzecią jest zmienność świata: relacje statystyczne mogą przestać obowiązywać, a model adaptacyjny może mylić zmianę legalną z naruszeniem. Czwartą jest koszt samego monitora oraz jego podatność na niedostępność. Piątą – niepełna mediacja: to, czego nie kontroluje granica zasobu, pozostaje poza warunkowym dowodem bezpieczeństwa.

W szczególności standaryzacja kontraktów, klasyczne zabezpieczenia, segmentacja, zarządzanie tożsamością, aktualizacje, kopie zapasowe i inżynieria bezpiecznych stanów OT nie tracą znaczenia. Metaprzestrzeń jest dodatkową warstwą rozpoznawania i weryfikacji relacji, a nie uniwersalnym zamiennikiem tych środków.

## 12. Wniosek

Nie trzeba rekonstruować wszystkich możliwych stanów świata, aby rozstrzygnąć określoną właściwość. Trzeba jednak zachować informacje konieczne dla tego rozstrzygnięcia oraz umieć rozpoznać, kiedy warunki jego poprawności przestały obowiązywać.

W cyberbezpieczeństwie prowadzi to do połączenia probabilistycznego modelowania relacji z niezależną autoryzacją wykonania. Zamiast próbować wyczerpująco enumerować przestrzeń interakcji, modelujemy jej strukturę, ograniczamy przestrzeń hipotez, szacujemy niepewność i selektywnie pozyskujemy świadectwa. Nie próbujemy ujednolicić całej logiki biznesowej. Chronimy znaczenie relacji na granicach procesów, z zachowaniem możliwości kontrolowanej ewolucji.

**Nie zwiększamy wyłącznie mocy obliczeniowej. Optymalizujemy epistemiczny koszt rozstrzygnięcia – bez zamiany prawdopodobieństwa w autorytet. Adapt or die.**

## Bibliografia i materiały źródłowe

1. BIPM, *SI base unit: second*, definicja jednostki SI: https://www.bipm.org/en/si-base-units/second
2. L. Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System*, Communications of the ACM 21(7), 1978: https://doi.org/10.1145/359545.359563
3. R. E. Kalman, *A New Approach to Linear Filtering and Prediction Problems*, Journal of Basic Engineering 82(1), 1960: https://doi.org/10.1115/1.3662552
4. S. Wieremiejczyk, *Selektywna obserwacja w ewoluujących procesach: koszt rozstrzygnięcia i aktualność świadectwa*, 6.12.2026, wraz z materiałem MIR-XXVII, MIR-23 i analizą GNFS: [publikacja w rewizji źródłowej](https://github.com/DonkeyJJLove/writeups/blob/1a0542ffc2c26333b946842e94274a57790e4b47/artyku%C5%82y/rekurencyjna-certyfikacja-zbednosci-obserwacji/README.md).
5. N. Tishby, F. C. Pereira, W. Bialek, *The Information Bottleneck Method*, Allerton 1999; wersja arXiv 2000: https://arxiv.org/abs/physics/0004057
6. A. Bauer, M. Leucker, C. Schallhart, *Runtime Verification for LTL and TLTL*, ACM TOSEM 20(4), 2011: https://doi.org/10.1145/2000799.2000800
7. NIST SP 800-82 Rev. 3, *Guide to Operational Technology (OT) Security*, 2023: https://csrc.nist.gov/pubs/sp/800/82/r3/final
8. Yonhap, *LG Energy Solution resumes production at 7 global plants after cyberattack*, 7.12.2026: https://en.yna.co.kr/view/AEN20261207004054320
9. Yonhap, *LG Energy Solution suspends production at global plants after cyberattack*, 7.12.2026: https://en.yna.co.kr/view/AEN20261207004052320
10. Money Today, informacja o incydentach LGES z 27.11 i 6.12.2026: https://www.mt.co.kr/industry/2026/12/06/2026120618362352341
11. Puls Biznesu, *Cyberatak zatrzymał globalną produkcję LG Energy, firma sprawdza fabryki*: https://www.pb.pl/cyberatak-zatrzymal-globalna-produkcje-lg-energy-firma-sprawdza-fabryki-1271785
12. NIST SP 800-160 Vol. 2 Rev. 1, *Developing Cyber-Resilient Systems: A Systems Security Engineering Approach*, 2021: https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final
13. [Teoria luster i cyklometr semantyczny](../teoria-luster-cyklometr/README.md).
14. [Od trzech zgodnych luster do jednego zapisu w księdze](../m7-od-luster-do-ksiegi/README.md).
15. [Zera zer Młoty na Czarownice — model eksplozji przestrzeni stanów](../zera-zer-mloty-na-czarownice/README.md).
16. [Korpus badań Meta-BOM](../../badania/meta-bom/README.md).

## Nota o grafach

Wszystkie diagramy SVG są autorskimi schematami wygenerowanymi dla tego wydania. G1–G6 są koncepcyjne; G7 przedstawia analityczną funkcję $2^n$, bez danych empirycznych. Barwy i podpisy nie są klasyfikacją rzeczywistej infrastruktury. Pliki SVG są samodzielne, bez skryptów i odwołań do zewnętrznych zasobów.
