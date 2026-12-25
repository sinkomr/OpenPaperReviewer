# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Iwakiri et al., arXiv:2306.09907 | full_text | error | misattributed | B-03 and E-02 credited it with even longitudinal parity from dρxx/dn; its model gives R_top(B) = R_bot(-B) and an antisymmetric transverse part. Both sentences reworded and marked as the reviewer's reasoning. The source's other uses stand. |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008 (7 sources). The record lookup first reported year mismatches for C-002, C-004 and C-005 (journal year in the reference, preprint year at arXiv); their identifiers were changed to the journal DOIs, which match. C-006 and C-008 rest on the abstract quotations recorded in Phase 4; no Critical finding depends on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1 | σxx bound 55 µS at 2.25 T, about 110 µS at 1.11 T | 54.8, 111 µS | ν = ph/eB = 2.83 and 5.74; ρxy = h/νe² = 9.1 and 4.5 kΩ; 1/(2ρxy) | yes |
| D-02 | plotted σxx 570 µS and 1.27 mS | 0.57, 1.27 mS | √0.32, √1.61 mS² from Fig. 3e | yes |
| D-02 | plotted quantity matches I/Vx | consistent | Fig. 1e 2.4 µV/200 µm = 12 nV/µm; ÷ 3.2e4 µm/V gives Ex = 0.61 µV/µm; 70 nA / 122 µV = 0.57 mS | yes |
| D-03, I-1 | intercepts -2.0, 4.3, -4.2, 2.9, -1.6, 1.3 (1e4 µm/V); crossings 0.81 to 0.06 mS²; ratios 0.24 to 1.4 | same | straight line through the end points of each series in a 350 dpi crop of Fig. 3e | yes |
| D-05, I-5 | slopes reach zero near 0.80 and 0.95 T | 0.80, 0.95 T | least-squares line through the six points of Fig. 3g and 3h | yes |
| D-04, I-1 | d ln p/dV ≈ 4.3 V⁻¹ | 4.35 to 4.5 V⁻¹ | series capacitance of the stated layers, with or without a native oxide; C/ep | yes |
| D-04, I-1 | 0.9 µV longitudinal, 0.5 µV transverse per unit slope at 2.25 T | 0.9 to 1.3, 0.5 to 0.7 µV | ½ (or 1/√2) × V × slope × 4.35 × 0.36 mV | yes |
| D-04, E-04, I-1 | 0.8 µV at B = 0, 1 µA | 0.3 to 0.45 µV | ½ × 343 µV × 2.5 × 4.35 × 0.17 mV, no series resistance | no, corrected |
| I-1 | observed values 1 to 9 µV | 1.5 to 4 µV longitudinal, 9 and 21 µV transverse, 2.2 µV at B = 0 | Fig. 1e,f and S14a | no, corrected |
| B-05, I-3 | V/I² exceeds Fig. 1c,d by 2 to 16 | 2 to 17 longitudinal; 2 to over 100 transverse | 21 µV/(11 nA)² = 1.8e11 Ω/A against about 1.2e9 at 3.38 T | no, corrected |
| A-02 | α = 0.98 | 0.98 | ln(10.05/4.55)/ln 2.25 | yes |
| E-03 | transverse data peak about 1.7e9 | about 2.0e9 | Fig. 1d peaks 19e8 and -20e8 | no, corrected |
| E-05 | shear gradient 2.59e-5 nm⁻¹; 3 MV/m | 1.0 meV nm; 3.1 MV/m | 38.55 eV nm² × 2.59e-5; 1 meV nm / (e × 0.325 nm²) | yes |
| B-08 (random) | zero-field power about 100 times the estimate's | about 4 times | (1 µA)² × 343 Ω = 0.34 nW against 0.09 nW | no, corrected |
| F-03 (random) | ratio 0.35 gives field ratio 0.06 | 0.061 | 0.35/(200/35) | yes |
| A-03 (random) | τt = 25.5 ps, d = 35.2 nm | 25.4 ps, 35.2 nm | µm*/e; √48.1/(2 × 9.84e7) | yes |

## 3. Quotations

All 30 claim texts were matched mechanically against the paper's text: 25 exact and 1 as words only (E-03, symbols). D-04, E-01 and G-02 were not found because of hyphenation at line ends and agree with the text by eye. D-01 had lost the square in "σxx²"; corrected. It is now not matched only because the extraction splits the exponent.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks and the synthesis table. claims.json was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | σxx means I/Vx and the linearity is empirical | yes, D-02 alternatives | none | — |
| D-03 | the nearly zero terms refer to b only, the lines being linear in σ² | yes: the offset is c, named in the same sentence | none | — |
| D-04 | Fig. S6b shows the same longitudinal signal on both sides, unlike Hall-potential gating; the zero-field and transverse signals exceed a gating estimate | no | answered: D-04 and I-1 now say this and narrow the gating alternative; the verdict rests on D-02 and D-03 as well | — |
| A-02 | the Dingle ratio still indicates remote disorder and theory allows α near 1 | partly | none: the paper offers two independent criteria, its figure contradicts one and the other's fit is not shown | — |
| B-05 | parity and zero crossings do not depend on the absolute scale, and Fig. 1e,f agrees with Fig. 3a,b | partly | none: the discrepancy reaches two orders of magnitude in the central data figure, and the scale enters the model comparison | — |
| B-06 | the dip appears at both field signs | yes, strongest reading | none | — |
| C-03 | in the model the derivative is of a spin-dependent weight that cancels without λσz | yes: a quarter-period shift follows from any derivative | none | — |
| D-05 | the law is linear over the measured range and need not pass through zero | yes: no calculation is given | none | — |
| E-02 | the model is minimal and gives the parities | yes | none | — |
| E-03 | the fit reproduces the oscillatory part and a background was left out | partly | answered: the paper does not say so (I-2) | — |
| E-04 | temperature independence, null transverse signal and S4 controls leave only disorder | partly: the gating estimate was too large | answered: estimate corrected; circuit origins remain untested by the paper | — |
| E-05 | only a local term is claimed | yes: the model uses a device-wide 1 meV nm | none | — |
| F-02 | tensor rotation permits both parities | yes | none | — |
| G-01 | Onsager symmetry fixes linear parity for any orientation (S2.B) | no | answered: I-6 now says so; the comparability of the two devices is still not shown | — |

No severity or verdict was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Parity attributed to C-001 | reworded; C-001 marked corrected | group_B, group_E, ref_46, citations.json, synthesis | B-03, E-02 | no |
| 2 | Zero-field gating estimate 0.8 µV; "observed size" overstated | 0.3 µV; observed values listed; wording narrowed; Fig. S6b reply added | group_D, group_E, synthesis | D-04, E-04 | no |
| 3 | Scale discrepancy understated | 2 to over 100 | group_B, synthesis | B-05 | no |
| 4 | Zero-field heating power "100 times larger" | about 4 times | group_B | B-08 | no |
| 5 | Transverse data peak; "ωτ" for ω_cτ | 2.0e9; ω_cτ | group_E, group_D | E-03, D-02 | no |
| 6 | D-01 claim text dropped the square | "σxx²" | registry, claims.json | D-01 | no |
| 7 | Removed-background and Onsager replies not addressed | added | synthesis | E-03, G-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-001 for longitudinal parity.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
