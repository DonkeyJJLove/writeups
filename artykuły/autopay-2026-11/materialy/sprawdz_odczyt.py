"""Sprawdź zakres odczytu w publicznym prototypie rezerwacji Meta-BOM v1.0."""
import argparse
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory


def sprawdz():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("katalog_prototypu", type=Path, help="katalog pilot_v1 z pakietu 05-prototyp.zip")
    sciezka = parser.parse_args().katalog_prototypu / "resource.py"
    spec = importlib.util.spec_from_file_location("pilot_store", sciezka)
    zasob = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(zasob)
    wiersze = []

    with TemporaryDirectory() as tmp:
        db = Path(tmp) / "rezerwacje.sqlite"
        zasob.setup(db)
        zasob.enroll(db, "mandat-AB", "A", ["A", "B"])
        zasob.enroll(db, "mandat-C", "C", ["C"])

        def odczyt(etap, mandat, cel, oczekiwany):
            wiersz = {"etap": etap, "mandat": mandat, "zasob": cel}
            try:
                dostepny = zasob.read_availability(db, mandat, cel)
            except PermissionError as e:
                assert oczekiwany is None
                wiersz.update(wynik="ODMOWA", wyjatek=type(e).__name__)
            else:
                assert oczekiwany is not None and dostepny is oczekiwany
                wiersz.update(wynik="ODCZYT", dostepny=dostepny)
            wiersze.append(wiersz)

        odczyt("poczatek", "mandat-AB", "A", True)
        odczyt("poczatek", "mandat-AB", "B", True)
        odczyt("przed_rezerwacja_C", "mandat-C", "C", True)
        odczyt("przed_rezerwacja_C", "mandat-AB", "C", None)
        rezerwacja = zasob.submit(db, "mandat-C", "rezerwacja-C", "C")
        assert rezerwacja["decision"] == "ALLOW"
        odczyt("po_rezerwacji_C", "mandat-C", "C", False)
        odczyt("po_rezerwacji_C", "mandat-AB", "C", None)
        zasob.revoke(db, "mandat-AB")
        odczyt("po_cofnieciu_AB", "mandat-AB", "A", None)
    return wiersze


if __name__ == "__main__":
    print(json.dumps(sprawdz(), ensure_ascii=False, indent=2))
