"""Reproduce the publication figures with matplotlib, using the checked-in receipts."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle


HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1] / "badania" / "meta-bom"
RECEIPTS = RESEARCH / "walidacje" / "20261203-m7"
OUT = HERE / "figury"
PAPER, INK, SOFT = "#fbfaf6", "#172e39", "#415764"
RULE, PALE = "#c8d2cf", "#e7ece8"
TEAL, SEA = "#08685d", "#dcefe9"
RUST, BLUSH = "#963d22", "#f7e5d9"
BLUE, SKY = "#315d8a", "#e5edf5"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "svg.fonttype": "none",
    "svg.hashsalt": "m7-anchor-20261203", "axes.unicode_minus": False,
})


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def label(ax, x, y, value, size=13, color=INK, bold=False, align="left"):
    return ax.text(x, y, str(value), ha=align, va="center", fontsize=size,
                   color=color, fontweight="bold" if bold else "normal", linespacing=1.35)


def box(ax, x, y, w, h, color, edge="none"):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=color, edgecolor=edge, linewidth=1))


def line(ax, x1, y1, x2, y2, color=RULE, width=1):
    ax.plot([x1, x2], [y1, y2], color=color, lw=width, solid_capstyle="butt")


def arrow(ax, x1, y1, x2, y2, color=SOFT):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                mutation_scale=14, linewidth=1.6, color=color,
                                shrinkA=1, shrinkB=1))


def sheet(section, title, subtitle, height):
    fig = plt.figure(figsize=(12.5, height / 80), facecolor=PAPER)
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set(xlim=(0, 1000), ylim=(height, 0))
    ax.axis("off")
    box(ax, 0, 0, 1000, 6, TEAL)
    label(ax, 34, 34, section.upper(), 11, TEAL, True)
    label(ax, 34, 77, title, 26, INK, True)
    label(ax, 34, 118, subtitle, 14, SOFT)
    return fig, ax


def save(fig, ax, name, title, desc, source):
    height = ax.get_ylim()[0]
    line(ax, 34, height - 46, 966, height - 46)
    label(ax, 34, height - 23, source, 10.5, SOFT)
    OUT.mkdir(exist_ok=True)
    output = OUT / (name + ".svg")
    fig.savefig(output, facecolor=PAPER,
                metadata={"Title": title, "Description": desc, "Date": None,
                          "Creator": "Meta-BOM • M7-ANCHOR-20261203"})
    plt.close(fig)
    lines = output.read_text(encoding="utf-8").splitlines()
    output.write_text("\n".join(line.rstrip() for line in lines) + "\n", encoding="utf-8", newline="\n")


def research_map():
    register = read(RESEARCH / "stages/20261203/EXPERIMENTS_REGISTER.json")
    status = {r["experiment_id"]: r["reproduction"] for r in register}
    groups = [
        ("Obserwowalność i brakujące dane", "I II III IV"),
        ("Zależności i interwencje", "V VI VII VIII IX X XI"),
        ("Naprawa i reguły przebudowy", "XII XIII XIV XV XVI"),
        ("Przyczynowość i koszt obserwacji", "XVII XVIII XIX XX XXI XXII XXIII XXIV"),
    ]
    title = "Jak odtwarzano kolejne etapy badań luster?"
    fig, ax = sheet("Archiwum  /  mapa doświadczeń I–XXIV", title,
                    "Jedno pole oznacza jeden numerowany etap. Status pochodzi z rejestru reprodukcji.", 480)
    stats = {"REPRODUCED": 0, "PARTIAL": 0}
    for i, (heading, stages) in enumerate(groups):
        y = 172 + i * 58
        label(ax, 34, y + 20, heading, 12.5, INK, True)
        for j, stage in enumerate(stages.split()):
            state = status["MIR-" + stage]
            stats[state] += 1
            x = 363 + 75 * j
            partial = state == "PARTIAL"
            ink, fill = (RUST, BLUSH) if partial else (TEAL, SEA)
            box(ax, x, y, 65, 40, fill, ink)
            label(ax, x + 32.5, y + 20, stage + ("*" if partial else ""), 12, ink, True, "center")
    label(ax, 34, 409, f'Odtworzone według manifestu  ·  {stats["REPRODUCED"]}', 13, TEAL, True)
    label(ax, 499, 409, f'*  Częściowo odtworzone  ·  {stats["PARTIAL"]}', 13, RUST, True)
    save(fig, ax, "00-mapa-badan", title, "Etapy III, XIII i XVI mają częściową reprodukcję. Pozostałe 21 numerowanych etapów ma status odtworzony.",
         "Źródło  ·  etapy I–XXIV  /  EXPERIMENTS_REGISTER.json")


def mirror_chart():
    results = read(RESEARCH / "stages/20261203/experiments/MIR-CYC/results/wyniki-modelu.json")
    rows = [
        ("aligned", "Stan zgodny"),
        ("shared_stale_fresh_anchor", "Stary odczyt, świeża kotwica"),
        ("shared_stale_missing_anchor", "Stary odczyt, brak kotwicy"),
        ("shared_stale_old_epoch", "Stary odczyt, dawna epoka"),
        ("false_anchor_claims_current_epoch", "Fałszywa kotwica w bieżącej epoce"),
        ("candidate_mismatch", "Niezgodny kandydat"),
    ]
    title = "Kiedy zgodne obserwacje dają błędną zgodę?"
    fig, ax = sheet("MIR-CYC  /  wynik modelu", title,
                    "Liczba błędnych zgód w pełnej enumeracji trzech układów odniesienia.", 530)
    for x, name, color in [(425, "Głosowanie", BLUE), (702, "Bramka z kotwicą", TEAL)]:
        label(ax, x, 165, name, 15, color, True)
    for i, (key, name) in enumerate(rows):
        y = 206 + 44 * i
        row = results["scenarios"][key]
        label(ax, 34, y, name, 13, bold=key.startswith("false_anchor"))
        for x, field, color in [(425, "vote_false_allow", BLUE), (702, "gate_false_allow", TEAL)]:
            count = row[field]
            box(ax, x, y - 5, 151, 10, PALE)
            if count:
                box(ax, x, y - 5, 151 * count / row["trials"], 10, color)
            else:
                ax.plot(x, y, marker="o", markersize=4, color=color)
            label(ax, x + 171, y, count, 14, color, True)
    trials = {r["trials"] for r in results["scenarios"].values()}
    assert len(trials) == 1
    label(ax, 34, 459, f"Pełna długość każdego słupka odpowiada {trials.pop()} wariantom jednego scenariusza.", 12, SOFT)
    save(fig, ax, "01-model-luster", title, "Głosowanie wydało 216 błędnych zgód w czterech scenariuszach. Bramka wydała je w jednym.",
         "Źródło  ·  MIR-CYC  /  wyniki-modelu.json")


def anchor_graph():
    title = "Powrót do A tworzy kolejną generację"
    fig, ax = sheet("meta-bom-ai  /  graf stanu właściciela", title,
                    "Epoka mandatu pozostaje stała. A i B oznaczają dwie konfiguracje właściciela.", 552)
    for x, letter, generation in [(34, "A", 1), (364, "B", 2), (694, "A", 3)]:
        box(ax, x, 165, 272, 84, SKY, BLUE)
        label(ax, x + 17, 191, f"Konfiguracja {letter}", 17, INK, True)
        label(ax, x + 17, 224, f"Generacja {generation}", 13, BLUE)
    arrow(ax, 309, 207, 359, 207)
    arrow(ax, 639, 207, 689, 207)
    arrow(ax, 170, 252, 170, 300)
    arrow(ax, 500, 252, 500, 300)
    arrow(ax, 830, 252, 830, 300)
    labels = [(34, "Dopuszczenie", "Właściciel wiąże mandat", "z generacją 1.", SKY, BLUE),
              (364, "Stary mandat", "Odmowa pierwszego", "zapisu przy konfiguracji B.", BLUSH, RUST),
              (694, "Stary mandat", "Odmowa także po", "przywróceniu konfiguracji A.", BLUSH, RUST)]
    for x, heading, a, b, fill, accent in labels:
        box(ax, x, 305, 272, 111, fill)
        box(ax, x, 305, 5, 111, accent)
        label(ax, x + 16, 333, heading, 15, accent, True)
        label(ax, x + 16, 368, a, 12.5)
        label(ax, x + 16, 390, b, 12.5)
    box(ax, 34, 444, 932, 45, SEA)
    label(ax, 51, 467, "Nowy mandat w aktualnej konfiguracji → COMMITTED → odczyt VERIFIED", 14, TEAL, True)
    save(fig, ax, "02-generacja-mandatu", title, "Rotacja odcina poprzedni mandat. Nowy poprawny mandat prowadzi do jednego wpisu.",
         "Źródło  ·  meta-bom-ai  /  test_ledger.py  /  af10c95")


def posting_graph():
    title = "Płatność i prowizja mają wspólny wynik"
    fig, ax = sheet("meta-bom-ai-transactions  /  przebieg zapisu", title,
                    "Obie próby zaczynają się od zatwierdzonej dyspozycji i ważnego certyfikatu.", 550)
    columns = [(34, 229, "Dyspozycja"), (318, 237, "Księgowanie"), (610, 356, "Odczyt po transakcji")]
    for x, w, name in columns:
        label(ax, x, 167, name, 14, SOFT, True)
        line(ax, x, 187, x + w, 187)
    for y, heading, a, b, c, obs1, obs2, color, pale in [
            (210, "Próba poprawna", "Podpis przy decyzji", "Wpis płatności", "Wpis prowizji", "2 wpisy w dzienniku", "B +200   /   FEE +2", TEAL, SEA),
            (348, "Próba z odmową", "Podpis przy decyzji", "Wpis płatności", "Odmowa przy prowizji", "0 wpisów w dzienniku", "B 0   /   FEE 0", RUST, BLUSH)]:
        box(ax, 34, y, 229, 100, pale)
        label(ax, 49, y + 32, heading, 15, color, True)
        label(ax, 49, y + 69, a, 12.5)
        arrow(ax, 268, y + 50, 312, y + 50, color)
        box(ax, 318, y, 237, 100, PAPER, RULE)
        label(ax, 332, y + 34, b, 13, bold=True)
        label(ax, 332, y + 70, c, 12.5)
        arrow(ax, 560, y + 50, 604, y + 50, color)
        box(ax, 610, y, 356, 100, pale)
        label(ax, 628, y + 32, obs1, 16, color, True)
        label(ax, 628, y + 69, obs2, 15)
    label(ax, 34, 478, "Przy odmowie pierwszy wpis był już widoczny wewnątrz operacji. Po wycofaniu zniknął.", 12.5, SOFT)
    save(fig, ax, "03-atomowosc-ksiegowania", title, "Odmowa przy drugim zapisie wycofuje pierwszy. Oddzielny odczyt sprawdza obydwa wpisy.",
         "Źródło  ·  meta-bom-ai-transactions  /  test_autoryzacji_prowizji.py  /  81c1b31")


def regression_matrix():
    data = read(RECEIPTS / "KONTROLE-POROWNAWCZE.json")
    labels = {
        "test_posting_rechecks_the_enrolled_authority_and_exact_case": "Weryfikacja podpisu w poprawnej operacji",
        "test_negative_verification_at_posting_holds_both_balances_unchanged": "Odmowa przy niewłaściwym podpisie",
        "test_current_mandate_requires_matching_issuer_and_epoch": "Wymagany wystawca i aktualna epoka",
        "test_fee_verification_failure_rolls_back_first_posting": "Wycofanie płatności po odmowie prowizji",
        "test_scoped_writer_registers_the_same_signature_verifier": "Weryfikator w ograniczonym połączeniu",
    }
    outcomes = {"PASS": ("spełniona", TEAL, SEA), "FAIL": ("asercja niespełniona", RUST, BLUSH),
                "ERROR": ("brak funkcji SQL", RUST, BLUSH)}
    title = "Te same pięć testów na dwóch rewizjach"
    fig, ax = sheet("M7  /  macierz regresji prowizji", title,
                    "Każdy wiersz odpowiada jednej metodzie testowej uruchomionej na Linuksie.", 508)
    label(ax, 34, 165, "Własność sprawdzana w teście", 14, SOFT, True)
    for col, run in enumerate(data["runs"]):
        x = (510, 750)[col]
        label(ax, x, 165, ("Przed" if col == 0 else "Po zmianie") + "  ·  " + run["commit"][:7], 14, INK, True)
        indexed = {c["method"]: c["outcome"] for c in run["cases"]}
        assert set(labels) == set(indexed)
        for i, (key, name) in enumerate(labels.items()):
            y = 196 + i * 48
            if col == 0:
                label(ax, 34, y + 17, name, 13)
            msg, color, fill = outcomes[indexed[key]]
            box(ax, x, y, 213, 34, fill)
            label(ax, x + 11, y + 17, msg, 12, color, True)
        passed = sum(c["outcome"] == "PASS" for c in run["cases"])
        label(ax, x + 11, 440, f"{passed} z {len(labels)}", 17, TEAL if col else INK, True)
    save(fig, ax, "04-macierz-regresji", title, "Jedna z pięciu nowych kontroli spełniona przed zmianą i wszystkie pięć spełnionych po zmianie.",
         "Źródło  ·  powtórzenie porównawcze  /  KONTROLE-POROWNAWCZE.json")


def suite_chart():
    linux = read(RECEIPTS / "WYNIKI.json")["linux"]["suites"]
    windows = read(RECEIPTS / "MOON-kopie-robocze.json")["suites"]
    old = read(RECEIPTS / "MOON.json")
    old_full = read(RECEIPTS / "MOON-transakcje.json")
    old_scopes = {row["scope"]: row["runs"] for row in old["runs"]}
    old_portal = next(r for r in old_scopes["fee-posting-final"] if "portal.test_incident_catalog" in r["command"])
    old_counts = [old_scopes["owner-anchor-final-cli"][0]["test_count"], old_full["test_count"], old_portal["test_count"]]
    selected = ["ledger", "transactions", "portal"]
    by_suite = {r["suite"]: r for r in windows}
    assert [r["status"] for r in linux] == ["PASS"] * 3 and all(by_suite[s]["status"] == "PASS" for s in selected)
    values = [[r["passed"] for r in linux], old_counts, [by_suite[s]["test_count"] for s in selected]]
    names = ["Księga M7", "Silnik transakcyjny", "Portal"]
    title = "Ile testów wykonano na każdym stanowisku?"
    fig, ax = sheet("M7  /  pokrycie zestawami testowymi", title,
                    "Długość słupka odpowiada liczbie zakończonych testów. Każdy pokazany przebieg przeszedł.", 491)
    for col, (name, subtitle, color) in enumerate([
            ("Linux", "pełne zestawy", BLUE), ("MOON · próby izolowane", "portal w podzbiorze", SOFT),
            ("MOON · kopie robocze", "pełne zestawy", TEAL)]):
        x = [230, 472, 729][col]
        label(ax, x, 172, name, 13, color, True)
        label(ax, x, 199, subtitle, 11.5, SOFT)
        for i, name in enumerate(names):
            y = 250 + i * 61
            if col == 0:
                label(ax, 34, y, name, 13, INK, True)
            count = values[col][i]
            box(ax, x, y - 8, 151, 16, PALE)
            box(ax, x, y - 8, 151 * count / 150, 16, color)
            label(ax, x + 161, y, count, 14, color, True)
    label(ax, 34, 420, "Wspólna skala od 0 do 150 testów. Powtórzenia tej samej metody na dwóch systemach liczą się osobno.", 11.8, SOFT)
    save(fig, ax, "05-zakres-testow", title, "Porównanie pełnych zestawów na Linuksie i Windows z wcześniejszym, węższym przebiegiem portalu.",
         "Źródła  ·  WYNIKI.json  /  MOON.json  /  MOON-transakcje.json  /  MOON-kopie-robocze.json")


if __name__ == "__main__":
    research_map()
    mirror_chart()
    anchor_graph()
    posting_graph()
    regression_matrix()
    suite_chart()
