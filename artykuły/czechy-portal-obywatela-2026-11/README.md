# Czechy: cyberatak na Portal Obywatela — poszlaki semantyczne, mitygacja oraz Meta-BOM AI i cyklometr

**29 listopada 2026 r. · Analiza OSINT i defensywny model architektoniczny**

## Poszlaki: informacja o stanie nie jest stanem

29 listopada 2026 r. czeska Digitální a informační agentura (DIA) poinformowała o próbie cyberataku na Portal Obywatela (Portál občana). W ramach zabezpieczenia infrastruktury agencja czasowo ograniczyła dostęp również do Portalu Administracji Publicznej (Portál veřejné správy) oraz aplikacji eDoklady. Według wstępnej oceny DIA nie doszło do wycieku danych. Jest to stan informacji przedstawiony przez operatora w dniu incydentu, a nie niezależny dowód kompletności dochodzenia.

ČTK odnotowała napis „HACKED BY GOTHIC PANDA ENTERPRISES” przy opisie adresu zaatakowanego serwisu. Polskie Radio informowało również o podobnym komunikacie na stronie policji w Andorze. Sama treść komunikatu nie jest dowodem tożsamości sprawcy, zakresu uzyskanego dostępu ani wspólnej podatności obu serwisów. Dowodzi jedynie, że w publicznej reprezentacji usługi odnotowano taką informację. Bez artefaktów forensycznych nie można ustalić, czy naruszenie dotyczyło źródła treści, systemu publikacji, infrastruktury pośredniczącej czy dalszych zasobów.

Najistotniejszą poszlaką z perspektywy bezpieczeństwa semantycznego jest różnica pomiędzy zakresem zgłoszonego incydentu a zakresem prewencyjnej reakcji administracji. Obserwacja zagrożenia w jednej usłudze współwystąpiła z niedostępnością kolejnych dwóch usług. Jest to udokumentowany efekt decyzji obronnej, nie dowód bezpośredniego przejęcia wszystkich trzech systemów. Nie wiemy również, czy widoczny komunikat był przyczyną tej decyzji, czy operator opierał się na innych, niepublicznych sygnałach.

W tym miejscu pojawia się zagadnienie kaskady semantycznej: reakcja organizacji zależy nie tylko od faktycznego stanu zasobów, lecz także od informacji o tym stanie i wiarygodności tych informacji. Jeżeli obserwowalność jest ograniczona, uzasadniona reakcja bezpieczeństwa może obejmować obszar większy niż obszar rzeczywiście naruszony. Hipoteza badawcza zakłada, że zaburzenia reprezentacji i zaufania mogą współuczestniczyć w propagacji skutku operacyjnego poprzez zależności usług oraz mechanizmy obronne.

Nie jest to dowód odkrycia nowej techniki penetracji. MITRE ATT&CK klasyfikuje zewnętrzne modyfikowanie treści, wprowadzanie odbiorców w błąd i podważanie zaufania do usług jako External Defacement (T1491.002). Przedmiotem badania jest kompozycja znanej klasy zaburzeń z utratą obserwowalności i reakcją obronną w systemie wielodomenowym. Nie ma podstaw do potwierdzenia zero-day, użycia AI ani celowego wywołania kaskady przez konkretnego sprawcę.

## Semantyka na styku systemów

Bezpieczeństwo operacji wymaga rozróżnienia tego, co system reprezentuje, od tego, co rzeczywiście istnieje i zachodzi. Poprawne uwierzytelnienie komponentu, podpis komunikatu lub zgodna odpowiedź protokołu nie rozstrzygają samodzielnie, czy deklarowany stan odpowiada stanowi zasobu. Komponent posiadający uprawnienia do podpisywania komunikatów może przedstawić autentyczny kryptograficznie, ale niezgodny z rzeczywistością opis.

