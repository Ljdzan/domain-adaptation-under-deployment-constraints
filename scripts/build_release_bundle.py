#!/usr/bin/env python3
"""Create a deterministic, checksummed catalogue release bundle."""

from __future__ import annotations

import argparse
import hashlib
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXED_TIME = (2026, 8, 9, 0, 0, 0)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "dist")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    files = [
        *(ROOT / "data").glob("*.csv"),
        *(ROOT / "schema").glob("*.json"),
        ROOT / "schema" / "DATA_DICTIONARY.md",
        *(ROOT / "generated").glob("*.md"),
        *(ROOT / "metadata").glob("*.json"),
        ROOT / "README.md",
        ROOT / "docs" / "MANUSCRIPT_FRAMEWORK.md",
        ROOT / "CITATION.cff",
        ROOT / "CHANGELOG.md",
        ROOT / "LICENSE",
    ]
    files = sorted({path for path in files if path.is_file()}, key=lambda p: p.as_posix())
    args.output_dir.mkdir(parents=True, exist_ok=True)
    bundle = args.output_dir / f"domain-adaptation-catalogue-v{args.version}.zip"
    with zipfile.ZipFile(bundle, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = path.relative_to(ROOT).as_posix()
            info = zipfile.ZipInfo(relative, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())

    checksums = args.output_dir / "SHA256SUMS.txt"
    lines = [f"{digest(bundle)}  {bundle.name}"]
    for path in sorted((ROOT / "data").glob("*.csv")):
        lines.append(f"{digest(path)}  data/{path.name}")
    lines.append(
        f"{digest(ROOT / 'metadata' / 'manuscript_snapshot.json')}  "
        "metadata/manuscript_snapshot.json"
    )
    checksums.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {bundle} and {checksums}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
