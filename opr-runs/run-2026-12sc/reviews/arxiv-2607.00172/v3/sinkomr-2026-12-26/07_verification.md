# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Record lookup (verify_citations.py): 10 of 10 match.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-010 (10 sources). Quotations of C-001, C-002, C-004, C-007 and C-008 were matched against the downloaded full texts; C-003, C-005 and C-006 against the OpenAlex abstracts. C-009 and C-010 had been checked by record only; their arXiv versions (1410.3365v2, 1108.3117v3) were opened here and support the use in P-11. The publisher copy of C-005 was not reached (the saved files are error pages); it rests only on the abstract and on no Major finding.

## 2. Numbers

Fig. 3b, Fig. 4b and Fig. 5b were re-read with a new parser of the PDF's vector paths, and pages 4, 6 and 8 were viewed at 300 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08, I-1: shift measured / reconstructed, 300 to 750 mT | −2.4/−6.3, −5.1/−9.8, −8.5/−16.5, −18.8/−30.2 MHz | −2.41/−6.28, −5.10/−9.84, −8.51/−16.46, −18.82/−30.22 | f = 1/(2π√(L × 44 fF)) minus its zero-field value | yes |
| I-2, C-03: low-temperature Qi against Qother | five points up to 3.5×10^4 above 2.8×10^4 | 3.50, 3.32, 3.15, 2.99, 2.83 ×10^4; dashed curve starts at 2.85×10^4 | points at 2.2 to 3.0 K | yes |
| I-2, C-04: fit misfit | −22 to +27 % (−20 % at 2.2 K, −22 % at 7.8 K) | plotted curve −19 to +21 %, 18 of 29 above 10 %; refits up to 27 to 35 % depending on weighting | curve/data − 1 | no: corrected to the plotted curve |
| I-2, C-01: quasiparticle share, 2.2 to 4 K | about 30 % | 25 % (A matched to the plotted curve) to 32 % (A = 1.8×10^-3) | A[√T e^(−Δ/kT)] difference over 1.99×10^-5 | restated as a quarter to a third |
| I-2, C-01: free activation | near 14 K, fits to 6 % | 13.9 K, maximum 5.2 % | minimax over activation, least squares in 1/Qother and A | yes |
| I-3, D-04 | ratio 1.3; b above 200 mT; exponent about −0.4 | 391/300 = 1.30; a, b = 638, 222 and 584, 203; B(3)/B(6) = 1.32; exponent −0.39 | fit a/w + b to the curves | yes |
| D-05 | sine ratio 1.09 | 1.093 from a and from b | a_A/a_B, b_A/b_B | yes |
| D-02 | 1.259 | 1.259 | Eqs. 4, 5 at 2 and 8 K | yes (random) |
| A-02 | 0.024 | 0.0240 | tanh(h × 2 GHz / 2k × 2 K) | yes (random) |
| B-02 | 113.4 nH; 1.71 pH; 2.9 % | 113.40; 1.714; 2.9 % | 106 + 4250 × 0.00174; ħR/(πΔ0) | yes (random) |
| B-03 | 3.81 | 3.810 | 2 × 2.2 meV / (k × 13.4 K) | yes (random) |
| A-06 | 50.2, 45.1, 48.1, 48.3, 31.1, 51.7 fF; 43.9 fF | same | 1/((2πf0)² L) | yes (random) |

## 3. Quotations

All 40 claim texts were matched by build_claims.py: 38 exactly. A-03 (a hyphenated line break) and B-10 (a sentence split by Fig. 4) were checked by hand and are verbatim and correctly located.

## 4. Consistency

claims.json was built from the registry and the blocks. The synthesis table agrees with it after the two severity changes below (C-03, D-05).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-08 | The claim says "primarily"; L moves in the right direction and more than enough; absolute values differ by under 0.4 % | yes, in B-08 (strongest reading) | none: the shift, not the absolute value, is the test | — |
| B-09 | The sentence allows for misalignment uncertainty (Sec. III) | yes: the uncertainty is never quantified and Sec. VI drops it | none | — |
| B-10 | Runs were separate; Fig. 5b shows alignment differs between runs | yes, in B-10 | none: no estimate links an angle to the size of the mismatch | — |
| B-11 | The separation is demonstrated in temperature and roughly in field | yes | none | — |
| C-01 | "consistent with" is hedged; other channels may contribute | yes, in C-01 | none | — |
| C-03 | Eq. 6 is phenomenological and Qother is not used further | partly | severity lowered to Minor | Sec. IV calls the model phenomenological and allows other channels; neither the abstract nor Sec. VI quotes Qother, and the conclusions use measured Qi (Table I, Fig. 8). The wrong number needs correction; the conclusions affected by the poor fit are carried by C-01 and C-04 |
| C-04 | The curve follows a sixfold fall within about 20 % | yes, after restating the misfit from the plotted curve | none | — |
| C-10 | Sec. IV allows further loss channels; vortex and quasiparticle losses are well known | yes | none | — |
| D-04 | "approximate" and "expected"; the entry term does scale as 1/w | yes, in D-04 | none | — |
| D-05 | ξeff may have been fixed, which would make θ determined | no | answered in D-05; severity lowered to Minor | Sec. V uses the angles as "illustrating the sensitivity" and draws the width conclusion from BQ within runs (Fig. 5b); no abstract or Sec. VI statement uses their value |
| E-02 | α and width trends are the design metrics and they stand | yes, in E-02 | none: the 1/w rule offered in Sec. V must be withdrawn | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fit misfit quoted from a refit as that of the paper's fit, and called the "best model" | Figures of the plotted curve given | group_C.md, 06_synthesis.md | C-04, C-01 | no |
| 2 | Quasiparticle share "about 30 %" depends on the choice of A | "a quarter to a third" | group_C.md, 06_synthesis.md | C-01 | no |
| 3 | C-03 rated Major | Minor (defence pass) | group_C.md, 06_synthesis.md, claims.json | C-03 | severity only |
| 4 | D-05 rated Major; fixed-ξ reply not addressed | Minor; reply answered | group_D.md, group_E.md, 06_synthesis.md, claims.json | D-05, E-02 | severity only |
| 5 | C-009 and C-010 unverified | Opened and confirmed; verification line set to all | citations.json, 01, 05, 06, run.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003, C-005 and C-006 were read as abstracts only.