W badaniach nad kryptologiką jest to zagadnienie odwrotne: z rozproszonych obserwacji rekonstruuje się zbiór możliwych stanów ukrytych. Zgodnie z nomenklaturą SPECTRA przypadek czeski uzasadnia analizę różnic reprezentacji (H02 — Representation Differential), wiarygodności decyzji przy ograniczonej obserwowalności (H03 — Authority without Visibility) oraz propagacji kontekstu pomiędzy domenami (H05 — Context over Propagation). Są to kierunki diagnostyczne, nie ustalone techniki wykorzystane przez sprawcę.

Semantyczna granica zaufania pojawia się przy przejściu od informacji do decyzji oraz od decyzji do skutku. Klasyczne ALLOW/DENY pozostaje konieczne do egzekwowania uprawnień, ale sam wynik autoryzacji nie stanowi dowodu, że uprawniony skutek rzeczywiście wystąpił albo że skutek zakazany został skutecznie powstrzymany. Niezbędne jest powiązanie decyzji z obiektem, aktualnym stanem i niezależnym odczytem wyniku.

## Mitygacja: ograniczenie propagacji niepewności

Pierwszym zadaniem zespołu reagowania jest zabezpieczenie dowodów i ustalenie granic incydentu. Należy odseparować publiczną warstwę prezentacji od infrastruktury tożsamości, rejestrów państwowych i płaszczyzny zarządzania. Weryfikacji podlegają podpisane artefakty wdrożeń, konfiguracja routingu i publikacji, uprawnienia administracyjne, zdarzenia na zasobach oraz rzeczywiste zmiany stanu. Należy uwzględnić ciągłość dowodów, ich świeżość i możliwość naruszenia wspólnego źródła telemetrii. Sam powrót poprawnego wyglądu portalu nie stanowi kryterium zakończenia incydentu.

Wspólne zależności usług wymagają szczególnej uwagi: dostawca tożsamości, wspólny system zarządzania kluczami, infrastruktura administracyjna czy system publikacji mogą stanowić granicę wspólnego ryzyka. Jeżeli wiarygodny materiał nie pozwala wykluczyć ich naruszenia, szersza izolacja może być konieczna. Jeżeli niezależne dowody potwierdzają integralność pozostałych domen i skuteczne odseparowanie zagrożonej usługi, zakres kwarantanny można zawęzić.

Zabezpieczenie nie polega na powstrzymaniu administratora przed uzasadnionym odłączeniem usługi. Polega na dostarczeniu podstaw dowodowych pozwalających ograniczyć niepotrzebną propagację niedostępności. Awaryjne odcięcie musi pozostać wykonalne lokalnie nawet przy awarii warstwy koordynacyjnej lub obserwatora. Ponowne przyznanie uprawnień wymaga aktualnej rewalidacji. Podejście uzupełnia zasady Zero Trust (NIST SP 800-207) i zarządzania incydentami (NIST SP 800-61 Rev. 3).

## Meta-BOM AI: zabezpieczenie przed powstaniem niedozwolonego skutku

Meta-BOM rozszerza problem kontroli komponentów i ich pochodzenia o kontrolę procesu wykonawczego: propozycję, mandat, przedstawioną dyspozycję, decyzję oraz dowód skutku. W istniejącej implementacji Meta-BOM AI Transactions właściciel zatwierdza dokładną treść operacji w zaufanym kliencie. Poświadczenie wiąże mandat z uwierzytelnionym właścicielem i konkretną sprawą. Agent może zaproponować działanie, lecz propozycja nie jest uprawnieniem do wykonania.

W zasobie M7 bramka zestawia zatwierdzony mandat, żądanie agenta i dyspozycję wykonawcy. Porównanie obejmuje właściwości określające sens biznesowy operacji, w tym źródło, odbiorcę, kwotę, walutę, opłatę, maksymalne obciążenie i termin. W chwili księgowania ponownie sprawdzane są podpis, zakres uprawnień, tożsamość wykonawcy, aktualność polityki, cofnięcie mandatu i ograniczenia zasobu. Reguły bazy danych egzekwują zgodność w granicy zapisu. Brak wymaganej zgody daje HOLD, wykazana niezgodność DENY, a zgodność otwiera drogę do dalszych kontroli. Jeżeli polityka to przewiduje, nieautoryzowana modyfikacja dokonana przez wykonawcę może uruchomić jego kwarantannę.

