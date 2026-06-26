#!/usr/bin/env python3
"""Audit a LaTeX final-exam question-bank folder."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


SECTION_RE = re.compile(r"^\\(?:section|subsection|subsubsection)\*?\{", re.M)
ITEM_RE = re.compile(r"^\s*\\item(?:\[|\s|$)", re.M)
ID_RE = re.compile(r"\b[A-Z]{2,6}(?:-[A-Z0-9]+)?-\d{2,3}\b")
MARKERS = ("来源", "考点", "状态")
LOG_PATTERNS = ("Missing character", "Undefined", "Error", "Overfull", "Underfull")


def read_text(path: Path) -> str:
    for encoding in ("utf-8", "utf-8-sig", "gb18030"):
        try:
            return path.read_text(encoding=encoding, errors="strict")
        except UnicodeError:
            continue
    return path.read_text(encoding="utf-8", errors="replace")


def count_tex(path: Path) -> dict[str, object]:
    text = read_text(path)
    ids = ID_RE.findall(text)
    return {
        "path": path,
        "sections": len(SECTION_RE.findall(text)),
        "items": len(ITEM_RE.findall(text)),
        "ids": len(ids),
        "unique_ids": len(set(ids)),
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
    args = parser.parse_args()

    root = args.root.expanduser().resolve()
    if not root.exists():
        parser.error(f"folder does not exist: {root}")

    tex_files = sorted(root.rglob("*.tex"))
    pdf_files = sorted(root.rglob("*.pdf"))
    previews = sorted([*root.rglob("*.png"), *root.rglob("*.jpg"), *root.rglob("*.jpeg")])

    print(f"# Exam Bank Audit\n")
    print(f"- Root: `{root}`")
    print(f"- TeX files: {len(tex_files)}")
    print(f"- PDF files: {len(pdf_files)}")
    print(f"- Preview images: {len(previews)}")

    if tex_files:
        print("\n## TeX")
        for result in map(count_tex, tex_files):
            marker_text = ", ".join(f"{k}={v}" for k, v in result["markers"].items())
            print(
                f"- `{result['path'].relative_to(root)}`: "
                f"sections={result['sections']}, items={result['items']}, "
                f"ids={result['ids']} ({result['unique_ids']} unique), {marker_text}"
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
    print(f"- Stable IDs present: {'yes' if any(count_tex(p)['ids'] for p in tex_files) else 'no'}")
    print(f"- Source markers present: {'yes' if any(count_tex(p)['markers']['来源'] for p in tex_files) else 'no'}")
    print(f"- Status markers present: {'yes' if any(count_tex(p)['markers']['状态'] for p in tex_files) else 'no'}")
    print(f"- Preview pages present: {'yes' if previews else 'no'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
