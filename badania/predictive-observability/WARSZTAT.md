---
method_id: predictive-observability
version: "1.0"
status: "specyfikacja do implementacji i kwalifikacji"
date: "2026-12-14"
scope: "lokalny eksport badawczy"
---

# Warsztat projektowania śladu informacyjnego

Ten warsztat służy do przygotowania konkretnego procesu do analizy przez obserwatora o ograniczonym budżecie. Wynikiem pracy jest zestaw wypełnionych kart, projekt instrumentacji, kontrakt reprezentacji i plan kwalifikacji. Dokument opisuje lokalny eksport badawczy dla projektów wskazanych na końcu. Zapisy projektowe wymagają implementacji i pomiaru, zanim staną się opisem działającego systemu.

Najpierw przeczytaj [metodologię](METODOLOGIA.md). Kryteria porównań, podziały danych i sposób rozstrzygnięcia przewagi opisuje [kwalifikacja](KWALIFIKACJA.md). [Indeks pakietu](README.md) określa zakres wspólnej metody. Karty można przechowywać jako pliki YAML przy eksperymencie, zachowując identyfikatory, historię zmian i odwołania do dowodów.

## Zasada prowadzenia kart

Każde twierdzenie otrzymuje stan epistemiczny. **Zadeklarowane** oznacza oświadczenie aktora lub wymaganie projektu. **Zmierzone** oznacza zapis określonego instrumentu z opisem jego zakresu. **Potwierdzone** oznacza przejście wskazanej procedury weryfikacji na dostępnych dowodach. **Prognozowane** oznacza wynik wydany przed obserwacją rozstrzygającą. Potwierdzenie podpisu potwierdza własność podpisu; nie przenosi automatycznie tego statusu na prawdziwość wszystkich deklaracji emitenta.

Przy twierdzeniu zapisujemy także źródło, czas pozyskania i granicę ważności. Późniejsze potwierdzenie może zmienić dzisiejszą ocenę przebiegu, lecz nie dowodzi, że odpowiednie dane były dostępne wczoraj przed decyzją. Zachowujemy osobno czas zdarzenia, udostępnienia dowodu i wykorzystania go przez obserwatora.

## Karta 1. Proces

Wybierz jeden proces i jeden obserwowalny rezultat. Określ wejścia, rozgałęzienia, agregacje i punkt rzeczywistego skutku. Manifest oczekiwanego zakresu musi powstawać z wiedzy o zadaniu, a nie wyłącznie ze zbioru komunikatów, które przypadkiem dotarły. W przeciwnym razie brakujący element znika również z definicji kompletności.

```yaml
process_id: UZUPELNIJ
owner_role: UZUPELNIJ
start_event: UZUPELNIJ
effect_receipt: UZUPELNIJ
input_objects_and_versions: []
expected_scope_manifest: null
split_and_join_rules: []
retry_and_generation_rules: []
latest_useful_decision_point: UZUPELNIJ
cost_boundary: UZUPELNIJ
```

Karta jest gotowa, kiedy można wskazać początek pojedynczego wykonania, właściwy mianownik jego oceny i niezależnie od komunikatu aplikacji ustalić, jaki skutek rzeczywiście wystąpił. Jeżeli takie źródło prawdy nie istnieje, oznacz to jako pierwszą lukę instrumentacji.

## Karta 2. Pytanie operacyjne

Zapisz pytanie, którego odpowiedź zmienia sposób postępowania. Dobry wynik określa stan, zakres zależności, brakujące fakty i następny potrzebny pomiar. Rozróżnij odpowiedź błędną od poprawnego stwierdzenia, że materiał nie wystarcza. Użyteczność tego ostatniego zależy od terminu i możliwości uzupełnienia danych.

```yaml
question_id: UZUPELNIJ
process_id: UZUPELNIJ
question: UZUPELNIJ
answer_domain: [zgodne, niezgodne, nierozstrzygniete]
required_scope_output: UZUPELNIJ
action_supported_by_answer: UZUPELNIJ
ground_truth_source: UZUPELNIJ
decision_deadline: null
wrong_answer_cost: null
late_answer_cost: null
validity_conditions: []
```

