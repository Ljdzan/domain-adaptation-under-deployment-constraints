#!/usr/bin/env python3
"""Build the public bibliography snapshot from local manuscript sources.

The manuscript files remain outside the repository.  Maintainers run this tool
at release time and commit only the derived CSV and hash manifest.  Continuous
integration then treats that committed snapshot as the public reference-number
baseline.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
AUX_BIBCITE_RE = re.compile(r"\\bibcite\{([^}]+)\}\{\{(\d+)\}")
BIB_ENTRY_RE = re.compile(
    r"(?m)^\s*@[A-Za-z]+\s*\{\s*([^,\s]+)\s*,"
)
SNAPSHOT_FIELDS = (
    "manuscript_ref",
    "bib_key",
    "year",
    "paper_title",
    "catalogue_records",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return [
            {key: (value or "").strip() for key, value in row.items()}
            for row in csv.DictReader(handle)
        ]


def parse_aux(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    pairs = AUX_BIBCITE_RE.findall(text)
    mapping = dict(pairs)
    if len(mapping) != len(pairs):
        raise ValueError("duplicate bibliography keys were found in the .aux file")
    return mapping


def _field_value(entry: str, field_name: str) -> str:
    match = re.search(rf"(?im)\b{re.escape(field_name)}\s*=\s*", entry)
    if not match:
        return ""
    index = match.end()
    if index >= len(entry):
        return ""
    opener = entry[index]
    if opener == "{":
        depth = 1
        cursor = index + 1
        while cursor < len(entry) and depth:
            if entry[cursor] == "{" and entry[cursor - 1] != "\\":
                depth += 1
            elif entry[cursor] == "}" and entry[cursor - 1] != "\\":
                depth -= 1
            cursor += 1
        return entry[index + 1 : cursor - 1].strip() if depth == 0 else ""
    if opener == '"':
        cursor = index + 1
        while cursor < len(entry):
            if entry[cursor] == '"' and entry[cursor - 1] != "\\":
                return entry[index + 1 : cursor].strip()
            cursor += 1
        return ""
    cursor = index
    while cursor < len(entry) and entry[cursor] not in ",\r\n":
        cursor += 1
    return entry[index:cursor].strip()


def parse_bib(path: Path) -> dict[str, dict[str, str]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    starts = list(BIB_ENTRY_RE.finditer(text))
    entries: dict[str, dict[str, str]] = {}
    for position, match in enumerate(starts):
        key = match.group(1)
        end = starts[position + 1].start() if position + 1 < len(starts) else len(text)
        block = text[match.start() : end]
        if key in entries:
            raise ValueError(f"duplicate BibTeX key: {key}")
        entries[key] = {
            "title": _field_value(block, "title"),
            "year": _field_value(block, "year"),
        }
    return entries


def normalize_title(value: str) -> str:
    value = re.sub(
        r"\\(?:[`'\"^~=.uvHtcdb])\s*\{?([A-Za-z])\}?",
        r"\1",
        value,
    )
    value = re.sub(r"\\[A-Za-z]+\*?", "", value)
    value = value.replace("{", "").replace("}", "")
    return re.sub(r"[^a-z0-9]+", "", value.casefold())


def collect_catalogue(
    tables: list[tuple[str, str, Path]],
) -> tuple[dict[str, dict[str, str]], dict[str, list[str]]]:
    metadata: dict[str, dict[str, str]] = {}
    records: dict[str, list[str]] = defaultdict(list)
    for kind, id_field, path in tables:
        for row in load_csv(path):
            key = row.get("bib_key", "")
            ref = row.get("manuscript_ref", "").strip("[] ")
            if not key and not ref:
                continue
            if not key or not ref:
                raise ValueError(f"{path}: incomplete bibliography pair for {row}")
            candidate = {
                "ref": ref,
                "year": row.get("year", ""),
                "title": row.get("paper_title", ""),
            }
            prior = metadata.setdefault(key, candidate)
            if prior != candidate:
                raise ValueError(
                    f"catalogue rows disagree for {key}: {prior!r} versus {candidate!r}"
                )
            records[key].append(f"{kind}:{row[id_field]}")
    return metadata, records


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aux", type=Path, required=True)
    parser.add_argument("--bib", type=Path, required=True)
    parser.add_argument("--tex", type=Path, required=True)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--bbl", type=Path, required=True)
    parser.add_argument("--compiled-on", required=True)
    parser.add_argument("--curated-on", required=True)
    parser.add_argument("--repository-version", required=True)
    parser.add_argument(
        "--methods", type=Path, default=REPO_ROOT / "data" / "methods.csv"
    )
    parser.add_argument(
        "--supporting-resources",
        type=Path,
        default=REPO_ROOT / "data" / "supporting_resources.csv",
    )
    parser.add_argument(
        "--benchmarks", type=Path, default=REPO_ROOT / "data" / "benchmarks.csv"
    )
    parser.add_argument(
        "--figure5",
        type=Path,
        default=REPO_ROOT / "data" / "figure5_mapping.csv",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT / "data" / "manuscript_reference_snapshot.csv",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=REPO_ROOT / "metadata" / "manuscript_snapshot.json",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    source_paths = {
        "tex": args.tex,
        "pdf": args.pdf,
        "bib": args.bib,
        "aux": args.aux,
        "bbl": args.bbl,
    }
    required = [
        *source_paths.values(),
        args.methods,
        args.supporting_resources,
        args.benchmarks,
        args.figure5,
    ]
    missing = [str(path) for path in required if not path.is_file()]
    if missing:
        print("ERROR: missing required file(s): " + ", ".join(missing), file=sys.stderr)
        return 1

    try:
        aux_map = parse_aux(args.aux)
        bib_entries = parse_bib(args.bib)
        catalogue, record_links = collect_catalogue(
            [
                ("method", "method_id", args.methods),
                ("resource", "resource_id", args.supporting_resources),
                ("benchmark", "benchmark_id", args.benchmarks),
            ]
        )
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    errors: list[str] = []
    if set(aux_map) != set(catalogue):
        missing_from_catalogue = sorted(set(aux_map) - set(catalogue))
        extra_in_catalogue = sorted(set(catalogue) - set(aux_map))
        if missing_from_catalogue:
            errors.append(
                "manuscript keys missing from catalogue: "
                + ", ".join(missing_from_catalogue)
            )
        if extra_in_catalogue:
            errors.append(
                "catalogue keys absent from manuscript: " + ", ".join(extra_in_catalogue)
            )

    rows: list[dict[str, str]] = []
    for key, ref in sorted(aux_map.items(), key=lambda item: int(item[1])):
        if key not in catalogue:
            continue
        if key not in bib_entries:
            errors.append(f"{key}: absent from BibTeX source")
            continue
        meta = catalogue[key]
        if meta["ref"] != ref:
            errors.append(
                f"{key}: catalogue has [{meta['ref']}], compiled manuscript has [{ref}]"
            )
        if meta["year"] != bib_entries[key]["year"]:
            errors.append(
                f"{key}: catalogue year {meta['year']!r} != BibTeX year "
                f"{bib_entries[key]['year']!r}"
            )
        if normalize_title(meta["title"]) != normalize_title(bib_entries[key]["title"]):
            errors.append(
                f"{key}: catalogue title {meta['title']!r} != BibTeX title "
                f"{bib_entries[key]['title']!r}"
            )
        rows.append(
            {
                "manuscript_ref": ref,
                "bib_key": key,
                "year": meta["year"],
                "paper_title": meta["title"],
                "catalogue_records": ";".join(sorted(record_links[key])),
            }
        )

    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        print(f"Snapshot build failed: {len(errors)} error(s).", file=sys.stderr)
        return 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=SNAPSHOT_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    method_rows = load_csv(args.methods)
    supporting_rows = load_csv(args.supporting_resources)
    benchmark_rows = load_csv(args.benchmarks)
    figure5_rows = load_csv(args.figure5)
    manifest = {
        "schema_version": "1.0",
        "repository_version": args.repository_version,
        "manuscript_title": (
            "Domain Adaptation Under Deployment Constraints: A Unified Four-Axis "
            "Space, Evolutionary Paradigms, and System-Level Crises"
        ),
        "compiled_on": args.compiled_on,
        "curated_on": args.curated_on,
        "reference_count": len(rows),
        "catalogue_counts": {
            "named_methods": sum(
                row.get("entry_type") == "method" for row in method_rows
            ),
            "context_entries": sum(
                row.get("entry_type") == "cross_mechanism_anchor"
                for row in method_rows
            ),
            "catalogue_entries": len(method_rows),
            "supporting_resources": len(supporting_rows),
            "benchmarks": len(benchmark_rows),
            "figure5_mappings": len(figure5_rows),
        },
        "source_sha256": {
            label: sha256(path) for label, path in sorted(source_paths.items())
        },
        "reference_snapshot_sha256": sha256(args.output),
        "scope_note": (
            "Only derived metadata and cryptographic hashes are published; manuscript "
            "source files are not included in this repository."
        ),
    }
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(
        f"Wrote {len(rows)} references to {args.output} and manifest {args.manifest}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
