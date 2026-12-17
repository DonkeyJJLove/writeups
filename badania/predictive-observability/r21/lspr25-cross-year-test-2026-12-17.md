# R21 — LSPR25 i projekt testu międzyrocznego

**Data przeglądu: 17 grudnia 2026 r.**  
**Status: analiza źródeł i projekt; nie wykonano eksperymentu na plikach LSPR25.**

> **Aktualizacja R21-D1:** rozbieżność skrótu runnera wyjaśniono przez dokładną rekonstrukcję końców linii CRLF z tekstu LF. Skróty planu i danych oraz cztery wyniki decyzyjne zostały odtworzone offline. Nie odtworzono niezależnie surowego eksportu Collectora i D1 nie jest dowodem przewagi. Zobacz [rozwiązanie erratum](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/main/docs/R21-D1-ERRATUM.md).

## Nowe ustalenie

Rekord LSPR24 wskazuje LSPR25 jako trzecią odsłonę serii Locked Shields Partners Run. LSPR25 to właściwszy następny kandydat do sprawdzenia odporności na zmianę warunków między latami niż kolejny losowy podział rekordów z LSPR24. Publiczny rekord Zenodo opisuje ponad 30 mln przepływów, etykiety benign/malicious, ponad 80 cech CICFlowMeter oraz etykietowanie oparte na metadanych ról ćwiczenia i identyfikatorach infrastruktury Red Team. Ten sam rekord informuje jednak, że pliki są ograniczone, mimo publicznej widoczności metadanych. W tym przeglądzie nie uzyskano dostępu do plików i nie pobrano ani nie przetworzono danych.

Towarzysząca publikacja opisuje kontrolowane porównanie ośmiu strategii budowy sekwencji na LSPR23, LSPR24 i LSPR25, obejmujące 485 konfiguracji modeli. Jej streszczenie podaje silną ujemną korelację między wynikiem AP w tym samym roku i degradacją w następnym roku (r = -0,87), a także wskazuje, że wybór sposobu grupowania przepływów istotnie zmienia wyniki. To nie jest dowód na przewagę cyklometru ani na skuteczność R21. Jest to za to ważny czynnik zakłócający: jeżeli sposób budowy sekwencji nie będzie zamrożony i jednakowy dla ramion porównania, zysk przypisywany metawarstwie może wynikać z innego grupowania wejścia.

## Ocena przydatności dla R21

LSPR25 może być późniejszym zewnętrznym testem przeniesienia międzyrocznego, ale w obecnym stanie nie jest materiałem do powtarzalnej próby w tym środowisku: pliki są ograniczone, a opis i wcześniejsze wyniki publikacji są już publiczne. Ponadto trzy kolejne lata ćwiczeń to najwyżej trzy niezależne kohorty roczne; miliony przepływów nie mogą być potraktowane jako miliony niezależnych jednostek statystycznych. Jednostki niższego poziomu wolno liczyć dopiero po odtworzeniu granic sesji/scenariuszy, grupowaniu powiązanych hostów i kampanii oraz kontroli przecieków między podziałami.

Metryka częstości klasy pozytywnej wymaga wyjaśnienia przed porównaniem: opis rekordu podaje około 2,2%, natomiast streszczenie publikacji podaje 0,44% dla trudnego przypadku ewaluacyjnego LSPR25. To może wynikać z innego splitu lub mianownika, ale nie rozstrzygam tego bez dostępu do metod i plików. Protokół R21 musi zapisać dokładny zakres danych i mianownik każdej metryki.

## Następny eksperyment — tylko rozwojowy, dopóki dostęp do LSPR25 nie zostanie uzyskany

1. Na otwartych częściach LSPR23/LSPR24 zamrozić adapter, jednostkę obserwacji, reguły grupowania i harmonizację cech. Nie stroić parametrów na LSPR25.
2. Porównać na identycznych wejściach i przy tym samym całkowitym budżecie: pełne przetwarzanie, prosty stały wybór obserwacji oraz wariant R21. Warianty muszą używać tego samego modelu decyzyjnego; osobno rejestrować trafność, przeoczenia, fałszywe alarmy, czas, pamięć, liczbę przetworzonych rekordów i koszt pozyskania obserwacji.
3. Podzielić dane po roku/ćwiczeniu i grupach zdarzeń, nie losowo po przepływach. LSPR23→LSPR24 może służyć wyłącznie do developmentu i diagnostyki przeniesienia. LSPR25 pozostaje niedostępne i nie może być przedstawiane jako zaliczony holdout.
4. Przed dostępem do LSPR25 prerejestrować hipotezę, kod, miary, budżety, reguły wykluczeń oraz analizę sparowaną. Ponieważ istnieją już publiczne wyniki LSPR25, nawet późniejszy test na tym zbiorze będzie replikacją/transferem, a nie w pełni ślepą próbą. Silne końcowe potwierdzenie wymaga nowej, nieujawnionej serii ćwiczeń lub niezależnie przygotowanego holdoutu.
5. Oddzielić pytanie o detekcję przepływów od tezy R21 o semantycznej, wieloźródłowej obserwowalności i przewidywalnym pomijaniu obserwacji. LSPR25 opisano jako zbiór przepływów; sam nie wystarczy do potwierdzenia całej tezy o korelacji sieci, hostów, zdarzeń i decyzji operacyjnych.

## Decyzja

LSPR25 dodajemy do listy „warunkowy kandydat na test przeniesienia”, z blokadą dostępu i brakiem danych w tym środowisku. LSPR23/LSPR24 można wykorzystać do rozwoju adapterów i sprawdzenia procedury grupowania, ale nie raportować tego jako przełomu ani końcowego dowodu R21. Przed przypisaniem jakiegokolwiek zysku cyklometrowi trzeba kontrolować strategię konstrukcji sekwencji — wyniki opublikowanego porównania pokazują, że to samo w sobie może mocno zmieniać rezultat.

## Źródła

- Dijk et al., **Locked Shields Partners Run 25 (LSPR25)**, rekord Zenodo 10.5281/zenodo.17093949: https://zenodo.org/records/17093949
- Dijk et al., **Locked Shields Partners Run 24 (LSPR24)**, rekord Zenodo 10.5281/zenodo.14900873: https://zenodo.org/records/14900873
- Dijk et al., **Sequence Construction as a Primary Design Factor in Flow-Based Intrusion Detection: A Cross-Year Evaluation on the Locked Shields Datasets**, SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6597680
- Dijk et al., **LSPR23: A novel IDS dataset from the largest live-fire cybersecurity exercise**, Journal of Information Security and Applications 85 (2024): https://doi.org/10.1016/j.jisa.2024.103847


## Wdrożenie metodologiczne

Na podstawie tej obserwacji przygotowano projekt zmiany protokołu R21 do v0.3 przed otwarciem holdoutu. Wymaga on jednego, haszowanego schematu wejściowego i konstrukcji sekwencji wspólnego dla czterech ramion, jawnych reguł granic, kolejności czasowej i klastrowania zależności oraz dowodu rozłączności splitów. Walidator odrzuca brak tych pinów i różny hash grupowania w którymkolwiek ramieniu. Dokument jest oznaczony jako projekt zmiany; R21 v0.2 i wcześniejsze wyniki pozostają bez zmian. [Proponowany aneks R21 v0.3](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/main/docs/R21-GROUPING-AMENDMENT-v0.3.md) · [walidator](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/main/scripts/r21_manifest_validator.py).
