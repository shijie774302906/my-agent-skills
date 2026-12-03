---
name: geotech-paper-writing
description: >-
  Write, revise, translate, format, and audit geotechnical and engineering journal manuscripts
  (e.g., Computers and Geotechnics, Canadian Geotechnical Journal, Geotechnique, JGGE).
  Use this skill when drafting or polishing an Abstract, Introduction, Methods, Results, Discussion,
  or Conclusions; restructuring paragraphs or producing full sentence-level diffs; converting LaTeX
  tables to portrait single-page strict three-line format; auditing author-year citations and DOIs
  for zero uncited entries; or running pre-submission consistency and PDF visual checks.
---

# Geotechnical & Engineering Paper Writing and Review Workflow

This skill encodes a disciplined drafting, revision, translation, typesetting, and verification
workflow for geotechnical and engineering research papers. Prioritize scientific accuracy and
reader comprehension over mechanical word reduction or template mimicry.

## Priority Order

1. **User's explicit current instruction** overrides any default preference.
2. **Scientific facts, evidence boundaries, and statistical scope** come first. Never invent
   unverified causal explanations, hide substantive negative results, or generalize average gains
   to every site/case.
3. **Logical flow and reader understanding** come second. Organize each section by what the reader
   already knows and needs next.
4. **Conciseness and formal academic register** come third. Remove repetition without deleting
   necessary reasoning or boundary conditions.

## Working Protocol (Mandatory)

- **Show before editing manuscript files**: Present proposed text, structural revisions, or
  citation additions in chat for explicit confirmation before modifying `.tex` files or compiling
  review PDFs. Local phrasing approval or "continue discussing" does not authorize adoption.
- **Chinese skeleton first for major restructuring**: When reorganizing motivation, paragraph
  roles, or top-level narrative, align the Chinese logical chain first, then draft and polish the
  English text.
- **Full sentence-level diffs when requested**: Whenever the user asks for a diff, provide a
  complete, unabbreviated comparison using `~~deleted~~` and **bold additions** rather than
  bullet summaries.
- **Track document states separately**: Clearly distinguish `discussion draft`, `confirmed text`,
  `adopted into .tex`, and `PDF visually verified`.
- **Archive and verify every adoption**: Back up `main-before.tex`, save `main.diff` and SHA-256
  checksums, run the audit script, compile multi-pass LaTeX to **0 warnings / 0 Overfull / 0
  undefined refs**, and visually inspect rendered PNGs of every modified page before syncing the
  main PDF.

## Section Playbooks (Load Only What You Need)

Read the matching reference file before drafting or revising a section:

- **Full Chinese Writing Style Guide (Primary Authoritative Reference)** (complete Chinese rules
  on reader cognitive load, paragraph/sentence craft, isolated simulated undergraduate reader
  review, Chinese-to-English result translation, review/diff/adoption gates, and figure/evidence
  principles):
  [references/writing-style-zh.md](./references/writing-style-zh.md)
- **Introduction** (6-paragraph flow, primary/secondary literature convergence, anti-spoiler stance,
  `(1)`–`(3)` research questions, non-outline closing):
  [references/introduction-playbook.md](./references/introduction-playbook.md)
- **Body: Methods, Results, Discussion & Appendices** (explaining design choices, non-mechanical
  result translation, engineering-oriented terminology, Limitations & Future Work, pure-prose
  discussion with symmetric appendices):
  [references/body-methods-results-discussion.md](./references/body-methods-results-discussion.md)
- **Conclusions & Cross-Cutting Writing Redlines** (closed-loop 3-point conclusions, forbidden
  words/punctuation, short parentheses, decimal precision, single-pass rounding, review workflow):
  [references/conclusions-and-style-redlines.md](./references/conclusions-and-style-redlines.md)
- **Tables, Figures & References** (portrait single-page strict three-line LaTeX tables, figure
  and caption QA, verified author-year bibliography with 0 dead/missing citations):
  [references/tables-figures-references.md](./references/tables-figures-references.md)

## Quick Cross-Cutting Redlines

- **Forbidden in formal English prose**: first-person pronouns (`we`, `our`, `us`), `how`, frequent
  informal `because` (prefer `given`, `owing to`, `as`), informal phrases (`only a few`, `like`,
  `fast`), semicolons (`;`), explanatory em-dashes (`—`/`--`), prose colons introducing lists,
  and raw URLs in body text.
- **Short parentheses only**: Restrict parentheses to brief identifiers such as counts `(13/15)`,
  abbreviations, or figure/table references. Write confidence intervals, $p$-values, multi-number
  comparisons, and explanations in normal prose.
- **Equation symbol definitions**: Continue immediately after a display equation with a comma and
  lowercase `where ...` as one sentence (avoid starting a new `Here, ...` sentence by default).
- **Consistent numeric precision**: Standardize decimal places by metric class (for example,
  1 decimal place for empirical coverage percentages and 2 decimal places for relative error
  improvements). Always round once directly from unrounded source data.
- **No `see SM-X` clutter during body drafting**: Keep supplementary-material mapping in an
  internal index while polishing the main text; add targeted supplementary references only once
  the supplement structure is finalized.
- **No defensive disclaimers**: State methods, conditions, and negative findings directly and
  neutrally. Do not append self-questioning caveats at the end of every paragraph.

## Automated Pre-Submission Audit

After editing a LaTeX manuscript, run the bundled audit script:

```bash
python ./scripts/audit_manuscript.py path/to/main.tex
```

The script checks:
1. 1-to-1 match between `\cite*` keys and `\bibitem` entries (0 uncited, 0 missing) and
   alphabetical bibliography order.
2. Strict three-line LaTeX tables (`\toprule=1`, `\midrule=1`, `\bottomrule=1`) and absence of
   landscape environments (`landscape`, `sidewaystable`).
3. Cross-reference hygiene (0 undefined `\ref`, bold formatting of `Fig.`/`Table`/`Eq.`, 0
   hardcoded section/table/figure numbers).
4. Prose style redlines (`we/our/us`, `how`, semicolons, em-dashes, bare URLs outside the
   bibliography).

Follow the script with 3-pass `xelatex` (or `pdflatex`) compilation and visual inspection of
rendered PNG pages for all touched sections, tables, figures, and bibliography pages.
