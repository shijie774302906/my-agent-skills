# Body Sections Playbook (Methods, Results, Discussion & Appendices)

Use this reference when drafting, revising, or translating Methods, Data/Evaluation, Results,
Mechanism/Ablation Analysis, Discussion, and Appendices.

## 1. Reader-Centered Information Order (Global Body Principles)

1. **Start from what the reader already knows**: Assume standard geotechnical/engineering literacy,
   not familiarity with internal project scripts or previous drafts.
2. **Establish purpose before details**: Open each subsection by stating its role and how its
   parts serve that role. Explain what problem a module addresses before presenting its design.
3. **Explain new concepts on first appearance**: Give full name, what it evaluates, and its
   better/worse direction once; do not redefine it repeatedly in later results sections.
4. **Separate shared mechanisms from branch differences**: Explain common backbones or protocols
   once in a dedicated block; branch subsections should cover only what is unique.
5. **Explain design choices, not code execution logs**: Write `problem -> mechanism -> why it
   addresses the problem`. Avoid mechanical traces like "when X occurs, the program runs Y".
   Distinguish design intent from verified empirical performance.
6. **Three-item parallel lists are a review signal**: Check recurring `verb + A, B, and C` chains.
   If items have sequential, causal, or primary-secondary relationships, state the relationship
   explicitly instead of flattening them into a noun list.

## 2. Methods, Data & Formulations

- **Reproduction vs. main comparison**: State the overall agreement of baseline reproduction
  concisely (data, target sites, cross-validation seeds, and agreement level), then transition
  cleanly to the unified historical pool and local split protocol used across all compared models.
  Do not add defensive explanations preempting imagined misunderstandings.
- **Unified metric and baseline definitions**: Keep the exact same baseline definition and
  aggregation metric across tables, figures, and prose throughout all sections.
- **Equation formatting**: Follow numbered display equations with a comma and lowercase `where` to
  define symbols within the same sentence (do not start a separate `Here, ...` sentence by
  default). Keep `Here` only when genuinely meaning "in this study / in this setup".

## 3. Results & Analysis (Anti-Listing Translation & Narrative)

When drafting or translating Results and Mechanism Analysis sections:

- **Lead with the finding, then support with selective evidence**: Never narrate a table row by
  row or repeat every curve value.
- **Group by logical relationship, not mechanical recitation**:
  - Merge models or datasets sharing the same trend into a unified statement.
  - Contrast diverging behaviors explicitly.
  - Eliminate repetitive templates like `"On dataset A, model X improves CRPS by Y%. On dataset B,
    model X improves CRPS by Z%."`
  - **Do not mask structural repetition by merely rotating prepositions (`Across`, `On`, `For`) or
    swapping synonyms.** Reorganize the underlying comparison logic first.
- **Keep negative results and scope honest without self-sabotage**:
  - Report all representative models and substantive degradations accurately in context.
  - Never generalize a site-averaged improvement to "improved at all sites".
  - Do not append self-questioning or defensive disclaimers at the end of every paragraph.
- **Do not invent unverified causality for stylistic flow**: If an experiment only establishes a
  comparison rather than a physical or statistical cause, state the comparison cleanly without
  inserting "therefore" or "owing to".

## 4. Engineering-Oriented Terminology

Write with sites, soil layers, test responses, calibration observations, and prediction errors as
the primary subjects. Replace internal code or abstract ML jargon with clear engineering terms
while keeping mathematically necessary statistical terms intact:

| Avoid (Internal / Abstract Jargon) | Prefer (Geotechnical / Engineering Clarity) |
|---|---|
| `named sites` / `named cases` | `test sites` (define composition on first mention) |
| `calibration budget` (for % splits) | `calibration fraction` (or `calibration sample size`) |
| `evaluation suite` / `test suite` | `evaluation dataset` (or specific site group) |
| `conditional win frequency` | `percentage of site-calibration combinations outperforming the baseline` |
| `domain shift` (when vague) | `differences in site conditions`, `regional shift`, or `depth-clustered sampling` |
| `deployment` (in engineering advice) | `engineering application` or `field interpretation` |
| `robust` / `strong flexibility` / `favorable trade-off` (alone) | Specify what error decreases, what interval property improves, and under which condition |

- **Preserve precise mathematical terms**: Keep `Bayesian updating`, `Gaussian process`,
  `predictive distribution`, `CRPS`, `RMSE`, `prediction interval`, `coverage`, `PIT`, `stacking`,
  `linear pooling`, and `normal-inverse-Wishart update`.
- **Never confuse `local calibration` with `probabilistic calibration`**: The first calibrates
  model parameters using target-site measurements; the second measures agreement between predicted
  probabilities and observed frequencies.
- **Never present empirical correlations as physical laws**: Call them `empirical correlations` or
  `empirical strength relations`, not `physical constraints`.

## 5. Discussion & Symmetric Appendices

- **Keep Discussion focused and clean (prefer pure prose)**: Move bulky runtime/selection summary
  tables or deep single-site diagnostic figures into dedicated Appendices (e.g., Appendix A for
  site-level error diagnostics, Appendix B for runtime benchmark and selection summary).
- **Appendix cross-references**: Reference appendices in body prose as `(Appendix A)` or
  `(Appendix B)` rather than citing appendix figure/table numbers directly in the main text.
- **Limitations and Future Work**: Structure objectively—first acknowledge what the work actually
  achieves, then clearly state methodological ceilings (e.g., search bounded by starting framework
  and knowledge base) and data/soil/test-mode boundaries, closing with concrete future directions.
  Neither self-deprecate nor gloss over real limits with vague optimism.
