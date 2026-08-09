#!/usr/bin/env python3
"""Generate deterministic reader views from the catalogue CSV data."""

from __future__ import annotations

import argparse
import csv
import html
import sys
from collections import Counter
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PARADIGM_GROUPS = (
    ("A", "A. Statistical and adversarial feature alignment", {"A"}),
    ("B", "B. Pixel-level and generative transformation", {"B"}),
    ("C", "C. Self-referential adaptation", {"C"}),
    ("D", "D. Foundation-model interface adaptation", {"D"}),
    (
        "hybrid",
        "Hybrid methods",
        {"A/C", "B/C", "C/D", "cross_cutting"},
    ),
)

TOKEN_LABELS = {
    "classical_uda": "Classical UDA",
    "continual_multi_source_da": "Continual multi-source DA",
    "continual_tta": "Continual TTA",
    "data_free_transfer": "Data-free transfer",
    "federated_da": "Federated DA",
    "federated_domain_generalization": "Federated domain generalization",
    "foundation_model_da": "Foundation-model adaptation",
    "multi_source_da": "Multi-source DA",
    "open_set_da": "Open-set DA",
    "open_set_recognition": "Open-set recognition",
    "partial_da": "Partial DA",
    "semi_supervised_da": "Semi-supervised DA",
    "sfda": "SFDA",
    "simulation_to_real": "Simulation-to-real",
    "source_free_generation": "Source-free generation",
    "tta": "TTA",
    "universal_da": "Universal DA",
    "universal_sfda": "Universal SFDA",
    "zero_shot_da": "Zero-shot adaptation",
    "classification": "Classification",
    "detection": "Detection",
    "general": "General interface",
    "object_detection": "Object detection",
    "re_identification": "Re-identification",
    "semantic_segmentation": "Semantic segmentation",
    "regression": "Regression",
    "multimodal": "Multimodal",
    "synthetic_to_real": "Synthetic-to-real",
    "vision": "Vision",
    "distribution_shift": "Distribution shift",
    "domain_generalization": "Domain generalization",
    "model_selection": "Model selection",
    "protocol_audit": "Protocol audit",
    "robustness": "Robustness",
    "foundation_model_prior": "Foundation-model prior",
    "generative_foundation": "Generative foundation",
    "protocol_study": "Protocol or evaluation study",
    "statistical_foundation": "Statistical foundation",
    "survey": "Survey",
    "theory": "Theory",
    "uncertainty_calibration": "Uncertainty or calibration",
    "benchmark_suite": "Benchmark suite",
    "dataset": "Dataset",
    "corruption_benchmark": "Corruption benchmark",
}

CODE_STATUS_LABELS = {
    "official_active": "Author/project code",
    "official_archived": "Author/project code (archived)",
    "official_deprecated": "Author/project code (deprecated)",
    "project_page_only": "Project page",
    "community_only": "Community implementation",
    "not_verified": "Not listed",
    "no_public_code": "No public code identified",
}


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return [
            {key: (value or "").strip() for key, value in row.items()}
            for row in csv.DictReader(handle)
        ]


def cell(value: str) -> str:
    """Escape a CSV value for a GitHub Markdown table cell."""
    value = value.strip().replace("\r\n", "\n").replace("\r", "\n")
    parts = value.replace(";", "\n").split("\n")
    rendered = [
        html.escape(part, quote=False).replace("|", "&#124;") for part in parts
    ]
    return "<br>".join(rendered) or "N/A"


def link(label: str, url: str) -> str:
    return f"[{label}]({url})" if url else "N/A"


def token_labels(value: str) -> str:
    tokens = [token.strip() for token in value.split(";") if token.strip()]
    if not tokens:
        return "N/A"
    return "<br>".join(
        cell(TOKEN_LABELS.get(token, token.replace("_", " "))) for token in tokens
    )


def manuscript_citation(ref: str, bib_key: str) -> str:
    if not ref:
        return "Unmapped"
    ref = ref.strip("[] ")
    return f"[{cell(ref)}]"


def method_sort_key(row: dict[str, str]) -> tuple[int, str, str]:
    year = int(row["year"]) if row.get("year", "").isdigit() else 9999
    return year, row.get("canonical_name", "").casefold(), row.get("method_id", "")


