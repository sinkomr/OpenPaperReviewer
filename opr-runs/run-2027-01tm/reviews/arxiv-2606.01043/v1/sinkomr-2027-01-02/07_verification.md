# Verification log

Done in a fresh context: yes
Web access: yes (record lookup run in this phase; source texts read from the copies opened in Phase 4)

## 1. Sources

No source had an error. C-006 (Vergniory et al., reference [32]) could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Vergniory et al., PRB 92, 045134 | metadata | could not open | — | stays unverified; only H-02 (Cannot Evaluate) uses it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). All six records match on lookup (for C-001 the published title carries markup and was compared by eye). The five recorded quotations were matched mechanically against the opened texts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04 fan fit | slope 26.5 ± 0.4 T, intercept 0.34 ± 0.06 | 26.48 ± 0.36; 0.34 to 0.36 | least squares on the eight marker centres in the Fig. 5 vector paths | yes |
| E-04 fixed slope | 0.77 ± 0.13 | 0.75 to 0.77 ± 0.13 | mean of N − 23.93/H | yes |
| E-01 maxima and spectrum | maxima 0.104 to 0.347 T^-1; 24–25 T only for a short window | same | re-extracted Fig. 5c path and transform | yes |
| E-01 spacing (block) | 0.034–0.04 growing to 0.06–0.07 | 0.012–0.03 growing to 0.06–0.075 | differences of the maxima | no, corrected |
| E-01 mobility | μB ≈ 7×10^-4 at 12 T | 7.5×10^-4 | μ = 1/(neρ) = 6.2×10^-5 m²/V·s | yes |
| E-03 | k_F 0.027 Å^-1; 7×10^17 cm^-3 | 2.70×10^8 m^-1; 6.6×10^17 | k³/3π² | yes |
| B-01 | 0.87 and 1.73 Ω at 240 K; crossovers near 20 and 155 K | same | evaluation of Eq. 2 terms | yes |
| B-05 | 1.5×10^21 cm^-3 | 1.52×10^21 | B/(eρxy) | yes |
| F-02 | about 270 times | 230 to 270, depending on the plotted zero offset of Fig. 5a | σ × MR(1 T) against 4.9 (mΩ·m)^-1 | partly, reworded to "over 200 as labelled" |
| G-03, G-04 | 0, 0.09, 0.30, 0.65, 0.78 %; 10 K 0.35 % | same | re-extracted Fig. 7c paths | yes |
| G-06 | half-range 5.2, offset −44 | 5.2, −44.4 | (−39.2 to −49.6)/2 | yes |
| G-07 | 1.54 to 2.96×10^21 | same | 9 T/(eρxy) | yes |
| B-06 | about fifty times lower | 1.5×10^21 / 3×10^19 = 50 | ratio | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's text: 38 exact, and B-05 as words only (the superscript in 10^21), checked by hand. The "Claim (verbatim)" lines in the blocks agree with the registry and the paper.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the corrections; the synthesis table was updated for B-07, D-01, E-04, F-03 and G-05. Final counts: 12 Supported, 12 Partially Supported, 12 Unsupported, 2 Contradicted, 1 Cannot Evaluate; 5 Critical, 11 Major, 11 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | The claim rests also on the inversion and Z2, which imply surface states; the Dirac point is above E_F, so it cannot be seen | yes: the theory is judged in C-01; no measured feature is identified, which is what the claim adds | none | — |
| E-01 (Critical) | Above about 4 T the spectrum does peak at 24 T | yes; mobility and uneven maxima remain, confidence Medium | spacing figures corrected | — |
| E-04 (Critical) | 0.34 is nearer 1/2 than 0; "close" is loose | partly | verdict lowered from Contradicted to Unsupported; severity unchanged | Fig. 5e and Sec. V: the non-zero intercept does not exclude a non-trivial phase, so the data fail to determine it rather than refute it |
| E-05 (Critical) | Consistency with Dirac states is a weak statement | yes: neither phase nor surface origin is established | wording follows E-04 | — |
| G-02 (Critical) | A layered crystal has an anisotropic Fermi surface and Fig. 5 shows anisotropy | added: expectation is not a demonstration, Fig. 5b is described as longitudinal, and nothing separates surface from bulk | answered with evidence | — |
| B-01 (Major) | A T² term at high temperature may itself be phonons | yes; the paper assigns it to electron–electron scattering | none | — |
| D-01 (Major) | Broad features and sixfold symmetry agree | yes, that is the narrower form | confidence High to Medium | — |
| F-02 (Major) | The Fig. 6 unit label may be a slip; the HLN fit is only for characterization | partly | answered with evidence (no milli/micro choice reconciles it) | — |
| F-04 (Major) | "suggests" is hedged and bulk conduction is certain | yes; the inference returns in Sec. VIII and no feature is named | none | — |
| G-01 (Major) | The two field sweeps differ sixfold | yes, narrower form | geometry caveat added | — |
| G-03 (Major) | θ in the fit may be defined differently | yes: any sin² of a shifted θ has period 180°, the data 360° | none | — |
| G-05 (Major) | The 60° centre is rounder than at 0° and 45° | partly | verdict lowered from Contradicted to Unsupported, confidence Medium; severity unchanged | Fig. 7b: the data neither show nor refute the stated trend |
| G-06 (Major) | A modulation of the Hall size is present | yes | opposite sign near 0° added | — |
| G-07 (Major) | The H∥ab Hall setup may differ from the drawing | yes: the drawn geometry gives a null at 90° | Fig. 7f non-monotonicity added | — |
| G-08 (Major) | The electronic structure is anisotropic anyway | yes | none | — |
| H-01 (Major) | Z2 stands | yes, narrower form | none | — |
| F-03 (was Major) | Hedged side statement that no conclusion uses | no | severity lowered to Minor | Sec. VI: "The HLN analysis is used here to characterize the WAL behavior and to estimate the phase-coherence length"; Sec. VIII does not use the 3D statement, so every conclusion stands without it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contradicted went beyond a 0.34 ± 0.06 intercept | Unsupported | group_E, synthesis, claims.json | E-04, E-05 wording | yes, E-04 |
| 2 | "No opposite trend" ignored the net rise of the H∥ab values | Partially Supported | group_B, synthesis, claims.json | B-07 | yes |
| 3 | Judgement by eye recorded as Contradicted; no 90° data | Unsupported, Medium | group_G, synthesis, claims.json | G-05 | yes |
| 4 | Severity of a side statement | Minor; moved to section 4 | group_F, synthesis, claims.json | F-03 | severity |
| 5 | Wrong spacing figures for the maxima | replaced | group_E | E-01 | no |
| 6 | "270 times" depends on the offset and unit labels | "over 200 as labelled", robustness stated | group_F, 05_methods, synthesis | F-02 | no |
| 7 | Points not raised: Fig. 5b geometry, Fig. 7d sign, Fig. 7f shape | added | group_G, synthesis | G-01, G-02, G-06, G-07 | no |
| 8 | Confidence on a judgement of "agree well" | Medium | group_D, synthesis, claims.json | D-01 | no |

Final sweep: no source is marked as an error. The Phase 4 note on [45] still names G-03 as Contradicted, which is unchanged.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 ([32]), on which only the paper's report of an earlier trivial prediction (H-02, and its mention under H-01) rests.
