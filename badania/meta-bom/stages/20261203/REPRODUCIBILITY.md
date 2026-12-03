# Jak sprawdzić materiał

Użyj Pythona 3.11 lub nowszego. Uruchom polecenia z katalogu, w którym znajdują się pobrany pakiet oraz skrypt restore_archive.py.

```sh
python3 restore_archive.py NAZWA_PAKIETU.zip
python3 restore_archive.py NAZWA_PAKIETU.zip --experiment MIR-XXIV --output material-XXIV
```

Dla XXIV rozpakuj odzyskany oryginalny mirror_minimal_intervention_lab_XXIV.zip do nowego katalogu. Z katalogu zawierającego lab.py wykonaj `python3 lab.py` z zainstalowanym NumPy. Porównaj static_schedules.csv i policy.csv bajtowo. W results.json porównaj model, dokładne ułamki optimum, krzywą, próby stresowe i zliczenia Monte Carlo. Czasy wykonania są zależne od komputera. Starsze oryginalne skrypty I zapisują wyniki do /mnt/data. Użyj izolowanego, pustego montowania o tej nazwie.

Pakiet zbiorczy przechowuje oryginalne bajty pod kluczem SHA-256. Manifest przywraca nazwy i przynależność do doświadczeń. W archiwum wątku ścieżki zaczynają się od files/. Dla wpisów EXISTING_OWNER pobierz plik z konkretnej rewizji lub wydania i porównaj długość oraz SHA-256. Wewnętrzne powtórzenia w odmiennych historycznych ZIP są indeksowane po skrócie i zachowane w zapisie pierwotnego kontenera.

W tej edycji wykonano 27 procedur kontrolnych obejmujących modele I–XXIV, dodatkową kopię XXI, model cyklometru i model offline. Z każdego źródła utworzono pusty katalog roboczy. Dostępne były wyłącznie kod eksperymentu, jawne dane wejściowe i środowisko wykonawcze. Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, Numba 0.65.1 i scikit-learn 1.8.0. Biblioteki numeryczne pracowały z jednym wątkiem. Dla XXI dodatkowy audyt czytał jawnie siatkę XX. Również zachowany pierwszy nieudany przebieg V pokazał, że analiza wymaga zapisu stdout do runtime.txt. Przy drugim przebiegu wykonano udokumentowane przekierowanie.

Rejestry zawierają komendy, kody wyjścia, SHA-256 otrzymanych wyników i podstawę porównania. Równość bajtowa jest raportowana osobno. Dla zapisów JSON pominięto wyłącznie pola pomiaru czasu albo jawnie wymienione metadane środowiska. W danych liczbowych dopuszczono błąd względny 1e-10 i bezwzględny 1e-12 dla liczb zmiennoprzecinkowych. Dla XIV w jednym CSV pominięto jedynie kolumnę rollout_elapsed_s. Liczby całkowite porównano dokładnie. Podsumowania pochodne, których kod nie wytworzył, pozostały zachowane jako oryginały. Odrębny licznik TX-PAIRS obejmuje powtórne przeczytanie 2 000 000 par. Nie obejmuje nowego wykonania 2 000 000 operacji.
