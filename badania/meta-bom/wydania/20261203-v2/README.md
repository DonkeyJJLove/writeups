# Wydanie v2. Modele, M7 i podpisane odczyty portalu

[Pobierz pełny master v2](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v2/META_BOM_MASTER_RESEARCH_20261203_v2.zip) · [Pobierz sumy wydania](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v2/SHA256SUMS.txt) · [Manifest mastera](MASTER.json).

Archiwum ma 549 524 100 bajtów. Jego SHA-256 wynosi `d4ac426be9e6ac8552646d697617cdde543050ae2de73a55addc32e0cf0323c9`. Wewnętrzny manifest wiąże 18 oryginalnych kontenerów z ich rozmiarem i sumą. Są to master v1, M7, trzy zbiory pomiarów portalu we wspólnym pakiecie, ponowna walidacja oraz 14 wydań ilustrowanych do lektury offline. Wewnętrzny master v1 przywraca 70 kart z 12 rodzin. Wcześniejsze archiwa właścicieli mają osobne adresy i sumy.

W [artykule](../../../../artykuły/meta-bom-odczyty-portalu-20261203/) przedstawiono trzy zbiory, których odrębnych kontenerów nie obejmowały indeksy v1. [Powtórne pomiary](../../receipts/20261203-wznowienie/) potwierdziły 24 odtworzenia w zakresie procedur i trzy częściowe. Bezpośrednie sprawdzenie 29 prywatnych woluminów oraz dwóch indeksów potwierdziło tożsamość ich bajtów z pokwitowaniem właściciela.

[Ściągnij wyłącznie dowody portalu](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v2/META_BOM_RESEARCH_20261203_PORTAL-ODCZYTY.zip) · [Ściągnij wyłącznie ponowną walidację](https://github.com/DonkeyJJLove/writeups/releases/download/meta-bom-20261203-v2/META_BOM_RESEARCH_20261203_REWALIDACJA.zip) · [Wszystkie źródła i rozmiary](ELEMENTY.json) · [Znane braki](master/MISSING_ARTIFACTS.json).

Można złożyć identyczne archiwum z tej wersji repozytorium i pobranego mastera v1. Uruchom `python3 zloz_master.py /ścieżka/do/META_BOM_MASTER_RESEARCH_20261203_v1.zip META_BOM_MASTER_RESEARCH_20261203_v2.zip`. Program sprawdza każdą część przed dodaniem. Weryfikacja po rozpakowaniu jest opisana w [REPRODUCTION.md](master/REPRODUCTION.md).

Po publikacji pobrano wszystkie cztery pliki wydania na Linux i Windows MOON. Oba stanowiska potwierdziły SHA-256 i rozpakowały trzy ZIP-y. Sprawdzono publiczne wersje 46 plików z trzech repozytoriów, 74 pozycje w działającej przeglądarce przy szerokości 390 px i po 209 testów kodu na każdym systemie. [Pokwitowanie pobrania, wdrożenia i testów](ODBIOR.json) · [Otwórz potwierdzoną kartę portalu](https://preview-dcfc7772539816cf.up.railway.app/archiwum-badan.html?experiment=PORTAL-137).