def method_name(row: dict[str, str]) -> str:
    method_id = cell(row.get("method_id", ""))
    rendered = f'<a id="{method_id}"></a>**{cell(row.get("canonical_name", ""))}**'
    aliases = row.get("aliases", "")
    if aliases:
        rendered += f"<br><sub>Also listed as: {cell(aliases)}</sub>"
    return rendered


def code_listing(row: dict[str, str]) -> str:
    status = row.get("code_status", "")
    label = CODE_STATUS_LABELS.get(status, "Code/project")
    url = row.get("code_url", "")
    return link(label, url) if url else cell(label)


def build_methods(rows: list[dict[str, str]]) -> str:
    method_rows = [row for row in rows if row.get("entry_type", "") == "method"]
    counts = Counter(row.get("paradigm", "") for row in method_rows)
    lines = [
        "<!-- Generated by scripts/generate_markdown.py; do not edit by hand. -->",
        "",
        "# Method catalogue",
        "",
        "Named domain adaptation methods discussed in the manuscript, grouped by its "
        "four non-exclusive methodological paradigms.",
        "",
        f"**Named methods:** {len(method_rows)}.",
        "",
        "Paradigm and regime labels provide a method-level navigation view rather than a "
        "performance ranking. The source CSV retains the manuscript's Four-Axis fields and "
        "additional mechanism annotations; experiment-specific settings should be checked "
        "in the cited paper.",
        "",
        "## Index",
        "",
        "| Section | Entries |",
        "|---|---:|",
    ]
    for anchor, title, paradigms in PARADIGM_GROUPS:
        count = sum(counts.get(paradigm, 0) for paradigm in paradigms)
        lines.append(f"| [{title}](#{anchor}) | {count} |")

    for anchor, title, paradigms in PARADIGM_GROUPS:
        group_rows = sorted(
            (row for row in method_rows if row.get("paradigm", "") in paradigms),
            key=method_sort_key,
        )
        lines.extend(
            [
                "",
                f"<a id=\"{anchor}\"></a>",
                f"## {title}",
                "",
                "| Method | Year | Regime / task | Manuscript ref. | Primary paper | Code / project |",
                "|---|---:|---|---|---|---|",
            ]
        )
        for row in group_rows:
            setting = (
                f"{token_labels(row.get('regime', ''))}<br>"
                f"<sub>{token_labels(row.get('task', ''))}</sub>"
            )
            paper = link(cell(row.get("paper_title", "")), row.get("paper_url", ""))
            lines.append(
                "| "
                + " | ".join(
                    (
                        method_name(row),
                        cell(row.get("year", "")),
                        setting,
                        manuscript_citation(
                            row.get("manuscript_ref", ""), row.get("bib_key", "")
                        ),
                        paper,
                        code_listing(row),
                    )
                )
                + " |"
            )

    lines.append("")
    return "\n".join(lines)


def display_ref(value: str) -> str:
    value = value.strip()
    if not value:
        return "N/A"
    return value if value.startswith("[") else f"[{cell(value)}]"


