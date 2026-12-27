# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has a result of error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). All six records match by DOI (verify_citations.py). The quotations of C-001, C-002 and C-004 match the saved full text mechanically; C-003 was checked by hand (a line-break hyphen defeats the match). The cos 2phi dependence in C-001, on which E-05 and E-09 rest, was re-read in its Eqs. (10)-(11). For C-005 and C-006, which carry no Critical or Major finding and no Contradicted verdict, the recorded abstract quotations were accepted without reopening. No outside source cited in phases 1 to 6 lacks a table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods Topic 3 | km = 48.8, kp = gamma/2 = 26.6 MHz | same | km - kp = 2 x 11.1; km + kp = 2 x 37.7; gamma/2 from 24.4 and 2.2; the order kp > km gives no positive solution | yes |
| Methods Topic 3 | -22.7 dB at resonance; one minimum | same | 204.5/(48.8 x 53.2 + 204.5) = 0.073 | yes |
| Topic 3, I-2, B-03 | data "miss the resonance trace" | only without an amplitude factor | factor 0.45, kp - gamma/2 = -1.6: bare -37 dB (data -38), resonance -34 dB (data -34), widths 6.5 MHz (data about 7 to 8) | no: restated |
| Topic 3 (new) | zero positions | 4.1604, 4.1564 GHz at -62, +62 MHz | numerical roots of Eq. (2), kp - gamma/2 = -1.6 | matches Fig. 2d, 3a |
| Topic 3, E-06 | no double minimum | one minimum only | detuning -500 to 500 MHz, g = 14.3, four values of kp - gamma/2 | yes |
| Topic 5, D-02, I-3 | Kittel slope bound 2.8 MHz/Oe | holds for a saturated uniform film | (a+b)/(2 sqrt(ab)) >= 1 | yes |
| D-02, Topic 5, I-3 | drawn slope "at least five times" lower | 4.7 to 6.2 | 2.8/0.6; 2.8/0.45 | no: corrected |
| Topic 5 | pulling of 2 MHz compatible with "small detuning" | 30 to 80 MHz | g^2 D/(D^2 + km^2) >= 1.9 | clarified |
| E-05 | cos 2theta law gives g "at or above 11.1 MHz" at 15 and 20 deg | 12.4 and 10.95 | 14.3 cos 30, 14.3 cos 40 | no: corrected |
| E-08 | splittings 18.0, 19.0, 16.7 MHz; implied g0 = 12.5 | same | 2 sqrt(g^2 - g0^2); plotted 13.7, 15.0, 12.3 | yes |
| C-08 | unwrapped step about -3.4 rad | same | (5.6 - 2 pi) - 2.6 = -3.3; (5.4 - 2 pi) - 2.6 = -3.5 | yes, but its size exceeds pi |
| C-02 | 400 Oe minimum about -61 dB | about -63 dB | 0.0007 on a 1200 dpi crop of Fig. 2d | no: corrected |

## 3. Quotations

build_claims.py matched 31 of 33 claim texts exactly. E-02 and E-09 did not match because of a line-break hyphen and a line break around the symbol g; both were checked by hand against Sec. 3.2 and the Abstract. F-02's registry location named the Conclusion, which words the statement differently; corrected to the Abstract.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. The synthesis table was updated for C-08, E-02, E-05, E-08 and F-02, and compared by the validator. Group C and E summary counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-10 (Critical) | Eigenvalues are normally reconstructed from fits; the fits are in S7, and g in Fig. 4d crosses the threshold | partly | kept Unsupported, Critical; added that the verdict is on the material supplied | — |
| B-03 (Major) | The model reproduces the zero positions, and S7 holds the fits; an amplitude factor is routine | no: the review said Eq. (2) missed the trace | answered with evidence: agreement now stated, mismatch narrowed; kept Major (no overlay) | — |
| C-04 (Major) | The deep-dip ridge is interrupted at 330 Oe (Fig. 2c) and Fig. 4a shows two minima | yes | none | — |
| D-02 (Major) | Both zeros are measured in complex data, and drawn magnon line, model and positions are self-consistent | partly | answered with evidence; kept Major (no magnon data against the Kittel bound) | — |
| E-02 (Major) | "g larger than the difference" means larger than the threshold the paper defines, half the difference, which Fig. 4d satisfies | no | verdict lowered from Contradicted to Unsupported; kept Major, since the double minimum still does not show it | Sec. 2.1 (threshold definition) and Fig. 4d: the fitted g does exceed the threshold, so only the factor-of-2 wording is wrong |
| E-05 (was Major) | It is offered as an attribution; the EP reading uses the fitted g, not the cause of the anisotropy | no | severity lowered to Minor | Sec. 3.2, Fig. 4d: the threshold comparison and eigenvalues use fitted g at each angle, so they stand or fall with the fits (E-07), not with this sentence |
| E-06 (Major) | Figs. 2c and 4c agree; per-angle fits may vary the damping | partly | answered with evidence; kept Major | — |
| E-07 (Major) | The fits are in the supplement | yes (Cannot Evaluate) | none | — |
| E-09 (Major) | The angle dependence is plainly measured (Fig. 4b) | yes | none | — |
| F-01 (Major) | Two knobs need not be orthogonal to give two-dimensional control | yes; the EP half depends on E-10 | none | — |
| F-02 (was Major) | The Conclusion says only "suggests potential" | noted but not weighed | severity lowered to Minor | Conclusion, last sentence, and Introduction, last sentence ("offering a route toward"): the paper states the application as potential and no result depends on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Model mismatch overstated; agreement of the inferred parameters with the zero positions omitted | Amplitude-factor alternative quantified; agreement stated; remaining mismatches limited to the double minimum and the 0/5 degree depths, with their caveats | 05, group_B, group_E, 06 | B-03, E-06, E-10 | no |
| 2 | C-08 judged Contradicted although the unwrapped step (-3.4 rad) is larger in size than pi, as claimed | Supported | group_C, 06 | C-08 | yes: Contradicted to Supported (severity Minor to none) |
| 3 | E-08 judged Contradicted although the claimed sign pattern is what Figs. 4e-f show | Partially Supported | group_E, 06 | E-08 | yes: Contradicted to Partially Supported |
| 4 | E-02 Contradicted rested on a wording slip | Unsupported | group_E, 06 | E-02 | yes: Contradicted to Unsupported |
| 5 | E-05 severity | Minor; 20 degree value corrected | group_E, 06 | E-05 | severity Major to Minor |
| 6 | F-02 severity; registry location | Minor; Abstract | group_F, 02, 06 | F-02 | severity Major to Minor |
| 7 | "At least five times" | "About 4.7 to 6 times"; pulling detuning quantified | 05, group_D, 06 | D-02 | no |
| 8 | 400 Oe depth -61 dB | -63 dB | group_C, 06 | C-02 | no |
| 9 | Q = 81 not compared with the inferred kp | Noted as consistent with an unloaded Q of 78 | group_B | B-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not verified because not available: the supplement S1-S7, on which the E-07 verdict and the possibility of revising E-10, B-03 and E-06 depend.
