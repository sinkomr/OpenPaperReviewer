# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). The record lookup gave 8 matches and 1 mismatch before correction (C-009, year) and 9 matches after it. C-001 to C-004 (the sources behind E-01) were re-opened in the copies read by the review (arXiv versions). C-005 was checked against arXiv:2310.03929v1 only; the PubMed Central copy was not re-opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1: Fig. 4d left | .02 .02 .02 .10 .18 .24 | same | marker centres in `pdftocairo -svg` of p. 5; 65.99 pt per unit | yes |
| C-04, I-1: Fig. 4d right | .98 .96 .94 .80 .78 .56 | same | as above | yes |
| C-04, I-1: Fig. 4d both | .00 .04 .08 .14 .14 .36 | same | as above | yes |
| C-04: sums, d | 1.00 1.02 1.04 1.04 1.10 1.16 | same | row sums | yes |
| C-04: sums, c | 1.00 to 1.02 | same | left 1, .98, 1, 1, 1, .96; right 0, 0, 0, 0, 0, .04; both .02, .04, .02, .02, .02, 0 | yes |
| C-04: N = 50 | error bars sqrt(p(1-p)/50) | same | p = .36: half-length .068; p = .56: .070 | yes |
| D-01: dashed curves at 2 s/V | .169, .612, .219 | same | path end points | yes |
| D-01: a, b, b - a | .093, .246, .153 V/s | .0928, .2455, .1527 | a = -ln(1 - .169)/2; b = -ln(.612)/2 | yes |
| D-01: model algebra | tau = (Vr - Vl)/(b - a) | same | right only = exp(-(Vsym - Vl)/(v tau)); left only = 1 - exp(-(Vsym - Vr)/(v tau)); both is the rest | yes |
| D-01: tau, separation | 4.6 s, 3.3 s, 0.83 V | 4.58, 3.27, 0.825 | 0.70/.1527; 0.50/.1527; 5.4 × .1527 | yes |
| D-01: branch positions | -4.83, -5.33 V | medians about -4.85, -5.34 V; separation 0.48-0.55 V | row-wise darkest window in the 12 rasters | yes |
| D-01: predicted values | .04, .74, .22 | .036, .744, .220 | Vsym -4.6, tau 5.4, text positions, 1/v = 2 | yes |
| D-01: model-free estimate | 2 to 5 s | 1.0 to 4.5 s | dt/(-ln(1 - p)), p = both/(both + right) or both/right | corrected |
| D-02: fraction switching at 0.5 V/s | 25 to 45 percent | 24 to 60 percent; raster check 48 percent | left .24, left + both .60; (5 + 19)/50 | corrected |
| C-05: Vsym | -4.2 V, -4.5 V | -4.20, -4.52 | Vr + .0928 × tau | yes |
| Methods Topic 2: raster counts | 5, 22, 19, 4; ranges 5-7, 21-22, 19-20, 1-5 | same | review's script rerun | yes |
| A-02 | 1.2 ms, 18 µs | 1.17 ms, 18.3 µs | 4.8 s/4096; /64 | yes |
| A-03 | 0.09 | 0.088 | sqrt(.45 × .55/32) | yes |
| D-03 | (1.0 to 1.7) × 10^5 | same | 3 and 5 s over 30 µs | yes |

## 3. Quotations

All 27 claim texts were matched against the paper's text by `build_claims.py`: 25 exact, 2 as words only (B-04, B-07), 0 not found. B-04 and B-07 were compared by hand and differ only by subscripts and a line-break hyphen. The quotations in the citations table for C-001 to C-004 were found in the sources; the C-008 quotation was extended to include the rate.

## 4. Consistency

`claims.json` was built from the registry and the scrutiny blocks. No verdict, severity or confidence differs between the blocks, the synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Contradicted, Major) | The categories follow an asymmetric rule (the starting branch counted on any appearance, the other only alone), under which no total exceeds one; the raw maps show the trend anyway | no: the review said no single convention fits both panels, which was too strong | wording narrowed; verdict and severity kept. The caption states no such rule, it is not the three exclusive outcomes of Eq. (1), and the right points would then be compared with the right-only curve | — |
| D-01 (Partially Supported, Major) | The paper calls the model approximate, gives "several seconds", excludes model uncertainty from ±0.3 s, and may have fitted with other voltages | partly, in I-1 | answered in I-1; verdict and severity kept. The stated caveats cover the constant-rate approximation, not the inconsistent categories or unstated voltages; the quoted value needs inputs it lacks, while "order of seconds" stands | — |

E-01 (Contradicted, Minor) was also tested. The reply is that the sentence means relaxation after a drive, not equilibrium switching. For a two-state fluctuator the relaxation time is set by the same rates, and C-001 and C-002 report switching on scales longer than seconds measured with superconducting qubits. Verdict kept.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No single convention fits both panels" was too strong | narrowed to conventions that treat left and right alike; the asymmetric rule is stated and discussed | group_C, 06 | C-04 | no |
| 2 | Model-free time range and switching fraction not reproduced | 1 to 5 s; a quarter to over half | group_D, 06 | D-01, D-02 | no |
| 3 | "plotted 0.17, 0.61, 0.22" were the dashed curves | reworded | group_D | D-01 | no |
| 4 | Raster check described as reproducing the rising fraction only partly | stated as not monotonic, not reproducing the plotted values, and carrying no verdict | 05 | C-04 | no |
| 5 | [16] marked "Could not access" although v1 is the only version and is what the paper cites | "Does not support" after reading Appendix E; "could not settle" removed | ref_16, group_E, 06, citations | E-02 | no |
| 6 | C-009 record year and C-008 title did not match | reference texts corrected to the records; status confirmed | citations, 06 | — | no |
| 7 | The paper's statement that weaker defects also show hysteresis was not mentioned | added | group_B | B-06 | no |
| 8 | Appendix C listed [30] among sources checked as records only | range fixed | 06 | — | no |
| 9 | P-9 named C-003 as a step-response benchmark | removed | 01 | — | no |
| 10 | The figure crop cut off most of panel d | re-cropped from the PDF | figures/fig4cd.png | C-04 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of the sources read as preprints were not opened. Not re-checked in this phase: the coincidence times of jumps read from Fig. 2 (B-07) and the Fig. 2d shift (B-01).