def build_supporting_resources(
    rows: list[dict[str, str]], context_rows: list[dict[str, str]]
) -> str:
    lines = [
        "<!-- Generated by scripts/generate_markdown.py; do not edit by hand. -->",
        "",
        "# Supporting works and contextual entries",
        "",
        "Foundations, theory, surveys, and evaluation studies cited by the manuscript. "
        "These works are kept outside the named DA-method count.",
        "",
        f"**Cited supporting works:** {len(rows)}.",
        "",
        "| Resource | Type / manuscript role | Year | Manuscript ref. | Primary paper | Code / project |",
        "|---|---|---:|---|---|---|",
    ]
    for row in sorted(
        rows,
        key=lambda item: (
            item.get("resource_type", ""),
            int(item["year"]) if item.get("year", "").isdigit() else 9999,
            item.get("canonical_name", "").casefold(),
        ),
    ):
        resource_id = cell(row.get("resource_id", ""))
        name = (
            f'<a id="{resource_id}"></a>'
            f"**{cell(row.get('canonical_name', ''))}**"
        )
        role = (
            f"{token_labels(row.get('resource_type', ''))}<br>"
            f"{cell(row.get('role', ''))}"
        )
        paper = link(cell(row.get("paper_title", "")), row.get("paper_url", ""))
        lines.append(
            "| "
            + " | ".join(
                (
                    name,
                    role,
                    cell(row.get("year", "")),
                    manuscript_citation(
                        row.get("manuscript_ref", ""), row.get("bib_key", "")
                    ),
                    paper,
                    code_listing(row),
                )
            )
            + " |"
        )
    lines.extend(
        [
            "",
            "## Contextual entries",
            "",
            "These entries are cited as foundations, reusable interfaces, or figure and "
            "deployment baselines. They support the manuscript's analysis but are not "
            "counted among the named DA methods.",
            "",
            f"**Contextual entries:** {len(context_rows)}.",
            "",
            "| Entry | Year | Manuscript placement | Manuscript ref. | Primary paper | Code / project |",
            "|---|---:|---|---|---|---|",
        ]
    )
    for row in sorted(context_rows, key=method_sort_key):
        placement = cell(row.get("manuscript_section", ""))
        if row.get("figure_or_table", ""):
            placement += f"<br><sub>{cell(row.get('figure_or_table', ''))}</sub>"
        paper = link(cell(row.get("paper_title", "")), row.get("paper_url", ""))
        lines.append(
            "| "
            + " | ".join(
                (
                    method_name(row),
                    cell(row.get("year", "")),
                    placement,
                    manuscript_citation(
                        row.get("manuscript_ref", ""), row.get("bib_key", "")
                    ),
                    paper,
                    code_listing(row),
                )
            )
            + " |"
        )
    lines.append("")
    return "\n".join(lines)


def build_benchmarks(rows: list[dict[str, str]]) -> str:
    lines = [
        "<!-- Generated by scripts/generate_markdown.py; do not edit by hand. -->",
        "",
        "# Benchmarks and datasets",
        "",
        "Benchmarks and datasets cited by the manuscript.",
        "",
        f"**Benchmarks and datasets:** {len(rows)}.",
        "",
        "| Resource | Type | Task / modality | Regime coverage | Manuscript ref. | Paper / homepage |",
        "|---|---|---|---|---|---|",
    ]
    for row in sorted(
        rows,
        key=lambda item: (
            int(item["year"]) if item.get("year", "").isdigit() else 9999,
            item.get("canonical_name", "").casefold(),
        ),
    ):
        benchmark_id = cell(row.get("benchmark_id", ""))
        name = (
            f'<a id="{benchmark_id}"></a>'
            f"**{cell(row.get('canonical_name', ''))}** ({cell(row.get('year', ''))})"
        )
        links = link(cell(row.get("paper_title", "")), row.get("paper_url", ""))
        if row.get("homepage_url", ""):
            links += f"<br>{link('Project/data homepage', row.get('homepage_url', ''))}"
        lines.append(
            "| "
            + " | ".join(
                (
                    name,
                    token_labels(row.get("benchmark_type", "")),
                    f"{token_labels(row.get('task', ''))}<br>{token_labels(row.get('modality', ''))}",
                    token_labels(row.get("regime_coverage", "")),
                    manuscript_citation(
                        row.get("manuscript_ref", ""), row.get("bib_key", "")
                    ),
                    links,
                )
            )
            + " |"
        )
    lines.append("")
    return "\n".join(lines)


def record_link(
    token: str, context_ids: set[str], record_names: dict[str, str]
) -> str:
    label = cell(record_names.get(token, token.split(":", 1)[-1]))
    if token.startswith("method:"):
        identifier = token.split(":", 1)[1]
        if identifier in context_ids:
            return f"[{label}](SUPPORTING_RESOURCES.md#{cell(identifier)}) (context)"
        return f"[{label}](METHODS.md#{cell(identifier)})"
    if token.startswith("resource:"):
        identifier = token.split(":", 1)[1]
        return f"[{label}](SUPPORTING_RESOURCES.md#{cell(identifier)}) (supporting work)"
    if token.startswith("benchmark:"):
        identifier = token.split(":", 1)[1]
        return f"[{label}](BENCHMARKS.md#{cell(identifier)}) (benchmark/dataset)"
    return f"`{cell(token)}`"


