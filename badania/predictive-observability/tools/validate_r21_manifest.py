#!/usr/bin/env python3
"""Validate the frozen R21 experiment manifest using only the standard library.

This is a pre-run gate.  It validates pins, independence units, budget fields,
OpenTelemetry provenance and the statistical contract.  It does not execute
R21 and a passing synthetic fixture is not evidence of experimental advantage.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from pathlib import Path
from typing import Any


HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
SHA256_DIGEST = re.compile(r"^sha256:[0-9a-f]{64}$")
ARM_IDS = {
    "grouped_baseline",
    "r20_no_reinvestment",
    "r21_reinvestment",
    "otel_equivalent",
}
BUDGET_FIELDS = {
    "cpu_seconds",
    "wall_seconds",
    "peak_rss_bytes",
    "io_read_bytes",
    "io_write_bytes",
    "io_operations",
    "network_bytes",
    "source_reads",
    "model_calls",
    "model_input_tokens",
    "model_output_tokens",
    "operator_seconds",
}
FINAL_LABEL_KEYS = {
    "label",
    "oracle",
    "oracle_label",
    "ground_truth",
    "expected_decision",
    "actor_label",
}


def _label_paths(value: Any, path: str) -> list[str]:
    """Return every nested field that can reveal a final answer."""
    found: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            child_path = f"{path}.{key}"
            if isinstance(key, str) and key.lower() in FINAL_LABEL_KEYS:
                found.append(child_path)
            found.extend(_label_paths(child, child_path))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(_label_paths(child, f"{path}[{index}]"))
    return found


def _mapping(value: Any, path: str, errors: list[str]) -> dict[str, Any]:
    if not isinstance(value, dict):
        errors.append(f"{path}: expected object")
        return {}
    return value


def _list(value: Any, path: str, errors: list[str]) -> list[Any]:
    if not isinstance(value, list):
        errors.append(f"{path}: expected array")
        return []
    return value


def _required(obj: dict[str, Any], key: str, path: str, errors: list[str]) -> Any:
    if key not in obj:
        errors.append(f"{path}.{key}: missing")
        return None
    return obj[key]


def _exact(value: Any, expected: Any, path: str, errors: list[str]) -> None:
    if value != expected:
        errors.append(f"{path}: expected {expected!r}, got {value!r}")


def _hex(value: Any, pattern: re.Pattern[str], path: str, errors: list[str]) -> None:
    if not isinstance(value, str) or not pattern.fullmatch(value):
        errors.append(f"{path}: invalid immutable pin")


def _nonnegative_number(value: Any, path: str, errors: list[str]) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        errors.append(f"{path}: expected non-negative number")
        return
    if not math.isfinite(value) or value < 0:
        errors.append(f"{path}: expected finite non-negative number")


def _validate_code_ref(ref: Any, path: str, errors: list[str]) -> None:
    ref = _mapping(ref, path, errors)
    for key in ("repository", "entrypoint"):
        value = _required(ref, key, path, errors)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{path}.{key}: expected non-empty string")
    _hex(_required(ref, "commit_sha", path, errors), HEX40,
         f"{path}.commit_sha", errors)
    _hex(_required(ref, "config_sha256", path, errors), HEX64,
         f"{path}.config_sha256", errors)


def validate_manifest(data: Any, *, allow_synthetic: bool = False) -> list[str]:
    errors: list[str] = []
    root = _mapping(data, "$", errors)
    _exact(_required(root, "schema_version", "$", errors), "1.2",
           "$.schema_version", errors)
    _exact(_required(root, "protocol_version", "$", errors), "0.2",
           "$.protocol_version", errors)

    purpose = _required(root, "purpose", "$", errors)
    if purpose not in {"qualification", "synthetic_preflight"}:
        errors.append("$.purpose: expected qualification or synthetic_preflight")
    if purpose == "synthetic_preflight" and not allow_synthetic:
        errors.append("$.purpose: synthetic fixture requires --allow-synthetic")
    if purpose == "qualification":
        _exact(_required(root, "status", "$", errors),
               "frozen_before_validation", "$.status", errors)
    else:
        _exact(_required(root, "status", "$", errors),
               "synthetic_only", "$.status", errors)

    protocol = _mapping(_required(root, "protocol", "$", errors),
                        "$.protocol", errors)
    _hex(_required(protocol, "commit_sha", "$.protocol", errors), HEX40,
         "$.protocol.commit_sha", errors)
    _hex(_required(protocol, "file_sha256", "$.protocol", errors), HEX64,
         "$.protocol.file_sha256", errors)
    if _required(protocol, "path", "$.protocol", errors) != "badania/predictive-observability/R21-protokol.md":
        errors.append("$.protocol.path: must pin R21-protokol.md")

    arms = _list(_required(root, "arms", "$", errors), "$.arms", errors)
    seen_arms: set[str] = set()
    for index, arm in enumerate(arms):
        path = f"$.arms[{index}]"
        arm = _mapping(arm, path, errors)
        arm_id = _required(arm, "id", path, errors)
        if isinstance(arm_id, str):
            if arm_id in seen_arms:
                errors.append(f"{path}.id: duplicate {arm_id}")
            seen_arms.add(arm_id)
        _validate_code_ref(arm, path, errors)
    if seen_arms != ARM_IDS:
        errors.append(f"$.arms: required IDs are {sorted(ARM_IDS)}")

    comparator = _required(root, "selected_primary_comparator", "$", errors)
    if comparator not in {"grouped_baseline", "otel_equivalent"}:
        errors.append("$.selected_primary_comparator: invalid comparator")
    selection = _mapping(_required(root, "validation_selection", "$", errors),
                        "$.validation_selection", errors)
    _hex(_required(selection, "summary_sha256", "$.validation_selection", errors),
         HEX64, "$.validation_selection.summary_sha256", errors)
    _exact(_required(selection, "selected_comparator", "$.validation_selection", errors),
           comparator, "$.validation_selection.selected_comparator", errors)

    units = _list(_required(root, "units", "$", errors), "$.units", errors)
    ids: list[str] = []
    input_hashes: dict[str, str] = {}
    split_counts = {"development": 0, "validation": 0, "final": 0}
    for index, unit in enumerate(units):
        path = f"$.units[{index}]"
        unit = _mapping(unit, path, errors)
        unit_id = _required(unit, "id", path, errors)
        if not isinstance(unit_id, str) or not unit_id.strip():
            errors.append(f"{path}.id: expected non-empty string")
        else:
            ids.append(unit_id)
        split = _required(unit, "split", path, errors)
        if split not in split_counts:
            errors.append(f"{path}.split: invalid split")
        else:
            split_counts[split] += 1
        input_sha256 = _required(unit, "input_sha256", path, errors)
        _hex(input_sha256, HEX64, f"{path}.input_sha256", errors)
        if isinstance(input_sha256, str) and HEX64.fullmatch(input_sha256):
            previous_unit = input_hashes.get(input_sha256)
            if previous_unit is not None:
                errors.append(
                    f"{path}.input_sha256: repeated across independent units; "
                    f"first seen at {previous_unit}"
                )
            else:
                input_hashes[input_sha256] = path
        if split == "final":
            leaked = _label_paths(unit, path)
            if leaked:
                errors.append(f"{path}: final unit leaks labels at {leaked}")
    if len(ids) != len(set(ids)):
        errors.append("$.units: duplicate independent unit ID")
    if split_counts["development"] == 0 or split_counts["validation"] == 0:
        errors.append("$.units: development and validation splits must be non-empty")
    if purpose == "qualification" and split_counts["final"] < 400:
        errors.append("$.units: qualification requires at least 400 final sessions/scenarios")
    if purpose == "synthetic_preflight" and split_counts["final"] == 0:
        errors.append("$.units: synthetic preflight requires a final-shaped fixture")

    _exact(_required(root, "independent_unit", "$", errors),
           "session_or_scenario", "$.independent_unit", errors)
    independence_audit = _mapping(_required(root, "independence_audit", "$", errors),
                                "$.independence_audit", errors)
    _hex(_required(independence_audit, "report_sha256", "$.independence_audit", errors),
         HEX64, "$.independence_audit.report_sha256", errors)
    order = _list(_required(root, "execution_order", "$", errors),
                  "$.execution_order", errors)
    if len(order) != len(ids) or set(order) != set(ids):
        errors.append("$.execution_order: must be an exact permutation of unit IDs")

    seeds = _mapping(_required(root, "seeds", "$", errors), "$.seeds", errors)
    for key in ("generation", "ordering", "bootstrap"):
        value = _required(seeds, key, "$.seeds", errors)
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            errors.append(f"$.seeds.{key}: expected non-negative integer")

    budget = _mapping(_required(root, "budget", "$", errors), "$.budget", errors)
    if set(budget) != BUDGET_FIELDS:
        missing = sorted(BUDGET_FIELDS - set(budget))
        extra = sorted(set(budget) - BUDGET_FIELDS)
        errors.append(f"$.budget: exact vector required; missing={missing}, extra={extra}")
    for key in BUDGET_FIELDS.intersection(budget):
        _nonnegative_number(budget[key], f"$.budget.{key}", errors)
    for key in ("cpu_seconds", "wall_seconds", "peak_rss_bytes"):
        if isinstance(budget.get(key), (int, float)) and not isinstance(budget.get(key), bool) and budget[key] <= 0:
            errors.append(f"$.budget.{key}: must be greater than zero")

    deadline = _required(root, "decision_deadline_ms", "$", errors)
    if isinstance(deadline, bool) or not isinstance(deadline, int) or deadline <= 0:
        errors.append("$.decision_deadline_ms: expected positive integer")

    models = _list(_required(root, "models", "$", errors), "$.models", errors)
    if not models:
        errors.append("$.models: at least one versioned model is required")
    for index, model in enumerate(models):
        path = f"$.models[{index}]"
        model = _mapping(model, path, errors)
        for key in ("id", "version"):
            if not isinstance(_required(model, key, path, errors), str):
                errors.append(f"{path}.{key}: expected string")
        _hex(_required(model, "artifact_sha256", path, errors), HEX64,
             f"{path}.artifact_sha256", errors)

    otel = _mapping(_required(root, "opentelemetry", "$", errors),
                    "$.opentelemetry", errors)
    for key in ("version", "artifact"):
        value = _required(otel, key, "$.opentelemetry", errors)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"$.opentelemetry.{key}: expected non-empty string")
    digest = _required(otel, "digest", "$.opentelemetry", errors)
    if not isinstance(digest, str) or not SHA256_DIGEST.fullmatch(digest):
        errors.append("$.opentelemetry.digest: expected sha256:<64 lowercase hex>")
    _hex(_required(otel, "config_sha256", "$.opentelemetry", errors), HEX64,
         "$.opentelemetry.config_sha256", errors)
    components = _list(_required(otel, "components", "$.opentelemetry", errors),
                       "$.opentelemetry.components", errors)
    if not components or any(not isinstance(item, str) or not item for item in components):
        errors.append("$.opentelemetry.components: expected non-empty component names")
    _validate_code_ref(_required(otel, "analytics", "$.opentelemetry", errors),
                       "$.opentelemetry.analytics", errors)

    stats = _mapping(_required(root, "statistics", "$", errors),
                     "$.statistics", errors)
    _validate_code_ref(_required(stats, "implementation", "$.statistics", errors),
                       "$.statistics.implementation", errors)
    fixed_stats = {
        "test": "exact_one_sided_mcnemar",
        "interval": "cluster_bca_bootstrap_session",
        "bootstrap_replicates": 50000,
        "alpha": 0.01,
        "confidence": 0.99,
        "minimum_effect_pp": 10,
    }
    for key, expected in fixed_stats.items():
        _exact(_required(stats, key, "$.statistics", errors), expected,
               f"$.statistics.{key}", errors)
    if stats.get("bootstrap_seed") != seeds.get("bootstrap"):
        errors.append("$.statistics.bootstrap_seed: must match $.seeds.bootstrap")

    safety = _mapping(_required(root, "safety_thresholds", "$", errors),
                      "$.safety_thresholds", errors)
    for key, expected in {
        "fpr_upper": 0.03,
        "fnr_upper": 0.10,
        "wrong_decision_worsening_upper_pp": 1,
    }.items():
        _exact(_required(safety, key, "$.safety_thresholds", errors), expected,
               f"$.safety_thresholds.{key}", errors)

    access = _mapping(_required(root, "label_access", "$", errors),
                      "$.label_access", errors)
    _exact(_required(access, "final_labels_revealed", "$.label_access", errors),
           False, "$.label_access.final_labels_revealed", errors)
    adjudicator = _mapping(_required(access, "adjudicator", "$.label_access", errors),
                           "$.label_access.adjudicator", errors)
    _exact(_required(adjudicator, "independent", "$.label_access.adjudicator", errors),
           True, "$.label_access.adjudicator.independent", errors)
    _exact(_required(adjudicator, "blind_to_arm_outputs", "$.label_access.adjudicator", errors),
           True, "$.label_access.adjudicator.blind_to_arm_outputs", errors)
    _hex(_required(adjudicator, "attestation_sha256", "$.label_access.adjudicator", errors),
         HEX64, "$.label_access.adjudicator.attestation_sha256", errors)
    _list(_required(root, "exclusion_rules", "$", errors),
          "$.exclusion_rules", errors)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument(
        "--allow-synthetic",
        action="store_true",
        help="accept an explicitly synthetic preflight fixture",
    )
    args = parser.parse_args()
    raw = args.manifest.read_bytes()
    try:
        data = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "FAIL", "errors": [str(exc)]}, indent=2))
        return 1
    errors = validate_manifest(data, allow_synthetic=args.allow_synthetic)
    result = {
        "status": "PASS" if not errors else "FAIL",
        "purpose": data.get("purpose") if isinstance(data, dict) else None,
        "manifest_sha256": hashlib.sha256(raw).hexdigest(),
        "independent_units": len(data.get("units", [])) if isinstance(data, dict) else 0,
        "errors": errors,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
