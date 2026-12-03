# Pierwsze odtworzenie i brak zapisu stdout

*MIR-V--pierwsza-proba-stdout · część MIR-V.*

## Dlaczego pierwsze odtworzenie V zatrzymało się przed analizą?

Źródło i warunki uruchomienia porównano z procedurą analizy wymagającą pliku runtime.txt. Przy drugim przebiegu przekierowano standardowe wyjście.

Drugi przebieg mógł wykonać analizę i dał wyniki zarejestrowane w manifeście. Pierwszą próbę zachowano jako odkrytą zależność procedury.

![Odczyt osobnej próby dla MIR-V--pierwsza-proba-stdout](pierwsza-proba-stdout-wynik.svg)

## Co sprawdza ta próba

Pierwsze niepowodzenie dotyczy odtworzenia procedury. Nie falsyfikuje wartości wyników drugiego przebiegu.

## Dowód

Twierdzenie `W-MIR-V--pierwsza-proba-stdout` · przebieg `RECHECK-20261203-V` · status `RECOVERY_OBSERVED`.

[opis pierwszego uruchomienia V](../../../REPRODUCIBILITY.md) · `E-MIR-V--pierwsza-proba-stdout-1` · SHA-256 `a1a80c2c85028ad20dd5c7ed4a30ef98d637c4f34ecd27809b711724c6c45ddf`.

[clean_run.steps](../manifest.json) · `E-MIR-V--pierwsza-proba-stdout-2` · SHA-256 `0fe6ddfd554069b39424906c8e022a11d7fefb9afeba4533c6d93651e40be0ce`.

[Badanie nadrzędne](../WRITEUP.md) · [Artykuł z ilustracjami](../../../../../../../artykuły/meta-bom-pakiety-20261203/lustra/README.md) · [Proces badawczy](../../../../../README.md).
