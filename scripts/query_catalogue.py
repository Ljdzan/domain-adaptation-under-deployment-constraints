#!/usr/bin/env python3
"""Filter the method catalogue by manuscript-aligned fields."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
FILTERS = {
    "paradigm": "paradigm",
    "entry_type": "entry_type",
    "regime": "regime",
    "task": "task",
    "axis1": "axis_1_target_supervision",
    "axis2": "axis_2_source_access",
    "axis3": "axis_3_label_space",
    "axis4": "axis_4_target_protocol",
    "code_status": "code_status",
}
OUTPUT_FIELDS = (
    "method_id",
    "canonical_name",
    "year",
    "entry_type",
    "paradigm",
    "regime",
    "task",
    "axis_1_target_supervision",
    "axis_2_source_access",
    "axis_3_label_space",
    "axis_4_target_protocol",
    "manuscript_ref",
    "bib_key",
    "paper_url",
    "code_url",
    "code_status",
)


def load(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return [
            {key: (value or "").strip() for key, value in row.items()}
            for row in csv.DictReader(handle)
        ]


def token_matches(value: str, requested: str) -> bool:
    return requested in {token.strip() for token in value.split(";")}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data", type=Path, default=REPO_ROOT / "data" / "methods.csv"
    )
    for option in FILTERS:
        parser.add_argument(f"--{option.replace('_', '-')}")
    parser.add_argument("--year-from", type=int)
    parser.add_argument("--year-to", type=int)
    parser.add_argument(
        "--text", help="case-insensitive search across name, aliases, title, and notes"
    )
    parser.add_argument(
        "--format", choices=("table", "csv", "json"), default="table"
    )
    parser.add_argument(
        "--list-values",
        action="store_true",
        help="print observed controlled values and exit",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if not args.data.is_file():
        print(f"ERROR: missing catalogue {args.data}", file=sys.stderr)
        return 1
    data = load(args.data)

    if args.list_values:
        for option, field in FILTERS.items():
            values = sorted(
                {
                    token
                    for row in data
                    for token in row.get(field, "").split(";")
                    if token
                }
            )
            print(f"{option}: {', '.join(values)}")
        return 0

    selected: list[dict[str, str]] = []
    for row in data:
        keep = True
        for option, field in FILTERS.items():
            requested = getattr(args, option)
            if requested and not token_matches(row.get(field, ""), requested):
                keep = False
                break
        if not keep:
            continue
        year = int(row["year"]) if row.get("year", "").isdigit() else 0
        if args.year_from is not None and year < args.year_from:
            continue
        if args.year_to is not None and year > args.year_to:
            continue
        if args.text:
            haystack = " ".join(
                row.get(field, "")
                for field in ("canonical_name", "aliases", "paper_title", "notes")
            ).casefold()
            if args.text.casefold() not in haystack:
                continue
        selected.append(row)

    selected.sort(
        key=lambda row: (
            int(row["year"]) if row.get("year", "").isdigit() else 9999,
            row.get("canonical_name", "").casefold(),
        )
    )
    compact = [{field: row.get(field, "") for field in OUTPUT_FIELDS} for row in selected]

    if args.format == "json":
        print(json.dumps(compact, indent=2, ensure_ascii=False))
    elif args.format == "csv":
        writer = csv.DictWriter(sys.stdout, fieldnames=OUTPUT_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(compact)
    else:
        print("method_id\tyear\tparadigm\tregime\tref\tcode_status\tcanonical_name")
        for row in compact:
            print(
                "\t".join(
                    (
                        row["method_id"],
                        row["year"],
                        row["paradigm"],
                        row["regime"],
                        row["manuscript_ref"] or "unmapped",
                        row["code_status"],
                        row["canonical_name"],
                    )
                )
            )
        print(f"\n{len(compact)} matching record(s).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
