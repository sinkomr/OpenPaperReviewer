# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | de Voogd et al. 2017 | metadata | could not open (not retried; searches logged in Phase 4) | — | stays unverified |
| C-007 | Kemiktarak et al. 2007 | metadata | could not open (not retried; searches logged in Phase 4) | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-009 (7 sources). Quotations were matched mechanically against the copies in hand, C-001 against the OSTI record page, and C-005 by eye (two-column layout). The record lookup matched 8 of 9 entries. The one mismatch is the year of C-004 (2021 online, 2022 print volume); a note was added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, Fig. 2b residual | 0.26-0.29 dB rms, max about 1-1.3 dB | 0.26-0.29 dB, max 0.96-1.31 dB | vector paths, data minus model, 0.25-0.6 GHz; 180 nH without 490-525 MHz | yes |
| I-1, near resonance (added) | — | 0.77, 0.70, 0.66 dB rms; elsewhere 0.19, 0.16, 0.28 | within 20 MHz of each model minimum; 510 MHz region excluded from "elsewhere" | new |
| C-01, Fig. 3a spans | 2.75/2.61 and 2.58/2.07 dB | same | 400 dpi rendering: -5.72+2.97, -5.43+2.82, -4.69+2.11, -4.45+2.38 | yes |
| I-2, Fig. 2d radius | 96-102 nm; 160-190 nm; 95-350 nm | 96, 102 nm; 186, 163 nm; 95-353 nm | refit of vector markers; eps0 A/L^2 = 0.154 aF/nm; k = 2 pi eps0 r | yes |
| I-3, Fig. 4d correlation | r = 0.02; -0.5 at 0.75-1 nm | r = 0.035; -0.52 at 0.75 nm | own extraction, axis 0-12 nm from grid lines; numpy correlation | yes, within the axis mapping; wording now "about 0.0" |
| I-3, slope | 0.009-0.015 dB per 20 pm | 0.008 (regression), 0.016 (ratio of standard deviations) | same traces | yes; range now 0.009-0.016 |
| I-3, expected slope | about 0.1 dB per 20 pm | 0.085-0.13 dB | 0.23 dB x (1 - e^-0.46), 0.23 dB x (e^0.46 - 1) | yes |
| I-3, scatter (added) | — | 0.003 dB; residual 0.009 dB = 12 pm | std of second differences / sqrt(6); 0.009 / 0.015 x 20 pm | new |
| I-4, E-05 RF amplitude | 0.22 V per 1 uW; 22 mV at 20 dB loss | 0.22-0.24 V | V+ = sqrt(2 x 1 uW x 50) = 10 mV; I = 2 V+/58.5 ohm = 0.34 mA; 1/(wC) = 713 ohm; V = 0.24 V; circuit solution 0.22-0.23 V | yes |
| E-05, lowest power (added) | — | about 0.4 mV | 0.23 V x 10^(-55/20) | new |
| I-4, E-06 signal | 0.33 aF, 1.1 GOhm, 3 pH, 9 mOhm, 7e-15 S/ohm, 1e-7 S | same | hbar/(2 RJ Delta); 1/(wC); hbar/(2 pi^2 sigma Delta xi); (wC)^2 with C = 30 aF; 1.1 uS x 0.015/0.23 = 7e-8 S | yes |
| A-06 | a few fF | 2.4 fF | 2 x 530 fF x 1.0/433 | yes |
| D-06 | about 1400 and 410 | 1431, 413 | 0.229/1.6e-4, 0.066/1.6e-4 | yes |
| C-03 | 2.1e-4 rad | 2.09e-4 | 3.6 aF x 5.8e-5 rad/aF | yes |

## 3. Quotations

All 36 claim texts were compared with the non-layout text: 34 exact, 1 as words only (E-02), 1 not found (E-01). E-01 and E-02 were read by hand against Sec. VI; both are verbatim apart from extraction of symbols and line breaks.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks with `build_claims.py --write`. No claim differed between block, synthesis table and `claims.json` after the change to D-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Major) | The magnitude mismatch is the standing-wave ripple and uncalibrated VNA stated in Sec. II | no | answered with evidence: the residual is 0.66-0.77 dB near resonance against 0.16-0.28 dB elsewhere | — |
| B-02 (Major) | A and L are the real geometry, so only r is free | no | answered: the paper does not say how A and L were obtained; free-slope fit is as good | — |
| C-01 (Major) | Reference is uncalibrated; the step test (Fig. 4f) agrees to 10 % | no | answered: a constant level error cannot change a span; Fig. 4f covers one chip | — |
| D-02 (Major) | Fig. 4d oscillations are far above the point scatter | no | answered: a pattern is seen, but the residual against height (about 12 pm) does not fix a 20 pm figure | — |
| D-03 (Major) | Sequential scans drift; Figs 4a and 4c show the same stripes | partly | severity lowered to Minor | Figs 4a, 4c and the Fig. 4c caption ("taken before the map"): orientation and period agree, so D-01 stands once drift is stated |
| E-05 (Major, Contradicted) | "Configuration" means zero bias; power can be lowered (Fig. 3b) | no | answered: at -55 dBm the error bars exceed the junction signal; the claim names Fig. 4a, taken at the highest power | — |
| E-06 (Major) | The paper says the sample terms are small at these setpoints | no | answered: the sentence still concludes they would be resolved; lower RJ does not close the gap | — |
| F-01 (Major) | It is a proposal, and Zs is stated as not extracted | partly | answered: the stated caveat does not cover the sensitivity gap | — |

The headline findings A-02, B-02, C-01, D-02 and F-01 are Partially Supported, so the rubric's headline rule sets them at Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rated Major | Minor; moved out of issue I-3's heading into the minor points | group_D.md, 06_synthesis.md, claims.json | D-03 | no |
| 2 | Magnitude mismatch not separated from the stated ripple | near-resonance residual added | group_A.md, 06_synthesis.md, claims.json | A-02 | no |
| 3 | Uncalibrated-reference reply not answered | span argument added | group_C.md, 06_synthesis.md | C-01 | no |
| 4 | Correlation and slope figures tied to one axis mapping; one explanation offered for the slope gap | "about 0.0", 0.009-0.016 dB, second explanation (disconnected bias line) added | group_D.md, 06_synthesis.md | D-02, D-03 | no |
| 5 | Lower-power option not discussed | Fig. 3b at -55 dBm added | group_E.md, 06_synthesis.md | E-05 | no |
| 6 | Defence checks not recorded in blocks | added | group_B.md, group_E.md, group_F.md, 06_synthesis.md | B-02, E-06, F-01 | no |
| 7 | C-004 year differs from the record | note added | citations.json | A-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (de Voogd et al.), the capacitance formula in B-02, taken as the paper writes it; C-007 (Kemiktarak et al.), part of the stray-capacitance comparison in A-05. No Contradicted verdict or Critical severity rests on either.
