# Verification log

Done in a fresh context: yes
Web access: yes
Date: 2026-12-26

## 1. Sources

Record lookup: 16 of 17 entries match; C-018 has no identifier. Rows below are sources that could not be opened and one whose use was misdescribed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-018 | Vijay et al. 2025, J. Phys. Condens. Matter | none | could not open | — | stays unverified; no verdict rests on it |
| C-019 | Mangelis et al. 2017 | metadata | could not open | — | stays unverified; B-13 remains Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012, C-013, C-014, C-015, C-016 (15 sources). C-006 quotation replaced with the sentence the review relies on. C-009: the source stands; the review's verdict on the paper's use of it was corrected (section 6).

Read in this check: Sales preprint text and Fig. 10 (rendered at 300 dpi); abstracts of C-004, C-005, C-011, C-012, C-013, C-014 and C-016 through OpenAlex; text matches in the stored copies of C-002, C-003, C-006, C-007, C-008, C-009 and C-015.

Sales et al. attributions: CoSn near 7 µΩ cm at 300 K (stated in the text), about 2 µΩ cm at 100 K and about 25 µΩ cm for 2 % Fe (both read from Fig. 10): all confirmed. The same source also has a 7 % Ni crystal near 5 µΩ cm at 300 K, below CoSn, which the review had not mentioned.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01: ρ(300 K), µΩ cm | 13, 4.8, 17 | 13.2, 4.85, 17.0 | Fig. 2(a) at 600 dpi | yes |
| B-01: ρ(100 K), µΩ cm | 4.4, 1.8, 9.8 | 4.4, 1.8, 9.8 | Fig. 2(a) | yes |
| B-01, B-08: ratios | 2.7, 3.5 | 2.75, 3.54 | 0.132/0.048; 0.170/0.048 | yes |
| B-03: S²σ | 6.9 mW m⁻¹ K⁻² | 6.87 | (18.3×10⁻⁶)² × 2.05×10⁷ | yes |
| F-02: zT bound | 0.014 (0.017) | 0.0137 (0.0171) | S²/L with L = 2.44×10⁻⁸, and 0.8 L | yes |
| F-02: x = 0.01, 0.08 | 0.007, 0.003 | 0.0068, 0.0028 | (12.9 µV/K)²/L; (8.2 µV/K)²/L | yes |
| F-02: κ_e | 150 W m⁻¹ K⁻¹ | 150 | 2.44×10⁻⁸ × 2.05×10⁷ × 300 | yes |
| E-02: mean U (x = 0.01, 0.05, 0.08) | 3.45, 3.52, 4.16 eV | 3.49, 3.57, 4.20 eV | 778 − hν + E_LVV − 0.28; ticks located by pixel on a 600 dpi render of Fig. 6, 51.9 px/eV | yes, within ±0.05 eV |
| E-02: s.d. | 0.36, 0.15, 0.16 eV | 0.35, 0.14, 0.16 | same | yes |
| E-02: each x = 0.08 tick above 3.86 | 4.00 to 4.38 | 4.04 to 4.43 | same | yes |
| D-04: FWHM of A, B, C, eV | 0.72/0.68/0.67; 0.95/1.00/0.77; 1.45/2.21/1.71 | 0.73/0.73/0.71; 0.95/1.01/0.78; 1.44/2.17/1.70 | colour-traced components, Fig. 5(a), 93.3 px/eV | yes |
| D-05: I_A/I_B; height × width | 1.2, 1.5, 1.8; 0.9, 1.0, 1.6 | 1.20, 1.50, 1.80; 0.92, 1.08, 1.64 | same trace | yes |
| E-04: energy spread for one label | up to 3.7 eV | 3.7 | 48.5 − 44.8 (p. 15-16) | yes |
| B-04: x = 0.01 at 100 K | 2.09 computed, 1.85 plotted | 2.10, 1.85 | (9.6 µV/K)² × 22.8 MS/m | yes |

## 3. Quotations

All 51 claim texts were matched against the plain-text extraction: 49 exact. A-01 and B-09 did not match (a line-break hyphen; a page break with a figure between) and were checked by hand: verbatim. The XAS sentences, Fig. 11 caption and conclusions relied on in E-05 and F-01 were read in the text and the figure page. Source quotations in `citations.json` and the reference files were compared as listed in section 1.

