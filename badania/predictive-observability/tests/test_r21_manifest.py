from __future__ import annotations

import copy
import importlib.util
import json
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "validate_r21_manifest.py"
FIXTURE = HERE / "fixtures" / "r21-manifest.synthetic.json"
SPEC = importlib.util.spec_from_file_location("validate_r21_manifest", TOOL)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class R21ManifestTests(unittest.TestCase):
    def setUp(self) -> None:
        self.manifest = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def errors(self, manifest=None, *, allow_synthetic=True):
        return MODULE.validate_manifest(
            self.manifest if manifest is None else manifest,
            allow_synthetic=allow_synthetic,
        )

    def test_synthetic_fixture_passes_only_with_explicit_flag(self):
        self.assertEqual([], self.errors())
        self.assertTrue(any("--allow-synthetic" in error for error in self.errors(allow_synthetic=False)))

    def test_qualification_requires_400_final_units(self):
        value = copy.deepcopy(self.manifest)
        value["purpose"] = "qualification"
        value["status"] = "frozen_before_validation"
        self.assertTrue(any("at least 400" in error for error in self.errors(value)))

    def test_missing_otel_digest_and_duplicate_unit_are_rejected(self):
        value = copy.deepcopy(self.manifest)
        del value["opentelemetry"]["digest"]
        value["units"][3]["id"] = value["units"][2]["id"]
        errors = self.errors(value)
        self.assertTrue(any("opentelemetry.digest" in error for error in errors))
        self.assertTrue(any("duplicate independent unit" in error for error in errors))

    def test_duplicate_input_digest_across_units_is_rejected(self):
        value = copy.deepcopy(self.manifest)
        value["units"][2]["input_sha256"] = value["units"][0]["input_sha256"]
        errors = self.errors(value)
        self.assertTrue(any("repeated across independent units" in error for error in errors))

    def test_final_label_leakage_is_rejected(self):
        value = copy.deepcopy(self.manifest)
        value["units"][2]["ground_truth"] = "ALLOW"
        self.assertTrue(any("leaks labels" in error for error in self.errors(value)))

    def test_nested_final_label_leakage_is_rejected(self):
        value = copy.deepcopy(self.manifest)
        value["units"][2]["metadata"] = {"Oracle_Label": "ALLOW"}
        errors = self.errors(value)
        self.assertTrue(any("Oracle_Label" in error for error in errors))

    def test_independent_blind_adjudicator_attestation_is_required(self):
        value = copy.deepcopy(self.manifest)
        value["label_access"]["adjudicator"]["independent"] = False
        errors = self.errors(value)
        self.assertTrue(any("label_access.adjudicator.independent" in error for error in errors))

    def test_primary_comparator_requires_pinned_validation_selection(self):
        value = copy.deepcopy(self.manifest)
        value["validation_selection"]["selected_comparator"] = "otel_equivalent"
        errors = self.errors(value)
        self.assertTrue(any("validation_selection.selected_comparator" in error for error in errors))
        del value["validation_selection"]["summary_sha256"]
        errors = self.errors(value)
        self.assertTrue(any("validation_selection.summary_sha256" in error for error in errors))

    def test_independence_audit_digest_is_required(self):
        value = copy.deepcopy(self.manifest)
        del value["independence_audit"]["report_sha256"]
        errors = self.errors(value)
        self.assertTrue(any("independence_audit.report_sha256" in error for error in errors))

    def test_preregistered_thresholds_cannot_drift(self):
        value = copy.deepcopy(self.manifest)
        value["statistics"]["minimum_effect_pp"] = 5
        value["safety_thresholds"]["fpr_upper"] = 0.04
        errors = self.errors(value)
        self.assertTrue(any("minimum_effect_pp" in error for error in errors))
        self.assertTrue(any("fpr_upper" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
