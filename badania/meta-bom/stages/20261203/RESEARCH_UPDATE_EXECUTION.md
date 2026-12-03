# RESEARCH_UPDATE_EXECUTION

Wznów jednorazową konsolidację Meta-BOM dla stanu źródeł do 3 grudnia 2026 r., 10:36 UTC. Zacznij od MANIFEST.json, REPRODUCTION_RUNS.json, AUDIT.json i aktualnych pokwitowań transferu. Zachowaj starsze wersje, nieudane uruchomienia i werdykty częściowe. Ustal bieżące HEAD/TREE trzech repozytoriów i przeczytaj właściwe instrukcje. Istniejące wydanie meta-bom-20261203-v1 jest wersją odniesienia. Nową wersję twórz tylko po stwierdzeniu rzeczywistej zmiany bajtów lub zakresu.

## RESEARCH_ARCHIVE_TRANSFER_AND_PUBLICATION

Źródła i materiały objęte transferem zawierają poniższe rejestry. Każdy identyfikator eksperymentu ma własny manifest. Konkretny plik źródłowy, rozmiar, skrót i odbiorca występują w tych rejestrach. Prywatną mapę identyfikatorów źródłowych ma operator.

| Grupa | Pakiet docelowy | Uprawnienie i odbiór |
|---|---|---|
| ARTEX | META_BOM_RESEARCH_20261203_ARTEX.zip | Zapis wydania writeups. Pobierz 13379 B i porównaj SHA-256 `97da894d238e7e1344f22f6c5791346ce5935acb0a8b1d7533df42f07fd41a66`. |
| CYKLOMETR | META_BOM_RESEARCH_20261203_CYKLOMETR.zip | Zapis wydania writeups. Pobierz 219661 B i porównaj SHA-256 `00a3518717fd5d68a03cfc6c7c9061c15470a917c814fde057c7bfc00c0f8a27`. |
| FINANSE | META_BOM_RESEARCH_20261203_FINANSE.zip | Zapis wydania writeups. Pobierz 29961 B i porównaj SHA-256 `eed51ed73dd9432f07f8e0dd7c70e80d245af9c267ddff97aeb9c48e24436aa7`. |
| ILUSTRACJA | META_BOM_RESEARCH_20261203_ILUSTRACJA.zip | Zapis wydania writeups. Pobierz 1880026 B i porównaj SHA-256 `501aedb8188fcf1b87d9a1f0184263189f34e21e0ea4f292ac27aea3ad957557`. |
| KATALOG | META_BOM_RESEARCH_20261203_KATALOG.zip | Zapis wydania writeups. Pobierz 11743 B i porównaj SHA-256 `2234cdaff8e6401a78480df756db02ac0b6d4357563341b426b08bf11df9863c`. |
| LUSTRA | META_BOM_RESEARCH_20261203_LUSTRA.zip | Zapis wydania writeups. Pobierz 123349828 B i porównaj SHA-256 `bcdf9f1890341d40d2261c85223574c36982760e0d6f1f2657f660cc2aba6a9b`. |
| MODEL-LUSTER | META_BOM_RESEARCH_20261203_MODEL-LUSTER.zip | Zapis wydania writeups. Pobierz 13258 B i porównaj SHA-256 `3079403ba906e479ee5a83e161c3ec676529384e4f053338372dd57ff52f8933`. |
| PROTOKOLY | META_BOM_RESEARCH_20261203_PROTOKOLY.zip | Zapis wydania writeups. Pobierz 48002 B i porównaj SHA-256 `78a8a279f1b6b9211d0edabd1359d72c5be7ee8285cb5f6b0700c4178a24fd27`. |
| REPLAY | META_BOM_RESEARCH_20261203_REPLAY.zip | Zapis wydania writeups. Pobierz 14974 B i porównaj SHA-256 `a1b42ca884813aa88a35b296fb060dd1b71504d3dcbe7340bc31feb30f8fe0af`. |
| ROBOT | META_BOM_RESEARCH_20261203_ROBOT.zip | Zapis wydania writeups. Pobierz 5555646 B i porównaj SHA-256 `42bebfe6c8e8214c9b7a47e72efcff095ad5b92cfe9992be1ec5690e08e4138e`. |
| SEMANTYKA | META_BOM_RESEARCH_20261203_SEMANTYKA.zip | Zapis wydania writeups. Pobierz 8053448 B i porównaj SHA-256 `9b249a885abab710f08a30d59ae1cdfed020a41712fca5d68bfa410d51d5ac05`. |
| TRANSAKCJE | META_BOM_RESEARCH_20261203_TRANSAKCJE.zip | Zapis wydania writeups. Pobierz 408578106 B i porównaj SHA-256 `28733ae7a1c16d743368de765ee14e56f623389ee92ed56c97a7364b02778198`. |

