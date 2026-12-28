# Obserwowalność predykcyjna — książka i wspólna metodyka

**28 grudnia 2026 — [MOON ŁOŚ 16.0.13 DEV: synteza dowodowa K5C](./MOON-LOS-16.0.13-DEV-K5C.md)**. Przykład syntetyczny rozdziela lokalną tożsamość, kandydatów i L2 po bramce. Walidacja funkcjonalna, nie kwalifikacja R21.

**21 grudnia 2026 — [MOON ŁOŚ 16.0.10 DEV. Szybsza rekonstrukcja K2](./MOON-LOS-16.0.10-DEV.md)**. W 10 000 syntetycznych ramek na MOON czas obliczeń z walidacją i potwierdzeniem spadł o 28,90%. Wszystkie rankingi i potwierdzenia były zgodne z wcześniejszą wersją.

**Jak konstruować ślad informacyjny, dzięki któremu ograniczony obserwator wcześniej rozstrzyga właściwe pytania o proces.**

Autor koncepcji i projektów: **Sebastian Wieremiejczyk / DonkeyJJLove**. Identyfikator metody: **predictive-observability**. Kontrakt metody: **1.0**. Książka: **wydanie 1.0**, 14 grudnia 2026 r.

Ten katalog jest wspólnym źródłem metody dla repozytoriów zajmujących się logami, pomiarami, relacjami i modelowaniem metaprzestrzeni. Zawiera pełną książkę prowadzącą od pytań operacyjnych i konstrukcji obserwatora do analizy potwierdzonych wyników, kwalifikacji oraz praktycznego projektu. Kod, dane i dopuszczenia konkretnych implementacji pozostają przy swoich źródłach; lokalny katalog dowodów przypina ich rewizje i zakresy.

## Najnowsza kwalifikacja i kontrola człowieka

[R20 — wynik kwalifikacji i kierunek obserwowalności kontrolowanej przez człowieka](./R20-wyniki-i-koncepcja-kontroli-czlowieka.md) opisuje 46,87% oszczędności CPU przy identycznych śladach i decyzjach wobec silnego planisty. Wynik nie dowodzi lepszej jakości wykrywania, przewagi nad pełnym torem OpenTelemetry ani wykrywania ukrytej AI w Windows. Dokument rozwija też roboczą hipotezę semantyki zrozumiałej dla operatora oraz rozdziela koszt obliczeń, jakość epistemiczną i kontrolę człowieka.

**Następny prerejestrowany etap:** [R21 — reinwestowanie budżetu w dowody rozstrzygające](./R21-protokol.md). To plan badania, nie wynik; porównuje silny baseline, R20 bez reinwestycji, wariant reinwestujący i pełny tor OpenTelemetry przy równym budżecie.

## Książka

[**Obserwowalność predykcyjna. Budowa, pomiar i kwalifikacja metastruktur obronnych — spis treści**](ksiazka/README.md) obejmuje **20 rozdziałów** w czterech częściach: problem i instrumentacja; selekcja, adaptacja i koszt; studia przypadków; kwalifikacja i praktyka. Każdy rozdział rozwija konkretny problem, przykłady, kontrprzykłady i ćwiczenia z rozwiązaniami.

[**Cała książka w jednym pliku**](KSIAZKA.md) jest wersją do czytania ciągłego, składaną z tych samych rozdziałów. [Słownik operacyjny](ksiazka/SLOWNIK.md) porządkuje pojęcia. [Przewodnik po dowodach](evidence/README.md) opisuje 23 identyfikatory źródeł i przypadków, poziomy weryfikacji, odtwarzanie rachunku oraz nowe wykonanie 24 testów czystego modelu temporalnego 0n.

Studia przypadków obejmują skończony model i laboratorium AI Observability Cyclometer, HDFS, BGL, Hadoop, prefiksy SSH, warianty C16/C16B/C16C, dodatkowe okna obserwacji oraz transfer do Texas i Żyliny. Pomyślne wyniki i porażki mają ten sam wymóg pochodzenia. Projekt dwunastu ramion pojedynku operacyjnego pozostaje oznaczony jako **DESIGN_NOT_EXECUTED**, a profil 128 partycji jako przykład konstrukcyjny.

## Ilustrowane rozwinięcie architektury

[**Metamarkerowanie obserwacyjne — architektura obserwowalności stanów ukrytych**](METAMARKERY-OBSERWACYJNE.md) przedstawia metawarstwy M0–M6, cyklometr trzech soczewek, predykcyjną certyfikację zbędności, adaptacyjną rozdzielczość i rekurencyjną rewalidację. Sześć diagramów SVG pokazuje konstrukcję metody; przykłady i wykres redukcji są wyraźnie oznaczone jako projektowe lub hipotetyczne, a nie wyniki testów MOON.

## Studium przypadku po wydaniu książki

[MOON ŁOŚ 16.0.3 DEV — dlaczego jest alert mimo braku wskazań obu modeli?](./MOON-LOS-16.0.3-DEV.md) Prześledź zmianę jednego pomiaru, dwie niezależnie oceniane reguły i późniejszy powrót dostępu do kanału. Ćwiczenie uzupełnia książkę bez zmiany jej wydania i katalogu dowodów.

## Zwięzłe kontrakty i formularze

[**METODOLOGIA.md — kontrakt metody**](METODOLOGIA.md) prowadzi od pytań operacyjnych i par nierozróżnialnych przebiegów, przez instrumentację, relacje wykonania i schematy z deltami, do aktywnego wyboru obserwacji oraz kontrolowanego rozwoju pamięci. Zawiera opis M0–M6, przykład procesu wsadowego i bibliografię pierwotnych źródeł. Rozwinięcie tych zasad stanowi książka.

