# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Duong et al. 2026 ([45]) | full_text | error | unsupported | density statement patched in A-05, A-06 re-judged |

Valid: C-001, C-002, C-004, C-005, C-007 to C-014 (12 sources). C-003 is corrected, above.

Record lookup: 12 of 12 DOI and arXiv entries then in the table matched. C-014 was added in this phase (the paper's [64], relied on for a remark on its author list) and checked on its abstract page. The C-012 quotation began with a broken word and was extended.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, rho(0) at 5 K | 0.059 µΩcm, about 80 times low | 0.0586; 4.6/0.0586 = 78 | 1/[e(ne mu_e + nh mu_h)] | yes |
| A-05, 75 K | 0.64 against about 37 µΩcm, factor 60 | 0.636 against about 40 (re-read), factor about 65 | same | corrected |
| A-05, Hall curve and MR | 0.090, 0.062 µΩcm, 5% | 0.0898, 0.0617, 5.2% | two-band tensor at 8.5 T | yes |
| B-08, fit | slope 1.8, intercept 1.0 ± 0.4 T; 1.4 ± 0.1 | 1.78 ± 0.15, 1.04 ± 0.40; 1.40 ± 0.12 | least squares on the read points | yes |
| B-08, Bc × mu | 4000 to 1800 | 4000 to 1809 | Bc / (1/mu) | yes |
| B-09 | 5.6 T at 5 K | 5.61 T | 1/(1782 cm2/Vs) | yes |
| D-04 | ratio about 3 | 3.0, 3.1, 3.0 | 0.08/0.027, 0.52/0.17, 1.14/0.38 | yes |
| C-05 | about 30 times | 27 | 1.6% / 0.06% | yes |
| B-05 | 2.94 kT; n = 0.70e21 | 2.937 kT; 0.70e21 | hbar(3π²n)^(2/3)/2e | yes |
| E-02 (new) | crossover form fits 4 to 14 T | x = B/17.1 T, prefactor 0.94, rms 0.006 µΩcm | least squares of A x²/(1+x²) on Fig. 4b | new |
| D-02 | offsets 1 to 2% of rho_xx | about 0.7 to 2% | offset / rho(T) | corrected |
| D-06 | half the peak-to-peak | equals the peak-to-peak | -Δρ sin φ cos φ has peak-to-peak Δρ | corrected |
| A-02 | rho0 about 3.9 µΩcm | 3.88 | 132/34 | yes |

Fig. 3 (B-02, 81%) and Fig. 4c (D-07, 200 K maximum near 153 degrees) were looked at again and agree.

## 3. Quotations

All 45 claim texts were matched against the paper text: 43 exact, B-10 as words only (symbols), F-01 not found because of a hyphenated line break; both were checked by hand and are verbatim. Source quotations of C-001, C-005, C-012 and C-013 were matched on a second, non-layout extraction.

## 4. Consistency

Verdicts, severities and confidences agreed between blocks, synthesis and claims.json before this phase. claims.json was rebuilt from the blocks after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Critical) | Anomaly rides on orbital background; model allows positive LMR; amplitude follows an anomaly crossover form | partly | answered with evidence; Critical kept | — |
| E-02 | [31] is nearly linear between its quadratic and saturated limits, and [49] reads linearity this way | no | verdict lowered from Contradicted to Unsupported; Major kept, since the conclusions (p. 11) use the field evolution as evidence | p. 5-6 (Lc/LB, [31, 49]) and Fig. 4b: the data are compatible with [31]; the attribution still is not shown |
| B-10 | The regime label is a side remark and the mechanism holds in either regime | no | severity lowered Major to Minor | Abstract and Conclusions (p. 11) rest on the Bc relation and do not use the regime |
| A-05 | The fit reproduces rho_xy; details in supporting information | yes, A-05 | none | — |
| D-04 | Different devices or an anisotropic plane | yes, D-04 | none | — |
| B-08 | "Scales" means linear; the offset comes from how Bc is defined | yes: the paper writes proportionality | none | — |
| B-09 | Slope tracks mobility and quantum limit is excluded | yes | none | — |
| C-04 | Positive LMR shows the scattering is sufficient | yes, circular | none | — |
| C-05, E-06 | p. 8 says other nodes and pockets are needed for a quantitative response | yes: the abstract and pp. 4-6 claim agreement without that caveat | none | — |
| E-03, E-05 | The model supports an anomaly reading, as in [49] | yes | none | — |
| F-01 | Either sign is established theory [24-30] | yes, F-01 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 said the cited theory contradicts a linear high-field amplitude; its crossover form fits the data | Block, I-4, reference file rewritten | group_E, synthesis, ref_31, ref_49, citations | E-02, E-04 | yes: Contradicted to Unsupported, High to Medium |
| 2 | Hole density in [45] given as 2e22 cm^-3 | 4e22 to 5.7e22 | group_A, synthesis, ref_45, ref_46, citations | A-05, A-06 | A-06: Contradicted to Partially Supported, High to Medium |
| 3 | B-10 severity too high | Minor | group_B, synthesis | B-10 | severity only |
| 4 | rho at 75 K, offset percentages, peak-to-peak wording | corrected as in section 2 | group_A, group_D, synthesis | A-05, D-02, D-06 | no |
| 5 | [64] remark had no table entry; said "different first author" | C-014 added; wording states author order | synthesis, citations | none | no |
| 6 | E-04 summary said orbital anisotropy accounts for the PHE, against D-04 | reworded | group_E | E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the erroneous statement about [45] or of the claim that [31] contradicts the data. No source is marked removed or nonexistent.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The remark in C-04 that smooth disorder favours intranode scattering is marked in its block as background not checked against a source, and no verdict rests on it.
