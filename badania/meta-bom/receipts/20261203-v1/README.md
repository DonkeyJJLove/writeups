# Pokwitowania archiwum z 3 grudnia 2026 r.

Z publicznego wydania pobrano wszystkie 14 opublikowanych plików. Każdy odczyt obejmował wszystkie bajty. Pliki miały łącznie 1 095 600 517 B. Rozmiary i SHA-256 po pobraniu były zgodne z lokalną kopią źródłową oraz metadanymi GitHuba. Liczba bajtów obejmuje dwie formy dystrybucji tych samych badań, zbiorczą i tematyczną.

[Pokwitowania dla każdego pliku](RELEASE_DOWNLOADS.json) · [17 sprawdzonych archiwalnych plików źródłowych](HISTORICAL_DOWNLOADS.json) · [Kontrola CRC, pełnego rozpakowania i skrótów](ZIP_VALIDATION.json) · [Reprodukcja etapu XXIV z pakietu zbiorczego](MASTER_REPRODUCTION.json)

Sekcję archiwum z repozytorium transakcyjnego sprawdzono w Chromium i w Chrome na Windows MOON. Test przeszedł przez 70 pozycji rejestru. Sprawdzono adres bezpośredni, pobieranie pakietu, wyświetlanie SHA-256, odsyłacz do modelu i układ na ekranie o szerokości 375 pikseli. Dziesięć testów regresji portalu przeszło na obu stanowiskach. Test MOON wymagał odtworzenia oryginalnych bajtów zamrożonego JSON z Git, ponieważ pierwszy checkout zastosował CRLF. Odczyty opisują uruchomienia na stanowiskach testowych.

[Wyniki interfejsu](PORTAL_TESTS.json) · [Kod sekcji portalu](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/tree/88ed6c5fc8f9be5d8d7f34c9a283cea131f1b89b/portal/static) · [Katalog badań](../../stages/20261203/) · [Wydanie](https://github.com/DonkeyJJLove/writeups/releases/tag/meta-bom-20261203-v1)

## Odbiór publicznej VM Railway

3 grudnia 2026 r. na istniejącej VM przełączono wydanie `ddb21ae2afa7d5e6` na `88ed6c5fc8f9be5d`. Każdy z sześciu opublikowanych plików został pobrany z publicznego adresu HTTPS osobno na MOON i na drugim stanowisku. Wszystkie dwanaście skrótów odpowiadało plikom zatwierdzonego commitu. Oba stanowiska odczytały działające API. Chrome na MOON wybrał kolejno wszystkie 70 rekordów z publicznej strony, otworzył etap XXIV na ekranie 375 pikseli i przeszedł do modelu relacji.

[Archiwum na Railway](https://preview-dcfc7772539816cf.up.railway.app/archiwum-badan.html) · [Pokwitowanie wdrożenia i obu odczytów](RAILWAY_PUBLIC.json)

## Zachowane próby M7 i materiał roboczy MOON

W dwóch wcześniej zatrzymanych kampaniach pokwitowania dokumentują odpowiednio 15 360 zatwierdzonych przypadków pierwszej kohorty oraz 14 336 przypadków sprawdzonych w przyjętym zakresie kohorty v3. Raport odrębnej próby godzinowej podaje 8 788 096 pełnych przejść M7. Komparator wykonał 2 000 000 000 porównań na korpusie wejściowym. Każda liczba ma własną jednostkę i źródło. Obecny audyt ponownie pobrał wszystkie 169 plików z trzech opublikowanych katalogów właściciela, łącznie 28 817 231 B. Rozmiar i SHA-256 każdego odczytu zgadzały się z utrwalonym obiektem Git.

[Zatrzymana pierwsza kohorta](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/ddb21ae2afa7d5e68ef5b4dc46860e09307adb73/walidacja/pelna-2mld/pierwsza-kohorta-po-stop.json) · [Zatrzymana kohorta v3](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/ddb21ae2afa7d5e68ef5b4dc46860e09307adb73/walidacja/pelna-2mld/kohorta-v3-po-stop.json) · [Raport właściciela](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/ddb21ae2afa7d5e68ef5b4dc46860e09307adb73/walidacja/pelna-2mld/PUBLIKACJA.md) · [Pełny rejestr 169 plików](CANONICAL_MOON_FILES.json)

Na MOON zinwentaryzowano dodatkowo 8 563 ścieżki w dwóch zbiorach materiału roboczego. Ich łączny rozmiar przed rozliczeniem duplikatów wyniósł 86 970 416 056 B. Po deduplikacji wewnątrz każdego zbioru fizycznie zapisano 65 750 389 985 B obiektów w 29 prywatnych woluminach ZIP. Każdy obiekt rozpakowano na dysk i porównano jego SHA-256 z oryginałem. Dwa indeksy prywatne wskazują ścieżki pochodzenia i woluminy. Dla 142 ścieżek z ograniczeniami odnotowano skrót i miejsce przechowywania u właściciela. Osiemnaście wystąpień plików powiązano z identycznymi bajtowo plikami sprawdzonych wydań historycznych. Osobne pokwitowanie obejmuje pierwszy prywatny pakiet z materiałami rozmów i laboratorium.

[Pokwitowania archiwów prywatnych bez danych źródłowych](PRIVATE_PRESERVATION.json)
