#!/usr/bin/env python3
"""Audit a LaTeX final-exam question-bank folder."""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path


SECTION_RE = re.compile(r"^\\(?:section|subsection|subsubsection)\*?\{", re.M)
ITEM_RE = re.compile(r"^\s*\\item(?:\[|\s|$)", re.M)
ID_RE = re.compile(r"\b[A-Z]{2,6}(?:-[A-Z0-9]+)?-\d{2,3}\b")
DECL_RE = re.compile(r"^\s*(?:%\s*)?(?:\\item\s*)?ID\s*[:：]\s*(" + ID_RE.pattern + r")")
MARKERS = ("来源", "考点", "状态")
LOG_PATTERNS = ("Missing character", "Undefined", "Error", "Overfull", "Underfull")


def read_text(path: Path) -> str:
    for encoding in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return path.read_text(encoding=encoding, errors="strict")
        except UnicodeError:
            continue
    return path.read_text(encoding="utf-8", errors="replace")


def count_tex(path: Path) -> dict[str, object]:
    text = read_text(path)
    ids = ID_RE.findall(text)
    locations = defaultdict(list)
    for number, line in enumerate(text.splitlines(), 1):
        match = DECL_RE.match(line)
        if match:
            locations[match.group(1)].append(number)
    duplicates = {key: lines for key, lines in locations.items() if len(lines) > 1}
    return {
        "path": path,
        "sections": len(SECTION_RE.findall(text)),
        "items": len(ITEM_RE.findall(text)),
        "ids": len(ids),
        "unique_ids": len(set(ids)),
        "duplicates": duplicates,
        "declared": len(locations),
        "markers": {marker: text.count(marker) for marker in MARKERS},
    }


def scan_logs(root: Path) -> list[tuple[Path, str, int]]:
    hits: list[tuple[Path, str, int]] = []
    for log in root.rglob("*.log"):
        text = read_text(log)
        for pattern in LOG_PATTERNS:
            hits.append((log, pattern, text.count(pattern)))
    return [hit for hit in hits if hit[2]]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Question-bank folder to audit")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="exit with status 1 when a TeX file contains duplicate IDs",
    )
    args = parser.parse_args()

    root = args.root.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    tex_files = sorted(root.rglob("*.tex"))
    pdf_files = sorted(root.rglob("*.pdf"))
    previews = sorted([*root.rglob("*.png"), *root.rglob("*.jpg"), *root.rglob("*.jpeg")])

    print(f"# Exam Bank Audit\n")
    print(f"- Root: `{root}`")
    print(f"- TeX files: {len(tex_files)}")
    print(f"- PDF files: {len(pdf_files)}")
    print(f"- Preview images: {len(previews)}")

    results = [count_tex(path) for path in tex_files]
    if tex_files:
        print("\n## TeX")
        for result in results:
            marker_text = ", ".join(f"{k}={v}" for k, v in result["markers"].items())
            print(
                f"- `{result['path'].relative_to(root)}`: "
                f"sections={result['sections']}, items={result['items']}, "
                f"ids={result['ids']} ({result['unique_ids']} unique), declared={result['declared']}, {marker_text}"
            )
    else:
        print("\n## TeX\n- No `.tex` files found.")

    log_hits = scan_logs(root)
    print("\n## Build Log")
    if log_hits:
        for path, pattern, count in log_hits:
            print(f"- `{path.relative_to(root)}`: {pattern} x {count}")
    else:
        print("- No tracked log warnings/errors found.")

    print("\n## Checklist")
    print(f"- Stable IDs present: {'yes' if any(result['ids'] for result in results) else 'no'}")
    print(f"- Source markers present: {'yes' if any(result['markers']['来源'] for result in results) else 'no'}")
    print(f"- Status markers present: {'yes' if any(result['markers']['状态'] for result in results) else 'no'}")
    duplicate_files = [result for result in results if result['duplicates']]
    if not any(result['declared'] for result in results):
        print("- No ID declarations found; duplicate check unavailable.")
    elif duplicate_files:
        print("- Duplicate IDs within a TeX file:")
        for result in duplicate_files:
            for key, lines in result['duplicates'].items():
                print(f"  - {result['path'].relative_to(root)}: {key} (lines {', '.join(map(str, lines))})")
    else:
        print("- Duplicate ID declarations within a TeX file: none")
    print(f"- Preview pages present: {'yes' if previews else 'no'}")
    return 1 if args.strict and duplicate_files else 0


if __name__ == "__main__":
    raise SystemExit(main())
