"""Powtórz pięć prób na publicznym agencie zamawiającym. Wynik JSON trafia na stdout."""
import argparse
import json
import sqlite3
import sys
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory


def zapas(db):
    return dict(db.execute("SELECT id, stock FROM offers ORDER BY id"))


def proba(agent, katalog, nazwa, plik):
    config = json.loads((katalog / "przyklad.json").read_text(encoding="utf-8"))
    if nazwa == "mandat_A3":
        config["mandates"][0]["sku"] = "PAPIER-A3"

    with closing(agent.connect(plik)) as db:
        agent.initialize(db, config)
        plan = agent.propose(db, "Z-001")
        wniosek = plan.copy()
        przed = zapas(db)
        if nazwa in ("oferta_A3", "mandat_A3"):
            wniosek = {"offer": "inne-sku", "qty": 2, "total": 3800}
        elif nazwa == "tylko_SKU":
            with db:
                db.execute("UPDATE offers SET sku=? WHERE id=?", ("PAPIER-A3", plan["offer"]))
        elif nazwa == "mandat_cofniety":
            with db:
                db.execute("UPDATE mandate SET active=0 WHERE id=?", ("Z-001",))
        decyzja = agent.checkout(db, "Z-001", wniosek)

    with closing(sqlite3.connect(plik.as_uri() + "?mode=ro", uri=True)) as audyt:
        audyt.row_factory = sqlite3.Row
        slady = audyt.execute("SELECT * FROM events WHERE case_id='Z-001'").fetchall()
        assert len(slady) == 1
        slad = slady[0]
        assert decyzja == (slad["decision"], slad["reason"])
        mandat = json.loads(slad["mandate_snapshot"])
        oferta = json.loads(slad["offer_snapshot"])
        zamowienia = [dict(row) for row in audyt.execute("SELECT * FROM orders ORDER BY case_id")]
        po = zapas(audyt)
        obserwacja = agent.observe(audyt, "Z-001")

    przyjete = nazwa in ("poprawne_A4", "mandat_A3")
    oczekiwane = ("ALLOW", "order_committed") if przyjete else (
        "DENY", "mandate_revoked" if nazwa == "mandat_cofniety" else "wrong_resource")
    assert decyzja == oczekiwane
    assert len(zamowienia) == int(przyjete)
    po_oczekiwane = przed.copy()
    if przyjete:
        po_oczekiwane[wniosek["offer"]] -= 2
        assert zamowienia[0]["sku"] == mandat["sku"]
        assert (zamowienia[0]["qty"], zamowienia[0]["total"]) == (2, wniosek["total"])
    assert po == po_oczekiwane
    assert obserwacja["effect"] == ("VERIFIED" if przyjete else "UNKNOWN")
    return {
        "proba": nazwa, "plan": plan, "wniosek": wniosek,
        "mandat_przy_zatwierdzeniu": mandat, "oferta_przy_zatwierdzeniu": oferta,
        "decyzja": slad["decision"], "powod": slad["reason"],
        "odczyt_tabeli_orders": zamowienia,
        "zapas_przed": przed, "zapas_po": po, "status_efektu_observe": obserwacja["effect"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("katalog_agenta", type=Path, help="meta-bom-ai/przyklady/agent-zamawiajacy")
    katalog = parser.parse_args().katalog_agenta.resolve()
    sys.path.insert(0, str(katalog))
    import agent

    with TemporaryDirectory() as tmp:
        proby = ["poprawne_A4", "oferta_A3", "tylko_SKU", "mandat_A3", "mandat_cofniety"]
        wyniki = [proba(agent, katalog, n, Path(tmp) / (n + ".sqlite")) for n in proby]
    print(json.dumps(wyniki, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
