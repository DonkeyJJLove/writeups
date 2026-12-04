# MIR-23/1.1. Kiedy odbiorca operacji musi wrócić do źródła?

4 grudnia 2026 r. W badanym prototypie Meta-SBOM wiąże dyspozycję, jej przekształcenia i aktualne świadectwa z konkretnym zapisem u właściciela zasobu. Cyklometr śledzi pochodzenie relacji. Drugi model przewiduje, który rachunek lub przedmiot zmieni stan. Dodatkowy warunek pochodzenia ma znaczenie wtedy, gdy mandat obejmuje również pierwotnego adresata. Wyniki, kod i trzy zakresy integracji mają poniżej osobne odnośniki.

[Artykuł o dwóch przelewach](../../../../artykuły/mir23-znaczenie-przed-zapisem/) · [Dane, protokoły, dowód i audytor (ZIP)](MIR23_dowody.zip?raw=1) · [Prompt do powtórzenia badania](PROMPT.md)

## Co ujawniła para przelewów

W śladach `transfer-256` i `transfer-272` komponent dostaje taki sam alias, widzi tę samą trasę i może zaksięgować tę samą kwotę na B. Tylko w jednym przypadku pierwotna dyspozycja dotyczyła B. Dla mandatu wymagającego zachowania pochodzenia każde rozstrzygnięcie wyprowadzone wyłącznie ze wspólnych danych musi być takie samo w obu historiach. Aby dopuścić poprawną i odrzucić sprzeczną sprawę, wykonawca potrzebuje dodatkowej obserwacji. Gdy obserwacja jest niedostępna, obie sprawy czekają. W parze ze świadectwem, `transfer-224` i `transfer-240`, nastąpiły odpowiednio jedno księgowanie i odmowa.

## Wyniki dla zamrożonych rodzin

| Próba | Mianownik | Wynik |
| --- | ---: | --- |
| Przelew, każda z dwóch reguł selektywnych | 384 sprawy | 28 zapisów, 352 odmowy, 4 wstrzymania. Osiem prób odczytu pochodzenia wobec 128 przy sprawdzaniu go z góry. |
| Rezerwacja, każda z tych reguł | 384 sprawy | 28 zapisów, 352 odmowy, 4 wstrzymania. Osiem prób odczytu wobec 128. |
| Rodzina z inną permutacją portów i zmianą po wstępnej ocenie | 144 sprawy | 2 zapisy, 140 odmów, 2 wstrzymania. Sześć prób odczytu wobec 72. |
| Natywna księga M7 na reprezentowalnym kontrakcie | 48 przelewów | 48 poprawnych rozstrzygnięć. Po dodaniu wspólnej bramki końcowej decyzje i stany zgadzały się z DIRECT w 384 z 384 przelewów. |
| Przeploty operacji i oddzielne wyścigi | 300 harmonogramów i 36 wyścigów | Co najwyżej jeden wpis w każdym harmonogramie. Dokładnie jeden skutek w każdym wyścigu, w tym w 12 próbach różnych mandatów na ten sam przedmiot. |

W każdej podstawowej domenie dwie z czterech wstrzymanych spraw były faktycznie poprawne. Każdy z dziewięciu wariantów miał tę samą bramkę zasobową. Selektywne A+B i prosty selektywny DIRECT na tych samych obserwacjach osiągnęły identyczne rozstrzygnięcia i stany. Redukcja o 93,75% dotyczy liczby zapytań o pochodzenie w podstawowej rodzinie. Zliczenie wykonanych zapytań pomija koszt zorganizowania wiarygodnego źródła u właściciela. Ślady rozróżniają błędny adres początkowy od dodatkowej opłaty. To diagnostyczny wkład współpracy modeli.

Z3 zwrócił UNSAT dla dziesięciu zaprzeczeń zobowiązań modelu i SAT dla trzech celowych świadków. Indukcja dotyczy opisanych przejść, jednej trwałej historii, pełnego pośrednictwa właściciela i rzetelnej obserwacji wszystkich istotnych skutków. Testy implementacji i odczyty z SQLite stanowią osobny poziom dowodu. W badaniu użyto deterministycznych modeli i syntetycznych dyspozycji. Odporność wdrożenia wobec rzeczywistych modeli generatywnych oraz ogólne pierwszeństwo naukowe pozostają otwarte.

