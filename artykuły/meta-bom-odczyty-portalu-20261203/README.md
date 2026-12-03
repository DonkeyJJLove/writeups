# Co potwierdzają podpisy w archiwum portalu Meta-BOM?

29 listopada demonstrator zapisywał dyspozycje, decyzje i odczyty skutków. W czasie konsolidacji 3 grudnia znaleźliśmy trzy oryginalne ZIP-y w repozytorium transakcji. Ich skrótów nie było w manifeście etapu v1 ani w indeksie zewnętrznych archiwów. Sprawdziliśmy ich bajty i ponownie wykonaliśmy weryfikację podpisanych zapisów poza siecią.

Podpisany odczyt zgadza się z oczekiwanym rozstrzygnięciem w 38 sprawach. W 36 świadek potwierdził blokadę, w dwóch dopuszczony skutek. W jednej z dopuszczonych spraw wystąpiło ponowienie. Zestaw obejmuje 24 karty i 14 osobnych prób wariantów. Odmowa i brak wpisu mają inne znaczenie dowodowe niż sam komunikat interfejsu.

W 137 przebiegach obejmujących 84 karty oraz kontrole odczytano 139 identyfikatorów spraw. Weryfikator sklasyfikował 133 przebiegi jako zablokowane i cztery jako potwierdzone. W historii decyzji odczytał sześć zapisów COMMITTED i jedno ponowienie REPLAY. Liczba spraw jest większa od liczby przebiegów, ponieważ wariant powtórzonej faktury obejmuje osobny wcześniejszy przypadek. Sto przebiegów dotyczyło transakcji finansowych, a 37 odczytu zasobu.

Dwie pary obejmują wydanie pliku i płatność. W każdej parze zgodna dyspozycja pozostawiła jeden wpis, a zmieniona zero. Wszystkie cztery zachowane odpowiedzi zweryfikowano z przypisanym identyfikatorem i wyzwaniem. Podpis chroni treść odpowiedzi i pozwala powiązać ją z konkretną próbą. Zakotwiczenie w kluczu pobranym osobno od archiwum jest założeniem tego pomiaru.

![Osobne mianowniki trzech zbiorów odczytów](rozstrzygniecia.svg)

Każdy panel ma własną skalę. PORTAL-38 i PORTAL-NAV4 liczą sprawy, PORTAL-137 liczy przebiegi. Źródłem wykresu są wyniki wywołania weryfikatorów. Odczyt offline sprawdza dowody z demonstratora z 29 listopada. Nie odtwarza dawnej sesji HTTP ani przebiegu przeglądarki. Dane nie mierzą częstości zdarzeń ani skuteczności ochrony u podmiotów z katalogu.

[Wyniki trzech weryfikacji](../../badania/meta-bom/walidacje/20261203-portal/ODCZYTY.json) · [Karty i pakiet źródłowy](../../badania/meta-bom/walidacje/20261203-portal/) · [Źródło i klucze publiczne](https://github.com/DonkeyJJLove/meta-bom-ai-transactions/tree/148783ada725bef4f0802330ceeee9dd5cd54694/portal/walidacja-incydenty)
