# Odtworzenie poza siecią

W pustym katalogu rozpakuj pakiet PORTAL-ODCZYTY. Sprawdź każdy wpis pliku SHA256SUMS.txt poleceniem `sha256sum -c SHA256SUMS.txt`. W środowisku Python 3.12 z cryptography 50.0.0 uruchom `python odtworz.py`. Weryfikator porówna wynik z results/odczyty.json. Wszystkie trzy oryginalne ZIP-y, katalogi, publiczne piny i wymagane moduły weryfikacji znajdują się w pakiecie. Test wykonano bez połączenia z demonstratorem.

Jednostkami są odpowiednio sprawa, przebieg i sprawa. Dla kontroli nawigacji porównujemy pobrane wyzwanie, identyfikator, podpis i liczbę wpisów z archiwalnym manifestem. Dla płatności używany jest świadek właściciela, dla wydania pliku weryfikator podpisanej odpowiedzi i dokumentów.
