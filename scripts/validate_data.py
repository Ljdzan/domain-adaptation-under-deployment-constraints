#!/usr/bin/env python3
"""Validate the survey companion catalogue using only the Python standard library.

The four CSV files are the authoritative data sources:

* ``data/methods.csv`` contains method-level metadata.
* ``data/supporting_resources.csv`` separates foundations, theory, and studies.
* ``data/benchmarks.csv`` records benchmark and dataset resources.
* ``data/figure5_mapping.csv`` resolves Figure 5 labels through stable IDs.

This validator deliberately checks structure and internal consistency without
making network requests.  Live URL checks belong to ``check_links.py``.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlparse


REPO_ROOT = Path(__file__).resolve().parents[1]
EXPECTED_METHOD_COUNT = 102
EXPECTED_SUPPORTING_RESOURCE_COUNT = 46
EXPECTED_BENCHMARK_COUNT = 11
EXPECTED_FIGURE5_COUNT = 13

METHOD_FIELDS = (
    "method_id",
    "canonical_name",
    "aliases",
    "entry_type",
    "year",
    "paradigm",
    "regime",
    "task",
    "modality",
    "bridge_proxy",
    "anchor",
    "stabilizer",
    "update_locus",
    "feasible_update_set",
    "retained_state",
    "axis_1_target_supervision",
    "axis_2_source_access",
    "axis_3_label_space",
    "axis_4_target_protocol",
    "primary_failure_surface",
    "compound_crisis",
    "selection_channel",
    "resource_footprint",
    "manuscript_ref",
    "bib_key",
    "manuscript_section",
    "figure_or_table",
    "paper_title",
    "paper_url",
    "code_url",
    "code_status",
    "last_verified",
    "notes",
)

FIGURE5_FIELDS = (
    "figure_order",
    "figure5_label",
    "method_id",
    "supporting_resource_id",
    "canonical_name",
    "displayed_ref",
    "current_ref",
    "bib_key",
    "mapping_status",
    "figure_marker_paradigm",
    "catalogue_paradigm",
    "figure_marker_label_space",
    "figure_marker_components",
    "zone",
    "notes",
)

SUPPORTING_RESOURCE_FIELDS = (
    "resource_id",
    "canonical_name",
    "resource_type",
    "year",
    "role",
    "manuscript_ref",
    "bib_key",
    "paper_title",
    "paper_url",
    "code_url",
    "code_status",
    "last_verified",
    "notes",
)

BENCHMARK_FIELDS = (
    "benchmark_id",
    "canonical_name",
    "benchmark_type",
    "year",
    "task",
    "modality",
    "regime_coverage",
    "manuscript_ref",
    "bib_key",
    "paper_title",
    "paper_url",
    "homepage_url",
    "last_verified",
    "notes",
)

ENTRY_TYPES = {"method", "cross_mechanism_anchor"}
PARADIGMS = {"A", "B", "C", "D", "A/C", "B/C", "C/D", "cross_cutting"}
CODE_STATUSES = {
    "official_active",
    "official_archived",
    "official_deprecated",
    "project_page_only",
    "not_verified",
    "no_public_code",
    "community_only",
}
RESOURCE_TYPES = {
    "statistical_foundation",
    "generative_foundation",
    "foundation_model_prior",
    "uncertainty_calibration",
    "theory",
    "survey",
    "protocol_study",
}
BENCHMARK_TYPES = {"benchmark_suite", "dataset", "corruption_benchmark"}

# The list includes the explicit exception states needed by Figure 5.  Keeping
# these states machine-readable prevents a known typo/alias from being silently
# presented as an ordinary one-to-one citation mapping.
MAPPING_STATUSES = {
    "exact",
    "label_corrected",
    "alias_resolved",
    "bibliography_unmapped",
    "prior_only",
}

FIGURE_MARKER_PARADIGMS = {"A", "B", "C", "D", "A/C", "B/C", "C/D"}
FIGURE_MARKER_LABEL_SPACES = {"closed_set", "open_partial_universal"}
FIGURE_MARKER_COMPONENTS = {
    "blue_circle",
    "orange_circle",
    "blue_diamond",
    "blue_triangle",
    "yellow_triangle",
    "red_star",
}
FIGURE5_ZONES = {
    "zone_i_old_world",
    "zone_ii_source_free",
    "zone_iii_frontier",
}
UNMAPPED_METHOD_IDS = {"m-3c-gan"}

AXIS_ENUMS = {
    "axis_1_target_supervision": {
        "unlabeled_target",
        "few_shot_target",
        "semi_supervised_target",
        "weakly_supervised_target",
        "no_target_labels",
        "no_target_data",
        "target_text_only",
        "not_applicable",
        "mixed_or_unspecified",
    },
    "axis_2_source_access": {
        "source_data_accessible",
        "source_model_only",
        "pretrained_prior",
        "multiple_sources_accessible",
        "federated_sources",
        "synthetic_or_generated_source",
        "mixed",
    },
    "axis_3_label_space": {
        "closed_set",
        "partial_set",
        "open_set",
        "universal",
        "category_shift",
        "mixed_or_unspecified",
        "not_applicable",
    },
    "axis_4_target_protocol": {
        "offline_batch",
        "test_batch",
        "online_streaming",
        "continual_streaming",
        "no_update_inference",
        "test_sample",
        "not_applicable",
        "federated_rounds",
        "mixed",
        "unspecified",
    },
}

REGIMES = {
    "classical_uda",
    "semi_supervised_da",
    "sfda",
    "universal_sfda",
    "tta",
    "continual_tta",
    "open_set_da",
    "partial_da",
    "universal_da",
    "multi_source_da",
    "continual_multi_source_da",
    "federated_da",
    "federated_domain_generalization",
    "zero_shot_da",
    "foundation_model_da",
    "simulation_to_real",
    "source_free_generation",
    "open_set_recognition",
    "data_free_transfer",
}
TASKS = {
    "classification",
    "semantic_segmentation",
    "object_detection",
    "re_identification",
    "general",
}
MODALITIES = {
    "vision",
    "vision_language",
    "language",
    "multimodal",
    "remote_sensing",
    "medical_imaging",
    "synthetic_to_real",
}
COMPOUND_CRISES = {
    "identifiability",
    "validation",
    "stability",
    "source_conflict",
    "semantic_preservation",
    "interface_fragility",
    "not_applicable",
}
SELECTION_CHANNELS = {
    "source_validation_or_unsupervised_proxy",
    "source_validation_or_predeclared",
    "proxy_only_or_predeclared",
    "source_few_shot_or_target_proxy",
    "distributed_predeclared",
    "no_update",
    "not_specified",
}
RESOURCE_FOOTPRINTS = {
    "low",
    "low_to_moderate",
    "moderate",
    "moderate_to_high",
    "high",
    "very_high",
    "not_reported",
}

REQUIRED_METHOD_VALUES = (
    "method_id",
    "canonical_name",
    "entry_type",
    "year",
    "paradigm",
    "regime",
    "task",
    "modality",
    "bridge_proxy",
    "anchor",
    "stabilizer",
    "update_locus",
    "feasible_update_set",
    "retained_state",
    "axis_1_target_supervision",
    "axis_2_source_access",
    "axis_3_label_space",
    "axis_4_target_protocol",
    "primary_failure_surface",
    "compound_crisis",
    "selection_channel",
    "resource_footprint",
    "manuscript_section",
    "paper_title",
    "paper_url",
    "code_status",
    "last_verified",
)

METHOD_ID_RE = re.compile(r"^m-[a-z0-9]+(?:-[a-z0-9]+)*$")
BIB_KEY_RE = re.compile(r"^ref[A-Za-z0-9]+$")
TOKEN_LIST_RE = re.compile(r"^[a-z0-9_]+(?:;[a-z0-9_]+)*$")
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


@dataclass
class Diagnostics:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def report(self) -> None:
        for message in self.warnings:
            print(f"WARNING: {message}", file=sys.stderr)
        for message in self.errors:
            print(f"ERROR: {message}", file=sys.stderr)


def read_csv(path: Path, diagnostics: Diagnostics) -> tuple[list[str], list[dict[str, str]]]:
    if not path.is_file():
        diagnostics.error(f"missing CSV file: {path}")
        return [], []

    try:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames is None:
                diagnostics.error(f"{path}: missing header row")
                return [], []
            fieldnames = [name.strip() for name in reader.fieldnames]
            rows: list[dict[str, str]] = []
            for line_number, raw in enumerate(reader, start=2):
                if None in raw:
                    diagnostics.error(
                        f"{path}:{line_number}: row has more values than the header"
                    )
                row = {
                    str(key).strip(): (value or "").strip()
                    for key, value in raw.items()
                    if key is not None
                }
                row["__line__"] = str(line_number)
                rows.append(row)
            return fieldnames, rows
    except (OSError, UnicodeError, csv.Error) as exc:
        diagnostics.error(f"could not read {path}: {exc}")
        return [], []


def validate_header(
    path: Path,
    actual: list[str],
    expected: tuple[str, ...],
    diagnostics: Diagnostics,
) -> None:
    missing = [field for field in expected if field not in actual]
    extra = [field for field in actual if field not in expected]
    if missing:
        diagnostics.error(f"{path}: missing columns: {', '.join(missing)}")
    if extra:
        diagnostics.error(f"{path}: unexpected columns: {', '.join(extra)}")
    if not missing and not extra and actual != list(expected):
        diagnostics.error(
            f"{path}: columns are not in the documented order; expected "
            + ",".join(expected)
        )


def validate_schema_contract(path: Path, diagnostics: Diagnostics) -> None:
    if not path.is_file():
        diagnostics.error(f"missing schema file: {path}")
        return
    try:
        schema = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        diagnostics.error(f"could not parse {path}: {exc}")
        return

    header = schema.get("x-csv", {}).get("header")
    if header != list(METHOD_FIELDS):
        diagnostics.error(
            f"{path}: x-csv.header must exactly match the documented methods.csv header"
        )

    properties = schema.get("properties", {})
    enum_contracts = {
        "entry_type": ENTRY_TYPES,
        "paradigm": PARADIGMS,
        "modality": MODALITIES,
        "compound_crisis": COMPOUND_CRISES,
        "selection_channel": SELECTION_CHANNELS,
        "resource_footprint": RESOURCE_FOOTPRINTS,
        "code_status": CODE_STATUSES,
    }
    for field_name, expected in enum_contracts.items():
        actual = properties.get(field_name, {}).get("enum")
        if not isinstance(actual, list) or set(actual) != expected:
            diagnostics.error(
                f"{path}: enum for {field_name} disagrees with validate_data.py"
            )

    multi_value_contracts = {
        "task": TASKS,
        **AXIS_ENUMS,
    }
    for field_name, expected in multi_value_contracts.items():
        actual = properties.get(field_name, {}).get("x-controlled-values")
        if not isinstance(actual, list) or set(actual) != expected:
            diagnostics.error(
                f"{path}: x-controlled-values for {field_name} disagrees with "
                "validate_data.py"
            )


def validate_auxiliary_schema_contract(
    path: Path, expected_header: tuple[str, ...], diagnostics: Diagnostics
) -> None:
    if not path.is_file():
        diagnostics.error(f"missing schema file: {path}")
        return
    try:
        schema = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        diagnostics.error(f"could not parse {path}: {exc}")
        return
    if schema.get("x-csv", {}).get("header") != list(expected_header):
        diagnostics.error(
            f"{path}: x-csv.header must match its authoritative CSV header"
        )


def is_http_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def split_multi(value: str) -> list[str]:
    return [token.strip() for token in value.split(";") if token.strip()]


def normalize_ref(value: str) -> str:
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1].strip()
    return value


def validate_methods(
    path: Path, rows: list[dict[str, str]], diagnostics: Diagnostics
) -> dict[str, dict[str, str]]:
    by_id: dict[str, dict[str, str]] = {}
    names: dict[str, str] = {}
    bib_to_ref: dict[str, str] = {}
    ref_to_bib: dict[str, str] = {}
    today = dt.date.today()

    if not rows:
        diagnostics.error(f"{path}: catalogue must contain at least one method row")
        return by_id

    for row in rows:
        line = row["__line__"]
        where = f"{path}:{line}"
        for field_name in REQUIRED_METHOD_VALUES:
            if not row.get(field_name, ""):
                diagnostics.error(f"{where}: required field {field_name!r} is blank")

        method_id = row.get("method_id", "")
        if method_id and not METHOD_ID_RE.fullmatch(method_id):
            diagnostics.error(
                f"{where}: method_id {method_id!r} must use the stable m-kebab-case form"
            )
        if method_id in by_id:
            diagnostics.error(
                f"{where}: duplicate method_id {method_id!r}; first seen on line "
                f"{by_id[method_id]['__line__']}"
            )
        elif method_id:
            by_id[method_id] = row

        canonical_name = row.get("canonical_name", "")
        normalized_name = canonical_name.casefold()
        if normalized_name in names:
            diagnostics.error(
                f"{where}: duplicate canonical_name {canonical_name!r}; first seen "
                f"on line {names[normalized_name]}"
            )
        elif canonical_name:
            names[normalized_name] = line

        year = row.get("year", "")
        if year and (not year.isdigit() or not 1900 <= int(year) <= today.year + 1):
            diagnostics.error(f"{where}: invalid publication year {year!r}")

        if row.get("entry_type", "") not in ENTRY_TYPES:
            diagnostics.error(
                f"{where}: entry_type must be one of {sorted(ENTRY_TYPES)}"
            )
        if row.get("paradigm", "") not in PARADIGMS:
            diagnostics.error(
                f"{where}: paradigm must be one of {sorted(PARADIGMS)}"
            )
        for token in split_multi(row.get("regime", "")):
            if token not in REGIMES:
                diagnostics.error(
                    f"{where}: regime value {token!r} must be one of {sorted(REGIMES)}"
                )
        for field_name, allowed_values in (
            ("modality", MODALITIES),
            ("compound_crisis", COMPOUND_CRISES),
            ("selection_channel", SELECTION_CHANNELS),
            ("resource_footprint", RESOURCE_FOOTPRINTS),
        ):
            value = row.get(field_name, "")
            if value not in allowed_values:
                diagnostics.error(
                    f"{where}: {field_name} value {value!r} must be one of "
                    f"{sorted(allowed_values)}"
                )
        for token in split_multi(row.get("task", "")):
            if token not in TASKS:
                diagnostics.error(
                    f"{where}: task value {token!r} must be one of {sorted(TASKS)}"
                )
        code_status = row.get("code_status", "")
        if code_status not in CODE_STATUSES:
            diagnostics.error(
                f"{where}: code_status must be one of {sorted(CODE_STATUSES)}"
            )

        for multi_field in (
            "aliases",
            "task",
            "modality",
            "bridge_proxy",
            "anchor",
            "stabilizer",
            "update_locus",
            "feasible_update_set",
            "retained_state",
            "axis_1_target_supervision",
            "axis_2_source_access",
            "axis_3_label_space",
            "axis_4_target_protocol",
            "primary_failure_surface",
            "compound_crisis",
            "selection_channel",
            "figure_or_table",
        ):
            value = row.get(multi_field, "")
            if value and any(not token for token in value.split(";")):
                diagnostics.error(
                    f"{where}: {multi_field} contains an empty semicolon-delimited value"
                )
            if value and multi_field in {
                "bridge_proxy",
                "anchor",
                "stabilizer",
                "update_locus",
                "feasible_update_set",
                "retained_state",
                "primary_failure_surface",
            } and not TOKEN_LIST_RE.fullmatch(value):
                diagnostics.error(
                    f"{where}: {multi_field} must be a semicolon-delimited token list "
                    "using lowercase letters, digits, and underscores"
                )

        for axis_field, allowed_values in AXIS_ENUMS.items():
            for token in split_multi(row.get(axis_field, "")):
                if token not in allowed_values:
                    diagnostics.error(
                        f"{where}: {axis_field} value {token!r} must be one of "
                        f"{sorted(allowed_values)}"
                    )

        for url_field in ("paper_url", "code_url"):
            value = row.get(url_field, "")
            if value and not is_http_url(value):
                diagnostics.error(
                    f"{where}: {url_field} must be a complete http(s) URL, got {value!r}"
                )

        code_url = row.get("code_url", "")
        if code_status in {
            "official_active",
            "official_archived",
            "official_deprecated",
            "project_page_only",
            "community_only",
        } and not code_url:
            diagnostics.error(
                f"{where}: code_status {code_status!r} requires a code_url"
            )
        if code_status in {"not_verified", "no_public_code"} and code_url:
            diagnostics.error(
                f"{where}: code_status {code_status!r} cannot be combined with a code_url"
            )

        verified = row.get("last_verified", "")
        if verified:
            if not ISO_DATE_RE.fullmatch(verified):
                diagnostics.error(f"{where}: last_verified must use YYYY-MM-DD")
            else:
                try:
                    verified_date = dt.date.fromisoformat(verified)
                    if verified_date > today:
                        diagnostics.warn(
                            f"{where}: last_verified {verified!r} is later than the "
                            "runner's current date"
                        )
                except ValueError:
                    diagnostics.error(f"{where}: invalid last_verified date {verified!r}")

        manuscript_ref = normalize_ref(row.get("manuscript_ref", ""))
        bib_key = row.get("bib_key", "")
        if bool(manuscript_ref) != bool(bib_key):
            diagnostics.error(
                f"{where}: manuscript_ref and bib_key must either both be set or "
                "both be blank"
            )
        if manuscript_ref and (
            not manuscript_ref.isdigit() or int(manuscript_ref) <= 0
        ):
            diagnostics.error(
                f"{where}: manuscript_ref must be a positive integer "
                "(brackets are optional)"
            )
        if bib_key and not BIB_KEY_RE.fullmatch(bib_key):
            diagnostics.error(f"{where}: invalid bibliography key {bib_key!r}")
        if bib_key and manuscript_ref:
            previous_ref = bib_to_ref.setdefault(bib_key, manuscript_ref)
            previous_key = ref_to_bib.setdefault(manuscript_ref, bib_key)
            if previous_ref != manuscript_ref:
                diagnostics.error(
                    f"{where}: bib_key {bib_key!r} maps to both references "
                    f"{previous_ref} and {manuscript_ref}"
                )
            if previous_key != bib_key:
                diagnostics.error(
                    f"{where}: manuscript reference {manuscript_ref} maps to both "
                    f"{previous_key!r} and {bib_key!r}"
                )

        # Figure-only labels can be identified without fabricating a bibliography
        # mapping.  They remain explicit exceptions until the manuscript itself
        # contains the corresponding primary-paper key.
        if not manuscript_ref and not bib_key and method_id not in UNMAPPED_METHOD_IDS:
            diagnostics.error(
                f"{where}: only {sorted(UNMAPPED_METHOD_IDS)} may omit "
                "manuscript_ref and bib_key"
            )
        if method_id in UNMAPPED_METHOD_IDS and (manuscript_ref or bib_key):
            diagnostics.error(
                f"{where}: {method_id} must remain explicitly bibliography-unmapped "
                "until the manuscript snapshot itself contains its citation"
            )

    return by_id


def validate_supporting_resources(
    path: Path, rows: list[dict[str, str]], diagnostics: Diagnostics
) -> dict[str, dict[str, str]]:
    by_id: dict[str, dict[str, str]] = {}
    names: dict[str, str] = {}
    today = dt.date.today()
    required = (
        "resource_id",
        "canonical_name",
        "resource_type",
        "year",
        "role",
        "manuscript_ref",
        "bib_key",
        "paper_title",
        "paper_url",
        "code_status",
        "last_verified",
    )
    if not rows:
        diagnostics.error(f"{path}: supporting-resource table must not be empty")
        return by_id

    for row in rows:
        line = row["__line__"]
        where = f"{path}:{line}"
        for field_name in required:
            if not row.get(field_name, ""):
                diagnostics.error(f"{where}: required field {field_name!r} is blank")

        resource_id = row.get("resource_id", "")
        if not re.fullmatch(r"sr-[a-z0-9][a-z0-9._-]*", resource_id):
            diagnostics.error(f"{where}: resource_id must use the sr-* identifier form")
        if resource_id in by_id:
            diagnostics.error(
                f"{where}: duplicate resource_id {resource_id!r}; first seen on "
                f"line {by_id[resource_id]['__line__']}"
            )
        elif resource_id:
            by_id[resource_id] = row

        name = row.get("canonical_name", "")
        folded = name.casefold()
        if folded in names:
            diagnostics.error(
                f"{where}: duplicate supporting-resource name {name!r}; first seen "
                f"on line {names[folded]}"
            )
        elif name:
            names[folded] = line

        if row.get("resource_type", "") not in RESOURCE_TYPES:
            diagnostics.error(
                f"{where}: resource_type must be one of {sorted(RESOURCE_TYPES)}"
            )
        year = row.get("year", "")
        if year and (not year.isdigit() or not 1900 <= int(year) <= today.year + 1):
            diagnostics.error(f"{where}: invalid publication year {year!r}")

        manuscript_ref = normalize_ref(row.get("manuscript_ref", ""))
        bib_key = row.get("bib_key", "")
        if not manuscript_ref.isdigit() or int(manuscript_ref) <= 0:
            diagnostics.error(f"{where}: manuscript_ref must be a positive integer")
        if not BIB_KEY_RE.fullmatch(bib_key):
            diagnostics.error(f"{where}: invalid bibliography key {bib_key!r}")

        for url_field in ("paper_url", "code_url"):
            value = row.get(url_field, "")
            if value and not is_http_url(value):
                diagnostics.error(f"{where}: invalid {url_field} {value!r}")
        if not row.get("paper_url", "") and "unverified" not in row.get(
            "notes", ""
        ).casefold():
            diagnostics.error(
                f"{where}: a blank paper_url requires an explicit unverified note"
            )
        code_status = row.get("code_status", "")
        if code_status not in CODE_STATUSES:
            diagnostics.error(
                f"{where}: code_status must be one of {sorted(CODE_STATUSES)}"
            )
        if code_status in {
            "official_active",
            "official_archived",
            "official_deprecated",
            "project_page_only",
            "community_only",
        } and not row.get("code_url", ""):
            diagnostics.error(f"{where}: code_status {code_status!r} requires code_url")
        if code_status in {"not_verified", "no_public_code"} and row.get(
            "code_url", ""
        ):
            diagnostics.error(
                f"{where}: code_status {code_status!r} cannot have code_url"
            )

        verified = row.get("last_verified", "")
        try:
            verified_date = dt.date.fromisoformat(verified)
            if verified_date > today:
                diagnostics.error(
                    f"{where}: last_verified {verified!r} is later than the runner's date"
                )
        except ValueError:
            diagnostics.error(f"{where}: last_verified must be a valid YYYY-MM-DD date")

    return by_id


def validate_benchmarks(
    path: Path, rows: list[dict[str, str]], diagnostics: Diagnostics
) -> dict[str, dict[str, str]]:
    by_id: dict[str, dict[str, str]] = {}
    names: dict[str, str] = {}
    today = dt.date.today()
    required = (
        "benchmark_id",
        "canonical_name",
        "benchmark_type",
        "year",
        "task",
        "modality",
        "regime_coverage",
        "manuscript_ref",
        "bib_key",
        "paper_title",
        "paper_url",
        "last_verified",
    )
    if not rows:
        diagnostics.error(f"{path}: benchmark table must not be empty")
        return by_id

    for row in rows:
        line = row["__line__"]
        where = f"{path}:{line}"
        for field_name in required:
            if not row.get(field_name, ""):
                diagnostics.error(f"{where}: required field {field_name!r} is blank")

        benchmark_id = row.get("benchmark_id", "")
        if not re.fullmatch(r"(?:bm|ds)-[a-z0-9][a-z0-9._-]*", benchmark_id):
            diagnostics.error(
                f"{where}: benchmark_id must use the bm-* or ds-* identifier form"
            )
        if benchmark_id in by_id:
            diagnostics.error(
                f"{where}: duplicate benchmark_id {benchmark_id!r}; first seen on "
                f"line {by_id[benchmark_id]['__line__']}"
            )
        elif benchmark_id:
            by_id[benchmark_id] = row

        name = row.get("canonical_name", "")
        folded = name.casefold()
        if folded in names:
            diagnostics.error(
                f"{where}: duplicate benchmark name {name!r}; first seen on line "
                f"{names[folded]}"
            )
        elif name:
            names[folded] = line

        if row.get("benchmark_type", "") not in BENCHMARK_TYPES:
            diagnostics.error(
                f"{where}: benchmark_type must be one of {sorted(BENCHMARK_TYPES)}"
            )
        year = row.get("year", "")
        if year and (not year.isdigit() or not 1900 <= int(year) <= today.year + 1):
            diagnostics.error(f"{where}: invalid publication year {year!r}")

        manuscript_ref = normalize_ref(row.get("manuscript_ref", ""))
        bib_key = row.get("bib_key", "")
        if not manuscript_ref.isdigit() or int(manuscript_ref) <= 0:
            diagnostics.error(f"{where}: manuscript_ref must be a positive integer")
        if not BIB_KEY_RE.fullmatch(bib_key):
            diagnostics.error(f"{where}: invalid bibliography key {bib_key!r}")

        for url_field in ("paper_url", "homepage_url"):
            value = row.get(url_field, "")
            if value and not is_http_url(value):
                diagnostics.error(f"{where}: invalid {url_field} {value!r}")
        if not row.get("paper_url", "") and "unverified" not in row.get(
            "notes", ""
        ).casefold():
            diagnostics.error(
                f"{where}: a blank paper_url requires an explicit unverified note"
            )
        verified = row.get("last_verified", "")
        try:
            verified_date = dt.date.fromisoformat(verified)
            if verified_date > today:
                diagnostics.error(
                    f"{where}: last_verified {verified!r} is later than the runner's date"
                )
        except ValueError:
            diagnostics.error(f"{where}: last_verified must be a valid YYYY-MM-DD date")

    return by_id


def validate_global_bibliography_pairs(
    tables: list[tuple[Path, list[dict[str, str]], str]], diagnostics: Diagnostics
) -> None:
    key_to_ref: dict[str, str] = {}
    ref_to_key: dict[str, str] = {}
    for path, rows, ref_field in tables:
        for row in rows:
            ref = normalize_ref(row.get(ref_field, ""))
            key = row.get("bib_key", "")
            if not ref and not key:
                continue
            where = f"{path}:{row['__line__']}"
            prior_ref = key_to_ref.setdefault(key, ref)
            prior_key = ref_to_key.setdefault(ref, key)
            if prior_ref != ref:
                diagnostics.error(
                    f"{where}: bib_key {key!r} maps to references {prior_ref} and {ref}"
                )
            if prior_key != key:
                diagnostics.error(
                    f"{where}: reference {ref} maps to bib_keys {prior_key!r} and {key!r}"
                )


def validate_figure5(
    path: Path,
    rows: list[dict[str, str]],
    methods_by_id: dict[str, dict[str, str]],
    resources_by_id: dict[str, dict[str, str]],
    diagnostics: Diagnostics,
) -> None:
    orders: dict[int, str] = {}
    labels: dict[str, str] = {}
    referenced_ids: dict[str, str] = {}

    if not rows:
        diagnostics.error(f"{path}: Figure 5 mapping must contain at least one row")
        return
    if len(rows) != EXPECTED_FIGURE5_COUNT:
        diagnostics.error(
            f"{path}: expected {EXPECTED_FIGURE5_COUNT} labels in the current "
            f"Figure 5 snapshot, found {len(rows)}"
        )

    for row in rows:
        line = row["__line__"]
        where = f"{path}:{line}"
        for field_name in (
            "figure_order",
            "figure5_label",
            "canonical_name",
            "mapping_status",
            "figure_marker_paradigm",
            "figure_marker_label_space",
            "figure_marker_components",
            "zone",
        ):
            if not row.get(field_name, ""):
                diagnostics.error(f"{where}: required field {field_name!r} is blank")

        order_text = row.get("figure_order", "")
        if order_text:
            if not order_text.isdigit() or int(order_text) <= 0:
                diagnostics.error(f"{where}: figure_order must be a positive integer")
            else:
                order = int(order_text)
                if order in orders:
                    diagnostics.error(
                        f"{where}: duplicate figure_order {order}; first seen on line "
                        f"{orders[order]}"
                    )
                else:
                    orders[order] = line

        label = row.get("figure5_label", "")
        normalized_label = label.casefold()
        if normalized_label in labels:
            diagnostics.error(
                f"{where}: duplicate Figure 5 label {label!r}; first seen on line "
                f"{labels[normalized_label]}"
            )
        elif label:
            labels[normalized_label] = line

        method_id = row.get("method_id", "")
        supporting_resource_id = row.get("supporting_resource_id", "")
        if bool(method_id) == bool(supporting_resource_id):
            diagnostics.error(
                f"{where}: set exactly one of method_id or supporting_resource_id"
            )
            continue

        method = methods_by_id.get(method_id) if method_id else None
        if method_id:
            if method is None:
                diagnostics.error(
                    f"{where}: method_id {method_id!r} does not reference data/methods.csv"
                )
                continue
            if method_id in referenced_ids:
                diagnostics.error(
                    f"{where}: method_id {method_id!r} is mapped more than once in Figure 5"
                )
            else:
                referenced_ids[method_id] = line
        else:
            if not re.fullmatch(r"sr-[a-z0-9][a-z0-9._-]*", supporting_resource_id):
                diagnostics.error(
                    f"{where}: supporting_resource_id must use the sr-* identifier form"
                )
            if supporting_resource_id not in resources_by_id:
                diagnostics.error(
                    f"{where}: supporting_resource_id {supporting_resource_id!r} does "
                    "not reference data/supporting_resources.csv"
                )
            if supporting_resource_id in referenced_ids:
                diagnostics.error(
                    f"{where}: supporting_resource_id {supporting_resource_id!r} is "
                    "mapped more than once in Figure 5"
                )
            else:
                referenced_ids[supporting_resource_id] = line

        canonical = row.get("canonical_name", "")
        resource = resources_by_id.get(supporting_resource_id) if supporting_resource_id else None
        target = method or resource
        if method and canonical and canonical != method.get("canonical_name", ""):
            diagnostics.error(
                f"{where}: canonical_name differs from methods.csv for {method_id!r}"
            )
        if resource and row.get("mapping_status", "") != "prior_only" and canonical != resource.get(
            "canonical_name", ""
        ):
            diagnostics.error(
                f"{where}: canonical_name differs from supporting_resources.csv for "
                f"{supporting_resource_id!r}"
            )

        mapping_status = row.get("mapping_status", "")
        if mapping_status not in MAPPING_STATUSES:
            diagnostics.error(
                f"{where}: mapping_status must be one of {sorted(MAPPING_STATUSES)}"
            )

        current_ref = normalize_ref(row.get("current_ref", ""))
        displayed_ref = normalize_ref(row.get("displayed_ref", ""))
        mapped_ref = normalize_ref(target.get("manuscript_ref", "")) if target else current_ref
        bib_key = row.get("bib_key", "")
        mapped_key = target.get("bib_key", "") if target else bib_key
        if current_ref and (not current_ref.isdigit() or int(current_ref) <= 0):
            diagnostics.error(f"{where}: current_ref must be a positive integer")
        if displayed_ref and (
            not displayed_ref.isdigit() or int(displayed_ref) <= 0
        ):
            diagnostics.error(f"{where}: displayed_ref must be a positive integer")
        if current_ref != mapped_ref:
            diagnostics.error(
                f"{where}: current_ref {current_ref!r} does not match methods.csv "
                f"value {mapped_ref!r} for {method_id!r}"
            )
        if bib_key != mapped_key:
            diagnostics.error(
                f"{where}: bib_key {bib_key!r} does not match methods.csv value "
                f"{mapped_key!r} for {method_id!r}"
            )
        if mapping_status == "bibliography_unmapped" and (current_ref or bib_key):
            diagnostics.error(
                f"{where}: an unmapped Figure 5 entry must not claim current_ref/bib_key"
            )
        if mapping_status != "bibliography_unmapped" and not (current_ref and bib_key):
            diagnostics.error(
                f"{where}: mapped Figure 5 entries require current_ref and bib_key"
            )

        if mapping_status == "exact":
            if label != canonical:
                diagnostics.error(
                    f"{where}: exact mappings require figure5_label == canonical_name"
                )
            if displayed_ref != current_ref:
                diagnostics.error(
                    f"{where}: exact mappings require displayed_ref == current_ref"
                )
        if mapping_status == "label_corrected" and label == canonical:
            diagnostics.error(
                f"{where}: label_corrected requires a displayed/canonical label difference"
            )
        if mapping_status == "alias_resolved":
            aliases = set(split_multi(method.get("aliases", ""))) if method else set()
            if label not in aliases:
                diagnostics.error(
                    f"{where}: alias_resolved label {label!r} is absent from the "
                    "linked method's aliases"
                )

        if mapping_status == "prior_only" and not supporting_resource_id:
            diagnostics.error(
                f"{where}: prior_only must reference supporting_resource_id"
            )
        if mapping_status != "prior_only" and supporting_resource_id:
            diagnostics.error(
                f"{where}: supporting_resource_id is reserved for prior_only mappings"
            )

        figure_paradigm = row.get("figure_marker_paradigm", "")
        if figure_paradigm not in FIGURE_MARKER_PARADIGMS:
            diagnostics.error(
                f"{where}: figure_marker_paradigm must be one of "
                f"{sorted(FIGURE_MARKER_PARADIGMS)}"
            )
        catalogue_paradigm = row.get("catalogue_paradigm", "")
        if method and catalogue_paradigm != method.get("paradigm", ""):
            diagnostics.error(
                f"{where}: catalogue_paradigm must match methods.csv for {method_id!r}"
            )
        if resource and catalogue_paradigm:
            diagnostics.error(
                f"{where}: a supporting-resource mapping must leave "
                "catalogue_paradigm blank"
            )
        marker_label_spaces = set(
            split_multi(row.get("figure_marker_label_space", ""))
        )
        if not marker_label_spaces or not marker_label_spaces <= FIGURE_MARKER_LABEL_SPACES:
            diagnostics.error(
                f"{where}: figure_marker_label_space must use values from "
                f"{sorted(FIGURE_MARKER_LABEL_SPACES)}"
            )
        marker_components = set(split_multi(row.get("figure_marker_components", "")))
        if not marker_components or not marker_components <= FIGURE_MARKER_COMPONENTS:
            diagnostics.error(
                f"{where}: figure_marker_components must use values from "
                f"{sorted(FIGURE_MARKER_COMPONENTS)}"
            )
        has_blue = any(component.startswith("blue_") for component in marker_components)
        has_open_color = any(
            component.startswith(("orange_", "yellow_", "red_"))
            for component in marker_components
        )
        if has_blue != ("closed_set" in marker_label_spaces):
            diagnostics.error(
                f"{where}: blue marker components must correspond to closed_set"
            )
        if has_open_color != ("open_partial_universal" in marker_label_spaces):
            diagnostics.error(
                f"{where}: orange/yellow/red marker components must correspond to "
                "open_partial_universal"
            )
        if row.get("zone", "") not in FIGURE5_ZONES:
            diagnostics.error(
                f"{where}: zone must be one of {sorted(FIGURE5_ZONES)}"
            )

    if orders:
        expected = list(range(1, len(orders) + 1))
        if sorted(orders) != expected:
            diagnostics.error(
                f"{path}: figure_order values must be contiguous starting at 1; "
                f"found {sorted(orders)}"
            )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--methods",
        type=Path,
        default=REPO_ROOT / "data" / "methods.csv",
        help="path to methods.csv",
    )
    parser.add_argument(
        "--figure5",
        type=Path,
        default=REPO_ROOT / "data" / "figure5_mapping.csv",
        help="path to Figure 5 mapping CSV",
    )
    parser.add_argument(
        "--supporting-resources",
        type=Path,
        default=REPO_ROOT / "data" / "supporting_resources.csv",
        help="path to supporting resources CSV",
    )
    parser.add_argument(
        "--benchmarks",
        type=Path,
        default=REPO_ROOT / "data" / "benchmarks.csv",
        help="path to benchmark and dataset CSV",
    )
    parser.add_argument(
        "--schema",
        type=Path,
        default=REPO_ROOT / "schema" / "methods.schema.json",
        help="path to the row-level methods schema",
    )
    parser.add_argument(
        "--supporting-schema",
        type=Path,
        default=REPO_ROOT / "schema" / "supporting_resources.schema.json",
    )
    parser.add_argument(
        "--benchmarks-schema",
        type=Path,
        default=REPO_ROOT / "schema" / "benchmarks.schema.json",
    )
    parser.add_argument(
        "--figure5-schema",
        type=Path,
        default=REPO_ROOT / "schema" / "figure5_mapping.schema.json",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    diagnostics = Diagnostics()

    validate_schema_contract(args.schema, diagnostics)
    validate_auxiliary_schema_contract(
        args.supporting_schema, SUPPORTING_RESOURCE_FIELDS, diagnostics
    )
    validate_auxiliary_schema_contract(
        args.benchmarks_schema, BENCHMARK_FIELDS, diagnostics
    )
    validate_auxiliary_schema_contract(
        args.figure5_schema, FIGURE5_FIELDS, diagnostics
    )

    method_header, method_rows = read_csv(args.methods, diagnostics)
    figure_header, figure_rows = read_csv(args.figure5, diagnostics)
    resource_header, resource_rows = read_csv(args.supporting_resources, diagnostics)
    benchmark_header, benchmark_rows = read_csv(args.benchmarks, diagnostics)
    if method_header:
        validate_header(args.methods, method_header, METHOD_FIELDS, diagnostics)
    if figure_header:
        validate_header(args.figure5, figure_header, FIGURE5_FIELDS, diagnostics)
    if resource_header:
        validate_header(
            args.supporting_resources,
            resource_header,
            SUPPORTING_RESOURCE_FIELDS,
            diagnostics,
        )
    if benchmark_header:
        validate_header(args.benchmarks, benchmark_header, BENCHMARK_FIELDS, diagnostics)

    methods_by_id = validate_methods(args.methods, method_rows, diagnostics)
    resources_by_id = validate_supporting_resources(
        args.supporting_resources, resource_rows, diagnostics
    )
    validate_benchmarks(args.benchmarks, benchmark_rows, diagnostics)
    validate_figure5(
        args.figure5, figure_rows, methods_by_id, resources_by_id, diagnostics
    )
    validate_global_bibliography_pairs(
        [
            (args.methods, method_rows, "manuscript_ref"),
            (args.supporting_resources, resource_rows, "manuscript_ref"),
            (args.benchmarks, benchmark_rows, "manuscript_ref"),
            (args.figure5, figure_rows, "current_ref"),
        ],
        diagnostics,
    )
    if method_rows and len(method_rows) != EXPECTED_METHOD_COUNT:
        diagnostics.error(
            f"{args.methods}: expected the manuscript's {EXPECTED_METHOD_COUNT} unique "
            "catalogue entries, "
            f"found {len(method_rows)}"
        )
    if resource_rows and len(resource_rows) != EXPECTED_SUPPORTING_RESOURCE_COUNT:
        diagnostics.error(
            f"{args.supporting_resources}: expected "
            f"{EXPECTED_SUPPORTING_RESOURCE_COUNT} supporting resources in the "
            f"current snapshot, found {len(resource_rows)}"
        )
    if benchmark_rows and len(benchmark_rows) != EXPECTED_BENCHMARK_COUNT:
        diagnostics.error(
            f"{args.benchmarks}: expected {EXPECTED_BENCHMARK_COUNT} benchmarks in "
            f"the current snapshot, found {len(benchmark_rows)}"
        )
    diagnostics.report()

    if diagnostics.errors:
        print(
            f"Validation failed: {len(diagnostics.errors)} error(s), "
            f"{len(diagnostics.warnings)} warning(s).",
            file=sys.stderr,
        )
        return 1

    print(
        f"Validated {len(method_rows)} catalogue entries, "
        f"{len(resource_rows)} supporting resources, {len(benchmark_rows)} benchmarks, "
        f"and {len(figure_rows)} Figure 5 mappings "
        f"({len(diagnostics.warnings)} warning(s))."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