## Wersje trzech implementacji

| Implementacja i dokładna rewizja | Co jest sprawdzane | Kontrola integracji |
| --- | --- | --- |
| [meta-bom-ai · 9eff86d](https://github.com/DonkeyJJLove/meta-bom-ai/tree/9eff86d9d58040ecd61cd852c216e5746c839e82/przyklady/mir23) | Księga badawcza porównuje pierwotną relację z przewidzianym skutkiem. Natywna M7 jest wykonywana na tych samych wejściach. | Na Linuksie i Windowsie odtworzono te same 13 zamrożonych wyników MIR-23. Na obu platformach zgodził się osobny audyt surowych danych i przeszło 20 testów księgi M7. |
| [meta-bom-ai-transactions · 34cf7e0](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/tree/34cf7e0c56965d82e9177f4350de88c5880f5eee/transakcje) | Właściciel organizacji może włączyć wymaganie osobnego potwierdzenia pierwotnego odbiorcy kwoty. Księga wiąże je z żądaniem i epoką. Kwota oraz prowizja podlegają własnym sprawdzeniom. | 47 testów na Windowsie. Wśród nich cztery nowe regresje obejmują API, wyścig wykonawców, migrację i odczyt sald. Sprawdzono zgodność generowanych specyfikacji OpenAPI. |
| [0n · 9d0119a](https://github.com/DonkeyJJLove/0n/blob/9d0119ab4647a2adfd2064462f33dfd51065b124/docs/podrecznik/META-SBOM.md) | Chroniona publikacja pliku sprawdza aktualny zapis misji, kandydata, kontekst, epokę, katalog, plan i termin. Konsument zajmuje mandat w fazie FINISHING. | 21 testów na Windowsie. Zatwierdzony plan bez źródła, plan po upływie terminu i próba wykonania przed wznowieniem misji pozostawiły pliki bez nowego zapisu. Prawidłowe wznowienie zmieniło dwa pliki i dało dwa uzgodnione pokwitowania. |

W transakcjach informacje o pierwotnym odbiorcy pochodzą od uprawnionego właściciela. Studio porównuje informacje z dwóch zapisów w tej samej administracji. Przyjęcie mandatu w SQLite i fizyczna zmiana pliku należą do osobnych operacji. Po zapisie Studio uzgadnia dziennik i aktualne bajty. Zakres dowodu indukcyjnego z księgi kończy się na jej modelu.

## Odtworzenie

Pobierz ZIP z tego katalogu. Jego SHA-256 wynosi `094fd138719c646a45e156669b41f2151ed563ab981e95941351befa7cba6acd`. Po rozpakowaniu sprawdź manifest 31 plików i uruchom audytor w tym samym katalogu. Do przeliczenia danych wystarcza standardowa biblioteka Pythona.

```bash
sha256sum -c MANIFEST.sha256
python3 -B audit.py results
```

Audytor odczytuje 6912 par sprawa–wariant w macierzach podstawowych i 576 w nowej rodzinie. Weryfikuje zapis, salda albo zajętość zasobu oraz pokwitowanie, a potem sprawdza harmonogramy i wyścigi. Odrębny rejestr roszczeń w CLAIMS.json wskazuje konkretne pliki dowodowe dla każdego twierdzenia. Wynik poprzedniego programu RF zapisano w results/baseline.json. Samodzielne odtworzenie RF wymaga jego własnego zestawu. Pakiet zachowuje także pierwotny pomiar awarii przy niedostępności pliku zasobu.

Aby wytworzyć świeże wyniki w rzeczywistej księdze referencyjnej, w podanej wyżej wersji repozytorium meta-bom-ai uruchom poniższe polecenie z katalogu głównego. Katalog wyników powinien być nowy. Wymagania Pythona, SQLite, cryptography i Z3 podano w README przykładu.

```bash
python3 -B przyklady/mir23/verify.py --out ../wynik-mir23
```