Nie łącz różnych pytań jednym wskaźnikiem trafności. Poprawne wykrycie rozbieżności, prawidłowe wskazanie dotkniętych wyników i dobór następnego odczytu mają osobne odpowiedzi referencyjne. Pytanie o pochodzenie artefaktu nie jest automatycznie pytaniem o aktualną dopuszczalność jego publikacji.

## Karta 3. Para nierozróżnialna

Przygotuj dwa kontrolowane przebiegi własnego procesu, które wymagają różnych odpowiedzi na to samo pytanie. Porównaj cały materiał rzeczywiście dostępny obserwatorowi do wybranego momentu. Jeżeli już zawiera rozstrzygającą różnicę, problem dotyczy jej wykorzystania. Jeżeli jej nie zawiera, potrzebny jest dodatkowy pomiar.

```yaml
pair_id: UZUPELNIJ
question_id: UZUPELNIJ
history_a_reference: UZUPELNIJ
history_b_reference: UZUPELNIJ
observation_cutoff: UZUPELNIJ
visible_inputs_equal: null
comparison_evidence: null
correct_answer_a: UZUPELNIJ
correct_answer_b: UZUPELNIJ
smallest_known_distinguishing_fact: UZUPELNIJ
```

Równość wejść musi być sprawdzalna, na przykład przez zapis obu prefiksów i porównanie pól udostępnianych modelowi. Sama podobna kolejność komunikatów nie wystarcza. Zachowaj również przypadki, w których nowy pomiar niczego nie rozdzielił; są użyteczne przy eliminowaniu niepotrzebnej instrumentacji.

## Karta 4. Fakt i źródło

Określ komponent, który może wiedzieć o fakcie w chwili jego powstania. Router zna trasę żądania, wykonawca zna użyte wejście, a punkt zatwierdzenia zna zaakceptowany skutek. Łączenie tych informacji wymaga jawnych referencji. Zapis pochodzący z jednego źródła nie staje się niezależnym potwierdzeniem przez skopiowanie do drugiego pliku.

```yaml
fact_id: UZUPELNIJ
claim: UZUPELNIJ
epistemic_state: zadeklarowane
producer_identity: UZUPELNIJ
instrument_and_scope: UZUPELNIJ
object_id: UZUPELNIJ
object_version: null
measured_at: null
available_to_observer_at: null
evidence_reference: null
verification_procedure: null
trust_assumptions: []
```

Wskaż, czy źródło poświadcza zamiar, próbę wykonania, odczyt, wynik obliczenia czy zatwierdzony efekt. To różne fakty. Gdy brakuje dowodu prawdziwości treści, zachowaj status deklaracji nawet wtedy, gdy pochodzenie komunikatu zostało poprawnie uwierzytelnione.

## Karta 5. Kontrakt obserwacji

Kontrakt ustala, kiedy odczyt jest kompletny i aktualny dla danego pytania. Jeżeli argument braku zmiany opiera się na wersjonowaniu stanu, token generacji musi pochodzić z wiarygodnej, aktualnej ścieżki źródłowej i obejmować wszystkie zależności istotne dla twierdzenia. Inne domeny, w tym pomiary fizyczne, wymagają własnego świadectwa aktualności z jawnym zakresem i ograniczeniami. Sama pamięć obserwatora, podpis starego komunikatu lub brak nowych wpisów nie poświadczają braku zmiany.

```yaml
observation_id: UZUPELNIJ
schema_version: UZUPELNIJ
authoritative_source: UZUPELNIJ
expected_scope_manifest: UZUPELNIJ
manifest_version: UZUPELNIJ
completeness_witness: UZUPELNIJ
current_generation_token: null
token_scope_and_invalidation: UZUPELNIJ
available_before_decision: null
atomic_execution_binding: UZUPELNIJ
read_and_validation_cost: null
```

Jeżeli decyzja ma obowiązywać przy wykonaniu, jej warunki muszą zostać atomowo związane z zatwierdzanym skutkiem. Zmiana którejkolwiek istotnej zależności powinna unieważnić token przed możliwością zatwierdzenia. Przy wielu źródłach trzeba jawnie określić granicę tego mechanizmu. Bez takiego związania karta może poświadczać stan migawki, ale nie aktualność warunków w momencie późniejszego skutku.

