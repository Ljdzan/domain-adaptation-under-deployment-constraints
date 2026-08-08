#!/usr/bin/env python3
"""Check internal and optional manuscript-source bibliography consistency."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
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
    methods_by_id = {row.get("method_id", ""): row for row in methods}
    resources_by_id = {row.get("resource_id", ""): row for row in resources}
    key_to_ref: dict[str, str] = {}
    ref_to_key: dict[str, str] = {}

    for index, row in enumerate(methods, start=2):
        add_mapping(
            row.get("bib_key", ""),
            normalize_ref(row.get("manuscript_ref", "")),
            f"{args.methods}:{index}",
            key_to_ref,
            ref_to_key,
            errors,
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
            for key, ref in sorted(key_to_ref.items()):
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

    source_note = "internal CSV mapping"
    if args.aux and args.bib:
        source_note += ", .aux numbering, and .bib keys"
    print(
        f"Validated {len(key_to_ref)} bibliography mappings against {source_note}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
