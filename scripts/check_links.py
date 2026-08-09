#!/usr/bin/env python3
"""Validate catalogue URL syntax and optionally probe links over the network."""

from __future__ import annotations

import argparse
import csv
import json
import os
import socket
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse


REPO_ROOT = Path(__file__).resolve().parents[1]
USER_AGENT = "DA-survey-catalogue-link-check/1.1 (+https://github.com/Ljdzan/domain-adaptation-under-deployment-constraints)"


@dataclass(frozen=True)
class Link:
    url: str
    record_id: str
    field: str
    line: int


@dataclass(frozen=True)
class ProbeResult:
    url: str
    status: str
    detail: str


def valid_http_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def load_links(
    path: Path, id_field: str, url_fields: tuple[str, ...]
) -> tuple[list[Link], list[str]]:
    links: list[Link] = []
    errors: list[str] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        for line, row in enumerate(csv.DictReader(handle), start=2):
            record_id = (row.get(id_field) or "").strip()
            for field in url_fields:
                url = (row.get(field) or "").strip()
                if not url:
                    continue
                if not valid_http_url(url):
                    errors.append(
                        f"{path}:{line}: {field} is not a complete http(s) URL: {url!r}"
                    )
                else:
                    links.append(Link(url, record_id, field, line))
    return links, errors


def request_url(url: str, method: str, timeout: float) -> int:
    headers = {"User-Agent": USER_AGENT, "Accept": "text/html,*/*;q=0.8"}
    if method == "GET":
        headers["Range"] = "bytes=0-1023"
    request = urllib.request.Request(url, headers=headers, method=method)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return int(response.status)


def probe(url: str, timeout: float, retries: int) -> ProbeResult:
    last_detail = ""
    for attempt in range(retries + 1):
        try:
            try:
                status = request_url(url, "HEAD", timeout)
            except urllib.error.HTTPError as exc:
                if exc.code in {400, 404, 405, 410, 501}:
                    status = request_url(url, "GET", timeout)
                else:
                    raise
            if 200 <= status < 400:
                return ProbeResult(url, "ok", str(status))
            last_detail = f"HTTP {status}"
        except urllib.error.HTTPError as exc:
            # Authentication, anti-bot, rate-limit, and HEAD-denied responses do
            # not establish that a scholarly link is dead.
            if exc.code in {401, 403, 405, 429}:
                return ProbeResult(url, "restricted", f"HTTP {exc.code}")
            if exc.code in {404, 410}:
                last_detail = f"HTTP {exc.code} after HEAD/GET verification"
                if attempt == retries:
                    return ProbeResult(url, "broken", last_detail)
                time.sleep(0.5 * (attempt + 1))
                continue
            last_detail = f"HTTP {exc.code}"
        except (urllib.error.URLError, TimeoutError, socket.timeout, OSError) as exc:
            last_detail = str(getattr(exc, "reason", exc))
        if attempt < retries:
            time.sleep(0.5 * (attempt + 1))
    return ProbeResult(url, "indeterminate", last_detail or "request failed")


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
        "--benchmarks",
        type=Path,
        default=REPO_ROOT / "data" / "benchmarks.csv",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--online", action="store_true", help="perform live HTTP probes"
    )
    mode.add_argument(
        "--offline",
        action="store_false",
        dest="online",
        help="validate URL syntax only (the default; accepted for explicit workflows)",
    )
    parser.set_defaults(online=False)
    parser.add_argument(
        "--strict",
        action="store_true",
        help="fail on definite 404/410 responses (transient failures remain warnings)",
    )
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument("--retries", type=int, default=1)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument(
        "--json-output",
        type=Path,
        help="write an actionable machine-readable live-link report",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    sources = (
        (args.methods, "method_id", ("paper_url", "code_url")),
        (
            args.supporting_resources,
            "resource_id",
            ("paper_url", "code_url"),
        ),
        (
            args.benchmarks,
            "benchmark_id",
            ("paper_url", "homepage_url"),
        ),
    )
    links: list[Link] = []
    errors: list[str] = []
    for path, id_field, url_fields in sources:
        if not path.is_file():
            errors.append(f"missing data file: {path}")
            continue
        source_links, source_errors = load_links(path, id_field, url_fields)
        links.extend(source_links)
        errors.extend(source_errors)
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        return 1

    unique_urls = sorted({link.url for link in links})
    links_by_url: dict[str, list[Link]] = {}
    for link in links:
        links_by_url.setdefault(link.url, []).append(link)
    print(f"Validated URL syntax for {len(unique_urls)} unique links.")
    if not args.online:
        return 0

    results: list[ProbeResult] = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
        futures = {
            executor.submit(probe, url, args.timeout, max(0, args.retries)): url
            for url in unique_urls
        }
        for future in as_completed(futures):
            results.append(future.result())

    counts: dict[str, int] = {}
    broken = 0
    for result in sorted(results, key=lambda item: item.url):
        counts[result.status] = counts.get(result.status, 0) + 1
        if result.status == "broken":
            broken += 1
            locations = ", ".join(
                f"{item.record_id}:{item.field}@{item.line}"
                for item in links_by_url[result.url]
            )
            print(
                f"BROKEN: {result.url} ({result.detail}; {locations})",
                file=sys.stderr,
            )
        elif result.status in {"restricted", "indeterminate"}:
            locations = ", ".join(
                f"{item.record_id}:{item.field}@{item.line}"
                for item in links_by_url[result.url]
            )
            print(
                f"WARNING: {result.url} ({result.status}: {result.detail}; "
                f"{locations})",
                file=sys.stderr,
            )

    summary = ", ".join(f"{key}={value}" for key, value in sorted(counts.items()))
    print(f"Live link probe complete: {summary}.")
    if args.json_output:
        report = {
            "summary": dict(sorted(counts.items())),
            "strict_failure_count": broken,
            "results": [
                {
                    "url": result.url,
                    "status": result.status,
                    "detail": result.detail,
                    "records": [
                        {
                            "record_id": link.record_id,
                            "field": link.field,
                            "line": link.line,
                        }
                        for link in links_by_url[result.url]
                    ],
                }
                for result in sorted(results, key=lambda item: item.url)
            ],
        }
        args.json_output.parent.mkdir(parents=True, exist_ok=True)
        args.json_output.write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with Path(summary_path).open("a", encoding="utf-8") as handle:
            handle.write("## Advisory live-link audit\n\n")
            handle.write(f"{summary}. Definite 404/410 results: {broken}.\n")
    return 1 if args.strict and broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
