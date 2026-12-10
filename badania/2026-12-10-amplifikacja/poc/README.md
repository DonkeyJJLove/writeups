# Uruchomiony PoC amplifikacji pracy po zmianie uprawnień

Data badania: 10.12.2026. Wynik główny: jedna zmiana członkostwa wywołała 12 288 ponownych ocen i 8192 zmiany decyzji w badanej materializowanej implementacji. Mediana CPU aktualizacji wyniosła 43,414 µs przy K=16 384 i Q=0. Pełny eksport przeszedł niezależną walidację Python ze statusem PASS.

## Czytanie wyniku

Raport_POC_amplifikacji_2026-12-10.md zawiera rozstrzygnięcie, metodę, dokładny rachunek pracy, czasy, kontrolę poprawności i bibliografię. Artykul_POC_amplifikacji_2026-12-10.md jest krótszym tekstem popularnonaukowym. Oba teksty są po polsku, w akapitach, bez tabel i grafów.

WYNIKI_KLUCZOWE.json łączy kluczowe wyniki z filtrami surowych danych. results/measurements.csv zawiera czasy, a results/counters.csv liczniki. analysis/configuration_summary.csv agreguje trzy ziarna, natomiast analysis/case_summary.csv zachowuje je osobno. validation_main.json dokumentuje pełną niezależną walidację.

## Powtórzenie całego ustalonego doświadczenia

Wymagany jest Linux, Python 3.10 lub nowszy oraz g++ z obsługą C++20. Programy Python korzystają tylko z biblioteki standardowej. Po rozpakowaniu przejdź do katalogu poc_amplifikacji i uruchom:

```bash
python3 run_poc.py --out ../wynik_powtorzenia
```

Katalog wynikowy musi być nowy. Skrypt kompiluje silnik, wykonuje pełną ustaloną siatkę, niezależnie waliduje eksport i tworzy agregaty. W katalogu wynikowym pozostawia dziennik każdego etapu i run_receipt.json. Uruchomienie nie pobiera zależności ani nie otwiera połączeń sieciowych. Nowe czasy będą obserwacjami z nowego środowiska; dokładne liczniki i decyzje powinny spełniać ten sam protokół.

## Sprawdzenie dostarczonych danych bez ponownego pomiaru

```bash
python3 validate.py --output results --report ../walidacja_dostarczonych_danych.json
```

Walidator rekonstruuje decyzje z zapisanych faktów, porównuje rzeczywiste eksporty, sprawdza liczniki i kompletność prób. Domyślnie wymaga wszystkich dziewięciu zestawów i 36 stanów po zdarzeniach. Wynik PASS_PARTIAL odnosi się wyłącznie do technicznej próby częściowej i nie zastępuje PASS pełnego zestawu.

## Samodzielne przeliczenie agregatów

```bash
python3 analyze.py --results results --out ../agregaty_ponowne
```

Wartości czasowe w surowych danych mają jednostkę ns. Mediana horyzontu jest medianą sumy update+query dla każdej próby. Nie musi równać się sumie median obu etapów. Q=0 oznacza brak zapytań po aktualizacji; Q=64 i Q=65 536 są oddzielnymi, ustalonymi ścieżkami odczytu.

## Pliki pochodzenia i dowodu

PROTOKOL.md i protocol_receipt.json dokumentują zapis planu przed pomiarami. code_receipt.json podaje wersje źródeł i pliku wykonywalnego zamrożone przed głównym uruchomieniem. W pakiecie dostarczono źródło; run_poc.py buduje lokalny plik wykonywalny. DOWOD_I_AUDYT.md zawiera dowód modelu, przegląd kodu i zakres walidacji. README_ENGINE.md szczegółowo opisuje formaty binarne, liczniki i granice czasu.

environment.json i execution_receipt.json opisują środowisko oraz rzeczywiste wykonanie. main_stdout.log jest dziennikiem jedynego głównego przebiegu. smoke_output/validation_report.json zachowuje potwierdzenie wcześniejszej próby technicznej; pełne dane właściwego badania są w results. sources.json identyfikuje wykorzystane źródła literaturowe.

SHA256SUMS umożliwia kontrolę integralności zawartości pakietu poleceniem sha256sum -c SHA256SUMS z katalogu poc_amplifikacji. Sumy dokumentują tożsamość plików, a nie autentyczność niezależnego pomiaru. Właściwą poprawność modelu i eksportu sprawdza validate.py.

## Znaczenie wyniku

PoC mierzy amplifikację pracy wewnętrznej po zwykłej zaufanej aktualizacji w modelu dokumentów i grup. Każda próba ma jedno zdarzenie, skończony profil odczytów i identyczny kontrakt dla wszystkich metod. Badanie nie obejmuje utraty dostępności rzeczywistej usługi. Liczba 12 288 oznacza ponowne oceny na jeden zmieniony fakt, bez utożsamiania jej z ilorazem czasów CPU lub kosztem działań sprawcy.
