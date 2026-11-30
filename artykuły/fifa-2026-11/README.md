# FIFA. Kto ma prawo odczytać dokument?

30 listopada 2026 r. · Analiza incydentu i próba w laboratorium Meta-SBOM

25 listopada 2026 r. rzecznik FIFA potwierdził w wypowiedzi dla *The Record*, że w wyniku cyberataku osoby nieuprawnione uzyskały dostęp do części danych osobowych i biznesowych federacji. Grupa Handsome Boy Hacking Club twierdziła, że przejęła ponad 12 GB. FIFA potwierdziła sam dostęp. W swojej wypowiedzi nie określiła rozmiaru zbioru. Dzień później Dale Johnson z BBC Sport podał, że napastnicy podszywali się pod pracowników. Publiczne relacje pozostawiają otwarte pytanie, jakie konto, żądanie lub decyzja umożliwiły odczyt konkretnego dokumentu.

Przypadek trafił do katalogu ze względu na to, **kto uzyskał dostęp**. Nawet gdyby liczba 12 GB okazała się błędna, potwierdzenie federacji wystarcza do stwierdzenia, że dane stały się dostępne dla kogoś spoza kręgu uprawnionych. W tym sensie doszło do naruszenia semantyki procesu. Zgoda na udostępnienie informacji ma znaczenie tylko w odniesieniu do określonego odbiorcy, zasobu i zakresu. Publiczne źródła pozwalają wskazać naruszoną regułę. Nie pozwalają odtworzyć chwili, w której zawiodła kontrola.

W laboratorium tę regułę można sprawdzić na jednej dyspozycji. Właściciel zezwala Czytelnikowi Alfa na odczyt metadanych fikcyjnego dokumentu A17. Tytuł ćwiczenia mieści się w zakresie zgody. Treść całego dokumentu, metadane dokumentu B42 oraz wydanie tych samych metadanych Czytelnikowi Beta wykraczają poza nią. Każda z tych zmian osobno wystarcza do odmowy. Szczególnie istotny jest przypadek, w którym żądanie nadal wskazuje Alfę, ale modelowana obserwacja tożsamości odbiorcy wskazuje Betę. Samo ponowne przeczytanie poprawnie wypełnionego żądania nie ujawniłoby tej różnicy.

Dla każdego z trzech pól wykonano pięć prób. Zgodność mandatu, żądania i obserwacji dawała zgodę. Zmiana w żądaniu lub rozbieżność ujawniona przez obserwację dawała odmowę. Przy braku obserwacji albo zastąpieniu jej kopią deklaracji wykonawcy system wstrzymywał wydanie. Decyzja zapadała przed przekazaniem danych klientowi. Po zatwierdzeniu zapisu osobne połączenie SQLite odczytywało zezwolenie dla danej próby, a klient HTTP sprawdzał bajty, które rzeczywiście otrzymał. Te dwa pomiary odpowiadają na różne pytania. Pusty rejestr sam w sobie nie wyklucza przecież, że aplikacja mimo to wysłała dane.

**W 3 z 15 prób klient otrzymał po 56 bajtów metadanych UTF-8**, a w rejestrze pojawiło się po jednym zezwoleniu. Sześć odmów i sześć wstrzymań pozostawiło rejestr pusty dla każdej z tych prób. Klient nadal otrzymał raport z decyzją, ale w żadnej z tych dwunastu odpowiedzi nie było treści metadanych A17. W publicznym laboratorium można to powtórzyć. Po otwarciu karty FIFA wystarczy przejść do modelu, wybrać badaną relację i nacisnąć „Porównaj 5 wariantów”.

Tożsamości, dokument i obserwacje w eksperymencie są syntetyczne. Rzeczywiste były zapis i odczyt w testowej bazie oraz przesłanie odpowiedzi HTTP. Model pokazuje, jak sprawdzić odbiorcę, dokument i zakres **przed ujawnieniem**, a po decyzji ustalić, czy klient otrzymał wyłącznie dozwoloną treść. Ocena, czy taka kontrola zatrzymałaby historyczny incydent, wymagałaby ustalenia rzeczywistej drogi wydania danych w FIFA oraz źródła, które mogło wtedy niezależnie potwierdzić tożsamość odbiorcy.

## Źródła i materiały do odtworzenia

Jonathan Greig, *The Record*, 25 listopada 2026 r. Wypowiedź rzecznika FIFA i osobno przytoczona deklaracja grupy o rozmiarze danych. [FIFA says hackers accessed ‘limited set of personal and business information’](https://therecord.media/fifa-data-breach-limited)

Dale Johnson, BBC Sport, 26 listopada 2026 r. Ustalenia redakcji dotyczące podszywania się pod personel. [Fifa confirms internal data stolen in cyber attack](https://www.bbc.co.uk/sport/football/articles/crd61nvg4d84o)

Laboratorium incydentów Meta-SBOM. [Karta FIFA ze źródłami](https://preview-dcfc7772539816cf.up.railway.app/incydenty.html?case=fifa-dostep) · [Wykonywalny model dostępu](https://preview-dcfc7772539816cf.up.railway.app/relacje.html?case=fifa-dostep)

Meta-BOM AI Transactions, wersja `6769d55`. [Reguła decyzji i wydania danych](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/6769d55ca50f97024f709987323dacc5bb294343/portal/relation_lab.py) · [Test bajtów odebranych przez klienta](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/6769d55ca50f97024f709987323dacc5bb294343/portal/test_read_disclosure.py) · [Test odczytu rejestru](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/blob/6769d55ca50f97024f709987323dacc5bb294343/portal/test_relation_lab.py)
