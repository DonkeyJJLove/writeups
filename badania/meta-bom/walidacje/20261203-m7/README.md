# Kiedy M7 sprawdza kotwicę ponownie?

Model MIR-CYC ujawnił ograniczenie porównywania zgodnych obserwacji. Źródło przekazujące błędny stan mogło podać aktualną epokę. W doświadczeniu M7-ANCHOR-20261203 sprawdziliśmy dwa konkretne pytania. Co stanie się ze wcześniej dopuszczonym przelewem po zmianie źródła zaufania? Czy podpis reguły prowizji jest sprawdzany również wtedy, gdy środki mają zostać zaksięgowane? [Doświadczenie wyjściowe MIR-CYC](../../stages/20261203/experiments/MIR-CYC/)

W demonstracyjnej księdze SQLite właściciel ustala identyfikator polityki i zbiór źródeł. Przy dopuszczeniu mandatu księga wiąże go z aktualną generacją tej konfiguracji. W próbie po zmianie źródła numer epoki pozostał taki sam. Przy zapisie księga odmówiła wykonania starego mandatu. Odrębny odczyt bazy potwierdził brak wpisu oraz brak zmiany sald. Powrót do wcześniejszego źródła również nie przywrócił uprawnienia. Poprawny mandat dał jeden wpis, a ponowienie zwróciło jego potwierdzenie. Historyczne, niewykonane mandaty bez przypisanej kotwicy wymagają ponownego dopuszczenia przez właściciela po migracji. [Kod i osiem nowych regresji księgi](https://github.com/DonkeyJJLove/meta-bom-ai/tree/af10c955310b09ec11c5acd89cd2b16b1c2083fc/przyklady/ksiega-m7)

W silniku transakcyjnym wykorzystaliśmy istniejący profil z osobno przypisanym kluczem wystawcy reguły prowizji. W poprzedniej wersji poprawny certyfikat przeszedł kontrolę przy instalacji. Pomiar poprawnej operacji nie zarejestrował ponownej weryfikacji podpisu przy księgowaniu. Zmieniony silnik sprawdza podpis Ed25519 przy decyzji i przed każdym z dwóch wpisów. W teście kontrolowany negatywny wynik weryfikacji przy drugim wpisie wycofał również pierwszy. Osobne połączenie SQLite odczytało pierwotne salda. Przy prawidłowej weryfikacji ponowienie operacji zaksięgowało obie pozycje. Z pięciu nowych testów jeden przechodził na poprzedniej wersji, a na zmienionej przeszło pięć. Odrzucenie obcego wystawcy przy instalacji i odmowa dla przestarzałej epoki działały już wcześniej. [Testy przy zapisie i odczyt skutku](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/81c1b31e627cfc73b075a70aa0a9ae6700ef812d/transakcje/test_autoryzacji_prowizji.py)

| Zestaw | Linux | Windows MOON, pierwsza walidacja |
|---|---:|---:|
| Samodzielna księga M7 | 20/20 | 20/20 |
| Pełny zestaw transakcyjny | 139/139 | 139/139 |
| Portal | 41/41 | 10/10 wybranych regresji |

Pierwszy przebieg na Linuksie zatrzymał osiem testów przy zbyt małej ilości wolnego miejsca w katalogu tymczasowym. Ten sam objaw wystąpił w poprzedniej rewizji. Po wskazaniu woluminu spełniającego wymagany próg 12 GiB wszystkie 139 testów przeszło. Wyniki w tabeli dotyczą testów oprogramowania w izolowanych księgach. Prawdziwość danych podanych przez poprawnie skonfigurowane źródło pozostaje założeniem. Osobnych badań wymagają przejęcie klucza wystawcy oraz przywrócenie całej infrastruktury do starszego, wewnętrznie zgodnego stanu.

![Wycofanie pierwszego wpisu po odmowie prowizji i odczyt po transakcji](../../../../artykuły/m7-od-luster-do-ksiegi/figury/03-atomowosc-ksiegowania.svg)

## Odtworzenie

Pobierz dokładne rewizje podane w wynikach. W repozytorium transakcyjnym zainstaluj zależności z pliku `transakcje/requirements.txt`. Uruchom zestawy z katalogów wskazanych w rejestrze. Dla pełnego zestawu transakcyjnego ustaw katalog tymczasowy na woluminie z co najmniej 12 GiB wolnego miejsca oraz zapasem na dane próby. Przeliczenie historycznych kampanii wielkoskalowych pozostaje odrębnym doświadczeniem.

[Rewizje, polecenia i wyniki Linux](WYNIKI.json) · [Próby kontrolne i skróty plików na MOON](MOON.json) · [Pełny przebieg transakcyjny na MOON](MOON-transakcje.json)

## Powtórzenie z kopii roboczych

Po aktualizacji obu repozytoriów na Windows MOON bezpośrednio z kopii roboczych przeszły pełne zestawy księgi (20/20), transakcji (139/139) i portalu (41/41). Odrębne powtórzenie na Linuksie przeciwko starej i nowej rewizji zapisało wynik każdej z pięciu metod testujących prowizję. [Odczyt rewizji i pełny przebieg Windows](MOON-kopie-robocze.json) · [Wyniki każdej metody na dwóch rewizjach](KONTROLE-POROWNAWCZE.json).

[Od trzech zgodnych luster do jednego zapisu w księdze. Artykuł, grafy i wykresy](../../../../artykuły/m7-od-luster-do-ksiegi/)

## Osobne writeupy prób M7

[Centralna koncepcja i formalizacja](../../README.md) · [Rejestr dowodowy](../../PUBLIKACJE.json) · [Pełny imienny wykaz 200 metod](METODY-TESTOW.json).

- [Niezgodna polityka lub źródło](proby/ksiega-enrollment-matches-independent-owner-profile-and-rolls-back.md)
- [Oczekujący mandat w starej bazie](proby/ksiega-historical-pending-mandate-requires-fresh-enrollment.md)
- [Przywrócenie starego schematu przy otwartym połączeniu](proby/ksiega-open-writer-detects-restore-of-pre-migration-schema.md)
- [Współdzielona baza w pamięci](proby/ksiega-open-writer-needs-initialized-shared-memory.md)
- [Powrót A → B → A](proby/ksiega-owner-anchor-rotation-back-requires-new-grant.md)
- [Ponowienie po zaksięgowaniu](proby/ksiega-owner-reprovision-is-idempotent-and-replay-stays-one-payment.md)
- [Rotacja źródła w tej samej epoce](proby/ksiega-same-epoch-owner-anchor-rotation-blocks-pending-write.md)
- [Obca baza o zgodnym numerze wersji](proby/ksiega-unrelated-resource-cannot-supply-a-writer.md)
- [Właściwy wystawca i aktualna epoka](proby/prowizja-current-mandate-requires-matching-issuer-and-epoch.md)
- [Wycofanie pierwszego wpisu po odmowie prowizji](proby/prowizja-fee-verification-failure-rolls-back-first-posting.md)
- [Obcy podpis podczas decyzji o zapisie](proby/prowizja-negative-verification-at-posting-holds-both-balances-unchanged.md)
- [Podpis sprawdzony przy księgowaniu](proby/prowizja-posting-rechecks-the-enrolled-authority-and-exact-case.md)
- [Weryfikator w ograniczonym połączeniu](proby/prowizja-scoped-writer-registers-the-same-signature-verifier.md)
- [Osiem testów i próg wolnego miejsca](proby/prog-dysku.md)

## Pakiet do niezależnego odtworzenia

[Pobierz ZIP z kodem, wynikami i surowymi logami](pakiety/META_BOM_RESEARCH_20261203_M7-ANCHOR.zip) · [Odbiór po rozpakowaniu, rozmiar i SHA-256](ODTWORZENIE-PAKIETU.json). W pustym katalogu odtworzono 13 nowych regresji i pięć klasyfikacji wersji bazowej.
