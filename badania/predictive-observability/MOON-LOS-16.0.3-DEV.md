# Dlaczego jest alert, skoro oba modele pokazują „bez wskazań”?

**MOON ŁOŚ 16.0.3 DEV · 16 grudnia 2026 r.** Studium przypadku z syntetycznym przykładem. Uzupełnia [Obserwowalność predykcyjną](./README.md). Książka i jej katalog dowodów zachowują wydanie 1.0.

Operator widzi nowy układ zdarzeń w dwóch kanałach. Otwiera okno obserwacji. Reguła oceny pojedynczej próbki, Bielik i GPT-OSS pokazują „bez wskazań”. Który wynik powinien zakwestionować?

Najpierw warto sprawdzić, o co zapytano. Zapisane głosy dotyczą priorytetu bieżącej próbki. Reguła relacji R1 sprawdza, czy dwa kanały, wcześniej aktywne osobno, pojawiły się razem. Odpowiedź na pierwsze pytanie nie rozstrzyga drugiego. Samo odtworzenie warunku, który wyzwolił alert, wciąż pozostawia otwartą przyczynę zdarzeń w Windows.

## Jedno zdarzenie mniej

W [teście F02](https://github.com/DonkeyJJLove/moon-los/blob/4696e7c26a781ae2274483449f39f4607247af25/test_window_analysis.py) przez 20 okien kanały System i Security są aktywne na zmianę. W dziesięciu oknach System ma jedno zdarzenie, a Security zero. W pozostałych dziesięciu System ma zero, a Security 30. Mediana dla Security wynosi 15. Ani razu nie zaobserwowano obu kanałów aktywnych w tym samym oknie.

W kolejnym oknie System ma jedno zdarzenie, a Security 120. [Reguła skoku](https://github.com/DonkeyJJLove/moon-los/blob/4696e7c26a781ae2274483449f39f4607247af25/alarm12.py) wymaga tu co najmniej 100 zdarzeń i co najmniej ośmiokrotności mediany. Oba warunki zachodzą dokładnie od 120. Równocześnie po raz pierwszy w tym zakresie pojawia się para System i Security.

Zmień w kopii tylko 120 na 119. Wskazanie skoku znika. Wskazanie pary zostaje. Przy pełnym odczycie z zerem zdarzeń Security znikają obie podstawy. Kiedy zabraknie odczytu Security, jego licznik staje się nieznany. Z kolei luka w Application pozostawia obie oceny System i Security bez zmian. Tak można sprawdzić, który wniosek rzeczywiście zależy od danego pomiaru.

Liczby dotyczą ćwiczenia. Próg 120 wynika z jego historii. Nie jest uniwersalną granicą zagrożenia.

## Droga od sprawy do dowodu

W Alertach albo w Zero-Day Hunter wybierz wskazanie i otwórz **Analizuj okno**. W **Oknach obserwacji** przejdź od wniosku do danych i czasu, a potem do relacji. Zestaw **Ślad alertu** z **Pełnym grafem**. Zaznacz interesujący obiekt i odszukaj jego identyfikator w logu. W **Regułach i porównaniu** odtwórz zmianę jednego wejścia. Wróć do właściwej sprawy, zanim zapiszesz wyjaśnienie. W tym samym oknie mogą wystąpić różne sprawy.

[Rekord analizy](https://github.com/DonkeyJJLove/moon-los/blob/4696e7c26a781ae2274483449f39f4607247af25/window_analysis.py) pozwala odróżnić wiedzę dostępną przy ocenie od późniejszego uzupełnienia. W teście F03 po odmowie dostępu następują trzy pełne odczyty. Usunięcie późniejszych okien z kopii testowej nie zmienia skrótu pierwotnego wyniku. Potwierdzenie powrotu odczytu wymaga kolejnych indeksów i rosnących czasów z odstępami do 90 sekund. Nie wyjaśnia wcześniejszej luki ani nie zamyka sprawy.

To przykład metaniezmiennika. Każde wyjaśnienie historyczne ma opierać się na dowodach dostępnych do wskazanej chwili. Późniejsze ustalenie może zmienić decyzję operatora, ale nie może przepisać pierwotnej oceny. Druga projekcja tego samego pomiaru również nie zwiększa liczby niezależnych źródeł.

## Granice obserwacji

[Warstwy L1–L7](https://github.com/DonkeyJJLove/moon-los/blob/4696e7c26a781ae2274483449f39f4607247af25/test_layers.py) pomagają rozpoznać, którego świadectwa brakuje. W tej wersji przypadki L1–L4 sprawdzono na danych syntetycznych. Nie podłączono czujników fizycznych ani źródeł topologii, tras i przepływów. Lokalne dane częściowo opisują sesję obserwatora w L5, przejście od agregatów do ich prezentacji w L6 i lokalny rejestr operacji w L7. Wspólna minuta nie ustala kolejności zdarzeń, tożsamości procesu ani związku przyczynowego.

W [porównaniu hipotez](https://github.com/DonkeyJJLove/moon-los/blob/4696e7c26a781ae2274483449f39f4607247af25/test_hypotheses_v2.py) dwa modele mogą otrzymać ten sam zestaw dowodów niezależnie od siebie. Ten etap wymaga decyzji operatora i zatwierdzonego, zatrzymanego archiwum. Weryfikacja obejmuje między innymi identyfikator, typ i wartość przywołanego dowodu. Gdy oba modele odwołają się do tego samego nieistniejącego obiektu, oba uzasadnienia trzeba odrzucić. Taki test sprawdza weryfikator. Przydatność podpowiedzi dla człowieka wymaga odrębnego pomiaru.

## Co sprawdzono w wydaniu DEV

Dla kodu 16.0.3 DEV na Windows przeszło 261 testów jednostkowych. Automatyczna kontrola objęła 270 kombinacji układu przy 96 DPI. W [próbie aktualizacji](https://github.com/DonkeyJJLove/moon-los/blob/4696e7c26a781ae2274483449f39f4607247af25/test_upgrade16.py) sprawdzano mechanizm podmiany plików. W osobnym ćwiczeniu na syntetycznej historii po przejściu z 16.0.2 do 16.0.3 i powrocie starsza wersja odczytała obie notatki tej samej sprawy i drugą rewizję wzorca.

Pozostają otwarte odbiór przez operatora, porównanie użyteczności hipotez obu modeli i osobna próba trwałości przez 72 godziny po aktualizacji. Wyników tego ćwiczenia nie można przenosić na inne projekty ani interpretować jako miary wykrywania zagrożeń.

[Instrukcja operatora](https://github.com/DonkeyJJLove/moon-los/blob/4696e7c26a781ae2274483449f39f4607247af25/docs/operator.md#analiza-okna) · [Warunki walidacji](https://github.com/DonkeyJJLove/moon-los/blob/4696e7c26a781ae2274483449f39f4607247af25/docs/walidacja.md) · [Kod wydania DEV](https://github.com/DonkeyJJLove/moon-los/tree/4696e7c26a781ae2274483449f39f4607247af25)