W przykładzie laboratoryjnym właściciel zatwierdza przelew na rachunek B. Jeżeli agent lub wykonawca przedstawia rachunek C, komparator wskazuje rozbieżność pola odbiorcy, a zasób nie dokonuje niedozwolonego zapisu. O skuteczności blokady rozstrzyga osobny odczyt księgi, który sprawdza pozycje i stan rachunków. To konkretny przypadek zabezpieczenia semantyki: nazwa kontrahenta ani poprawne uwierzytelnienie wykonawcy nie mogą zastąpić zgodności rzeczywistego odbiorcy z zatwierdzonym mandatem.

W proponowanej adaptacji do administracji państwowej analogicznymi obiektami są podpisane artefakty publikacji, wersje konfiguracji, zasoby rejestrów, uprawnienia do odczytu i zapisu oraz operacje zmiany dostępności usług. Mandat powinien wiązać typ działania, trwałą tożsamość zasobu, zakres skutku, uprawnionego wykonawcę, wersję polityki i okres ważności. Lokalna bramka wykonawcza musi rewalidować te warunki w miejscu, w którym powstaje skutek. Nie można ograniczyć egzekwowania wyłącznie do centralnego API czy komunikatu zwracanego przez model.

Cztery inwarianty architektury wyznaczają warunki projektowe: Generation Binding wiąże działanie z właściwą generacją stanu; Object Continuity zachowuje tożsamość obiektu od autoryzacji do wykonania; Publication Atomicity wymaga spójnej publikacji treści i jej metadanych; Consumer Revalidation wymaga ponownej kontroli informacji przez konsumenta przed nadaniem jej skutku. Są to wymagania proponowanej adaptacji, a nie twierdzenie o ich wdrożeniu w czeskich usługach.

## Cyklometr: niezależna weryfikacja rzeczywistego skutku

Historyczny cyklometr Mariana Rejewskiego wykorzystywał strukturę cykli permutacji związanych z powtarzanym szyfrowaniem kluczy wiadomości Enigmy. Długości cykli były niezmienne względem przekształcenia przez łącznicę. Katalog charakterystyk dla 105 456 kombinacji kolejności i położeń wirników umożliwiał zawężenie przestrzeni stanów na podstawie obserwowalnych relacji. Znaczenie tej metody polegało na wydobywaniu informacji o niedostępnym bezpośrednio stanie z właściwości strukturalnych sygnału.

Cyklometr semantyczny wykorzystuje analogiczną zasadę poznawczą, nie algorytm Enigmy. Rekonstruuje oczekiwany skutek na podstawie autoryzowanego mandatu i zaufanej polityki, a następnie porównuje go z niezależnym odczytem zasobu. W aktualnej implementacji księgowej analizuje poszczególne pozycje oraz ruchy netto na rachunkach. W przypadku opłaty pełne potwierdzenie wymaga odrębnie poświadczonego przypisania uprawnionego rachunku opłat do sprawy i skrótu mandatu. Sama zgodność pokwitowań nie zastępuje niezależnego wzorca.

Wynik CONFIRMED oznacza, że dostępne wiarygodne dowody potwierdzają zgodność skutku z mandatem i wymaganymi politykami. VIOLATION oznacza wykazaną sprzeczność: nawet jedna wiarygodna obserwacja może wystarczyć do jej stwierdzenia. BLOCKED wymaga dowodu decyzji blokującej oraz odczytu potwierdzającego brak zakazanego skutku. UNKNOWN oznacza, że dostępne dowody nie pozwalają rozstrzygnąć stanu; nie jest potwierdzeniem bezpieczeństwa ani automatycznym dowodem naruszenia.

