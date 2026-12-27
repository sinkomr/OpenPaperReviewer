# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, was run in one agent (SKILL.md allows this). The checks below were made by re-opening the sources, re-running scripts and re-reading the paper rather than from memory, but the checker is the same agent that wrote the review.
Web access: yes

Run status: not a resumed run (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Mahmood et al. [ref 33] | full text (arXiv v1) | error, corrected | misattributed (review's reference text paired the arXiv id with the journal year) | reference text corrected; content unaffected |
| C-003 | Zwettler et al. [ref 29] | metadata | could not open (403 at publisher; no abstract in OpenAlex or Semantic Scholar) | — | kept as unverified; A-04 is Cannot Evaluate and A-05 does not rest on it |
| C-004 | Corrigendum to [29] | metadata | could not open | — | kept as unverified; cited only for the existence of the notice |
| C-007 | arXiv abstract page of the paper | full text | error, corrected | misattributed (no first author or year in the review's reference text) | reference text corrected |

Valid: C-001 (abstract), C-005 (abstract), C-006 (abstract), C-008 (full text) (4 sources). All eight records were re-checked with `scripts/verify_citations.py citations.json`: 8 matches after correction. All quotations in `citations.json` were compared with the opened text (C-002 and C-008 programmatically against the downloaded full texts; C-001, C-005, C-006 against the abstracts as returned by OpenAlex/Semantic Scholar; C-007 against the arXiv page).

Paper references (Phase 1): 45 records with identifiers were checked by `verify_citations.py`; all match; one notice (erratum on [29]).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-08 | χ²red ≈ 0.88 from read-off values | 0.878 | M_l read from Supp. Fig. S5b; mean 67,653; Σ(M_l − N)² = 534,810; / (67,653 × 9) | yes |
| A-09 | σ = √N ≈ 260 | 260.1 | √67,653 | yes |
| B-04, synthesis M1 | kBT ≈ 17 meV, 4kBT ≈ 70 meV at 200 K | 17.2, 68.9 meV | 8.617 × 10⁻⁵ eV/K × 200 K | yes |
| D-03, Topic 3 | squared-Lorentzian width factor 0.64; Gaussian 0.71 | 0.6436; 0.7071 | √(√2 − 1); 1/√2 | yes |
| D-03 | excess-rate widths ≈ 21 and 36 meV | 20.98, 35.74 | 13.5/0.6436; 23/0.6436 | yes |
| D-03, E-01 | √2 × 15 ≈ 21 meV | 21.21 | | yes |
| C-03 | Q ≈ 0.2 Å⁻¹ for an 8a period | 0.206 | 2π/(8 × 3.82 Å) | yes |
| E-07 | ∫₀^∞ e^{−Γτ/2} cos(E−τ/2) dτ = 2Γ/(Γ² + E−²) | numerical 0.46154 vs analytic 0.46154 (Γ = 3, E− = 2) | midpoint-rule integration | yes |
| B-01, D-01 | noise floor ≈ 0.13 of peak | 1/7.5 = 0.133 | values read from Fig. 3c | yes |
| B-02, synthesis M3 | 2Δ ≈ 60–70 meV at antinode | 2 × (30–35) meV | Δ read from Supp. Fig. S1b | yes |

## 3. Quotations

All 37 claim texts in `02_claims_registry.md` were compared programmatically with a fresh `pdftotext` extraction of the PDF after normalizing whitespace, hyphenation and punctuation: 35 matched directly; E-04 (spans the p. 4–5 page break) and E-06 (a superscript "(2)" is interleaved in the extracted line) were confirmed verbatim by reading the passages. Full-form claim blocks in `03_scrutiny/` quote the same text as the registry. Quotations from SI V p. 22 used in E-03, E-04 and the synthesis were compared with the rendered page.

## 4. Consistency

The verdict, severity, confidence and tier of every claim were compared between the scrutiny blocks, `claims.json` (generated from them by script) and Appendix A of the synthesis: no differences. The headline table in Section 9 lists exactly the 14 claims marked headline in the registry and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-04 (absent "in the normal state") | 200 K is unambiguously normal; the peak also persists at 30 and 70 K, so it is tied to the superconducting state. | yes, in B-04: persistence below Tc is credited; what is missing is where between 70 and 200 K the peak disappears, and thermal smearing and ageing at 200 K are not excluded | none |
| B-05, B-06 (attribution) | The peak has exactly the predicted energy, momentum and temperature behaviour; no other mechanism predicts a one-bin peak at E1 = E2 = 0. | yes, in B-05: the review grants the match with [33] and calls attribution plausible; it is Partially Supported because the control and statistics are thin, not because an alternative is shown to fit | none |
| C-02 (K = 0 vs acceptance) | P(2) is normalized by I(2) + I_acc, which carries the acceptance. | yes, in C-02: normalization by intensity does not remove the geometric number of (k1, k2) pairs per K bin | none |
| A-03, B-02 (energy zero) | The same sample orientation and detector geometry are used, and a peak exactly at the origin would be a coincidence otherwise. | yes, in B-02: the review notes only a large error would matter, and keeps Partially Supported because no uncertainty is given; severity Major reflects that the narrower form stands | none |
| D-01 (width trend) | The 8.5 K and 70 K widths differ by about five times the fit errors; the diagonal widths do not change, so a global artefact is unlikely. | yes, in D-01: both points acknowledged; history and fit-model issues remain | none |
| E-02 (static disorder) | Static disorder is temperature-independent by definition, so it cannot cause a temperature-dependent width. | yes, in E-02: a static distribution of gaps acts through Δ(T), which changes with temperature | none |
| E-03, E-04 (mechanism) | "Points to" is a hedged statement; SI V gives a concrete mechanism. | yes: E-03 is Partially Supported on exactly this basis; E-04 ("can only arise") is not hedged | none |
| F-01, F-03 | Novelty is independent of the attribution details. | yes: F-02 (novelty of the peak) is Supported; F-01 and F-03 inherit the attribution limit | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 reference text gave arXiv:2108.04260 with year 2022 | Preprint year 2021 and journal record given separately; status corrected | citations.json, 06_synthesis.md | none | no |
| 2 | C-007 reference text lacked first author and year | Corrected | citations.json, 06_synthesis.md | none | no |
| 3 | D-03 was marked headline although its specific values (12 and 23 meV) appear only in the body; the abstract's broadening sentence is carried by D-01 and D-02. The validator flagged that a headline Partially Supported claim must be Major. On the merits the claim is not a headline claim, so its headline flag was changed; its verdict (Partially Supported) and severity (Minor) were not changed to satisfy the validator. | Headline flag set to no | 02_claims_registry.md, claims.json, 06_synthesis.md (Section 9 table) | D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-002 and C-007 were corrected, not removed; their content-based uses are unchanged).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-003 (Zwettler et al. 2024, [29]): A-04 (the 15 meV resolution, verdict Cannot Evaluate) and the mention in A-05; ref_29.md.
- C-004 (corrigendum to [29]): only the statement that a corrigendum exists (record confirmed by Crossref; content unread).
