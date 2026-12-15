# Jak odtworzyć wynik cyklometru V3.2

[Raport z MOON](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e2147ed64b516784869f9663e21a7eb99abda907/evidence/quality-v32.json) zawiera 36 par przypadków, wyniki kontroli i skróty plików źródłowych. Do powtórzenia testu wystarczy Python 3.11 lub nowszy w systemie Linux albo WSL. Skrypt tworzy dwie tymczasowe bazy SQLite i działa lokalnie bez usług sieciowych oraz modeli językowych.

## 1. Przygotuj źródła

Umieść obok siebie katalogi [do-t-predictive-defense-arena](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/tree/e2147ed64b516784869f9663e21a7eb99abda907) i [ai-observability-cyclometer](https://github.com/DonkeyJJLove/ai-observability-cyclometer/tree/3e21bdcdbb9c58daccd636b3f7d1b37d6b40dfeb) w podanych rewizjach. Otwórz terminal w katalogu Areny. Pierwsze polecenie sprawdzi, czy plik z wynikiem odniesienia ma taką samą sumę SHA-256 jak w [zestawieniu](data/quality-v32-summary.json).

```bash
sha256sum evidence/quality-v32.json
```

Oczekiwana suma pliku z MOON wynosi `29091bcb2ea1b7ca8c305c921599f455eb0935735e87a0a657f8070018fbd59b`.

## 2. Uruchom test

Zapisz wynik pod nową nazwą. [Skrypt](https://github.com/DonkeyJJLove/do-t-predictive-defense-arena/blob/e2147ed64b516784869f9663e21a7eb99abda907/scripts/quality_smoke.py) tworzy plik dopiero po przejściu wszystkich kontroli i chroni istniejące pliki przed nadpisaniem.

```bash
python3 -B scripts/quality_smoke.py --aioc ../ai-observability-cyclometer --report quality-local.json
```

W odpowiedzi odszukaj `status` równy `PASS`. W sekcji `checks` powinno być 36 par, 396 par pomiarów, 1 292 porównania stanów i tyle samo dokładnych odtworzeń. W każdym z 72 wykonań test weryfikuje skutek decyzji i sprawdza cały dziennik.

## 3. Porównaj wszystkie przypadki z raportem z MOON

Każde uruchomienie nadaje zdarzeniom własne identyfikatory. Przez to różnią się skróty dzienników i manifestów. Poniższe polecenie sprawdza integralność każdego manifestu osobno. Następnie porównuje źródła, plan, liczniki i wszystkie pary łącznie ze skrótami sekwencji ocen.

```bash
python3 -B - <<'PY'
import hashlib
import itertools
import json
from pathlib import Path

def read_report(path):
    report = json.loads(Path(path).read_text(encoding="utf-8"))
    manifest = report["manifest"]
    raw = json.dumps(manifest, ensure_ascii=False, sort_keys=True,
                     separators=(",", ":"), allow_nan=False).encode()
    if hashlib.sha256(raw).hexdigest() != report["manifest_sha256"]:
        raise SystemExit(f"Niespójny manifest w {path}")
    if report["status"] != "PASS":
        raise SystemExit(f"Sprawdź status w {path}")
    plan = list(itertools.product(report["sizes"], report["families"], report["seeds"]))
    rows = [(c["documents"], c["fault"], c["seed"]) for c in manifest["cases"]]
    if rows != plan or len(set(rows)) != 36:
        raise SystemExit(f"Niepełny lub inny plan w {path}")
    fields = ("verdict", "published", "prefixes", "paired_decisions_sha256")
    decisions = [tuple(c[k] for k in fields) for c in manifest["cases"]]
    return (report["schema"], report["trial"], report["scope"], report["checks"],
            manifest["source_sha256"], plan, decisions)

if read_report("quality-local.json") != read_report("evidence/quality-v32.json"):
    raise SystemExit("Raporty różnią się. Sprawdź źródła, plan, liczniki i pary.")
print("Zgodne źródła, plan, liczniki i przebieg decyzji we wszystkich 36 parach.")
PY
```

Aby prześledzić konkretny przypadek, w `manifest.cases` odszukaj jego rodzinę (`fault`), liczbę dokumentów (`documents`) i ziarno (`seed`). Pole `verdict` podaje ocenę końcową, `published` wskazuje wynik publikacji, a `prefixes` liczbę porównanych stanów. Na przykład dla `missing_part`, 2 dokumentów i ziarna 31 raport zawiera `deny`, `false` i 24 stany.

[Wyniki wszystkich rodzin](README.md) · [Jak obserwator sprawdza powiązania](CYKLOMETR_V3_2.md)
