# Conclusions, Writing Redlines & Review Workflow

Use this reference when drafting or polishing Conclusions, performing full-manuscript consistency
sweeps, or preparing revisions for user review.

## 1. Conclusions Playbook

- **Concise closed-loop structure**: Use one brief opening sentence plus **3 numbered items**
  (roughly 350–400 words total, fitting cleanly on a single page). Map the 3 items directly to the
  Introduction's `(1)`–`(3)` research questions without inserting `Q1–Q3` tags.
- **100% factual alignment with the manuscript**:
  - Item 1: Method discovery/screening scope, resulting model families, and contrast between
    inconsistent and consistently generalizing architectures.
  - Item 2: Headline cross-site accuracy gains (with statistical significance), comparison against
    external baselines, primary mechanism of external gains, calibration/coverage recovery, and
    sensitivity-test performance (regional/depth shifts).
  - Item 3: Core driving components from ablation, distilled simplified model performance, runtime
    feasibility, and a tiered engineering model-selection guide.
- **Restrained, concrete tone**:
  - Avoid overclaiming verbs (`establish`, `confirm`, `prove`), hype (`SOTA`, `guaranteed gains`),
    vague adjectives (`significant` when not statistically tested, `robust` without an object), and
    piled-up trailing `-ing` participial clauses.

## 2. Language, Register & Punctuation Redlines

Apply these checks across Abstract, Introduction, Body, Discussion, Conclusions, and Appendices:

| Category | Rule |
|---|---|
| First-person pronouns | **Zero** `we`, `our`, `us` in manuscript prose; use neutral academic constructions. |
| Forbidden words | **Zero** `how` in prose; avoid frequent conversational `because` (use `given`, `owing to`, `as`, or restructure). |
| Formal academic register | Replace informal expressions: `only a few` -> `only a limited number of`; `like` -> `such as`; `fast` -> `computationally efficient` / `rapid`; `calling an LLM` -> `invoking an LLM`; `pairing code` -> `coupling LLM-generated programs`. |
| Punctuation | **Zero** semicolons (`;` / `；`); **zero** explanatory em-dashes (`—` / `——`); **zero** prose colons introducing lists or clauses. (Mathematical minus signs, standard hyphens in compound modifiers, and numeric ranges `10%--80%` are normal and kept.) |
| Parentheses | Keep parentheses **brief** (only counts like `(13/15)`, abbreviations, or cross-references). Write confidence intervals, $p$-values, multi-value comparisons, and explanations directly in the sentence. |
| Anti-fragmentation | When shortening long sentences, preserve topic sentences, explicit transitions (`Consequently,`, `By contrast,`), and clear back-references (`the resulting ...`). Never chop related reasoning into isolated telegraphic statements. |
| Supplementary signposts | During main-text revision, do not write `"detailed methods are provided in SM-X"` or similar pointers. Track supplement allocation in a separate planning doc until the supplement is finalized. |

## 3. Numeric Precision & Single-Pass Rounding

- Standardize decimal places by metric category across all text, tables, and figure labels:
  - Empirical interval coverage percentages: **1 decimal place** (e.g., `91.7%--96.0%`, `85.8%--93.7%`).
  - Relative CRPS / RMSE percentage improvements: **2 decimal places** (e.g., `+9.60%`, `-1.71%`).
- **Single-pass rounding only**: Always compute rounded display values directly from raw unrounded
  source CSV/JSON data. Never round an already-rounded 2-decimal number to 1 decimal place
  (which causes double-rounding errors, e.g., `88.3467%` -> `88.3%`, not `88.35% -> 88.4%`).

## 4. Review, Diff & Adoption Workflow

1. **Draft & Align**: For major revisions, align the Chinese logical skeleton before drafting the
   English version. For English polishing, work directly in English without forcing an extra
   Chinese round.
2. **Present Full Diff on Request**: Show an unabbreviated sentence-by-sentence comparison using
   `~~deleted~~` and **bold added** text; never substitute bullet summaries for a requested diff.
   Strip all diff markup before adoption.
3. **Wait for Explicit Adoption Authorization**: Do not edit the active `.tex` file or compile a
   review PDF until the user explicitly confirms the current version.
4. **Archive & Verify**:
   - Create a versioned provenance directory (`provenance/<topic>-YYYYMMDD-v1/`).
   - Copy `main-before.tex`, write `main.diff`, record SHA-256 hashes of before/after `.tex` and
     compiled PDF.
   - Run `audit_manuscript.py`, compile 3-pass XeLaTeX with **0 warnings / 0 Overfull / 0
     undefined refs**, render PNGs of all modified pages and visually inspect them, sync `main.pdf`,
     and update the project progress log (`PROCESS.md`).
