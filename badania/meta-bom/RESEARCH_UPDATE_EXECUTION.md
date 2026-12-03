# Wznowienie badania z promptem #23

Zacznij od [koncepcji i formalizacji procesu](README.md). Następnie odczytaj [indeks publikacji](PUBLIKACJE.json), [indeks etapów](RESEARCH_INDEX.json) i [spis braków w oryginalnym wydaniu](stages/20261203/MISSING_ARTIFACTS.json). Wyniki v2 z dwóch systemów i odczyty trzech repozytoriów zawiera [pokwitowanie wydania](wydania/20261203-v2/ODBIOR.json). Wcześniejsza galeria ma [oddzielne pokwitowanie](receipts/20261203-katalog/ODBIOR-WYDAN-OFFLINE.json).

Ustal aktualne domyślne gałęzie i ich identyfikatory oraz ostatnie pokwitowanie publikacji. Odróżnij zmiany README od testowanych rewizji implementacji. Dla każdej nowej tezy zapisz jednostkę próby, warunki obserwacji, kontrprzykład, datę, wersję, publiczny lub prywatny zakres i relację z poprzednim doświadczeniem. Wyniki tej sesji są punktem odniesienia do kolejnej, z osobnymi identyfikatorami wykonań.

[Wydania artykułów do lektury offline](../../artykuły/meta-bom-pakiety-20261203/PAKIETY-DO-LEKTURY.json) mają odrębne SHA-256 od pakietów danych. Plik ARTYKUL.html zawiera ryciny i opisy poszczególnych prób. W pliku POCHODZENIE.json zapisano źródłową rewizję oraz sumy dokumentów i obrazów.

## RESEARCH_ARCHIVE_TRANSFER_AND_PUBLICATION

[Wydanie v2](wydania/20261203-v2/) dodaje trzy oryginalne kontenery i bieżące pokwitowanie. Przy kolejnym wznowieniu sprawdź [master v2](wydania/20261203-v2/MASTER.json), [trzy źródła](walidacje/20261203-portal/POBRANIE-ZRODEL.json) i [wyniki reprodukcji](receipts/20261203-wznowienie/AUDYT.json). Ostatnie potwierdzone wydanie portalu wskazuje [rejestr odbioru v2](wydania/20261203-v2/ODBIOR.json).

| Materiał | Źródło i cel | Sprawdzenie i uprawnienie |
|---|---|---|
| Dwanaście pakietów oraz master v1 | [Indeks rodzin](stages/20261203/packages/PACKAGES_INDEX.json) i [master](stages/20261203/packages/MASTER.json) → wersjonowane wydanie właściciela | Przy przywracaniu pobierz bajty, sprawdź nazwę, długość, SHA-256, CRC i rozpakowanie. Dawne publiczne pobrania mają [pokwitowanie](receipts/20261203-v1/RELEASE_DOWNLOADS.json). |
| Testy kodu po MIR-CYC | [ZIP M7](walidacje/20261203-m7/pakiety/META_BOM_RESEARCH_20261203_M7-ANCHOR.zip) → pusty katalog odtworzenia | Sprawdź [sumę i rozmiar](walidacje/20261203-m7/ODTWORZENIE-PAKIETU.json). Wykonaj dołączoną procedurę i porównaj 13 wyników oraz pięć kontroli bazowych. |
| Nowe dowody publiczne | Stanowisko pomiarowe → nowy wersjonowany zestaw w archiwum autora | Zachowaj źródło, godziny, oba SHA-256 i odbiór po ponownym pobraniu. Uwzględnij negatywne wyniki. |
| Materiały z ograniczeniami | Źródło właściciela na MOON → jego prywatny magazyn | Użyj [publicznego pokwitowania zakresu](receipts/20261203-v1/PRIVATE_PRESERVATION.json). Publiczny katalog może wskazać status i pochodzenie zgodnie z uprawnieniami. |
| Dwie implementacje oraz korpus writeups | Nowy mechanizm → właściwe repozytorium kodu, indywidualny writeup → katalog i artykuł pakietu | Zweryfikuj gałąź, pełny commit i drzewo, wykonanie testów w repozytorium właściciela i odsyłacze w README wszystkich trzech repozytoriów. |
| Portal Railway | [Istniejąca sekcja archiwum](https://preview-dcfc7772539816cf.up.railway.app/archiwum-badan.html) → widok publicznego wydania | Oddziel odczyt działającej strony od dowodu wdrożenia nowej wersji. [Pokwitowanie v2](wydania/20261203-v2/ODBIOR.json) obejmuje trzy pliki statyczne, sumy z dwóch stanowisk i kontrolę 74 kart. [Pokwitowanie v1](receipts/20261203-v1/RAILWAY_PUBLIC.json) opisuje poprzednią wersję. |

Weryfikuj pełne zbiory pomiarów według ich własnych mianowników. Odtworzenie pojedynczego modelu, ponowne zliczenie wierszy i kontrola tożsamości ZIP mają w tym programie odrębne wyniki. Brak danych, niedostępne źródło i świadome wyłączenie publikacji opisz zgodnie z ich rzeczywistym stanem.

[Oryginalna, przypięta procedura archiwizacji etapu v1](stages/20261203/RESEARCH_UPDATE_EXECUTION.md) · [Galeria artykułów do pakietów](../../artykuły/meta-bom-pakiety-20261203/) · [Indeks poszczególnych prób](INDEKS_WRITEUPOW.md).