def build_reference_crosswalk(
    snapshot: list[dict[str, str]],
    methods: list[dict[str, str]],
    supporting_resources: list[dict[str, str]],
    benchmarks: list[dict[str, str]],
) -> str:
    paper_urls: dict[str, str] = {}
    for row in (*methods, *supporting_resources, *benchmarks):
        if row.get("bib_key", ""):
            paper_urls.setdefault(row["bib_key"], row.get("paper_url", ""))
    ordered = sorted(
        snapshot,
        key=lambda row: int(row["manuscript_ref"])
        if row.get("manuscript_ref", "").isdigit()
        else 9999,
    )
    context_ids = {
        row.get("method_id", "")
        for row in methods
        if row.get("entry_type", "") == "cross_mechanism_anchor"
    }
    record_names = {
        **{
            f"method:{row.get('method_id', '')}": row.get("canonical_name", "")
            for row in methods
        },
        **{
            f"resource:{row.get('resource_id', '')}": row.get("canonical_name", "")
            for row in supporting_resources
        },
        **{
            f"benchmark:{row.get('benchmark_id', '')}": row.get("canonical_name", "")
            for row in benchmarks
        },
    }
    lines = [
        "<!-- Generated by scripts/generate_markdown.py; do not edit by hand. -->",
        "",
        "# Manuscript reference crosswalk",
        "",
        "Current manuscript reference numbers joined to the corresponding catalogue "
        "records.",
        "",
        f"**Current manuscript snapshot:** {len(ordered)} references.",
        "",
        "| Ref. | BibTeX key | Year | Primary work | Catalogue record(s) |",
        "|---:|---|---:|---|---|",
    ]
    for row in ordered:
        tokens = [
            token.strip()
            for token in row.get("catalogue_records", "").split(";")
            if token.strip()
        ]
        records = (
            "<br>".join(record_link(token, context_ids, record_names) for token in tokens)
            or "N/A"
        )
        title = link(
            cell(row.get("paper_title", "")),
            paper_urls.get(row.get("bib_key", ""), ""),
        )
        lines.append(
            "| "
            + " | ".join(
                (
                    display_ref(row.get("manuscript_ref", "")),
                    f"`{cell(row.get('bib_key', ''))}`",
                    cell(row.get("year", "")),
                    title,
                    records,
                )
            )
            + " |"
        )
    lines.extend(
        [
            "",
            "The Figure 5-only 3C-GAN entry has no bibliography key and remains explicit "
            "in the method catalogue and source mapping data rather than being assigned a "
            "fabricated numeric reference here.",
            "",
        ]
    )
    return "\n".join(lines)


def build_summary(
    methods: list[dict[str, str]],
    supporting_resources: list[dict[str, str]],
    benchmarks: list[dict[str, str]],
    snapshot: list[dict[str, str]],
) -> str:
    role_counts = Counter(row.get("entry_type", "") for row in methods)
    method_rows = [row for row in methods if row.get("entry_type", "") == "method"]
    paradigm_counts = Counter(row.get("paradigm", "") for row in method_rows)
    regime_counts = Counter(
        token
        for row in method_rows
        for token in row.get("regime", "").split(";")
        if token
    )
    lines = [
        "<!-- Generated by scripts/generate_markdown.py; do not edit by hand. -->",
        "",
        "# Catalogue summary",
        "",
        "This page reports catalogue composition, not method performance.",
        "",
        "| Catalogue component | Records |",
        "|---|---:|",
        f"| Named adaptation methods | {role_counts.get('method', 0)} |",
        f"| Context entries (not counted as DA methods) | {role_counts.get('cross_mechanism_anchor', 0)} |",
        f"| Supporting resources | {len(supporting_resources)} |",
        f"| Benchmarks and datasets | {len(benchmarks)} |",
        f"| References in the current manuscript snapshot | {len(snapshot)} |",
        "",
        "## Named methods by paradigm",
        "",
        "| Paradigm | Entries |",
        "|---|---:|",
    ]
    lines.extend(
        f"| {cell(name)} | {count} |"
        for name, count in sorted(paradigm_counts.items())
    )
    lines.extend(
        [
            "",
            "## Regime coverage",
            "",
            "Multi-regime records contribute once to each applicable regime.",
            "",
            "| Regime | Entries |",
            "|---|---:|",
        ]
    )
    lines.extend(
        f"| {cell(TOKEN_LABELS.get(name, name.replace('_', ' ')))} | {count} |"
        for name, count in sorted(regime_counts.items())
    )
    lines.append("")
    return "\n".join(lines)


