#!/usr/bin/env python3
"""Optional dependency-free mechanical checks for a Seedance 2.5 prompt."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

RANGE_RE = re.compile(
    r"(?P<start>\d+(?:\.\d+)?)\s*(?:s|sec|seconds)?\s*[–—-]\s*"
    r"(?P<end>\d+(?:\.\d+)?)\s*(?:s|sec|seconds)\b",
    re.IGNORECASE,
)
REFERENCE_RE = re.compile(r"@(Image|Video|Audio)\s*\d+", re.IGNORECASE)


def read_prompt(path: str | None) -> str:
    if path:
        return Path(path).read_text(encoding="utf-8-sig")
    return sys.stdin.read()


def validate(text: str) -> list[tuple[str, str]]:
    findings: list[tuple[str, str]] = []
    ranges = [(float(m.group("start")), float(m.group("end")), m.group(0)) for m in RANGE_RE.finditer(text)]
    previous_end: float | None = None
    for start, end, raw in ranges:
        if end <= start:
            findings.append(("WARN", f"Non-positive time range: {raw}"))
        if previous_end is not None and abs(start - previous_end) > 1e-9:
            findings.append(("WARN", f"Timeline gap or overlap before {raw}; previous end was {previous_end:g}s"))
        previous_end = end
    if ranges:
        findings.append(("OK", f"Checked {len(ranges)} time range(s)"))

    references = sorted(set(m.group(0) for m in REFERENCE_RE.finditer(text)))
    if references:
        findings.append(("INFO", "References found: " + ", ".join(references)))
        if "reference asset roles" not in text.lower() and len(references) > 1:
            findings.append(("WARN", "Multiple references found without a 【Reference Asset Roles】 block"))

    lower = text.lower()
    if re.search(r"\b(single continuous take|one continuous take|one continuous shot|one-take)\b", lower) and re.search(r"\bhard cut\b", lower):
        findings.append(("WARN", "Possible contradiction: continuous take and hard cut in the same prompt"))
    if re.search(r"\bedit\s+@video\s*1\b", lower) and "sole editing master" not in lower:
        findings.append(("WARN", "Editing request found without an explicit sole-master declaration"))
    if "extend" in lower and "@video" in lower and not re.search(r"\b(forward|backward)\b", lower):
        findings.append(("WARN", "Extension direction is not explicit"))
    if re.search(r"(--rs\b|--rt\b|--dur\b|\bratio\s*=|\bduration\s*=|\bresolution\s*=)", lower):
        findings.append(("WARN", "Possible API output parameter inside the prompt; move it to the invocation settings"))
    if not text.strip():
        findings.append(("WARN", "Prompt is empty"))
    if not findings:
        findings.append(("OK", "No mechanical issues detected"))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", help="UTF-8 prompt file; omit to read stdin")
    args = parser.parse_args()
    try:
        text = read_prompt(args.path)
    except (OSError, UnicodeError) as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 2
    for level, message in validate(text):
        print(f"[{level}] {message}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