## Karta 6. Wzorzec, wystąpienie i delta

Wzorzec opisuje role i typy zależności. Wystąpienie wiąże je z konkretnymi obiektami, wersjami, generacjami i próbami. Delta przechowuje zmianę względem wskazanego stanu. Współdzielenie schematu nie może usuwać różnicy, która rozstrzyga pytanie operacyjne.

```yaml
pattern_id: UZUPELNIJ
pattern_version: UZUPELNIJ
roles_and_typed_relations: []
instance_id: UZUPELNIJ
bindings: {}
baseline_state_reference: UZUPELNIJ
delta: {}
preserved_questions: []
mandatory_identity_and_version_fields: []
invalidation_dependencies: []
source_references: []
```

Zapisz pytania, których odpowiedzi reprezentacja ma zachowywać. Możliwość rozwinięcia odwołania do surowego logu nie dowodzi, że dowolne pytanie da się rozstrzygnąć taniej. Rozwijanie referencji, aktualizacja indeksów i odbudowa po unieważnieniu obciążają rachunek kandydata.

## Karta 7. Pominięcie

Każde pominięcie otrzymuje nazwę mechanizmu i własny licznik. Ograniczenie kontekstu modelu po sprawdzeniu zdarzenia, pominięcie odczytu oraz wcześniejsze zakończenie obserwacji są różnymi działaniami. Prognozę zapisujemy przed poznaniem wyniku, którego dotyczy; późniejsza walidacja pozostaje osobnym zdarzeniem.

```yaml
omission_id: UZUPELNIJ
mode: context_reduction
prediction_recorded_before_target: null
question_and_scope: UZUPELNIJ
omitted_material: UZUPELNIJ
retained_witness: UZUPELNIJ
currentness_and_completeness_contract: UZUPELNIJ
fallback_trigger: UZUPELNIJ
fallback_scope: UZUPELNIJ
actual_reads_and_tokens: null
validation_and_recovery_cost: null
```

Dla pominięcia odczytu wskaż, skąd pochodzi aktualna wiedza o zbędności tego odczytu. Jeżeli wymaga ona innego odczytu, policz jego koszt. Przekroczenie terminu, nieznana generacja lub zmiana poza zakresem wzorca unieważniają odpowiedni argument pominięcia. Powrót do szerszej obserwacji również podlega pomiarowi.

## Karta 8. Kandydat do zmiany struktury

Jedna wersja kandydata powinna odpowiadać na jedną główną hipotezę. Przykład: współdzielenie schematu partycji ograniczy powtarzanie kontekstu bez utraty informacji o wersjach wejścia. Wskaż bazę porównawczą i zakres danych, na których wolno wybierać rozwiązanie. Dane służące do końcowej oceny pozostają poza tym wyborem.

```yaml
candidate_id: UZUPELNIJ
parent_version: UZUPELNIJ
single_primary_change: UZUPELNIJ
hypothesis: UZUPELNIJ
frozen_baselines: []
development_partition: UZUPELNIJ
qualification_partition: UZUPELNIJ
memory_initialization: UZUPELNIJ
total_cost_components: []
acceptance_contract_reference: KWALIFIKACJA.md
```

Zachowaj nieudaną wersję i powód jej odrzucenia. Lepsza trafność prognozy nie wystarcza, jeśli utrzymanie pamięci zwiększa całkowity koszt, a pytania i wyniki operacyjne pozostają takie same. Porównuj także z prostszą reprezentacją korzystającą z tych samych obserwacji.

## Karta 9. Pokwitowanie kwalifikacji

Pokwitowanie powstaje po wykonaniu zadeklarowanego porównania. Przedtem pozostaje pustym formularzem. Oddziel konfigurację, materiał wejściowy, decyzje obserwatora i klucz oceny. Nie zastępuj nieznanego wyniku słowem `PASS` tylko dlatego, że polecenie procesu zakończyło się poprawnie.

```yaml
qualification_id: UZUPELNIJ
method_id: predictive-observability
method_version: "1.0"
candidate_commit: null
protocol_and_input_digests: []
run_environment: null
independent_evaluation_unit: UZUPELNIJ
prediction_ledger: null
separate_scoring_key: null
operational_metrics_and_intervals: null
total_cost_and_fallbacks: null
violated_or_unmeasured_requirements: []
verdict: niewykonane
```

