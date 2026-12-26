# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Pettes et al. 2011 | abstract | error | unsupported | patched: the "acts like an amorphous support" wording is not in the abstract; reworded in E-01 and I-1 |
| C-002 | Jo et al. 2015 | full_text | error | unsupported | patched: only 730±60 is a re-analysis; 880±60 is a new air-annealed sample |
| C-016 | Erratum to ref 48 | metadata | could not open | — | stays unverified; only its existence is mentioned |

Valid: C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (13 sources). C-013 was checked at abstract level; the bilayer value near 640 is read from Fig. 4 of C-002, which was viewed again.

Record lookup: 15 of 16 entries matched. C-016 was reported as a first-author mismatch because the reference text gave no author; the author was added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | κ ≈ 574 | 572.7 | 1/(6.42×10^11 × 4×10^-6 × 0.68×10^-9) | yes |
| B-08 | 24% | 24.2% | 2.05/(2.05+10×0.642) | yes |
| B-03 | mean free path 0.14 µm (0.2 with 2D factor); ballistic R 9×10^4 | 0.136; 0.21; 8.8×10^4 | 573/4.2×10^9; ×π/2; 1/(4.2×10^9 × 4×10^-6 × 0.68×10^-9) | yes |
| C-04, I-2 | κ falls about 12% | 11.4% | R = 1/G: 6.02→6.54 ×10^6; less 2.05: 3.97→4.49; 1−3.97/4.49 | no: corrected to about 11% |
| C-04 | S2 G −8%; S1 26%, 5–11% lower | 7.8%; 26%, 5–11% | 1−1.53/1.66; 1−after/before | yes |
| D-02 | 70% | 70% | 1−380/1280 | yes |
| D-03 | κ0 ≈ 526; negative 1/κ0 for pristine | 526; −1.5×10^-4 | 1/0.0019; 1/1280 − (1/380 − 1/589) | yes |
| D-04 | 1.44 at θ = 0 | 1.44 | −0.17 − 0.1 ln(10^-7) | yes |
| C-06 | PPC 2.6σ and 4σ above | 2.6, 4.0 | 58/√(15²+16²); 62/√(15²+4²) | yes |
| B-12 | about 30 times | 29 | δi/i = 0.5 nA/0.5 µA; NET 0.14 K against 5 mK | yes |

Figures 3, S5 and S6 were cropped again; the values read off them agree.

## 3. Quotations

All 46 claim texts were matched against the extracted text. 42 matched exactly. B-07 matched as words only and A-05, B-03 and E-05 did not match; all four were checked by hand and are verbatim (the failures come from symbols and words broken across lines). Quotations in the Critical and Major blocks were found at their stated locations.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and the blocks. Verdicts: 21 Supported, 18 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate. Severities: 1 Critical, 8 Major, 15 Minor, 1 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | Contaminated-sheet MD (585) is as low as supported-graphene MD (609) | no | answered with evidence | — |
| C-01 | The attribution is hedged ("likely"), TEM shows residue, prior work agrees | partly | severity lowered Major → Minor | p5 "is likely ascribed"; p7 TEM (Fig. 3g). The claim is already worded as a probability, so it needs a caveat; where later conclusions treat it as settled, E-01 and E-02 carry the finding |
| C-04 | No significant change for laser; annealing changes are modest and attributed to carbon | no | answered; confidence High → Medium (size of an 8% change is a judgement) | — |
| C-07 | The simulation also saturates | no (only under D-01) | answered with evidence | — |
| C-08 | The lumped R_c includes device resistance common to both branches; value agrees with literature | partly | answered; circuit objection narrowed to the interface part of R_c | — |
| D-01 | Figs. 4d, 4f, 4g show out-of-plane and low-frequency suppression | yes | none | — |
| D-02 | The raw values alone give 70% | partly | severity lowered Major → Minor | Fig. S5 (380/1280) and p12. The ratio does not depend on the uniform factor and a per-structure correction would likely enlarge the drop, so the statement stands with a caveat |
| D-03 | "Around 585" agrees with the direct intercept 526 within errors | no | answered; confidence High → Medium | — |
| D-05 | The direct intercept is still within about 10% of experiment | no | answered; confidence High → Medium | — |
| E-02 | Bound is limited to intact natural BLG; model is flat to 0.07 ML; counter-examples are other systems | partly | answered with evidence | — |
| E-04 | Polymer contamination is the realistic condition | yes (encapsulation and CVD stacks are not represented, and the bound is E-02) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Amorphous-support view attributed to C-001 | Reworded; cited to C-002 | group_E, 06_synthesis, citations.json | E-01 | no |
| 2 | 880±60 described as a re-analysis; in E-05 the wrong sample was called air-annealed | Corrected | group_E, group_C, 01, 04_references, 06_synthesis, citations.json | E-05, C-04 | no |
| 3 | 12% in κ | about 11% | group_C, 06_synthesis | C-04 | no |
| 4 | "Unchanged at 303 K" for S1, whose before point is hidden; Fig. S6 error range; circuit objection too broad | Reworded | group_C, group_D | C-04, D-03, C-08 | no |
| 5 | Authors' replies not addressed | Added | group_C, group_D, group_E | C-01, C-04, C-07, D-02, D-03, D-05, E-01, E-02 | no |
| 6 | Severity of C-01 and D-02 | Major → Minor (section 5) | group_C, group_D, 06_synthesis, claims.json | C-01, D-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the wrong form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (erratum to ref 48): only the statement that the erratum exists and was not read. The paper's other references not listed in the citations table were checked at record level at most, and no finding rests on them.