def compare(path: Path, expected: str) -> bool:
    if not path.is_file():
        print(f"STALE: missing generated file {path}", file=sys.stderr)
        return False
    actual = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if actual != expected:
        print(
            f"STALE: {path} differs from the catalogue CSV data; run "
            "`python scripts/generate_markdown.py`.",
            file=sys.stderr,
        )
        return False
    return True


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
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
        "--reference-snapshot",
        type=Path,
        default=REPO_ROOT / "data" / "manuscript_reference_snapshot.csv",
    )
    parser.add_argument(
        "--methods-output",
        type=Path,
        default=REPO_ROOT / "generated" / "METHODS.md",
    )
    parser.add_argument(
        "--supporting-output",
        type=Path,
        default=REPO_ROOT / "generated" / "SUPPORTING_RESOURCES.md",
    )
    parser.add_argument(
        "--benchmarks-output",
        type=Path,
        default=REPO_ROOT / "generated" / "BENCHMARKS.md",
    )
    parser.add_argument(
        "--crosswalk-output",
        type=Path,
        default=REPO_ROOT / "generated" / "REFERENCE_CROSSWALK.md",
    )
    parser.add_argument(
        "--summary-output",
        type=Path,
        default=REPO_ROOT / "generated" / "SUMMARY.md",
    )
    parser.add_argument(
        "--check", action="store_true", help="fail if checked-in views are stale"
    )
    parser.add_argument(
        "--print-target",
        choices=(
            "methods",
            "supporting",
            "benchmarks",
            "crosswalk",
            "summary",
        ),
        help="print one generated document without writing files",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    for path in (
        args.methods,
        args.supporting_resources,
        args.benchmarks,
        args.reference_snapshot,
    ):
        if not path.is_file():
            print(f"ERROR: missing catalogue data file: {path}", file=sys.stderr)
            return 1

    methods = load_csv(args.methods)
    supporting_resources = load_csv(args.supporting_resources)
    benchmarks = load_csv(args.benchmarks)
    reference_snapshot = load_csv(args.reference_snapshot)
    methods_doc = build_methods(methods)
    context_rows = [
        row for row in methods if row.get("entry_type", "") == "cross_mechanism_anchor"
    ]
    supporting_doc = build_supporting_resources(supporting_resources, context_rows)
    benchmarks_doc = build_benchmarks(benchmarks)
    crosswalk_doc = build_reference_crosswalk(
        reference_snapshot, methods, supporting_resources, benchmarks
    )
    summary_doc = build_summary(
        methods, supporting_resources, benchmarks, reference_snapshot
    )

    documents = {
        "methods": methods_doc,
        "supporting": supporting_doc,
        "benchmarks": benchmarks_doc,
        "crosswalk": crosswalk_doc,
        "summary": summary_doc,
    }
    outputs = {
        "methods": args.methods_output,
        "supporting": args.supporting_output,
        "benchmarks": args.benchmarks_output,
        "crosswalk": args.crosswalk_output,
        "summary": args.summary_output,
    }

    if args.print_target:
        print(documents[args.print_target], end="")
        return 0
    if args.check:
        ok = True
        for name, output in outputs.items():
            ok = compare(output, documents[name]) and ok
        if ok:
            print("Generated Markdown is synchronized with the catalogue CSV data.")
        return 0 if ok else 1

    for name, output in outputs.items():
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(documents[name])
    print("Wrote " + ", ".join(str(path) for path in outputs.values()) + ".")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
