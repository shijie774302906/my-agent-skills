# Introduction Playbook

Use this reference when drafting, restructuring, or reviewing Section 1 (Introduction).

## 1. Recommended 6-Paragraph Narrative Architecture

Keep each paragraph dedicated to one clear job, with a topic sentence stating the paragraph's main
claim and a closing sentence summarizing its core tension so the next paragraph picks up smoothly.

1. **Engineering Context & Core Problem**: Open with why the target parameter or engineering task
   matters (backed by classic domain references), introduce the standard test or practice, explain
   the core uncertainty/bias problem across sites or conditions, and note practical small-sample
   constraints.
2. **Literature Review with Primary/Secondary Convergence**:
   - Briefly review secondary/competing routes first (e.g., purely data-driven machine-learning
     models), highlighting both their capability and their boundary under limited local data.
   - Converge smoothly onto the study's starting paradigm and its recent representative baseline
     (keep the baseline introduction to 2–3 sentences).
   - **Avoid 50/50 symmetric splitting** across camps, which produces a loose "critique A →
     critique B → critique A and B together" gap paragraph.
3. **Targeted Improvement Space & Manual Bottleneck**:
   - Focus strictly on the coupled limitations of the starting paradigm that this study actually
     addresses and tests. Never raise problems that the manuscript does not solve.
   - Explain why coupling among components makes manual heuristic trial-and-error slow and
     labor-intensive.
4. **Proposed Methodological Entry Point**:
   - Introduce the methodological approach cleanly (for example, a closed-loop workflow using an
     LLM-based agent) and cite landmark demonstrations plus relevant engineering applications.
   - Keep technical containment accurate: describe components inside a system accurately (e.g.,
     "the LLM inside the agent proposes modifications, generates executable code, and invokes
     external numerical tools") rather than treating the whole system and its internal component
     as parallel opposites.
5. **Task Fit & Empirical Gap (Pivot with `However,`)**:
   - Explain why the geotechnical problem aligns naturally with the proposed approach (public
     multi-site databases, standardized interfaces, proper scoring rules, explicit statistical
     output that runs numerically without runtime LLM calls).
   - Pivot cleanly to what remains unverified empirically: whether the approach yields real gains
     on field data, whether resulting models generalize to unseen external sites, and what
     mechanisms drive performance.
6. **Research Questions & Research Path Closing**:
   - Present 3 distinct, non-overlapping research questions formatted directly as `(1)`, `(2)`,
     and `(3)` without `Q1/Q2/Q3` or `RQ1/RQ2` labels.
   - Close with one brief paragraph stating what workflow/models are established and the high-level
     research path (validation, sensitivity, ablation, engineering guidance).

## 2. Anti-Spoiler Rules ("Pre-Study Stance")

Write the Introduction strictly from the vantage point **before** exploration and ablation are run:

- **Do not name discovered components early**: Keep specific statistical components identified
  during exploration (and their dedicated citations) in the Methods/Discovery section.
- **Do not telegraph findings in the gap or research questions**: Avoid phrases like "redundant
  components", "overfitting branches", or "a parsimonious core" in the Introduction. Frame
  research questions objectively first ("can ... identify improvements?"), then probe generalization
  and underlying drivers ("which components drive gains, and can models be simplified?").
- **Do not prematurely annotate metric polarity or experimental qualifiers**: Save metric direction
  ("lower is better") and tuning details ("historically tuned") for the Methods/Metrics section.

## 3. Research Question & Closing Checklist

- Use `(1)`, `(2)`, `(3)` with progressive depth:
  1. Discovery/improvement capability under controlled inputs and public benchmark data.
  2. External generalization accuracy and calibration against the starting baseline and category +
     example comparators (e.g., `data-driven machine-learning models, such as MTGP and NGBoost`).
  3. Driving components, mechanisms, and simplification potential for engineering utility.
- **No chapter-by-chapter table of contents** at the end of Section 1 ("Section 2 describes...,
  Section 3 presents...").
- **No sample counts, split percentages, or compute budgets** prematurely dumped into the closing
  paragraph.
- **No defensive disclaimers** tacked onto paragraph endings.
- **Citation grounding**: Ensure opening engineering claims, primary public databases, and every
  cited paradigm have verified classic and recent peer-reviewed references with checked DOIs.
