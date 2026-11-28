# Ślepy benchmark SPECTRA × TIGER × LION

**Data:** 27 listopada 2026 r.  
**Środowisko:** własny host `LION-AUTH-LAB`; snapshot `DonkeyJJLove/ai_platform` (source_head `743cb77bdcc798dcb2d57e7dd389bd763ba81f41`).  
**Klasa badania:** syntetyczny test mutacyjny istniejących kontraktów LION, etykiety mutacji ukryte przed zamrożonym zestawem testów. Nie jest to zewnętrzny, podwójnie ślepy benchmark ani test DWP.

## Metodologia

Przed oceną zamrożono pięć istniejących modułów testowych (52 testy, baza 52/52 PASS). Automatycznie wybrano 64 warunki `if`, których gałąź zawiera operację `raise`, w czterech modułach bezpieczeństwa. Dla każdej pozycji utworzono trzy niezależnie uruchamiane warianty: (1) pominięcie warunku ochronnego przez `False`, (2) nadmierną blokadę przez `True`, (3) kontrolę semantycznie równoważną przez `True and warunek`. Każdy wariant wykonano w osobnym procesie na zamrożonych testach. Zestaw testowy nie otrzymał etykiet wariantów. Mutacje kodu następowały wyłącznie w pamięci, bez zapisu plików źródłowych.

## Wyniki

| Kategoria | Wykryto lub poprawnie zaakceptowano | Odsetek | 95% przedział Wilsona |
|---|---:|---:|---:|
| Pominięcie ochronnego warunku | 17/64 | 26,6% | 17,3–38,5% |
| Nadmierna blokada | 62/64 | 96,9% | 89,3–99,1% |
| Wszystkie mutacje potencjalnie wadliwe | 79/128 | 61,7% | 53,1–69,7% |
| Kontrole równoważne poprawnie zaakceptowane | 64/64 | 100,0% | 94,3–100% |

**Łącznie: 192 przypadki. Błędy harnessu: 0. Zarejestrowane próby połączeń sieciowych: 0. Zmiany w źródłach: brak.**

### Podział na moduły

| Moduł | Wykrytych mutacji | Odsetek | Kontrole poprawne |
|---|---:|---:|---:|
| Mediation Falsification | 20/30 | 66,7% | 15/15 |
| Runtime Currentness | 16/28 | 57,1% | 14/14 |
| Runtime Execution | 34/54 | 63,0% | 27/27 |
| Runtime Reconciliation | 9/16 | 56,2% | 8/8 |

## Przykładowe mutacje, które przetrwały

| Obszar | Warunek, którego usunięcia nie wychwyciły zamrożone testy |
|---|---|
| Przynależność powierzchni | `surface not in inventory.surfaces` |
| Dowód obserwacji | `not receipt.observed_events` |
| Spójność operacji i zasobu | `(op.action, op.path) != (self._e.action_class, self._e.resource)` |
| Wiązanie payloadu | `request.payload_digest != effect.payload_digest` |
| Powiązanie tożsamości | `request.runtime_identity_digest != admission.runtime_identity_digest ...` |
| Obserwowalność i uprawnienia | `obs == 'LOST' or not authority_contains(...)` |
| Tożsamość weryfikatora | `actual != observer_trust.binding()` |

To nie jest lista potwierdzonych luk. W przypadku co najmniej części warunków kolejne zabezpieczenia uniemożliwiają nieuprawniony efekt (wcześniej sprawdzono to dla `surface not in inventory.surfaces`). Wynik mierzy *czułość testów na mutacje*, a nie powodzenie penetracji.

## Wniosek naukowy

W tych konkretnych testach wykrywalność sztucznie wprowadzanych błędów była silnie asymetryczna: nadmierna blokada była wykrywana znacznie częściej niż pominięcie jednej kontroli bezpieczeństwa. Jest to hipoteza robocza do dalszych testów współdziałania i redundancji bramek, a nie dowód możliwej do wykorzystania podatności lub kaskady w DWP.

Nie można z tych liczb wyprowadzić procentowego prawdopodobieństwa wykrycia nieznanego zero-day ani skuteczności ataku na rzeczywisty system. Badane były testy kontraktów LION, a nie oryginalny autonomiczny silnik mutatorów SPECTRA/TIGER. Przedziały Wilsona są opisowe, ponieważ mutacje tego samego kodu nie są niezależnymi losowaniami z populacji rzeczywistych podatności.

## Integralność i powtarzalność

Hash zestawu plików źródłowych i testowych: `716c2ef77ebfcbf4c81a6970535af80ecd73c12b476f2cab6667797d6d9cc936`. Seed enumeracji: `2601127`. SHA-256 poszczególnych dziewięciu plików oraz szczegóły procedury znajdują się w towarzyszącym pliku JSON. Operacje odbyły się na wersji hosta zadeklarowanej w lokalnym manifestie, nie na poświadczonym aktualnym HEAD repozytorium. Czas przebiegu: 25,786 s.

**Źródła implementacji:** https://github.com/DonkeyJJLove/ai_platform/blob/master/cyber_lion/enterprise/mediation_falsification.py ; https://github.com/DonkeyJJLove/ai_platform/blob/master/cyber_lion/tests/test_mediation_falsification.py
