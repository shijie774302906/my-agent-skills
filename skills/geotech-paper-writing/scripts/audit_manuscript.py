#!/usr/bin/env python3
"""Automated LaTeX manuscript quality & consistency audit.

Checks:
1. Bibliography 1-to-1 audit (uncited bibitems, missing bibitems, duplicate keys, alphabetical hint).
2. Strict three-line LaTeX table audit (toprule=1, midrule=1, bottomrule=1 per tabular/tabularx).
3. Landscape environment audit (landscape / sidewaystable).
4. Cross-reference audit (undefined \\ref/\\eqref, hardcoded Section/Table/Fig numbers, unbolded Fig./Table/Eq.).
5. Writing style redlines in prose (we/our/us, how, semicolons, explanatory em-dashes, bare URLs outside bibliography).

Usage:
    python audit_manuscript.py path/to/main.tex
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


def strip_comments(text: str) -> str:
    cleaned_lines = []
    for line in text.splitlines():
        m = re.search(r"(?<!\\)%", line)
        cleaned_lines.append(line[: m.start()] if m else line)
    return "\n".join(cleaned_lines)


def split_body_and_bib(text: str) -> tuple[str, int, str]:
    m_doc = re.search(r"\\begin\{document\}", text)
    body_start = m_doc.end() if m_doc else 0
    body_line_offset = text[:body_start].count("\n")
    m_bib = re.search(r"\\begin\{thebibliography\}", text)
    if m_bib:
        return text[body_start : m_bib.start()], body_line_offset, text[m_bib.start() :]
    return text[body_start:], body_line_offset, ""


def _sort_key_from_bibitem_label(label: str) -> tuple[str, int, str]:
    """Order by first-author surname, then single < two-author < et al., then year."""
    author_part = label.split("(")[0].strip()
    year_m = re.search(r"\(([^)]+)\)", label)
    year_str = year_m.group(1) if year_m else ""
    # Strip LaTeX accent commands while preserving base ASCII letters
    norm = re.sub(r"\\[a-zA-Z]+\{([^}]*)\}", r"\1", author_part)
    norm = re.sub(r"\\[`'\"^~=.uvHcdbkr]\{?([a-zA-Z])\}?", r"\1", norm)
    norm = re.sub(r"\\O\b", "O", norm)
    if "et al." in norm:
        rank = 2
        surname = norm.replace("et al.", "").strip()
    elif " and " in norm:
        rank = 1
        surname = norm.split(" and ")[0].strip()
    else:
        rank = 0
        surname = norm
    surname_key = re.sub(r"[^a-zA-Z]", "", surname).lower()
    full_key = re.sub(r"[^a-zA-Z]", "", norm).lower()
    return (surname_key, rank, full_key + year_str)


def audit_bibliography(full_text: str, bib_text: str) -> list[str]:
    issues: list[str] = []
    bib_entries = re.findall(r"\\bibitem(?:\[([^\]]*)\])?\{([^}]+)\}", bib_text)
    bib_keys = [k.strip() for _, k in bib_entries]
    bib_set = set(bib_keys)

    seen: set[str] = set()
    dups: list[str] = []
    for k in bib_keys:
        if k in seen:
            dups.append(k)
        seen.add(k)
    if dups:
        issues.append(f"Duplicate bibitem keys: {dups}")

    cited_keys: set[str] = set()
    for grp in re.findall(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}", full_text):
        for k in grp.split(","):
            k = k.strip()
            if k:
                cited_keys.add(k)

    uncited = sorted(bib_set - cited_keys)
    missing = sorted(cited_keys - bib_set)

    print(f"[Bibliography] bibitems={len(bib_keys)}, unique_cited={len(cited_keys)}")
    if uncited:
        issues.append(f"Uncited bibitems ({len(uncited)}): {uncited}")
    if missing:
        issues.append(f"Cited keys missing from bibliography ({len(missing)}): {missing}")

    keys = [_sort_key_from_bibitem_label(lbl) for lbl, _ in bib_entries if lbl]
    if len(keys) == len(bib_entries):
        for i in range(len(keys) - 1):
            if keys[i] > keys[i + 1]:
                issues.append(
                    f"Possible alphabetical order issue in bibliography: "
                    f"'{bib_entries[i][0]}' before '{bib_entries[i + 1][0]}'"
                )
    return issues


def audit_tables(body_text: str) -> list[str]:
    issues: list[str] = []
    landscapes = re.findall(r"\\begin\{(landscape|sidewaystable)\}", body_text)
    if landscapes:
        issues.append(f"Landscape table/page environments found ({len(landscapes)}): {landscapes}")

    blocks = re.findall(
        r"\\begin\{(tabularx?|longtable)\}(.*?)\\end\{\1\}", body_text, flags=re.DOTALL
    )
    print(f"[Tables] tabular/tabularx/longtable blocks={len(blocks)}, landscape_envs={len(landscapes)}")
    for idx, (env, content) in enumerate(blocks, 1):
        top = len(re.findall(r"\\toprule\b", content))
        mid = len(re.findall(r"\\midrule\b", content))
        bot = len(re.findall(r"\\bottomrule\b", content))
        hlines = len(re.findall(r"\\hline\b|\\cline\b", content))
        if top + mid + bot + hlines == 0:
            continue
        if (top, mid, bot) != (1, 1, 1) or hlines > 0:
            issues.append(
                f"Table block #{idx} ({env}) violates strict three-line rule: "
                f"toprule={top}, midrule={mid}, bottomrule={bot}, hline/cline={hlines}"
            )
    return issues


def audit_crossrefs(body_text: str) -> list[str]:
    issues: list[str] = []
    labels = set(re.findall(r"\\label\{([^}]+)\}", body_text))
    refs = set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", body_text))
    undefined = sorted(refs - labels)
    print(f"[Cross-refs] labels={len(labels)}, referenced={len(refs)}, undefined={len(undefined)}")
    if undefined:
        issues.append(f"Undefined \\ref/\\eqref targets: {undefined}")

    hardcoded = re.findall(r"\b(?:Section|Table|Fig\.)[~ ]+\d+\b", body_text)
    if hardcoded:
        issues.append(f"Potential hardcoded cross-references ({len(hardcoded)}): {hardcoded[:10]}")

    unbolded = re.findall(r"(?<!\\textbf\{)(?:Fig\.|Table)[~ ]+\\ref\{[^}]+\}", body_text)
    if unbolded:
        issues.append(f"Unbolded Fig./Table \\ref calls ({len(unbolded)}): {unbolded[:8]}")
    return issues


def _blank_preserve_lines(match: re.Match[str]) -> str:
    return "\n" * match.group(0).count("\n")


def audit_style_redlines(body_text: str, line_offset: int) -> list[str]:
    issues: list[str] = []
    prose = re.sub(
        r"\\begin\{(equation|align|aligned|eqnarray|tabularx?|longtable)\*?\}.*?\\end\{\1\*?\}",
        _blank_preserve_lines,
        body_text,
        flags=re.DOTALL,
    )
    prose = re.sub(r"\$[^$\n]*\$", " ", prose)
    prose = re.sub(
        r"\\(?:label|ref|eqref|cite[a-zA-Z]*|includegraphics|newcommand|renewcommand)\*?(?:\[[^\]]*\])*\{[^}]*\}",
        " ",
        prose,
    )

    checks = [
        ("First-person pronoun (we/our/us)", r"\b(?:[Ww]e|[Oo]ur|us)\b", 0),
        ("Forbidden word 'how'", r"\bhow\b", re.IGNORECASE),
        ("Semicolon in prose", r"(?<!\\)[;；]", 0),
        ("Em-dash in prose", r"(?:---|—|——)", 0),
        ("Bare URL in body prose", r"https?://", 0),
        ("Q1/RQ1 label in prose", r"\bR?Q[1-9]\b", 0),
    ]
    for name, pattern, flags in checks:
        hits = []
        for idx, line in enumerate(prose.splitlines(), 1):
            if re.search(pattern, line, flags):
                hits.append((idx + line_offset, line.strip()[:100]))
        if hits:
            preview = "; ".join(f"L{ln}: {txt}" for ln, txt in hits[:4])
            issues.append(f"{name} ({len(hits)} line(s)): {preview}")
    return issues


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python audit_manuscript.py <path/to/main.tex>", file=sys.stderr)
        return 2
    tex_path = Path(sys.argv[1])
    if not tex_path.is_file():
        print(f"File not found: {tex_path}", file=sys.stderr)
        return 2

    raw = tex_path.read_text(encoding="utf-8")
    clean = strip_comments(raw)
    body, body_offset, bib = split_body_and_bib(clean)

    all_issues: list[str] = []
    all_issues.extend(audit_bibliography(clean, bib))
    all_issues.extend(audit_tables(body))
    all_issues.extend(audit_crossrefs(body))
    all_issues.extend(audit_style_redlines(body, body_offset))

    print("\n=== AUDIT SUMMARY ===")
    if not all_issues:
        print("PASS: 0 issues detected.")
        return 0
    for item in all_issues:
        print(f"- [CHECK] {item}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