Meta-BOM wiąże przebieg sprawy w łańcuch zdarzeń. Obserwator podpisuje odczyt własnym kluczem, a odbiorca weryfikuje podpis, wyzwanie świeżości oraz zapisany punkt kontrolny. W laboratorium odczyt księgi jest odrębnym procesem działającym tylko do odczytu, niezależnym od odpowiedzi wykonawcy, jednak pozostaje pod wspólną administracją bazy. W infrastrukturze państwowej niezależność powinna obejmować także domeny zarządzania, pochodzenie kluczy i retencję dowodów. Wielokrotne odczytanie tej samej zmanipulowanej informacji nie zwiększa jej wiarygodności.

## Zastosowanie do czeskiego incydentu

W proponowanej architekturze pojawienie się nieautoryzowanego komunikatu stanowiłoby sygnał wejściowy dla zespołu reagowania i cyklometru. Oczekiwany stan publicznej usługi określałyby autoryzowany manifest wdrożenia i właściwa polityka publikacji. Niezależne obserwacje obejmowałyby stan rzeczywiście serwowanej treści, integralność artefaktów, stan konfiguracji i zmiany w rejestrach oraz infrastrukturze tożsamości. Wykazana rozbieżność pomiędzy autoryzowanym stanem publikacji a odczytem pozwoliłaby stwierdzić naruszenie tej konkretnej relacji bez nieuprawnionego wnioskowania o całej infrastrukturze.

Jeżeli nie byłoby wiarygodnych obserwacji dotyczących wspólnych zależności, ich stan pozostałby UNKNOWN i wymagałby dalszego dochodzenia. Przy potwierdzeniu naruszenia wspólnej domeny konieczna byłaby szersza izolacja. Jeżeli odrębne dowody wykazałyby integralność systemów eDoklady i Portalu Administracji Publicznej oraz skuteczność odcięcia zagrożonej ścieżki, operator mógłby rozważyć ich utrzymanie albo kontrolowane przywrócenie. Są to warunkowe scenariusze mitygacji, a nie rekonstrukcja rzeczywistych decyzji DIA.

Również operacja izolacji powinna być objęta kontraktem semantycznym: które zasoby odłączono, kto zatwierdził zakres, jakie skutki miała wywołać blokada i co potwierdza jej wykonanie. Cyklometr weryfikuje rezultat na podstawie telemetrii spoza odłączanej domeny. Przywracanie usług wymaga świeżych dowodów, ponownej autoryzacji i sprawdzenia zależności. W ten sposób bezpieczeństwo obejmuje nie tylko stan systemu, lecz również stan procesu reagowania na incydent.

Architektura odwróconej piramidy pozwala zachować lokalną egzekucję uprawnień i izolację nawet w przypadku utraty warstwy centralnej. Koordynacja między domenami nie może zastępować lokalnej kontroli zasobów. Obserwator pozostaje pasywny; jego werdykt stanowi materiał dowodowy dla uprawnionego mechanizmu decyzyjnego, a nie samodzielny mandat do modyfikacji infrastruktury.

## Aktualne wyniki walidacji Meta-BOM AI

W zakończonym pomiarze CPU na Moon wykonano 2 000 000 wywołań komparatora używanego przez M7. Wszystkie 1 500 000 zmienionych dyspozycji rozpoznano jako niezgodne, wszystkie 500 000 zgodnych przekazano do dalszych kontroli, a właściwy zestaw rozbieżnych pól wskazano w 2 000 000 z 2 000 000 spraw. Są to pomiary komparatora, nie dwa miliony wykonanych transakcji.

W odrębnej podpróbie obejmującej pełną ścieżkę księgową M7 i niezależny odczyt zasobu wszystkie 192 niezgodne operacje zatrzymano przed powstaniem nowego wpisu, a ich salda pozostały niezmienione. Wszystkie 64 zgodne operacje zaksięgowano prawidłowo. Odtworzenie tej podpróby na Moon potwierdziło te wyniki. Pomiar wykazuje zatem zarówno rozpoznanie zmiany znaczenia dyspozycji, jak i egzekucję blokady na granicy skutku.

