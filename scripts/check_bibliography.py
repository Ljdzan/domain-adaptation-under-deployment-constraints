#!/usr/bin/env python3
"""Check internal and optional manuscript-source bibliography consistency."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
EXPECTED_REFERENCE_COUNT = 157
SNAPSHOT_FIELDS = (
    "manuscript_ref",
    "bib_key",
    "year",
    "paper_title",
    "catalogue_records",
)
AUX_BIBCITE_RE = re.compile(r"\\bibcite\{([^}]+)\}\{\{(\d+)\}")
BIB_ENTRY_RE = re.compile(
    r"@[A-Za-z]+\s*\{\s*([^,\s]+)\s*,", re.MULTILINE
)


def normalize_ref(value: str) -> str:
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1].strip()
    return value


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return [
            {key: (value or "").strip() for key, value in row.items()}
            for row in csv.DictReader(handle)
        ]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def add_mapping(
    key: str,
    ref: str,
    source: str,
    key_to_ref: dict[str, str],
    ref_to_key: dict[str, str],
    errors: list[str],
) -> None:
    if not key and not ref:
        return
    if not key or not ref:
        errors.append(f"{source}: bib_key/manuscript_ref pair is incomplete")
        return
    previous_ref = key_to_ref.setdefault(key, ref)
    previous_key = ref_to_key.setdefault(ref, key)
    if previous_ref != ref:
        errors.append(
            f"{source}: {key!r} maps to both [{previous_ref}] and [{ref}]"
        )
    if previous_key != key:
        errors.append(
            f"{source}: reference [{ref}] maps to both {previous_key!r} and {key!r}"
        )


def parse_aux(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    return {key: ref for key, ref in AUX_BIBCITE_RE.findall(text)}


def parse_bib(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    return set(BIB_ENTRY_RE.findall(text))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--methods", type=Path, default=REPO_ROOT / "data" / "methods.csv"
    )
    parser.add_argument(
        "--figure5",
        type=Path,
        default=REPO_ROOT / "data" / "figure5_mapping.csv",
    )
    parser.add_argument(
        "--supporting-resources",
        type=Path,
        default=REPO_ROOT / "data" / "supporting_resources.csv",
    )
    parser.add_argument(
        "--benchmarks",
        type=Path,
        default=REPO_ROOT / "data" / "benchmarks.csv",
    )
    parser.add_argument(
        "--snapshot",
        type=Path,
        default=REPO_ROOT / "data" / "manuscript_reference_snapshot.csv",
        help="committed full-manuscript reference baseline",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=REPO_ROOT / "metadata" / "manuscript_snapshot.json",
        help="hash and record-count manifest for the committed snapshot",
    )
    parser.add_argument(
        "--snapshot-schema",
        type=Path,
        default=REPO_ROOT / "schema" / "manuscript_reference_snapshot.schema.json",
    )
    parser.add_argument(
        "--aux",
        type=Path,
        help="optional LaTeX .aux file for exact numeric-reference validation",
    )
    parser.add_argument(
        "--bib",
        type=Path,
        help="optional BibTeX file for exact key validation",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    errors: list[str] = []

    for path in (
        args.methods,
        args.figure5,
        args.supporting_resources,
        args.benchmarks,
        args.snapshot,
        args.manifest,
        args.snapshot_schema,
    ):
        if not path.is_file():
            errors.append(f"missing required data file: {path}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    methods = load_rows(args.methods)
    figures = load_rows(args.figure5)
    resources = load_rows(args.supporting_resources)
    benchmarks = load_rows(args.benchmarks)
    snapshot = load_rows(args.snapshot)
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors.append(f"could not parse {args.manifest}: {exc}")
        manifest = {}
    try:
        snapshot_schema = json.loads(args.snapshot_schema.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors.append(f"could not parse {args.snapshot_schema}: {exc}")
        snapshot_schema = {}
    if snapshot_schema.get("x-csv", {}).get("header") != list(SNAPSHOT_FIELDS):
        errors.append(
            f"{args.snapshot_schema}: x-csv.header disagrees with the snapshot CSV"
        )
    methods_by_id = {row.get("method_id", ""): row for row in methods}
    resources_by_id = {row.get("resource_id", ""): row for row in resources}
    key_to_ref: dict[str, str] = {}
    ref_to_key: dict[str, str] = {}
    catalogue_records: dict[str, list[str]] = {}

    snapshot_header = list(snapshot[0]) if snapshot else []
    if snapshot_header != list(SNAPSHOT_FIELDS):
        errors.append(
            f"{args.snapshot}: expected header {','.join(SNAPSHOT_FIELDS)}"
        )
    if len(snapshot) != EXPECTED_REFERENCE_COUNT:
        errors.append(
            f"{args.snapshot}: expected {EXPECTED_REFERENCE_COUNT} references, "
            f"found {len(snapshot)}"
        )
    if manifest.get("reference_count") != EXPECTED_REFERENCE_COUNT:
        errors.append(
            f"{args.manifest}: reference_count must be {EXPECTED_REFERENCE_COUNT}"
        )
    if manifest.get("reference_snapshot_sha256") != sha256(args.snapshot):
        errors.append(
            f"{args.manifest}: reference_snapshot_sha256 does not match {args.snapshot}"
        )
    expected_counts = {
        "named_methods": sum(row.get("entry_type") == "method" for row in methods),
        "context_entries": sum(
            row.get("entry_type") == "cross_mechanism_anchor" for row in methods
        ),
        "catalogue_entries": len(methods),
        "supporting_resources": len(resources),
        "benchmarks": len(benchmarks),
        "figure5_mappings": len(figures),
    }
    if manifest.get("catalogue_counts") != expected_counts:
        errors.append(
            f"{args.manifest}: catalogue_counts are stale; expected {expected_counts}"
        )
    source_hashes = manifest.get("source_sha256", {})
    if set(source_hashes) != {"aux", "bbl", "bib", "pdf", "tex"} or any(
        not re.fullmatch(r"[0-9a-f]{64}", str(value))
        for value in source_hashes.values()
    ):
        errors.append(
            f"{args.manifest}: source_sha256 must contain five lowercase SHA-256 hashes"
        )
    snapshot_key_to_ref: dict[str, str] = {}
    snapshot_ref_to_key: dict[str, str] = {}
    snapshot_by_key: dict[str, dict[str, str]] = {}
    for index, row in enumerate(snapshot, start=2):
        source = f"{args.snapshot}:{index}"
        key = row.get("bib_key", "")
        ref = normalize_ref(row.get("manuscript_ref", ""))
        if not key or not ref or not row.get("year", "") or not row.get(
            "paper_title", ""
        ):
            errors.append(f"{source}: required snapshot metadata is blank")
            continue
        add_mapping(
            key,
            ref,
            source,
            snapshot_key_to_ref,
            snapshot_ref_to_key,
            errors,
        )
        if key in snapshot_by_key:
            errors.append(f"{source}: duplicate snapshot bib_key {key!r}")
        snapshot_by_key[key] = row
    expected_refs = {str(number) for number in range(1, EXPECTED_REFERENCE_COUNT + 1)}
    if set(snapshot_ref_to_key) != expected_refs:
        missing = sorted(expected_refs - set(snapshot_ref_to_key), key=int)
        extra = sorted(set(snapshot_ref_to_key) - expected_refs, key=int)
        if missing:
            errors.append(
                f"{args.snapshot}: missing numeric references {', '.join(missing)}"
            )
        if extra:
            errors.append(
                f"{args.snapshot}: unexpected numeric references {', '.join(extra)}"
            )

    for index, row in enumerate(methods, start=2):
        add_mapping(
            row.get("bib_key", ""),
            normalize_ref(row.get("manuscript_ref", "")),
            f"{args.methods}:{index}",
            key_to_ref,
            ref_to_key,
            errors,
        )
        if row.get("bib_key", ""):
            catalogue_records.setdefault(row["bib_key"], []).append(
                f"method:{row.get('method_id', '')}"
            )

    for path, rows in (
        (args.supporting_resources, resources),
        (args.benchmarks, benchmarks),
    ):
        for index, row in enumerate(rows, start=2):
            add_mapping(
                row.get("bib_key", ""),
                normalize_ref(row.get("manuscript_ref", "")),
                f"{path}:{index}",
                key_to_ref,
                ref_to_key,
                errors,
            )
            if row.get("bib_key", ""):
                kind = "resource" if path == args.supporting_resources else "benchmark"
                id_field = "resource_id" if kind == "resource" else "benchmark_id"
                catalogue_records.setdefault(row["bib_key"], []).append(
                    f"{kind}:{row.get(id_field, '')}"
                )

    for index, row in enumerate(figures, start=2):
        method_id = row.get("method_id", "")
        source = f"{args.figure5}:{index}"
        supporting_resource_id = row.get("supporting_resource_id", "")
        current_ref = normalize_ref(row.get("current_ref", ""))
        figure_key = row.get("bib_key", "")
        if method_id:
            method = methods_by_id.get(method_id)
            if method is None:
                errors.append(f"{source}: unknown method_id {method_id!r}")
                continue
            method_ref = normalize_ref(method.get("manuscript_ref", ""))
            if current_ref != method_ref or figure_key != method.get("bib_key", ""):
                errors.append(
                    f"{source}: Figure 5 bibliography mapping disagrees with "
                    f"methods.csv for {method_id!r}"
                )
        elif supporting_resource_id:
            resource = resources_by_id.get(supporting_resource_id)
            if resource is None:
                errors.append(
                    f"{source}: unknown supporting_resource_id "
                    f"{supporting_resource_id!r}"
                )
                continue
            resource_ref = normalize_ref(resource.get("manuscript_ref", ""))
            if current_ref != resource_ref or figure_key != resource.get("bib_key", ""):
                errors.append(
                    f"{source}: Figure 5 bibliography mapping disagrees with "
                    f"supporting_resources.csv for {supporting_resource_id!r}"
                )
        else:
            errors.append(
                f"{source}: mapping has neither method_id nor supporting_resource_id"
            )
        add_mapping(
            figure_key,
            current_ref,
            source,
            key_to_ref,
            ref_to_key,
            errors,
        )

    if key_to_ref != snapshot_key_to_ref:
        missing = sorted(set(snapshot_key_to_ref) - set(key_to_ref))
        extra = sorted(set(key_to_ref) - set(snapshot_key_to_ref))
        if missing:
            errors.append(
                "catalogue is missing manuscript bibliography keys: "
                + ", ".join(missing)
            )
        if extra:
            errors.append(
                "catalogue contains keys absent from the manuscript snapshot: "
                + ", ".join(extra)
            )
        for key in sorted(set(key_to_ref) & set(snapshot_key_to_ref)):
            if key_to_ref[key] != snapshot_key_to_ref[key]:
                errors.append(
                    f"{key!r}: catalogue has [{key_to_ref[key]}], snapshot has "
                    f"[{snapshot_key_to_ref[key]}]"
                )

    for path, rows, kind, id_field in (
        (args.methods, methods, "method", "method_id"),
        (
            args.supporting_resources,
            resources,
            "resource",
            "resource_id",
        ),
        (args.benchmarks, benchmarks, "benchmark", "benchmark_id"),
    ):
        for index, row in enumerate(rows, start=2):
            key = row.get("bib_key", "")
            if not key:
                continue
            snapshot_row = snapshot_by_key.get(key)
            if snapshot_row is None:
                continue
            source = f"{path}:{index}"
            if row.get("year", "") != snapshot_row.get("year", ""):
                errors.append(
                    f"{source}: year disagrees with snapshot for {key!r}"
                )
            if row.get("paper_title", "") != snapshot_row.get("paper_title", ""):
                errors.append(
                    f"{source}: paper_title disagrees with snapshot for {key!r}"
                )

    for key, snapshot_row in snapshot_by_key.items():
        expected_records = ";".join(sorted(catalogue_records.get(key, [])))
        if snapshot_row.get("catalogue_records", "") != expected_records:
            errors.append(
                f"{args.snapshot}: catalogue_records for {key!r} are stale; expected "
                f"{expected_records!r}"
            )

    if bool(args.aux) != bool(args.bib):
        errors.append("--aux and --bib must be supplied together")
    elif args.aux and args.bib:
        if not args.aux.is_file():
            errors.append(f"missing .aux file: {args.aux}")
        if not args.bib.is_file():
            errors.append(f"missing .bib file: {args.bib}")
        if args.aux.is_file() and args.bib.is_file():
            aux_map = parse_aux(args.aux)
            bib_keys = parse_bib(args.bib)
            if aux_map != snapshot_key_to_ref:
                errors.append(
                    "compiled .aux bibliography mapping differs from the committed "
                    "manuscript snapshot"
                )
            for key, ref in sorted(snapshot_key_to_ref.items()):
                if key not in bib_keys:
                    errors.append(f"bibliography key {key!r} is absent from {args.bib}")
                compiled_ref = aux_map.get(key)
                if compiled_ref is None:
                    errors.append(f"bibliography key {key!r} is absent from {args.aux}")
                elif compiled_ref != ref:
                    errors.append(
                        f"{key!r}: CSV has [{ref}], but compiled manuscript has "
                        f"[{compiled_ref}]"
                    )

    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        print(f"Bibliography check failed: {len(errors)} error(s).", file=sys.stderr)
        return 1

    source_note = "committed 157-reference manuscript snapshot"
    if args.aux and args.bib:
        source_note += ", .aux numbering, and .bib keys"
    print(
        f"Validated {len(key_to_ref)} bibliography mappings against {source_note}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
