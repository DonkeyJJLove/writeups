# R21 — bramka manifestu

Katalog zawiera wyłącznie publiczny kontrakt techniczny przygotowania badania
R21. Nie zawiera wyniku R21 ani operacyjnych danych MOON.

`tools/validate_r21_manifest.py` sprawdza, czy przed walidacją zamrożono cztery
ramiona, niezależne sesje lub scenariusze, pełny wektor kosztu, kolejność,
ziarna, modele, tor OpenTelemetry z równoważnym analitykiem oraz statystykę i
progi z protokołu 0.2. Manifest kwalifikacyjny bez co najmniej 400 jednostek
końcowych albo z etykietą końcową w wejściu jest odrzucany.

Manifest 1.2 additionally pins a separate audit report for how independent
sessions/scenarios were defined and separated across splits. The gate checks
the digest shape; an independent review verifies the report's content.

Manifest 1.1 binds a SHA-256 digest of the validation-selection summary and
requires a blinded independent-adjudicator attestation digest. The gate checks
these fields' structure and consistency; an external audit must verify the
referenced summary and attestation contents before the study starts.

Plik `tests/fixtures/r21-manifest.synthetic.json` służy wyłącznie do testu
mechanizmu. Wymaga jawnej opcji `--allow-synthetic`; bez niej nie przechodzi
bramki. Jego identyfikatory, sumy i limity nie mogą zostać użyte jako manifest
badania.

Przykład kontroli technicznej:

```console
python tools/validate_r21_manifest.py --allow-synthetic tests/fixtures/r21-manifest.synthetic.json
python -m unittest discover -s tests -p "test_r21_manifest.py"
```

Rzeczywisty manifest R21 należy opublikować dopiero po przypięciu kodu,
materiału, budżetu i obrazu OpenTelemetry. Jego pozytywna walidacja zezwala
jedynie na rozpoczęcie zamrożonego badania; nie jest dowodem przewagi.