Wynik może być pozytywny, negatywny albo nierozstrzygający. Przedział niepewności, brak wystarczającej liczebności i niezmierzony składnik kosztu są częścią wyniku. Pokwitowanie musi prowadzić do materiału pozwalającego powtórzyć ocenę, a nie tylko do wykresu lub streszczenia.

## Wypełniony profil projektowy: raport ze 128 partycji

Poniższy profil jest przykładem projektowym z fikcyjnymi identyfikatorami. Opisuje, co należy zaimplementować i sprawdzić. Nie przedstawia nowego eksperymentu ani zmierzonych wyników.

Firma przygotowuje raport sprzedaży ze snapshotu 18. Planista tworzy manifest obejmujący dokładnie partycje od 0 do 127. Każda partycja może mieć kilka prób, ale agregator przyjmuje jeden wskazany wynik aktualnej generacji. Pytanie brzmi: czy wszystkie wejścia rzeczywiście użyte w raporcie pochodzą ze snapshotu 18, a jeśli nie, które wyniki zależą od rozbieżności?

```yaml
profile_id: raport-128-projekt
epistemic_state: zadeklarowane
process_id: raport-sprzedazy
run_id: raport-R1
expected_manifest: manifest-M1-v1
expected_partitions: "0..127, dokładnie 128 różnych identyfikatorów"
required_snapshot: snapshot-18
pattern: "snapshot -> partycje -> agregacja -> publikacja"
question_id: Q-spojnosc-wejsc
pair_a: "wszystkie przyjęte wyniki z snapshotu 18"
pair_b: "przyjęta próba partycji 43 korzysta ze snapshotu 17"
distinguishing_fact: "wersja faktycznie odczytanego wejścia partycji 43"
planned_source: "pokwitowanie odczytu powiązane z wynikiem wykonawcy"
required_followup: "manifest wyników rzeczywiście przyjętych przez agregator"
delta:
  partition_id: 43
  attempt_id: proba-2
  required_input: snapshot-18
  observed_input_in_fixture: snapshot-17
effect_point: "zatwierdzenie publikacji konkretnego artefaktu raportu"
qualification_verdict: niewykonane
```

W parze kontrolnej istniejąca telemetria zawiera te same komunikaty rozpoczęcia i zakończenia zadań oraz te same statusy sukcesu. Brakuje wersji rzeczywiście odczytanego wejścia. Porównanie ma sprawdzić, czy obserwator przed terminem decyzji otrzymuje w obu przebiegach identyczny materiał. Dopiero wtedy para dokumentuje tę konkretną lukę obserwowalności.

Planowana instrumentacja wiąże odczyt snapshotu z identyfikatorem próby i powstałym artefaktem. Osobny manifest agregacji określa, które artefakty rzeczywiście wykorzystano. Rozbieżność w odrzuconej próbie partycji 43 nie dowodzi jeszcze rozbieżności opublikowanego raportu. Dlatego pierwsze pytanie uzupełniające dotyczy członkostwa wyniku `proba-2` w agregacie. Następnie obserwator wyznacza zależne podsumowania i zakres ponownego przeliczenia.

Przykładowa metastruktura przechowuje jeden schemat przetwarzania oraz wiązania 128 wystąpień. Po sprawdzeniu odpowiednich dowodów może przekazać modelowi podsumowanie kompletności i spójności wraz z deltą partycji 43. Zachowuje indywidualne identyfikatory, wersje, referencje dowodowe i jawne nierozstrzygnięcia. Nie wolno scalać snapshotów 17 i 18 tylko dlatego, że przebiegi mają taki sam kształt.

Poświadczenie kompletności porównuje zbiór przyjętych partycji z manifestem M1-v1. Liczba 128 sama nie wystarcza: dwa wyniki partycji 42 i brak partycji 43 także mogą dać 128 rekordów. Sprawdzenie obejmuje tożsamość elementów, dopuszczalne próby oraz generację manifestu.

