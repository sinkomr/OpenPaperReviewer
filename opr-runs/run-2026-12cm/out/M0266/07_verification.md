# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Three could not be opened beyond their records.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Gafurov et al. 2014 | metadata | could not open | none | kept only for what the record shows (the article at the volume and page printed for [10]) |
| C-013 | Morozov et al. 2024 | metadata | could not open | none | E-01 stays Cannot Evaluate; no Critical finding rests on it |
| C-014 | Coey et al. 2005 | metadata | could not open | none | title only; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-015, C-016, C-017 (14 sources). C-017 was added in this phase: [2] was cited in E-05 without an entry.

Record lookup: 14 match and 3 are year mismatches (C-003, C-004, C-016). All three are preprint dates; the journal records, confirmed on Crossref, carry the years given. C-009 was reopened as an abstract (OpenAlex); it has no open copy. Quotations of the full-text sources were matched against the downloaded texts, and the d = 2 table of C-001 was reread.

Uncited in the citations table: [1], [3], [6], [7] and Tsai et al., whose records Phase 1 looked at and on which no statement rests.

## 2. Numbers

The digitizing script was read, its gridline calibration checked against the figure images, and rerun.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 | slope 0.7355, s.e. 0.019, R² 0.9917 | same | refit of 15 points | yes |
| C-04 | β = 0.45 ± 0.02 | 0.454 ± 0.016 | 1/(1 + 1.56 × 0.77) | yes |
| C-04 | β = 0.32 | 0.316 | 1/(1 + 2.1665 × 1), ν recalled | yes |
| C-05 | more than ten standard errors | 14 | (0.73 − 0.45)/0.02 | yes |
| C-06 | 0.57 to 0.16 s; 0.16-0.22 s at 50-70 G/s | same | B_min/V | yes |
| C-07 | 5.3-8.3 orders | same | log10(0.2/10⁻⁶), log10(0.2/10⁻⁹) | yes |
| D-03 | about 5200 G; 13 350 G | 5196; 13 351 | √3 × 3000; 7000 + 11000/√3 | yes |
| D-03 | zero-field/7000 G ratio 0.61 | 0.61 | single Lorentzian | yes |
| D-03 | residual 0.21 against 0.10 | same | refit of Fig. 1 | yes; the free fit's width, 1.0×10⁴ G, was not reported and now is |
| D-04, D-05 | α ≈ 3.1 or 1.5; 5×10⁻¹² s | same | ΔB/3500 G; 1/(α ω) | yes |
| A-03 | about 14 G | 14-16 G | (0.09 to 0.11)/0.0066 per G | yes |
| D-01 | residual 0.029 (0.6 %) against 0.098 (2 %) | same | full scale 4.94 | yes |
| B-04 | about 2 % of the rise, five times noise | 2.2 %, 5 | 0.10/4.62; 0.10/0.018 | yes |

Added in this phase: a two-component fit with a free dispersive part (best residual 0.098, 0.086 with offset; with B_res ≥ 10⁴ G, at least 0.13).

## 3. Quotations

All 32 claim texts were matched by script: 30 exact. B-06 and D-03 were checked by hand against the abstract; both are verbatim, the match failing on the line breaks in "scan-direction-asymmetric" and "spin-orbit-broadened".

## 4. Consistency

`claims.json` was rebuilt from the blocks. The 32 rows of the synthesis table agree with it in tier, verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | the null result is reported in the text; data on request | yes: no spectrum or noise level at any second angle | none | — |
| B-03 | stepped facets sample all orientations | yes | none | — |
| B-04 | Fig. 2 traces nearly coincide | yes: offset, and nothing above 700 G | none | — |
| B-06 | B_min(V) is stated to depend on rate | partly; the narrower form stands, the conclusions quote no rate | none | — |
| C-04 | 3/4 occurs in the cited literature (Bray, Polkovnikov, roughness) | no | answered with evidence: those are other exponents | — |
| C-05 | a clean power law near 3/4 | yes | none | — |
| C-06 | τ is defined at B_min ≈ 10-15 G and depends on field by Eq. (3) | no | verdict Contradicted to Partially Supported; severity Critical to Major | Sec. III, p. 5 ("at the observed dip positions (Bmin ≈ 10–15 G)") and Sec. IV.A, τ_rel(B): the value is right at those fields, so a sub-second ratio at fast sweeps survives |
| C-09, A-03 | a lagging field cannot create a forward-only minimum | no | answered: true of a constant lag; a start-up transient is added as a hypothesis | — |
| D-01 | a very broad resonance looks like this | yes; extended to a Dysonian shape | answered with evidence | — |
| D-03, D-04 | a two-component fit to Fig. 1 gives about 1.0×10⁴ G | no | answered: poor fit, resonance near 500 G | — |
| E-03 | offered as a proposed mechanism | yes: the abstract says "demonstrate" | none | — |
| D-05, C-08, E-02 | follow from earlier sections or cited work | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 judged without the paper's field condition | Partially Supported, Major; synthesis I-3 moved to I-6, later items renumbered, sections 1, 2 and 9 and Appendix A updated | group_C, 06, claims.json | C-06 | yes |
| 2 | C-08 marked blocked by C-06 | blocked-by removed; it fails on its own | group_C, claims.json | C-08 | no |
| 3 | Other exponents near 3/4 not disclosed | added | group_C, ref_13, 06 | C-04 | no |
| 4 | Free-fit width near 1.0×10⁴ G omitted | disclosed; Dysonian fit added | group_D, 06, citations | D-01, D-03 | no |
| 5 | Lag hypothesis did not say it cannot make a minimum | said; start-up transient added | group_A, group_C, 06 | A-03, C-09 | no |
| 6 | "Flat part" of Fig. 1 given the mid-range slope | wording corrected | 05 | none | no |
| 7 | [2] had no citations entry | C-017 added | citations, group_E, 06 | E-05 | no |
| 8 | Preprint and journal years unexplained | notes added | citations | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (which article occupies the pages printed for [10], from its record; E-04), C-013 (what [5] reports; E-01 Cannot Evaluate), C-014 (mechanism of [15]; a remark in E-03, which does not rest on it). Recalled and unchecked: the 2D Ising ν = 1 and the bismuth resistivity.
