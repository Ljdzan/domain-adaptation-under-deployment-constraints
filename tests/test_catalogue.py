from __future__ import annotations

import csv
import hashlib
import html
import json
import subprocess
import sys
import unittest
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def rows(name: str) -> list[dict[str, str]]:
    with (ROOT / "data" / name).open(
        "r", encoding="utf-8-sig", newline=""
    ) as handle:
        return [dict(row) for row in csv.DictReader(handle)]


class CatalogueRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.methods = rows("methods.csv")
        cls.resources = rows("supporting_resources.csv")
        cls.benchmarks = rows("benchmarks.csv")
        cls.figure5 = rows("figure5_mapping.csv")
        cls.snapshot = rows("manuscript_reference_snapshot.csv")
        cls.methods_by_id = {row["method_id"]: row for row in cls.methods}

    def test_release_counts_and_roles(self) -> None:
        self.assertEqual(len(self.methods), 102)
        self.assertEqual(
            Counter(row["entry_type"] for row in self.methods),
            {"method": 92, "cross_mechanism_anchor": 10},
        )
        self.assertEqual(len(self.resources), 46)
        self.assertEqual(len(self.benchmarks), 11)
        self.assertEqual(len(self.figure5), 13)

    def test_reference_snapshot_is_complete_and_contiguous(self) -> None:
        self.assertEqual(len(self.snapshot), 157)
        self.assertEqual(
            {int(row["manuscript_ref"]) for row in self.snapshot},
            set(range(1, 158)),
        )
        self.assertEqual(len({row["bib_key"] for row in self.snapshot}), 157)

    def test_duplicate_catalogue_role_is_not_lost(self) -> None:
        ref69 = next(row for row in self.snapshot if row["bib_key"] == "ref69")
        self.assertEqual(ref69["manuscript_ref"], "75")
        self.assertEqual(
            set(ref69["catalogue_records"].split(";")),
            {"method:m-m3sda", "benchmark:ds-domainnet"},
        )

    def test_figure_only_entries_remain_unmapped(self) -> None:
        for method_id in ("m-3c-gan",):
            row = self.methods_by_id[method_id]
            self.assertEqual(row["manuscript_ref"], "")
            self.assertEqual(row["bib_key"], "")

    def test_figure5_keeps_marker_and_catalogue_semantics_separate(self) -> None:
        openmax = next(row for row in self.figure5 if row["figure5_label"] == "OpenMax")
        self.assertEqual(openmax["figure_marker_paradigm"], "A")
        self.assertEqual(openmax["catalogue_paradigm"], "cross_cutting")
        self.assertEqual(openmax["figure_marker_components"], "orange_circle")
        self.assertEqual(openmax["figure_marker_label_space"], "open_partial_universal")
        dino = next(row for row in self.figure5 if row["figure5_label"] == "DINO-FT")
        self.assertEqual(dino["mapping_status"], "prior_only")
        self.assertEqual(dino["catalogue_paradigm"], "")

    def test_code_status_url_contract(self) -> None:
        all_code_rows = self.methods + self.resources
        for row in all_code_rows:
            status = row["code_status"]
            url = row["code_url"]
            if status in {"not_verified", "no_public_code"}:
                self.assertEqual(url, "", row.get("method_id") or row.get("resource_id"))
            else:
                self.assertTrue(url.startswith("http"), row)
        rtn = self.methods_by_id["m-rtn"]
        self.assertEqual(rtn["code_status"], "official_deprecated")

    def test_identity_regressions(self) -> None:
        self.assertIn("m-swr-nsp", self.methods_by_id)
        self.assertNotIn("m-note", self.methods_by_id)
        self.assertNotIn(
            "ViDA", self.methods_by_id["m-continual-tta-framework"]["aliases"].split(";")
        )
        difo = self.methods_by_id["m-frozen-multimodal-fm-sfda"]
        self.assertEqual(difo["canonical_name"], "DIFO")
        self.assertNotIn("FMML", difo["aliases"].split(";"))

    def test_manifest_binds_snapshot_and_counts(self) -> None:
        manifest = json.loads(
            (ROOT / "metadata" / "manuscript_snapshot.json").read_text(
                encoding="utf-8"
            )
        )
        digest = hashlib.sha256(
            (ROOT / "data" / "manuscript_reference_snapshot.csv").read_bytes()
        ).hexdigest()
        self.assertEqual(manifest["reference_snapshot_sha256"], digest)
        self.assertEqual(manifest["reference_count"], 157)
        self.assertEqual(manifest["catalogue_counts"]["named_methods"], 92)
        self.assertEqual(manifest["catalogue_counts"]["context_entries"], 10)

    def test_generated_views_are_current(self) -> None:
        completed = subprocess.run(
            [sys.executable, "scripts/generate_markdown.py", "--check"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)

    def test_reader_views_separate_methods_from_context(self) -> None:
        methods_page = (ROOT / "generated" / "METHODS.md").read_text(
            encoding="utf-8"
        )
        supporting_page = (ROOT / "generated" / "SUPPORTING_RESOURCES.md").read_text(
            encoding="utf-8"
        )
        crosswalk_page = (ROOT / "generated" / "REFERENCE_CROSSWALK.md").read_text(
            encoding="utf-8"
        )
        for row in self.methods:
            anchor = f'<a id="{row["method_id"]}"></a>'
            if row["entry_type"] == "method":
                self.assertIn(anchor, methods_page)
                self.assertNotIn(anchor, supporting_page)
            else:
                self.assertNotIn(anchor, methods_page)
                self.assertIn(anchor, supporting_page)
        for row in self.methods:
            if row["entry_type"] != "cross_mechanism_anchor":
                continue
            name = html.escape(row["canonical_name"], quote=False)
            self.assertIn(
                f"[{name}](SUPPORTING_RESOURCES.md#{row['method_id']}) (context)",
                crosswalk_page,
            )

    def test_query_tool_filters_manuscript_dimensions(self) -> None:
        completed = subprocess.run(
            [
                sys.executable,
                "scripts/query_catalogue.py",
                "--paradigm",
                "C",
                "--regime",
                "sfda",
                "--format",
                "json",
            ],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        result = json.loads(completed.stdout)
        self.assertTrue(result)
        self.assertTrue(all(row["paradigm"] == "C" for row in result))
        self.assertTrue(
            all("sfda" in row["regime"].split(";") for row in result)
        )


if __name__ == "__main__":
    unittest.main()
