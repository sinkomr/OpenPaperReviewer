# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Ahn et al., Electron. Mater. Lett. 21, 420 (2025) | metadata | could not open | — | stays unverified; not used as evidence (F-04 remains Cannot Evaluate) |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). The preprint texts were searched for each recorded quotation and for the statements attached to them; C-001 and C-002 were also checked on rendered pages. C-001's quotation had an ellipsis and was replaced with the full sentence. The C-006 record was confirmed at Crossref and its author list completed. The correction on Ref. 2 (doi:10.1038/s41586-020-2305-x) was confirmed at Crossref as a record; the Ref. 30 notice was not re-checked in this phase. Neither bears on a claim.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-2 | γ = 350 and 740 A⁻¹T⁻¹ | 347, 737 | 3.3/(1900×5e-6×1); 7.0/(1900×5e-6×1) | yes |
| C-04 | 490 with a peak convention | 491 | √2×3.3/(1900×5e-6) | yes |
| F-01, I-3 | γ(Bi2Se3) = 0.005 | 0.0050 | 0.045/(1818×0.55e-3×9) | yes; R is from the 125 K sweep, now stated |
| F-01 | η route gives 0.005; HgTe 400 | 0.005; 400 | 0.001e-4/20e-6; 12e-4/3e-6 | yes |
| F-01 | η ratio about 2.5e4 at 5 µm width | 2.5e4 | (500×5e-6)/(0.005×20e-6) | yes |
| D-04 | denominator (ε_t²+ε_b²)² | same | V = I/G + B I² Σγ_i G_i²/G³, so γ = Σγ_i (G_i/G)² | yes |
| D-04 | side-lobe ratios 0.21 and 0.05 | 0.207, 0.048 | maxima of (x−1)/(x²+1) at x = 1+√2 and of (x−1)/(x²+1)² at x = 1.55 | yes |
| D-04 | observed about 0.24 | 0.21–0.24 | lobes 1.5 and 1.7 over 7.0 (Fig. 3b) | yes |
| D-06 | (|ε_t|⁵−|ε_b|⁵)/(ε_t²+ε_b²)² | same; one minimum, two zeros, no side lobes | γ_i ∝ ±|ε_i|, G_i ∝ ε_i² | yes |
| E-02, I-4 | γ(300 K) about −5 ± 8; 300 K trace flat | −2 to −5; tilt about −0.03 Ω at 1 T | Fig. 5c marker and Fig. 5a purple-pixel centreline at 300 dpi; 0.028/(1340×5e-6) ≈ 4, R0 assumed | "flat" corrected |
| E-01 | ratios about 16 and 11 | 16, 11 | 3.2/0.2; 3.3/0.3 | yes |
| I-1 (D-01) | 48 nW, 1.6 V/m, about 1 mV/K/T | 47.5 nW, 1.6 V/m, 1.6 mV/K/T | I²R; 16 µV/10 µm; E/(B ∇T) with assumed ∇T | yes, order of magnitude |
| B-02 | 16.5 µV expected | 16.5 | 3.3 Ω × 5 µA | yes |

## 3. Quotations

All 29 claim texts were matched mechanically: 28 exact. F-05 was not found only because "room-temperature" breaks across a line; checked by hand in the Abstract. C-04's claim text joined a p.6 sentence to a Table I row with an ellipsis; it is now the table row alone, which is the claim judged. The other quotations from the paper used in the findings ("indicating that the response originates", "maximin", "a finite and clearly response") were found as written.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | R and the signal both fall far from neutrality, as expected when bulk states conduct | yes, C-02 alternatives | none | — |
| C-04 | Figs. 3c and 5c agree; an unstated convention or R0 explains the formula mismatch | partly | answered with evidence; Fig. 2 against Fig. 3b still differ by 2.1× | — |
| D-01 | The wording is "we suggest"; the decaying side lobes favour scattering over warping | yes, D-01 and D-06 (shunting could also cause decay); the conclusion says "indicating" | none | — |
| D-05 | p.5 defines separate E_CNP for the two surfaces, so they are unequal | partly | answered in D-05; validity range of the theory still stands | — |
| D-06 | Only the scattering law gives lobes that decay | yes, D-06 | none | — |
| D-08 | An x–z null this deep would need current very close to ΓM | no | answered in D-08; confidence High → Medium; verdict and severity kept, since orientation is nowhere given | — |
| E-02 | The 300 K trace and point are finite | no (review said flat) | statement corrected; confidence High → Medium; "robust" still needs weakening, so Major | — |
| F-01 | The error understates the authors' advantage | yes, F-01 | none; "two orders" must still change, so Major | — |
| F-03 | The wording is "suggest" | yes, F-03 | none | — |
| F-05 | "Promising platform" is prospective and the 300 K response is nonzero | yes, F-05 | none | — |

Re-rated on the rubric's tests, all ten stay Major. No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 300 K trace called flat and not above noise | weak tilt consistent with Fig. 5c reported; γ(300 K) range restated | group_E, group_F, synthesis | E-02, F-05, E-01 | no (E-02 confidence High → Medium) |
| 2 | Authors' best argument on the x–z null not addressed | added with its limits | group_D, synthesis | D-08 | no (confidence High → Medium) |
| 3 | R of the Bi2Se3 film given as if at 60 K; it is from the 125 K sweep | temperature stated | group_F, ref_12, synthesis, citations | F-01 | no |
| 4 | C-001 quotation elided | full sentence | ref_12, citations | D-08 | no |
| 5 | C-04 claim text spliced | table row only | registry, group_C | C-04 | no |
| 6 | D-05 did not note the separate neutrality energies; D-04 cited Eq. 3 only | both stated | group_D | D-04, D-05 | no |
| 7 | E-01 did not note that at 300 K the zero-gate trace is no smaller; Fig. 1d gate label not noted | added | group_E, synthesis | E-01 | no |
| 8 | "E-04 in Group F" | F-04 | checklist file | F-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Bi2Te3 study), mentioned in F-04 only; no verdict rests on it.
