# Odtworzenie badania

Uruchom w katalogu publikacji, w oddzielnej kopii pakietu. Polecenia odtwarzają obserwacje i zastępują zapisane pliki z pomiarami czasu.

```sh
python -m pip install cryptography==50.0.0 matplotlib
python kod/badanie.py
python kod/analiza.py
python kod/rewalidacja.py
python kod/grafy.py
```

Dla wykresów potrzebny jest również program Graphviz dot. Python i biblioteka kryptograficzna użyte w pomiarze są zapisane w konfiguracja.json. Ziarna 711–716 dotyczą odpowiednio uczenia, trzech serii, kolejności polityk i kolejności bloków czasowych. Klucz testowy jest stałą fiksturą. Jedynym zasobem jest kolekcja w pamięci. Koszt jednej obserwacji to jeden odczyt pola. Zegar perf_counter_ns mierzy czas ścienny. Brak pinningu CPU i izolacji hosta ogranicza porównywalność timingów; ponowienia odtworzą decyzje i odczyty, czasy mogą się różnić.

W proby.csv.gz każdy z 1284 identyfikatorów ma pięć wierszy. Pola pre_changes i unavailable są trzema bitami w kolejności generacja, obiekt, kontrakt. effect pochodzi z końcowego stanu zasobu, allowed z audytora historii. UNKNOWN zapisuje zero skutków. Surowe czasy zapisano w nanosekundach. W polu reads wariant lokalny i statyczny liczą zero dodatkowych odczytów źródłowych; oba weryfikują podpis. W osobnym pomiarze czas-serii.csv uczenie i zastosowanie bramki są objęte pomiarem, rewalidację po przywróceniu źródeł zapisano osobno. Koszt sieci i czas oczekiwania na dostępność źródła nie zostały zasymulowane.

Asercje w badanie.py porównują decyzje i skutki trzech bramek oraz sprawdzają własność bezpieczeństwa. Analiza par w analiza.py liczy pary nieuporządkowane o przeciwnych etykietach, które po usunięciu pola mają identyczną projekcję. Plik rewalidacja.py sprawdza decyzję po każdym ponowieniu. Wykresy G3 i G5 mają charakter teoretyczny, G9 i G10 są generowane z zapisanych danych. Pozostałe grafy przedstawiają modele relacji.