**Odzyskanie.** Sprawdź każdy wpis w MANIFEST.json, spis wątków oraz spis składników źródłowych w masterze. W znanych źródłach sprawdź oryginały I–XXIV, dodatkowy ZIP XXI, poprzednie wersje tabel, oba zestawy 2M, historyczny milion, kampanię 200M, ślady GPU, SO-101 i kampanie ARTEX. Przejrzyj brakujące generatory III, XIII i XVI oraz źródła pośrednich wersji orbit według MISSING_ARTIFACTS.json. Przywracaj wyłącznie odnalezione oryginalne bajty. Zmianę pochodzenia odnotuj osobno.

**Transfer.** Wejścia publiczne pochodzą z archiwów sesji i z trwałych repozytoriów ujętych w MANIFEST.json. Odbiorcą publicznych ZIP jest wydanie [writeups](https://github.com/DonkeyJJLove/writeups/releases). Do dystrybucji potrzeba prawa zapisu repozytorium i zarządzania jego wydaniami. Zmierz SHA-256 przed wysłaniem. Po rzeczywistym zapisie pobierz całość przez HTTPS, zmierz rozmiar i SHA-256 oraz zapisz czas UTC, źródło, cel, identyfikator zasobu i status. Chronione źródła przenieś wyłącznie do prywatnego katalogu operatora MOON po sprawdzeniu uprawnienia do zapisu. Sprawdź kopię na drugim końcu. Nie usuwaj źródeł.

**Integralność i reprodukcja.** Każdy samodzielny ZIP ma zawierać dziewięć plików wymaganych przez sekcję 23 i dane, do których prowadzi manifest. Otwórz wszystkie ZIP, wykonaj test CRC, próbne rozpakowanie i porównanie SHA-256 każdego wypakowanego pliku. Z pustego katalogu uruchom podane programy we wskazanej wersji. Oddziel powtórzenie pomiaru, ponowne zliczenie danych i sprawdzenie pliku. Utrwal również błędy.

**Publikacja.** Zachowaj oryginalne warunki licencyjne. Dane poufne i tarcza kontrolna źródeł transportu pozostają prywatne. Umieść materiały zatwierdzone do udostępnienia pod tagiem przypiętym do commitu. Wersjonowane pliki przekraczające możliwości Git publikuj w Releases, a duże zbiory u dotychczasowego właściciela wskazuj przez niezmienny ref lub identyfikator i rozmiar z SHA-256. Git ostrzega powyżej 50 MiB, blokuje pliki większe niż 100 MiB. Jedno wydanie mieści do 1000 zasobów, każdy poniżej 2 GiB. [Limity plików](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) · [Limity wydań](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).

**Trzy repozytoria.** W writeups utrzymuj badania/meta-bom/stages/20261203, indeks badania/ oraz powiązany writeup. W meta-bom-ai i meta-bom-ai-transactions kieruj do odpowiednich doświadczeń, kodu, kontrprzykładów i pełnych wyników. Odczytaj zapis po commicie. Zachowaj politykę doboru głównego research_index.json.

**Railway.** W meta-bom-ai-transactions źródłem jest portal/static. Odbiorcą jest istniejąca VM preview-dcfc7772539816cf.up.railway.app. Wymaga ona potwierdzenia aktualnej konfiguracji wdrożeniowej właściciela. Ustal aktywne wydanie oraz porównaj podmieniane pliki z bazą. W osobnym wydaniu dodaj sekcję archiwum, zachowując istniejącą bazę i możliwość przywrócenia poprzedniej wersji. Po przełączeniu sprawdź health, treść, SHA-256 plików serwowanych przez HTTPS, wybór doświadczenia, odsyłacz do źródeł i działające pobranie ZIP. Przy braku potwierdzonego bindingu zapisz stan BLOCKED i zakres gotowego kandydata.

**Rozliczenie.** Prowadź CLAIM_ID → EXPERIMENT_ID → RUN_ID → EVIDENCE_ID → ARTIFACT_ID → SHA256. Porównaj liczbę zidentyfikowanych grup, zbiorów, stanowisk i faktycznie dostępnych źródeł. Zweryfikuj każdą pozycję MISSING_ARTIFACTS.json wraz z przypisaną jej przyczyną. Zakończenie operacji zapisz po uzyskaniu pokwitowania właściwego odbiorcy.

## Pokwitowania wykonania v1

Przy kolejnej konsolidacji odczytaj [pokwitowania wydania](../../receipts/20261203-v1/), [odczyty publicznej VM](../../receipts/20261203-v1/RAILWAY_PUBLIC.json) i [źródła dwóch zatrzymanych kampanii oraz pomiaru godzinowego](../../receipts/20261203-v1/CANONICAL_MOON_FILES.json). Dla roboczych zbiorów MOON skorzystaj z prywatnego manifestu właściciela, który przypisuje ścieżkę źródłową, rozmiar i SHA-256 do woluminu albo kanonicznego wystąpienia. W razie wznowienia użyj pokwitowań tylko dla zgodnego skrótu. Po publikacji ponownie sprawdź wszystkie pliki docelowe.