One misreading of the paper was found: the review said the paper lists Ni2.9Co0.1Sn among Co-based materials. It does not.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis appendix and `claims.json` before repair; group counts matched. After repair `claims.json` was rebuilt from the blocks. Claim blocks are within the rubric's word limits (the longest, B-01, is a headline block of under 600 words).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Critical) | Four-probe data on polished flux-free crystals show the drop directly; substitution can lower ρ (the Ni crystal in [6]); the measured crystal is at least lower | partly | answered with evidence; Critical kept. The magnitude needs geometry that is not given, and the curve shape (ρ300/ρ100 = 3.0, 2.7, 1.7) is not anomalous by itself, so "this crystal reads lower" is not a supported form of a composition-level anomaly. A judgement: a reader who accepts the single-crystal value as a narrower form would rate it Major, hence Confidence Medium | — |
| B-03 (Critical) | S is geometry-free and the arithmetic follows; separate crystals for ρ and S are routine | yes | none; neither σ's geometry nor specimen equivalence is shown, and no narrower value of the power factor is secured | — |
| E-04 (Critical) | The energy changes are a real shift with x (p. 14); similar behaviour was reported before [1] | no for the first | answered with evidence: Co3+ does not follow the shift; [1] unreached. Critical kept | — |
| E-05 (Critical) | Shoulders at the same energies in all samples, as for Co1−xFexSn [1] | yes | none; no reference spectrum or fit | — |
| F-01 (Critical) | pp. 16-19 give a composition-by-composition account | yes | none | — |
| F-02 (Critical) | Power factor matters on its own for some uses; S is still rising at 300 K | partly | answered with evidence (bound limited to the measured range; no application is named). Critical kept | — |
| A-07 (Major) | Flux-free crystals were selected and polished (§2); TEM shows no second phase | yes | none | — |
| B-08 (Major) | A local strain from Mn need not show in average lattice constants | no | verdict changed from Contradicted to Unsupported; severity kept | p. 6 attributes ρ to "lattice strain" whose only measure in the paper is Fig. 1(d); those averages cannot exclude local strain, so the data do not contradict the claim, they fail to show it |
| B-09 (Major) | High σ at least suggests many carriers | yes | none | — |
| C-03 (Major) | Broadening is visible by eye | yes | none | — |
| D-01 (Major) | A component near EF is present at all x | yes | evidence added (Fig. 5(a) line near -0.19 eV); unchanged | — |
| D-04 (Major) | C is broader at higher x, and core lines broaden | yes | none; the claim names A, B and C | — |
| D-08 (Major) | The calculation shows it | yes | none | — |
| D-09 (Major) | Ratios change strongly at x = 0.05 | yes | none | — |
| E-01 (Major) | The order of the three values is monotonic | yes | none; 0.01 and 0.05 are inside the scatter | — |
| E-02 (Major) | The wrong x = 0.08 value strengthens the trend | no | severity lowered to Minor | Abstract and §4 Conclusions state only that U increases with x; with 4.2 eV in place of 3.86 eV every conclusion stands as written (the unresolved 0.01-0.05 step is carried by E-01) |
| E-06, E-07, E-09 (Major) | The criterion and difference spectra follow common RPES practice | yes | none; no source or reference is given in the paper | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-13 and ref_30 said the paper lists a Ni compound as Co-based | Removed | group_B, ref_30, claims.json | B-13 | no |
| 2 | B-01 and I-1 omitted that the source has a Ni crystal below CoSn, and that at 100 K x = 0.05 is about level with CoSn | Added | group_B, synthesis, ref_6, citations.json | B-01, B-03 | no |
| 3 | B-08 Contradicted although local strain is not excluded | Unsupported; wording softened; group count updated | group_B, synthesis, claims.json | B-08 | yes |
| 4 | E-02 severity did not meet the Major test | Minor | group_E, synthesis, claims.json | E-02 | severity only |
| 5 | D-01 omitted that Fig. 5(a) draws feature A near -0.19 eV, and called it no disagreement | Added to D-01, D-02 and synthesis | group_D, synthesis | D-01, D-02 | no |
| 6 | E-04 did not answer the paper's shift-with-x reading | Added | group_E, synthesis | E-04 | no |
| 7 | F-02 did not limit the bound to the measured temperatures | Added | group_F | F-02 | no |
| 8 | [12] rated "Does not support", though it reports A-type order in FeSn | "Supports in part" | ref_12, synthesis | F-03 | no |
| 9 | ref_4 and ref_6 used non-rubric wording for the citation verdict | "Supports." | ref_4, ref_6 | — | no |
| 10 | C-006 quotation stopped before the supporting statement | Replaced | citations.json | F-02 | no |

Final sweep: no source is marked as an error; the two unverified sources carry no Contradicted verdict or Critical severity.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-018 (reference [1]): the parent Co 2p splitting and the precedent for valence fluctuation that C-01, E-04 and E-05 mention; their verdicts rest on the paper's own evidence. C-019 (reference [29]): the 1 mW m⁻¹ K⁻² value in B-13.
