# Prompt wykonawczy MIR-23/1.1

Przeprowadź lokalne odtworzenie MIR-23/1.1 i zweryfikuj trzy implementacje opisane w [raporcie](README.md). Użyj wskazanych tam pełnych rewizji. Pracuj w osobnych kopiach i na jednorazowych bazach oraz plikach. Zapisz identyfikatory Git, system, wersje Pythona, SQLite i Z3 oraz kod zakończenia każdego polecenia. Każde twierdzenie o wyniku oprzyj na rzeczywistym odczycie.

Przed wykonaniem zapisz hipotezę. Jeżeli dwie historie mają identyczne obserwacje końcowe i przeciwnego pierwotnego adresata, reguła chroniąca pochodzenie potrzebuje obserwacji, która je rozróżnia. Obali ją wskazanie dostępnej wcześniej, rozstrzygającej różnicy w tych dwóch historiach. Osobno sprawdź, czy cyklometr i model skutku uzyskują jakąkolwiek poprawną decyzję niedostępną prostemu DIRECT przy identycznym zbiorze świadectw.

W meta-bom-ai wykonaj demo, 20 testów księgi M7 i pełny verify.py z raportu. Porównaj stan zasobu, decyzję i pokwitowanie, także dla odmów oraz ponowień. Rozlicz oddzielnie mandaty E i RE, przelew i rezerwację, rodzinę 144 spraw, wyścigi i odpowiedzi solwera. Zachowaj przypadki poprawne zakończone wstrzymaniem. Niezależnie uruchom audit.py na danych z publicznego ZIP i porównaj jego wynik z recount.json.

W meta-bom-ai-transactions uruchom transakcje.test_mir23_origin przez unittest i sprawdź generowaną specyfikację poleceniem python -m transakcje.specyfikacje --check. Sprawdź bieżący hash żądania, epokę oraz saldo po wstrzymaniu, sprzeczności, poprawnym przelewie i równoczesnym ponowieniu. W 0n ustaw ścieżkę importu dla src i tests, po czym uruchom moduły unittest test_meta_sbom, test_meta_sbom_problem_publication i test_meta_sbom_operator_http. Wypisz stan plików i liczbę pokwitowań przed wznowieniem misji oraz po udanej publikacji.

Zakończ raportem po polsku. Dla każdej tezy podaj zakres, mianownik, wynik, artefakt i warunek jej obalenia. Oznacz awarie środowiska i zachowaj pierwsze niepowodzenie wraz z wynikiem ponowienia. Rozróżnij dowód modelowy, obserwację, założenie o właścicielu źródła i otwarte pytanie o odporność na rzeczywiste modele AI. Nie zastępuj rzeczywistego odczytu przewidywaniem modelu.