Przed publikacją aktualny token generacji musi obejmować manifest zadania, wybrane wyniki i właściwe warunki publikacji. Punkt zatwierdzenia wiąże je atomowo z konkretnym artefaktem. Jeżeli architektura zapewnia tylko wcześniejszy odczyt tokenu i osobne późniejsze wykonanie, nie ma jeszcze dowodu aktualności przy skutku. Tę lukę zapisujemy w kontrakcie zamiast ukrywać za większą liczbą logów.

W wykonywanym później badaniu deklaracja snapshotu pozostanie faktem zadeklarowanym. Pokwitowanie instrumentu będzie faktem zmierzonym w jego zakresie. Sprawdzenie związku odczytu, próby, artefaktu i manifestu pozwoli potwierdzić konkretną własność pochodzenia. Przewidywanie, że kolejna partycja zachowa znany schemat, pozostanie prognozą do czasu oceny. Każdy etap zachowuje moment dostępności swoich dowodów.

## Pierwsze wdrożenie warsztatu

Rozpocznij od jednego własnego procesu z jawnym rezultatem i znanym oczekiwanym zakresem. Wypełnij pierwsze trzy karty na istniejących danych. Wybierz jedno nierozstrzygnięcie, którego usunięcie może poprawić wynik przed użytecznym terminem. Odrzuć instrumentację, dla której nie potrafisz wskazać pytania i źródła wartości.

Następnie zaprojektuj minimalne dodatkowe pokwitowania i ich granice zaufania. Uruchom ich zbieranie wraz z pomiarem kosztu. Ustal zachowanie przy brakach, ponowieniach, opóźnieniach i nieaktualnych wersjach. Pełny obserwator referencyjny oraz reprezentacja kandydata powinny korzystać z porównywalnego zakresu informacji w badaniu wkładu samej metastruktury.

Pierwszą kwalifikację wykonuj na zapisanych, kontrolowanych przebiegach i osobnych danych oceny. Kolejnym etapem jest obserwacja w działającym procesie bez wpływu na jego wynik, z pomiarem rzeczywistej dostępności dowodów. Dopiero kwalifikowany mechanizm może wspierać wykonanie w granicach udokumentowanego kontraktu. Każda zmiana procesu wymaga sprawdzenia, czy wcześniejsze założenia nadal obowiązują.

## Zastosowanie kart w repozytoriach

[AI Observability Cyclometer](https://github.com/DonkeyJJLove/ai-observability-cyclometer) jest miejscem zastosowania kart do pochodzenia zdarzeń, relacji wykonania, ram semantycznych, kontekstu modeli i dodatkowych obserwacji. Projekt nowej karty nie przesądza, że odpowiadający jej mechanizm znajduje się już w aktualnym wydaniu. Każda implementacja powinna wskazać commit i własne pokwitowanie kwalifikacji.

[DO-T Log Observatory](https://github.com/DonkeyJJLove/do-t-log-observatory) dostarcza zastosowań do zastanej telemetrii systemowej. Karty pytania, pominięcia i kwalifikacji pomagają oddzielać zgodność z pełnym modelem, poprawność wobec etykiety i rzeczywiście pominięte odczyty. Zadanie prognozowania werdyktu OpenSSH zachowuje własną definicję wyniku. Dodanie metody do dokumentacji nie rozszerza automatycznie znaczenia jego istniejących wyników.

[DO-T Semantic Cyclometer](https://github.com/DonkeyJJLove/do-t-semantic-cyclometer) dostarcza zastosowań do relacji między fizycznymi pomiarami, diagnozy czujnika i przecieku oraz warunkowego pozyskania drugiego okna. Karty źródła i kontraktu pomagają oddzielić stan instalacji od właściwości instrumentu. Kwalifikacja zachowuje odrębność stanowisk UCI, Teksasu i Żyliny oraz ograniczenia transferu między nimi.

[0n](https://github.com/DonkeyJJLove/0n) służy do modelowania metaprzestrzeni i wersjonowanych relacji. Karty pytania, pary nierozróżnialnej oraz wzorca pomagają zbudować model problemu i zaplanować pomiary. Relacja zadeklarowana w modelu zachowuje status modelowy do czasu sprawdzenia jej odwzorowania na obserwacje; sam wynik symulacji nie otrzymuje statusu pomiaru środowiska.
