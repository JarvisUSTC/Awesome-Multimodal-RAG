#!/usr/bin/env python3
"""Validate formatting, arXiv URLs, date ordering, duplicates, and anchors in README.md."""

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path


def github_slug(heading: str) -> str:
    """Approximate GitHub's github-slugger algorithm for Markdown headings."""
    text = heading.strip().lower()
    out: list[str] = []
    for ch in text:
        cat = unicodedata.category(ch)
        if ch in (" ", "-"):
            out.append("-")
        elif ch == "_":
            out.append("_")
        elif cat.startswith(("L", "N")):
            out.append(ch)
        # Punctuation, symbols, emojis, and variation selectors are stripped.
    return "".join(out)


def validate(readme_path: Path) -> list[str]:
    text = readme_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    errors: list[str] = []

    # 1. Collect all heading slugs (handling duplicate slugs like GitHub does)
    slug_counts: dict[str, int] = {}
    valid_slugs: set[str] = set()
    in_code_block = False
    for line in lines:
        if line.strip().startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        m = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if m:
            base = github_slug(m.group(1))
            count = slug_counts.get(base, 0)
            slug = base if count == 0 else f"{base}-{count}"
            slug_counts[base] = count + 1
            valid_slugs.add(slug)

    # 2. Validate internal anchor links (#...)
    in_code_block = False
    for lineno, line in enumerate(lines, start=1):
        if line.strip().startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        for anchor in re.findall(r"\]\(#([^)\s]+)\)", line):
            if anchor not in valid_slugs:
                errors.append(f"Line {lineno}: broken internal anchor '#{anchor}'")

    # 3. Validate arXiv URL hygiene, duplicate links per line, duplicate arXiv IDs in bullet lists,
    #    valid YYYY-MM dates, and reverse-chronological sorting within each bullet subsection.
    current_section = ""
    seen_arxiv_bullets: dict[str, int] = {}
    last_date_in_section: tuple[str, int] | None = None
    in_code_block = False

    for lineno, line in enumerate(lines, start=1):
        if line.strip().startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue

        hm = re.match(r"^(#{2,4})\s+(.+?)\s*$", line)
        if hm:
            current_section = hm.group(2)
            last_date_in_section = None
            continue

        # Check insecure http://arxiv.org or /pdf/ arXiv URLs anywhere in README
        if re.search(r"http://arxiv\.org/", line):
            errors.append(f"Line {lineno}: use https:// instead of http:// for arXiv links")
        if re.search(r"https?://arxiv\.org/pdf/", line):
            errors.append(f"Line {lineno}: use https://arxiv.org/abs/... instead of /pdf/ for arXiv links")

        # Bullet entry checks
        if line.startswith("- **["):
            urls = re.findall(r"https?://[^\s\)\]>]+", line)
            if len(urls) != len(set(urls)):
                errors.append(f"Line {lineno}: duplicate URL within the same entry")

            # Check duplicate primary/companion arXiv IDs across bullet entries
            arxiv_ids = re.findall(r"https://arxiv\.org/abs/(\d{4}\.\d{4,5})", line)
            for aid in arxiv_ids:
                if aid in seen_arxiv_bullets:
                    errors.append(
                        f"Line {lineno}: duplicate arXiv ID '{aid}' (already listed on line {seen_arxiv_bullets[aid]})"
                    )
                else:
                    seen_arxiv_bullets[aid] = lineno

            # Check date format inside *(...)* metadata tag
            meta_match = re.search(r"\*\(([^)]+)\)\*", line)
            if meta_match:
                meta = meta_match.group(1)
                bad_date = re.search(r"\b(20\d{2})-(\d{1,2})\b", meta)
                if bad_date:
                    year_str, month_str = bad_date.group(1), bad_date.group(2)
                    if len(month_str) != 2 or not (1 <= int(month_str) <= 12):
                        errors.append(f"Line {lineno}: invalid YYYY-MM date '{bad_date.group(0)}'")
                    else:
                        date_val = f"{year_str}-{month_str}"
                        if last_date_in_section is not None and date_val > last_date_in_section[0]:
                            errors.append(
                                f"Line {lineno} ({current_section}): date '{date_val}' is newer than "
                                f"previous entry '{last_date_in_section[0]}' (line {last_date_in_section[1]}); "
                                f"entries must be sorted reverse-chronologically"
                            )
                        last_date_in_section = (date_val, lineno)

    return errors


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("README.md")
    errors = validate(target)
    if errors:
        print(f"README validation failed with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(f"README validation passed: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
