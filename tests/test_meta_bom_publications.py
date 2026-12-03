"""Integrity checks for the Meta-BOM publication catalogue and its executable evidence."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import unittest
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
HUB = ROOT / "badania/meta-bom"
STAGE = HUB / "stages/20261203"
M7 = HUB / "walidacje/20261203-m7"
GALLERY = ROOT / "artykuły/meta-bom-pakiety-20261203"
MARKDOWN_LINK = re.compile(r"\]\(([^ )]+)\)")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    data = path.read_bytes()
    if os.name == "nt" and b"\r\n" in data:
        # Honor the actual Git checkout conversion for this tracked file.
        eol = subprocess.check_output(
            ["git", "-C", str(ROOT), "ls-files", "--eol", "--", path.relative_to(ROOT).as_posix()]
        ).split(b"\t", 1)[0].split()
        if eol[:2] == [b"i/lf", b"w/crlf"]:
            data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


class MetaBomPublications(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = read(HUB / "PUBLIKACJE.json")
        cls.entries = cls.index["entries"]

    def test_scientific_units_and_evidence(self):
        facts = {e["experiment_id"] for e in read(STAGE / "EXPERIMENTS_REGISTER.json")}
        indexed = {r["id"]: r for r in self.entries}
        self.assertEqual(len(indexed), len(self.entries))
        self.assertEqual(facts, {d["id"] for d in self.entries if d.get("original_run_id")})
        self.assertEqual(len({d["claim_id"] for d in self.entries}), len(self.entries))
        checked = {}
        evidence_ids = set()
        for d in self.entries:
            with self.subTest(d["id"]):
                self.assertTrue(d["run_id"] and d["finding"] and d["evidence"])
                self.assertEqual(set(d["children"]), {k["id"] for k in self.entries if k["parent"] == d["id"]})
                if d["parent"]:
                    self.assertIn(d["parent"], indexed)
                for ev in d["evidence"]:
                    self.assertNotIn(ev["evidence_id"], evidence_ids)
                    evidence_ids.add(ev["evidence_id"])
                    self.assertRegex(ev["sha256"], r"^[0-9a-f]{64}$")
                    self.assertEqual(ev["artifact_id"], "A-" + ev["sha256"])
                    if "path" in ev:
                        path = ROOT / ev["path"]
                        if path not in checked:
                            checked[path] = digest(path)
                        self.assertEqual(ev["sha256"], checked[path])

    def test_articles_figures_packages_and_links(self):
        pkgs = {p["thread_id"]: p for p in read(STAGE / "packages/PACKAGES_INDEX.json")}
        self.assertEqual(set(pkgs), {p["id"] for p in self.index["article_packages"]})
        pages = {HUB / "README.md", HUB / "INDEKS_WRITEUPOW.md", GALLERY / "README.md",
                 HUB / "RAPORT_DLA_PROMPTU_23.md", HUB / "RESEARCH_UPDATE_EXECUTION.md"}
        for p in self.index["article_packages"]:
            article = ROOT / p["article"]
            pages.add(article)
            self.assertEqual(p["zip_sha256"], pkgs[p["id"]]["sha256"])
            content = article.read_text(encoding="utf-8")
            self.assertIn("![", content)
            self.assertIn(p["zip"], content)
            self.assertEqual(set(p["original_records"]), set(pkgs[p["id"]]["experiments"]))
        for p in self.index["additional_packages"]:
            pages.add(ROOT / p["article"])
        for entry in self.entries:
            page = ROOT / entry["writeup"]
            pages.add(page)
            if diagram := entry.get("diagram"):
                self.assertTrue((ROOT / diagram["path"]).is_file())
                self.assertIn("![", page.read_text(encoding="utf-8"))
        for page in pages:
            with self.subTest(page.relative_to(ROOT)):
                for link in MARKDOWN_LINK.findall(page.read_text(encoding="utf-8")):
                    parsed = urlsplit(link)
                    if parsed.scheme or not parsed.path:
                        continue
                    target = (page.parent / unquote(parsed.path)).resolve()
                    self.assertTrue(target.is_relative_to(ROOT) and target.exists(), (page, link))

    def test_frozen_sources_and_m7_bundle(self):
        for line in (STAGE / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
            expected, path = line.split("  ", 1)
            self.assertEqual(expected, digest(STAGE / path), path)
        receipt = read(M7 / "ODTWORZENIE-PAKIETU.json")
        path = M7 / receipt["file"]
        self.assertEqual(digest(path), receipt["sha256"])
        with ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            for line in archive.read("SHA256SUMS.txt").decode().splitlines():
                expected, member = line.split("  ", 1)
                self.assertEqual(hashlib.sha256(archive.read(member)).hexdigest(), expected, member)
        summary = read(M7 / "METODY-TESTOW.json")
        self.assertEqual(sum(r["test_count"] for r in summary["suites"]), 200)
        for suite in summary["suites"]:
            self.assertEqual(len({m["test"] for m in suite["methods"]}), suite["test_count"])
