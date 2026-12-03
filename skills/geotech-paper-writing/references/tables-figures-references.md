# Tables, Figures & References Playbook

Use this reference when creating or reformatting LaTeX tables, auditing figures and captions, or
adding and verifying bibliographic references.

## 1. LaTeX Tables: Portrait Single-Page Strict Three-Line Standard

- **Native LaTeX only**: Never paste table screenshots from PowerPoint/Word into a manuscript.
- **Zero landscape pages**: Convert wide or multi-page tables (`landscape`, `sidewaystable`,
  multi-page `longtable`) into **portrait single-page** tables:
  - Combine related narrow metadata columns cleanly (e.g., `Method and stage` + `Model formulation`
    + `Selection basis`) with zero loss of numerical or descriptive information.
  - For wide configuration + results tables, stack into a single-page two-panel portrait table
    `(a) Model configurations` and `(b) Predictive performance` inside `\begin{table}[p]`.
  - Use `\fontsize{9}{10.2}\selectfont` or `\fontsize{9}{10.5}\selectfont` (avoid `8.5 pt`, which
    can trigger LaTeX math-font substitution warnings).
- **Strict three-line rule (`booktabs`)**:
  - Every `tabular` / `tabularx` block must contain **exactly 1 `\toprule`, 1 `\midrule` (below
    the column header), and 1 `\bottomrule`**.
  - **No extra internal horizontal lines**: Separate section headers, baseline blocks, `Total`
    rows, or sub-groups exclusively with pure vertical spacing (`\addlinespace[4pt]` to
    `\addlinespace[8pt]`).
- **Float control**: Add `\FloatBarrier` after dense section/figure sequences so portrait tables
  stay inside their home subsection rather than drifting across chapters.

## 2. Figures & Captions QA

- **Visual consistency across the entire figure set**:
  - Maintain one consistent method color palette and marker identity across every figure
    (including appendix figures).
  - Avoid light-gray text that loses contrast in print; use dark neutral charcoal/navy.
  - Place legends cleanly inside whitespace without occluding data points or curves; ensure every
    color, bar type, line style, and reference line shown in a panel is explained in its legend
    or caption.
  - Check for typos, cropped labels, mismatched axis titles, or forward-referenced shorthand codes
    not yet introduced in that chapter.
- **Concise, self-contained captions**: State the figure's subject, panel contents `(a)`–`(d)`,
  key symbol/color meanings, and aggregation/scale notes. Keep extended mechanism interpretation in
  the main prose rather than overloading captions.
- **Cross-reference styling**: Always use dynamic LaTeX labels (`\ref{...}`, `\eqref{...}`) with
  bold name + number in prose: `\textbf{Fig.~\ref{...}}`, `\textbf{Table~\ref{...}}`,
  `\textbf{Eq.~(\ref{...})}`. Zero hardcoded numbers.

## 3. References & Zero-Dead-Citation Audit

- **Author-year format fixed**: Use `authoryear` with `\citep{...}` / `\citet{...}` and
  alphabetical `\begin{thebibliography}` (`\bibitem[Author(Year)]{Key}`). Never switch to numeric
  citations unless explicitly requested by the user. Never place bare URLs in prose (DOIs and URLs
  belong strictly inside `\bibitem` entries via `\url{...}`).
- **Strict alphabetical ordering**:
  - Sort by first author's surname.
  - For the same first author, single-author works precede two-author works (`Author1 and Author2`),
    which precede three-or-more-author works (`Author1 et al.`), then chronological order.
  - Match the visible `\bibitem[...]` author label with the entry's leading text (e.g., if cited
    as `(RVO, 2020--2025)`, list as `RVO (Netherlands Enterprise Agency).` under **R**).
- **Balanced citation coverage across sections**: Do not pile 90% of citations into the
  Introduction while leaving Methods/Data unreferenced. Ensure citations cover:
  1. Opening engineering significance & classic domain literature (Section 1).
  2. Databases and every external field site / benchmark source (Section 2).
  3. Core optimization, probabilistic scoring, calibration (CRPS, interval score, PIT), and
     statistical testing methods (Wilcoxon, Holm, bootstrap) (Section 2).
  4. Modeling formulations, empirical correlation libraries, and guidance literature (Section 3).
- **Authoritative verification (zero fabrication)**:
  - Verify every added paper's exact author list, publication year (matching print/issue volume
    year on Crossref), title, journal/publisher, volume/issue/pages, and working DOI via Crossref
    API (`https://api.crossref.org/works/<doi>`), DataCite API (`https://api.datacite.org/dois/<doi>`),
    or publisher metadata. Never guess sub-DOIs or page numbers.
  - Check LaTeX accents (`\O`, `\'c`, `\`o`, `\"a`, `\v{s}`, `\'e`) in rendered bibliography pages.
- **Mandatory script audit**: After every citation edit, run `scripts/audit_manuscript.py` and
  verify:
  - **Uncited `\bibitem`s = 0**
  - **Missing `\bibitem`s = 0**
  - **Undefined `\ref`s = 0**