[**WARSZTAT.md — zastosowanie w konkretnym środowisku**](WARSZTAT.md) zawiera karty procesu, pytania, brakującego faktu, instrumentacji, metastruktury, pominięcia i kandydata. Wypełniony profil raportu ze 128 partycji jest przykładem projektowym, a nie deklaracją wykonanego doświadczenia.

[**KWALIFIKACJA.md — jak rozstrzygnąć przewagę**](KWALIFIKACJA.md) określa rozdzielenie wkładu informacji, reprezentacji, predykcji i adaptacji, mocne punkty odniesienia, niezależność prób, audyt pominięć, pełny koszt oraz warunki przyjęcia kolejnej wersji.

## Co ma powstać po zastosowaniu metody

Wynikiem pracy jest wersjonowany profil obserwacji danego procesu. Profil wskazuje ważne pytania, fakty niezbędne do odpowiedzi, źródła tych faktów, ich dostępność w czasie, kontrakty reprezentacji, reguły unieważniania oraz koszt uzyskania rozstrzygnięcia.

Przykładowe zadania obejmują ustalenie rzeczywistego pochodzenia wyniku, rozpoznanie zakresu wpływu zmiany, wybór rozstrzygającego pomiaru, odróżnienie zmiany procesu od błędu czujnika i wyznaczenie zakresu ponownego przeliczenia. Ocena dopuszczalności operacji jest jednym z możliwych zastosowań tego samego aparatu.

Wspólna metodyka pozostawia semantykę poszczególnych środowisk ich właścicielom. Każda implementacja musi wskazać, które pytania zachowuje dana abstrakcja i w jakiej dziedzinie została sprawdzona.

## Role powiązanych repozytoriów

| Repozytorium | Rola w stosowaniu metody | Gdzie pozostaje materiał dowodowy |
| --- | --- | --- |
| [AI Observability Cyclometer](https://github.com/DonkeyJJLove/ai-observability-cyclometer) | Instrumentacja własnych procesów z AI, pochodzenie zdarzeń, relacje, selekcja kontekstu i dodatkowe obserwacje. | Lokalne dokumenty, protokoły i katalog validation/evidence konkretnej rewizji. |
| [DO-T Log Observatory](https://github.com/DonkeyJJLove/do-t-log-observatory) | Granice redukcji na zastanej telemetrii HDFS i OpenSSH; rozdzielenie zgodności decyzji, jakości względem etykiet i oszczędności odczytów. | Protokoły, wyniki, dane i manifesty tego repozytorium. |
| [DO-T Semantic Cyclometer](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer) | Relacje pomiarów fizycznych, diagnoza błędu czujnika i przecieku, warunkowe drugie okno oraz transfer między stanowiskami. | Dowód i badania UCI, Teksasu i Żyliny w jawnie określonych zakresach. |
| [0n](https://github.com/DonkeyJJLove/0n) | Modelowanie metaprzestrzeni, relacji i wariantów reprezentacji; tworzenie hipotez oraz projektowanie obserwacji do ich rozróżnienia. | Wersjonowane modele i artefakty 0n, z oddzieleniem modelu od obserwacji środowiska. |

Wspólny jest kontrakt pracy z informacją. Wynik pomiarów fizycznych nie staje się automatycznie wynikiem detekcji AI, przewidywanie werdyktu OpenSSH nie dowodzi autorstwa AI, a wynik modelu metaprzestrzeni nie jest sam przez się obserwacją procesu produkcyjnego.

## Wersjonowanie i odwołania

Każde nowe badanie podaje identyfikator i wersję metody, dokładny commit tego katalogu, commit implementacji, profil procesu, schemat danych, model, checkpoint, budżety, metrykę główną i zamrożone progi. Link do bieżącej gałęzi służy nawigacji; odtworzenie wyniku korzysta z niezmiennej rewizji.

Zmiana definicji pytania, kontraktu pominięcia albo reguły kwalifikacji wymaga nowej wersji metody i oceny wpływu na stosujące ją profile. Korekta redakcyjna może zachować wersję, lecz nadal ma własny commit. Wyników historycznych nie przenosi się na zmienioną implementację bez wskazanego uzasadnienia i weryfikacji.

Produkt może mieć ostrzejsze lub dodatkowe warunki wydania. Ta metodyka ich nie zastępuje. Domenowy protokół pojedynku AI, jego dwanaście ramion i zamrożone wymagania pozostają w swoim repozytorium; wspólny dokument dostarcza kontekstu i zasad porównania.

[**R21 — wyniki rozwojowe 17.12.2026**](R21-development-2026-12-17.md): faktoryzacja obliczeń na rzeczywistych logach HDFS i przy odtwarzaniu próby Łosia. Nie jest kwalifikacją pełnego R21.

## Zakres publikacji

Pakiet publikuje książkę, kontrakty, szablony i materiał weryfikacyjny. Podczas redakcji przeliczono dziewięć grup kontroli publicznych danych i odtworzono 24 istniejące testy czystego modelu temporalnego 0n. Katalog oddziela te czynności od historycznych eksperymentów domenowych i planów przyszłych badań. Dowód zachowania decyzji, poprawność wobec etykiety, oszczędność kosztu i przewaga operacyjna pozostają oddzielnymi twierdzeniami.

W korpusie LION jest to lokalny eksport badawczy writeups. Dokumentacja nie nadaje uprawnień wykonawczych i nie zastępuje globalnego właściciela architektury wskazanego w [kontrakcie repozytorium](../../cyber-lion.repository.json). Obowiązują zasady i licencja repozytorium nadrzędnego.

[Indeks badań](../README.md) · [Mapa writeups](../../README.md) · [Licencja](../../LICENSE).