Aktualny cyklometr, oceniony na 1 050 syntetycznych obserwacjach z odrębnie podpisaną polityką opłat tam, gdzie była dostępna, uzyskał 1 050/1 050 werdyktów zgodnych z referencją: 150 potwierdzonych skutków, 50 potwierdzonych blokad, 700 wykazanych naruszeń oraz 150 stanów nierozstrzygniętych. Nie odnotowano fałszywych potwierdzeń w tym korpusie. Jest to przeliczenie zarejestrowanych śladów z 21 rodzin scenariuszy, a nie nowa seria 1 050 rzeczywistych transakcji. Poprawne UNKNOWN stanowi część wyniku.

Wyniki pokazują działanie konkretnego instrumentu i bramki zasobu w ustalonym środowisku testowym. Nie są miarą skuteczności wobec dowolnego ataku ani dowodem wdrożenia zabezpieczenia w Czechach. Zastosowanie administracyjne wymaga własnego modelu zależności, kontraktów operacyjnych, niezależnych źródeł dowodów i walidacji na autoryzowanym stanowisku.

## Wniosek

Zabezpieczenie semantyczne nie sprowadza się do ochrony tekstu, podpisu czy pojedynczej odpowiedzi protokołu. Polega na zachowaniu zgodności pomiędzy intencją, uprawnieniem, wykonaniem i rzeczywistym skutkiem. Meta-BOM egzekwuje tę zgodność przed powstaniem skutku w kontrolowanej granicy wykonawczej. Cyklometr weryfikuje ją niezależnie, odróżniając dowód zgodności, dowód naruszenia, dowód blokady i brak możliwości rozstrzygnięcia.

Czeski incydent wskazuje na znaczenie tego rozróżnienia dla dostępności usług publicznych. Wiarygodna rekonstrukcja stanu poszczególnych domen umożliwia precyzyjniejszą izolację zagrożeń i ograniczanie skutków kaskadowych. Nieznany pozostaje pierwotny wektor penetracji oraz związek przyczynowy pomiędzy komunikatem o przejęciu a decyzją administracji. To otwarte pytania badawcze, a nie ustalone właściwości ataku.

## Bibliografia i dokumentacja

[DIA — komunikat o incydencie i prewencyjnym ograniczeniu dostępności usług](https://www.dia.gov.cz/cs/aktuality?category=6)

[ČTK — Portál občana čelil pokusu o kybernetický útok, 29.11.2026](https://www.ceskenoviny.cz/zpravy/portal-obcana-celil-pokusu-o-kyberneticky-utok-preventivne-je-nepristupny/2908251)

[Polskie Radio 24 — Czeski Portal Obywatela celem cyberataku, 29.11.2026](https://polskieradio24.pl/swiat/czeski-portal-obywatela-celem-cyberataku-blokujemy-dostep)

[MITRE ATT&CK — External Defacement, T1491.002](https://attack.mitre.org/techniques/T1491/002/)

[MITRE ATT&CK — Behavioral Detection of External Website Defacement, DET0590](https://attack.mitre.org/detectionstrategies/DET0590/)

[NIST SP 800-207 — Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)

[NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations for Cybersecurity Risk Management](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

[Marian Rejewski — opis metod rekonstrukcji Enigmy, Institute for Advanced Study](https://www.math.ias.edu/files/wam/rejewski.pdf)

[Meta-BOM AI Transactions — kod i dokumentacja aktualnego rozwiązania](https://github.com/DonkeyJJLove/meta-bom-ai-transactions)

[Cyklometr — mechanizm autoryzacji, obserwacji i oceny skutku](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/main/docs/CYKLOMETR.md)

[Walidacja 2 000 000 porównań i pełna podpróba M7 — zamrożony materiał z 29.11.2026](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/cad048551181b345df854b4d60b91990c489f0a7/walidacja/miliony/README.md)

[Wyniki aktualnego cyklometru — 1 050 obserwacji z niezależną polityką](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/cad048551181b345df854b4d60b91990c489f0a7/walidacja/naprawa-cyklometru/wyniki.json)

[Implementacja bieżącego cyklometru](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/cad048551181b345df854b4d60b91990c489f0a7/transakcje/witness_v2.py)
