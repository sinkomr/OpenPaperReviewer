# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All outside sources cited in phases 1-6 have an entry in `citations.json` (C-014 was never used; no statement cites it; Prodan et al. is the paper's own ref. [53] and is not used as a source by the review).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Adelson and Austin 1965 | metadata | could not open | none | F-06 stays Cannot Evaluate |

Valid: C-001 to C-013 (13 sources). Records looked up by script; C-002 and C-012 showed a year mismatch because their arXiv records predate publication, and their identifiers were changed to the journal DOIs (10.1063/5.0079202 from Crossref; 10.1016/j.commatsci.2017.01.017, matches). Titles containing mathematical markup (C-001, C-003 to C-005) were compared by hand. Quotations of C-002 to C-013 were matched mechanically in the copies read; the C-001 abstract was reopened through OpenAlex and also gives the B8₂ (Ni2In-type) structure. Versions read are as noted in `citations.json`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 projected lattice | 2.34 Å, no vacant site | 2.34 | 4.056/√3; 2a and 2d projections fill all three positions | yes |
| C-02 | 502 | 501.8 | 2.12e-6/(65e-6)² | yes |
| B-07, F-01 | µ0Ms 0.57 T | 0.575 | V = (√3/2)(4.056)²(5.040)/2 = 35.9 Å³; µ0·1.77µB/V | yes |
| F-01, I-3 demagnetization | 0.16 µΩ cm, half the signal | 0.04 µΩ cm | slope at 0.7 T ≈ 0.9 µΩ cm/T (not the 1.4 near zero field); shift 0.2 × 0.575 × 0.75/1.77 ≈ 0.05 T (not 0.11 T, the saturation value) | no, corrected |
| F-08, I-2 | 13 T, 18 nm | 12.5 T, 18 nm | 0.35/0.028; √((h/e)/13 T) | yes |
| D-04 slope | 228 | 228 (212 from 30 K) | (1.73-0.69)/(6.01-1.44)×1e3; (1.73-0.78)/(6.01-1.52)×1e3 | yes, but the end point matters; wording corrected |
| D-04 σ(2 K) | 478 against 370 | 478; 369 | 0.69e-6/(38e-6)²; 0.85e-6/(48e-6)² | yes |
| E-05 | 44% | 43.6% | 228/523.3 | yes |
| D-05 | 54% | 54.5% | 201.5/370 | yes |
| B-06 | 0.89 µB per Fe, 56% | 0.885, 56% | 1.77/2; /1.59 | yes |
| D-03 | slope 527, intercept -0.09 | 527, -0.09 | end points of Fig. 4d | yes |
| C-03 | c-axis Ms ends at 1.64 | 1.60 | Fig. 4a reread | no, corrected |

Readings rechecked on the figures: Fig. 1a, 1d, 2c, 2e, 2f, 3a-c, 4a, 4b, 4d, 6a,b.

## 3. Quotations

All 39 claim texts were matched against the paper's text: 38 exact, 1 (D-02) as words only because of superscripts, 0 not found. F-08 had dropped the words "suggest that" from the abstract's sentence; restored.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; no differences remain. Synthesis appendix updated for D-04 and E-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Critical) | "Quasi" means a kagome-like net of Fe and Ge in projection (Sec. I, Fig. 1a) | partly | answered in block and synthesis; kept: the claim is about Fe, which fills all projected sites, and in a looser sense the label is untestable | — |
| F-08 (Critical) | Only "suggest"/"likely" is claimed | no | hedge restored to the quotation and answered; kept: no evidence named discriminates the cause, so no narrower texture claim is supported | — |
| B-06 | 1.77 and 1.55 are the c-axis values and agree with Figs. 2a and 4a | partly | none; the in-plane conflict enters the Hall analysis | — |
| C-04 | Fig. 4b shows Fe2Ge above most of the set | yes | none | — |
| D-01 | Conductivity lies in the intrinsic regime | yes | none | — |
| D-02 | The paper says a few points deviate | yes | none; the deviation is systematic and M changes | — |
| D-04 | A refit of the paper's other data gives nearly the same slope | no | verdict lowered to Partially Supported; severity kept | Fig. 1d and Fig. 3c: slope 210-230, so a value near 200 survives; the total in-plane-field AHC and anisotropy still do not |
| D-05 | ρ² term accounts for the B//c total | yes | none | — |
| E-03 | p. 14: a comparative analysis with other angles (SM) suggests 25° | no | answered in block | — |
| E-04 | The SM may show a canted minimum | yes | none | — |
| E-05 | "In-plane AHC" means the geometry that gave 201.5 | partly | answered; confidence High to Medium | — |
| E-06 | ℤ4 = 3 implies Weyl points for the computed state | yes | none | — |
| F-01 | The anomaly is visible in raw 2 K data | yes | none | — |
| F-02 | 0.34 is read directly from Fig. 2f | yes | none | — |
| F-07 | Quasi-kagome geometry implies frustration (Sec. III) | yes, via A-02 and the ferromagnetic order | none | — |
| F-09 | It is a remark in the conclusion, not a headline | yes | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Demagnetization artefact overstated about fourfold | 0.04 µΩ cm, an eighth of the signal | group_F, synthesis | F-01 | no |
| 2 | D-04 said 201.52 could not be reproduced without noting the refit gives a similar slope | Rewritten; inputs and conductivities remain the finding | group_D, synthesis, methods | D-04 | Unsupported to Partially Supported |
| 3 | F-08 quotation omitted the hedge | Restored and answered | registry, group_F, synthesis | F-08 | no |
| 4 | A-02: "no atomic positions" did not mention Fig. 1a; Ni2In assignment rested on the prototype alone; alternative reading of "quasi" unanswered | Added Fig. 1a, C-001, C-002, defence | group_A, synthesis, ref_30, citations | A-02 | no |
| 5 | E-03 suggested a choice made to obtain a result, and omitted the p. 14 comparative analysis | Reworded about the paper; passage added | group_E | E-03 | no |
| 6 | E-05 ambiguity of "in-plane" not addressed | Defence added; confidence Medium | group_E, synthesis | E-05 | no |
| 7 | Fig. 4a value 1.64 | 1.60 | group_C, extraction | C-03 | no |
| 8 | Summary named only data inconsistency as most important, not the Critical findings | Rewritten | synthesis | — | no |
| 9 | Stray fragment of Fig. 3b in the review's figure | Blanked | figures | — | no |
| 10 | C-002, C-012 identifiers gave year mismatches | Journal DOIs | citations | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (Adelson and Austin 1965): F-06 (Cannot Evaluate) only. The symmetry and magnon background statements marked unverified in the scrutiny files rest on no source. The Supplementary Material was not available.
