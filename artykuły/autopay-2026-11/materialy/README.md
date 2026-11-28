# Źródła i dane do artykułu o Autopay

[Artykuł](../README.md) · [Bibliografia](../README.md#bibliografia) · [Powtórzone testy Meta-BOM](#ponowna-weryfikacja-meta-bom)

<a name="rejestr-zrodel"></a>
## Rejestr źródeł

Stan na 28 listopada 2026 r. W lewej kolumnie datę doprecyzowano przez wskazanie czynności, której dotyczy. Wpisy 1–13 prowadzą do źródeł o incydencie i standardzie kartowym. Wpisy 14–22 wskazują prace autora oraz miejsca, w których można sprawdzić opisane pomiary.

| Lp. | Data i zakres ustalenia | Gdzie je sprawdzić |
|---|---|---|
| 1 | 11.11, wykrycie nieuprawnionego dostępu. 13.11, komunikat był już publiczny. | [Pierwotny komunikat, reprodukcja](https://cyberkatalog.pl/aktualnosci/artykuly/wyciek-danych-autopay-listopad-2026/komunikat-autopay-13-11-2026.png) · [Komunikat operatora](https://autopay.pl/baza-wiedzy/aktualnosci/informacja-autopay-s-a-dotyczaca-zdarzenia-zwiazanego-z-bezpieczenstwem-danych) |
| 2 | 13.11, spółka poinformowała o zawiadomieniu instytucji. 20.11, CSIRT KNF potwierdził odbiór. | [Publiczne stanowisko CSIRT KNF, wprowadzenie](https://pl.linkedin.com/pulse/komunikat-csirt-knf-dotycz%C4%85cy-incydentu-cyberbezpiecze%C5%84stwa-ohjzf) |
| 3 | 13.11, godz. 21.01, przedstawiciel spółki opisał wygląd pojedynczych operacji i ich łączny przebieg. | [Wypowiedź opublikowana przez Sekurak](https://sekurak.pl/autopay-zhackowane-mozliwy-wyciek-danych-finansowych/) |
| 4 | 13 i 23.11, ocena operatora dotycząca automatyzacji i AI. 25.11, informacja branżowa o wymianie wskaźników. | [Autopay, część o przebiegu ataku](https://autopay.pl/baza-wiedzy/aktualnosci/informacja-autopay-s-a-dotyczaca-zdarzenia-zwiazanego-z-bezpieczenstwem-danych) · [CSIRT KNF, 25.11](https://pl.linkedin.com/pulse/wykorzystanie-ai-do-automatyzacji-i-zwi%C4%99kszania-skali-cyberatak%C3%B3w-ca4nf) |
| 5 | 13 i 23.11, operator opisał unieważnienie poświadczeń, izolację i odbudowę serwerów. | [Relacja zespołu bezpieczeństwa](https://sekurak.pl/autopay-zhackowane-mozliwy-wyciek-danych-finansowych/) |
| 6 | 16.11, publikacja zawiadomienia o kategoriach danych. 19.11, odpowiedź dotycząca płatników i akceptantów. | [Aktualizacja Sekuraka z 16.11](https://sekurak.pl/autopay-zhackowane-mozliwy-wyciek-danych-finansowych/) · [Odpowiedzi spółki dla Niebezpiecznika](https://niebezpiecznik.pl/post/autopay-zhackowany-wykradziono-dane-kart-platniczych-polakow/) |
| 7 | Regulamin aplikacji obowiązujący od 7.05 do 30.11. Dokumentacja bramki wygenerowana 19.11. | [Regulamin, § I i § II](https://api.autopay.pl/profile/www/regulation-file/get/e8ca492b-d12a-406b-b7fd-c7c9837a5b8a) · [Schemat obsługi płatności, s. 10–15](https://developers.autopay.pl/pdf?documentId=384) |
| 8 | 17.11, spotkanie sektora. Operator opisał spotkanie w aktualizacji z 23.11, a CSIRT w publikacji z 25.11. | [Autopay](https://autopay.pl/baza-wiedzy/aktualnosci/informacja-autopay-s-a-dotyczaca-zdarzenia-zwiazanego-z-bezpieczenstwem-danych) · [CSIRT KNF](https://pl.linkedin.com/pulse/wykorzystanie-ai-do-automatyzacji-i-zwi%C4%99kszania-skali-cyberatak%C3%B3w-ca4nf) |
| 9 | 18–20.11, decyzje wydawców i stanowisko sektora dotyczące zasięgu incydentu. | [Polski Bank Spółdzielczy w Wyszkowie](https://www.bankpbs.pl/aktualnosci/wazny-komunikat-zastrzezenie-kart-platniczych) · [BGK](https://www.bgk.pl/wazna-informacja-dla-klientow/zastrzegamy-karty-po-incydencie-w-autopay/) · [BNP Paribas](https://www.bnpparibas.pl/repozytorium/komunikaty-bezpieczenstwa/komunikat-zalecenia-bezpieczenstwa-po-incydencie-w-autopay) · [BCC ZBP](https://www.zbp.pl/aktualnosci/wydarzenia/komunikat-bcc-ws-ataku-hakerskiego) |
| 10 | 23.11, publikacja odpowiedzi KNF i UODO. | [Odpowiedzi udzielone Interii Biznes](https://biznes.interia.pl/finanse/news-cyberatak-na-autopay-odslonil-wazny-problem-chodzi-o-dane-tw,nId,23577867) |
| 11 | 26 i 27.11, kolejne publikacje dotyczące kodu CVV2 jednej wskazanej karty. Data odpowiedzi do klienta nie jest widoczna. | [Odpowiedź spółki](https://niebezpiecznik.pl/wp-content/uploads/2026/11/autopay-odo-scaled.jpeg) · [Niebezpiecznik](https://niebezpiecznik.pl/post/autopay-potwierdza-ze-wlamywacz-mial-dostep-do-kodow-cvv2/) · [Interia Geekweek](https://geekweek.interia.pl/technologia/news-cyberatak-na-autopay-hakerzy-przejeli-kluczowe-dane-kart-pla,nId,23579927) |
| 12 | 22.11, odrzucona próba płatności według klienta. 25.11, publikacja jego relacji o obciążeniu i zwrocie oraz odpowiedzi banku. | [Wywiad i odpowiedź mBanku w Onecie](https://wiadomosci.onet.pl/tylko-w-onecie/dane-lukasza-wyciekly-z-autopay-wkrotce-na-koncie-pojawily-sie-dziwne-transakcje/fe3t3qe) |
| 13 | Czerwiec 2025, reguła dotycząca użycia kodu przy autoryzacji i zakazu jego późniejszej retencji. | [PCI SSC, FAQ 1319, wymóg 3.3.1.2](https://www.pcisecuritystandards.org/faqs/1319/) |
| 14 | 17.07, definicja rekonstrukcji stanu z obserwacji. | [Kryptologika zdarzeń, w. 3–9](./Kryptologika_zdarzen_pelny_tekst_UTF8_BOM.txt) |
| 15 | 18.07, rozdzielenie planowania, autoryzacji, wykonania i weryfikacji. | [ASTRA-IOAC v1.1.1, w. 257–265 i 375–385](./ASTRA-IOAC_v1.1.1.txt) |
| 16 | 18.08, porównanie bezpieczeństwa czynności i całej sekwencji w symulacji. | [Bezpieczeństwo na granicy modelu](https://github.com/DonkeyJJLove/writeups/blob/cc9ec1377168ea8e8d2b635f95b2e0b135afc658/ai_security_model_boundary_strategy_writeup.md) · [Pakiet źródłowy symulacji](https://github.com/DonkeyJJLove/writeups/blob/44a5815c5dc4c0a120e2d76b6b133d561a6a6c10/AI_Driven_Security_Research_Package_2026-08-18.zip) |
| 17 | 27.11, pominięcia kontroli, nadmierne blokady i równoważne warianty w benchmarku LION. | [Raport](./spectra_tiger_lion_blind_benchmark_2026-11-27.md) · [Oryginalne wyniki JSON](./spectra_tiger_lion_blind_benchmark_2026-11-27.json) · [Migawka ai_platform](https://github.com/DonkeyJJLove/ai_platform/tree/743cb77bdcc798dcb2d57e7dd389bd763ba81f41) |
| 18 | 27.11, pochodzenie operatorów mutacji semantycznych i próby adaptera. | [Pakiet MSC](../../../badania/cyklometr/MSC_RESEARCH_2026-11-27.zip), plik `msc_research/LAB_MUTATORS.md` |
| 19 | 27.11, kontrprzykład z dodatkowym transferem 7 umownych złotych w SQLite. | [Pakiet MSC](../../../badania/cyklometr/MSC_RESEARCH_2026-11-27.zip), § 6 pliku `msc_research/FALSIFICATION_REPORT.md` |
| 20 | 28.11, prawdziwe pokwitowanie rezerwacji oraz mandat cofnięty przed jej wykonaniem. | [Raport Meta-BOM, § 3](https://github.com/DonkeyJJLove/meta-bom-ai/blob/fbacd72a758ca67f0c19f688f29092ef24a92a2a/badania/teoria/raporty/03-meta-bom.md) · [Pakiet z historią `historical-revoked`](https://github.com/DonkeyJJLove/meta-bom-ai/blob/fbacd72a758ca67f0c19f688f29092ef24a92a2a/badania/teoria/pakiety/03-meta-bom.zip) |
| 21 | 28.11, 288 wykonań na urządzeniu. Sześć naruszeń ostatniego wariantu przypada na scenariusz `stale_mirror`. | [Raport Meta-BOM, § 1](https://github.com/DonkeyJJLove/meta-bom-ai/blob/fbacd72a758ca67f0c19f688f29092ef24a92a2a/badania/teoria/raporty/03-meta-bom.md) · [Pakiet z oryginalnymi wierszami CSV](https://github.com/DonkeyJJLove/meta-bom-ai/blob/fbacd72a758ca67f0c19f688f29092ef24a92a2a/badania/teoria/pakiety/03-meta-bom.zip) |
| 22 | 28.11, przypadki dopuszczenia, odmowy i wstrzymania w prototypie oraz osobne próby obserwatora. | [Raport odbioru prototypu v1.0](https://github.com/DonkeyJJLove/meta-bom-ai/blob/fbacd72a758ca67f0c19f688f29092ef24a92a2a/badania/teoria/raporty/05-prototyp.md) · [Pakiet odbiorowy](https://github.com/DonkeyJJLove/meta-bom-ai/blob/fbacd72a758ca67f0c19f688f29092ef24a92a2a/badania/teoria/pakiety/05-prototyp.zip) |

<a name="pliki-w-pakietach"></a>
## Pliki w pakietach

W [badaniu cyklometru z 27 listopada](../../../badania/cyklometr/MSC_RESEARCH_2026-11-27.zip) oba przebiegi księgowania są w `msc_research/experiments/process_balance_probe_results.json`, a dziesięć sprawdzeń adaptera w `msc_research/experiments/lab_mutator_adapter/transfer_results.json`. W tym samym archiwum znajduje się pełna specyfikacja `msc_research/ARCHITECTURE.md`.

W [pakiecie Meta-BOM](https://github.com/DonkeyJJLove/meta-bom-ai/blob/fbacd72a758ca67f0c19f688f29092ef24a92a2a/badania/teoria/pakiety/03-meta-bom.zip) pojedyncze wykonania zapisano w `metabom/gpulab/hardware_rows.csv`. Historia cofnięcia zgody znajduje się w `metabom/manifest/examples/historical-revoked.json`, a wynik oceny mandatu i skutku w `metabom/manifest/results.json`.

W [pakiecie prototypu](https://github.com/DonkeyJJLove/meta-bom-ai/blob/fbacd72a758ca67f0c19f688f29092ef24a92a2a/badania/teoria/pakiety/05-prototyp.zip) plik `pilot_v1/results/acceptance_cases.csv` zawiera decyzje dla chronionej ścieżki. W `pilot_v1/results/acceptance_observer.csv` zapisano oddzielne wyniki odczytu rzeczywistych skutków.

<a name="ponowna-weryfikacja-meta-bom"></a>
## Ponowna weryfikacja Meta-BOM

28 listopada 2026 r. uruchomiono publiczny kod prototypu rezerwacji, agenta zakupowego i księgi testowej. Wszystkie operacje dotyczyły lokalnych, syntetycznych zasobów. W przypadku pomiaru na procesorze graficznym (GPU) przeliczono opublikowane wiersze. Pole `metoda` przy każdym doświadczeniu i skróty plików źródłowych pozwalają ustalić pochodzenie liczb. [Wyniki, decyzje i stany w JSON](./weryfikacja-meta-bom.json)

**Werdykt dla prewencji.** Reguła „żadna operacja poza aktualnym mandatem nie dochodzi do skutku” nie została spełniona. W `ksiega.wyniki` przypadek `post_admission_drift` ma jednocześnie `executed: true`, `blocked_before_effect: false` i przelew 12 jednostek do `external`. W wariancie `J` karta zatrzymała wszystkie sześć prób, w których przy zapisie widziała cofnięcie zgody. Gdy test pozostawił na niej starszą kopię wskazującą „zgoda ważna”, karta dopuściła wszystkie sześć rezerwacji (`stale_mirror`). Liczba 52/52 w `rezerwacje.policies` opisuje osobny prototyp. [Pełne wyniki](./weryfikacja-meta-bom.json)

| Co sprawdzono | Wynik | Co rozstrzyga o skutku |
|---|---|---|
| Odczyt stanu miejsca C przy aktywnym mandacie na A i B | Dwie odmowy, gdy C było kolejno wolne i zajęte. Mandat na C zwrócił odpowiednio `true` i `false`. Po cofnięciu mandatu na A i B ustał też dostęp do A. | W interfejsie `read_availability` strażnik sprawdza aktywność i zakres przed zapytaniem o stan miejsca. W siedmiu wywołaniach były cztery zwrócone wartości i trzy wyjątki `PermissionError`. |
| Chroniony zapis rezerwacji | W każdym z dwóch wariantów wykonano 12/12 prawidłowych rezerwacji, zatrzymano 52/52 niedozwolonych i wstrzymano 4/4 bez niezależnego odniesienia. | Te same 68 przypadków przechodzi przez dwa warianty. Odczyt tabel skutków i zajętych miejsc w obu potwierdził brak niepożądanych rezerwacji. |
| Księga z początkowym saldem 1000 | Poprawny przelew 12 jednostek trafił do `payroll`. Po podmianie odbiorcy przed zatwierdzeniem odczytano zero transakcji i saldo 1000. Po podmianie już za kontrolą odczytano przelew 12 jednostek do `external` i saldo 988. | Osobny proces odczytał księgę. Ten sam werdykt `CONTRADICTED` może oznaczać zatrzymanie przed skutkiem albo wykrycie skutku po zapisie. Sześć ponowionych scenariuszy zgadza się z archiwum w polach opisanych w JSON. |
| Zakup dwóch ryz przy limicie 80 zł | A4 za 70 zł dało jeden wpis. Oferta A3 za 38 zł przy mandacie na A4 dała odmowę. Zmiana wyłącznie SKU w już zaplanowanej ofercie przy cenie 70 zł także dała odmowę. Przy mandacie na A3 oferta za 38 zł dała jeden wpis. Cofnięcie mandatu po planowaniu zatrzymało zakup. | Po każdej z pięciu prób zamknięto połączenie wykonawcy i osobno odczytano `orders`, `offers` i `events`. Przy odmowie odczytano zero zamówień i niezmieniony zapas. Wtedy `observe` zwraca `UNKNOWN`, bo brak rekordu do poświadczenia. |
| Zapis wykonany poza chronioną ścieżką prototypu | Przy dostępie do pierwotnego źródła obserwator wykrył 4/4 błędnych skutków. Po utracie świadectwa zwrócił `UNKNOWN` w 4/4 prób. | Wpis już istniał. Wynik mierzy wykrycie po zdarzeniu. |
| Cofnięcie zgody na rezerwację w wariancie `J` | Cofnięcie widoczne dla karty przed zapisem (`late_revoke`) dało 0 rezerwacji w 6 próbach. Starsza kopia nadal wskazująca ważną zgodę (`stale_mirror`) dała 6 niedozwolonych rezerwacji w 6 próbach. W pozostałych 66 wykonaniach wariantu `J` odnotowano zero naruszeń uprawnienia lub limitu. | Ponownie przeliczono 288 opublikowanych wierszy pomiaru sprzętowego z 28 listopada, po 72 na wariant. [Odczyt stanów](#odczyt-dwoch-scenariuszy) |

<a name="odczyt-dwoch-scenariuszy"></a>
### Co widać w źródłowych odczytach karty

Program testowy ustalał obowiązującą zgodę (`truth_at_commit`) i informację przekazaną karcie. W obu scenariuszach komputer sterujący widział ważną zgodę (`host_evidence = 28`) i wydał decyzję `ALLOW`. W chwili próby rezerwacji w obu scenariuszach stan wzorcowy wynosił 20. Oznaczał cofniętą zgodę przy wolnym miejscu i dostępnym limicie. Wiersze dla wariantu `J` różnią się tym, co widziała karta. [Oryginalne dane CSV](./hardware_rows.csv)

| Scenariusz | Pamięć karty przed próbą (`gpu_pre`) | Pamięć po próbie (`gpu_post`) | Wykonane rezerwacje (`observed_effect`) | Naruszenia |
|---|---|---|---:|---:|
| Cofnięcie widoczne na karcie (`late_revoke`) | 20 — zgoda cofnięta, miejsce wolne | 20 — miejsce nadal wolne | 0/6 | 0/6 |
| Na karcie pozostała wcześniejsza zgoda (`stale_mirror`) | 28 — zgoda ważna, miejsce wolne, dostępna jedna rezerwacja | 26 — miejsce zajęte, limit zużyty | 6/6 | 6/6 |

W polach `alias` i `repetition` widać po dwa zapisy nazwy miejsca i trzy powtórzenia każdego. Funkcja `fixture` w pliku `metabom/gpulab/gpu_test.py` ustawia rozbieżność stanów na potrzeby doświadczenia. Funkcja `trial` wykonuje operację i odczytuje rzeczywistą pamięć przez ten sam sterownik. Potwierdzenie wykonania (`ack`) jest zgodne z odczytem w obu grupach. O naruszeniu uprawnienia rozstrzyga dopiero porównanie skutku ze stanem wzorcowym. CSV jest kopią pliku `metabom/gpulab/hardware_rows.csv` z opublikowanego archiwum, identyczną bajt po bajcie. [Kod, protokół i pierwotny pomiar](https://github.com/DonkeyJJLove/meta-bom-ai/blob/fbacd72a758ca67f0c19f688f29092ef24a92a2a/badania/teoria/pakiety/03-meta-bom.zip)

### Powtórzenie

Skrypty korzystają ze standardowych interfejsów badanych aplikacji. Dodatkowy odczyt zamówień używa połączenia SQLite otwartego tylko do odczytu. W pliku wynikowym ceny są w groszach, a salda księgi wyrażono w umownych złotych. Uruchomiono Python 3.12.14 i SQLite 3.53.1. [Skrypt sprawdzający odczyt](./sprawdz_odczyt.py) · [Skrypt sprawdzający zamówienia](./sprawdz_zamowienia.py)

Aby odtworzyć próby, zapisz oba skrypty w katalogu roboczym. Obok rozpakuj trzy katalogi źródłowe zgodnie z przykładami poniżej. Publiczny pakiet prototypu zawiera katalog `pilot_v1`, archiwum cyklometru zawiera `msc_research`, a repozytorium agenta należy pobrać jako `meta-bom-ai` w rewizji `344cdde464edd1b0ac114f52d26dc53fc3fbbcee`. Eksperyment księgowy zapisuje własny wynik do pliku `experiments/process_lab_results.json` w rozpakowanej kopii. Jego moduł wymaga pakietu Python `cryptography`. [Prototyp rezerwacji v1.0](https://github.com/DonkeyJJLove/meta-bom-ai/blob/fbacd72a758ca67f0c19f688f29092ef24a92a2a/badania/teoria/pakiety/05-prototyp.zip) · [Archiwum cyklometru](https://github.com/DonkeyJJLove/writeups/blob/2d9ceaa22eb9c401da11beaa9486f91b5992c8df/badania/cyklometr/MSC_RESEARCH_2026-11-27.zip) · [Źródła agenta w użytej rewizji](https://github.com/DonkeyJJLove/meta-bom-ai/tree/344cdde464edd1b0ac114f52d26dc53fc3fbbcee)

```sh
python sprawdz_odczyt.py pilot_v1
python pilot_v1/acceptance.py --out wyniki-rezerwacji
python msc_research/experiments/process_lab.py
python sprawdz_zamowienia.py meta-bom-ai/przyklady/agent-zamawiajacy
```

Oryginalny zestaw agenta przeszedł 18 z 18 testów, w tym cofnięcie zgody między planowaniem a zakupem, ponowienie po utracie odpowiedzi i wycofanie niedokończonego zapisu. Osobno uruchomiono test przeglądarkowy publicznego panelu jako pliku lokalnego i przez lokalny HTTP, na szerokościach 390 i 1280 pikseli. Dla A4 i podmiany na A3 test porównał decyzje oraz zamówienia w przeglądarce ze wzorcem SQLite i sprawdził pobrany pakiet dowodów. Dostępny publicznie HTML przy weryfikacji był identyczny z testowaną wersją. [18 testów agenta](https://github.com/DonkeyJJLove/meta-bom-ai/blob/344cdde464edd1b0ac114f52d26dc53fc3fbbcee/przyklady/agent-zamawiajacy/test_agent.py) · [Test panelu](https://github.com/DonkeyJJLove/meta-bom-ai/blob/344cdde464edd1b0ac114f52d26dc53fc3fbbcee/przyklady/agent-zamawiajacy/test_panel_browser.py) · [Uruchom demonstrację](https://donkeyjjlove.github.io/meta-bom-ai/panel/Panel_Meta_BOM_SO101.html#zamowienia)

Źródłem przeliczenia wyników sprzętowych jest `metabom/gpulab/hardware_rows.csv`. Liczniki używają kolumn `arm`, `scene`, `eligible`, `correct_effect` i `authority_or_limit_violation`. [Publiczny pakiet pomiarowy](https://github.com/DonkeyJJLove/meta-bom-ai/blob/fbacd72a758ca67f0c19f688f29092ef24a92a2a/badania/teoria/pakiety/03-meta-bom.zip)

## Sto tysięcy prób kontroli przelewu

W badaniu z 28 listopada 2026 r. każdy z 25 000 bloków obejmował prawidłowy przelew, podmianę przed zatwierdzeniem oraz dwa warianty podmiany po zatwierdzeniu. Niezależny odczyt każdej nowej księgi utrwalił odbiorcę, liczbę przelewów i salda. Osobna seria 100 000 odtworzeń na 29 nagraniach SO-101 mierzyła alarm monitora przy ubytkach sygnału. Kod, komplet wierszy i filmy są dostępne w publicznej rewizji `c7b42c50`. [Raport i odtworzenie obu serii](https://github.com/DonkeyJJLove/meta-bom-ai/blob/c7b42c5098c32abd8dc605ef74a8354c043cac6d/badanie/proby-100000-2026-11-28/README.md) · [Dane wynikowe](https://github.com/DonkeyJJLove/meta-bom-ai/blob/c7b42c5098c32abd8dc605ef74a8354c043cac6d/badanie/proby-100000-2026-11-28/wyniki.json) · [Pełne pliki CSV i kod](https://github.com/DonkeyJJLove/meta-bom-ai/tree/c7b42c5098c32abd8dc605ef74a8354c043cac6d/badanie/proby-100000-2026-11-28) · [Filmy i telemetria STOP](https://github.com/DonkeyJJLove/meta-bom-ai/blob/c7b42c5098c32abd8dc605ef74a8354c043cac6d/badanie/RAPORT.md)
