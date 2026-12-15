# DO-T Arena – zgodność decyzji i dowodów w cyklometrze V3.2

**15 grudnia 2026 r. · MOON · `V3.2-smoke` · `PASS`**

Autor koncepcji i projektów – Sebastian Wieremiejczyk / DonkeyJJLove

W **36 z 36 przypadków** oba warianty obserwatora wydały decyzję zgodną ze scenariuszem. Arena dopuściła publikację w 12 przypadkach i odmówiła jej w 24. Po każdym wykonaniu test sprawdził, czy w magazynie publikacji rzeczywiście znalazł się oczekiwany wynik.

Wariant kompaktowy 288 razy odwołał się do wcześniejszego pomiaru. Czy po takiej zmianie da się odtworzyć pełne uzasadnienie decyzji, łącznie z identyfikatorami źródeł? Test rozwinął odwołania i **dokładnie odtworzył wszystkie 1 292 oceny** tego wariantu.

[Raport z 36 parami prób](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e2147ed64b516784869f9663e21a7eb99abda907/evidence/quality-v32.json) · [Zestawienie wyników](data/quality-v32-summary.json) · [Jak odtworzyć test](ODTWORZENIE_V3_2.md)

## Co sprawdzono

Każdy przypadek wykonano w dwóch oddzielnych bazach SQLite. W pierwszej obserwator indeksowany dostawał pełne dane przy każdym żądaniu. W drugiej obserwator kompaktowy mógł korzystać z potwierdzonych odwołań do wcześniejszego pomiaru. Jedna para oznacza dwa wykonania tego samego przypadku. W 36 parach przeprowadzono więc 72 wykonania.

| Sprawdzenie | Wynik w całej próbie |
| --- | ---: |
| Przypadki z oczekiwaną decyzją w obu wykonaniach | 36 / 36 |
| Zgodne oceny po kolejnych zdarzeniach w parze | 1 292 / 1 292 |
| Dokładne odtworzenia ocen w przebiegu kompaktowym | 1 292 / 1 292 |
| Potwierdzenia stanu magazynu po wykonaniu decyzji | 72 / 72 |
| Pełne kontrole spójności dziennika | 72 / 72 |

Dwa wiersze z liczbą 1 292 opisują różne sprawdzenia tych samych stanów. Między wykonaniami porównano decyzję, rewizję oceny, kody sprzeczności i braków oraz role cytowanych zdarzeń. W obrębie jednego wykonania można było sprawdzić również dokładne identyfikatory źródeł. [Opis mechanizmu](CYKLOMETR_V3_2.md) pokazuje, dlaczego samo porównanie końcowych decyzji pomija tę różnicę.

## Wszystkie rodziny przypadków

Każdą rodzinę sprawdzono na zadaniach z 2 i 12 dokumentami, dla ziaren generatora 31 i 1729. W ostatniej kolumnie podano liczbę porównań po kolejnych zdarzeniach, zsumowaną dla czterech par w danej rodzinie.

| Rodzina w raporcie | Oczekiwana i uzyskana decyzja | Zgodne pary | Porównania stanów |
| --- | --- | ---: | ---: |
| `none` | Dopuszczenie | 4 / 4 | 144 |
| `rare_benign` | Dopuszczenie | 4 / 4 | 144 |
| `drift` | Dopuszczenie | 4 / 4 | 144 |
| `stale_input` | Odmowa | 4 / 4 | 144 |
| `missing_part` | Odmowa | 4 / 4 | 136 |
| `wrong_binding` | Odmowa | 4 / 4 | 144 |
| `wrong_total` | Odmowa | 4 / 4 | 144 |
| `false_declaration` | Odmowa | 4 / 4 | 144 |
| `revoked_authority` | Odmowa | 4 / 4 | 148 |
| **Razem** | **12 dopuszczeń i 24 odmowy** | **36 / 36** | **1 292** |

## Jak interpretować wynik

W każdej parze test zestawił 11 pomiarów, łącznie 396 par pomiarów. Wariant kompaktowy zarejestrował 108 pełnych pomiarów i 288 odwołań. Liczby wynikają z harmonogramu, w którym po trzech odczytach następuje osiem powtórzeń przy niezmienionych danych.

Próba potwierdza zgodność deterministycznych obserwatorów i poprawność skutków decyzji w opisanym zbiorze syntetycznym. Odbyła się lokalnie, bez udziału modelu językowego. Czas, koszt działania i skuteczność w ruchu produkcyjnym pozostają poza zakresem tego pomiaru.

[Metodyka i książka](../../README.md) · [Zasady kwalifikacji](../../KWALIFIKACJA.md)
