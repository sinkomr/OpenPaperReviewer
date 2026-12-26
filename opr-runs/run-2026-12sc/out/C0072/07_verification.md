# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Orlando et al. 1979 | abstract | error | other | The review's wording suggested the source supports stronger paramagnetic limiting. It says electron-phonon corrections bear on the limit, which can weaken it. Reworded; C-02 re-judged and unchanged. |

Valid: C-001, C-002, C-004, C-006, C-008, C-009, C-010, C-011, C-012 (9 sources). The record check first failed for C-004 (HTTP 429) and C-006 (timeout), then flagged a missing year in both entries; the years were added and all 10 records match. Sources behind Major findings (C-001, C-004) were searched in their full text; the C-003 abstract was fetched again. For the others the recorded quotation was compared with the statement it supports.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-1: WHH at 10 K, A | 4.1 T | 4.06 T | orbital dirty-limit WHH, Tc 11.9 K, Hc2(0) 18.1 T | yes |
| C-01: WHH at 8 K, A | 8.1 T | 8.06 T | same | yes |
| C-01, I-1: WHH at 10.5 K, B | 4.8 T | 4.78 T | Tc 12.7 K, Hc2(0) 19.7 T | yes |
| C-01, I-1: zero crossings | 10.8, 11.4 K | 10.80, 11.36 K | least squares on the Fig. 3c points; the drawn lines give about 10.85 and 11.55 K | yes |
| added: same, top of error bars | 11.3, 11.9 K | 11.34, 11.85 K | every point raised by 1.2 T | new |
| C-01: line's own intercept | 16.8 T | 16.8 T | 0.693 × 10.8 × 2.24 | yes |
| C-02: α | 1.17-1.19 | 1.17, 1.19 | √2 × 18.1/21.9; √2 × 19.7/23.4 | yes |
| C-02: with paramagnetism | 11.8, 12.7 T | 11.8, 12.7 T | Horb/√(1+α²) | yes |
| added: Pauli field × 1.4 | 14-15 T | 13.9, 15.0 T | α = 0.84, 0.85 | new |
| D-03: Fig. 4b resistance | 14, 13.5 Ω | 14.3, 13.3 Ω | 2.85/0.200; 1.1/0.083 | yes (text now 13.3 to 14.2) |
| C-03: Fig. 3 at H = 0 | 1.1, 0.75 Ω | about 1.1, 0.75 Ω | 600 dpi crop; Fig. 2b reads zero at both temperatures | yes |
| C-03: zero-voltage current at 10 K | 14, 80 mA | 14, 83 mA | A: 0.065 MA/cm² × 22 nm × 1 mm; B: Fig. 4b | new |
| A-04, I-5: TEM bands | 26, 47 nm (as first written) | 26.6, 46 nm | band pixels / scale-bar pixels (42/79 × 50; 43/93 × 100) | B changed from 47 to 46 nm everywhere (within ± 2) |
| D-02: J for B at the TEM thickness | 3.1e5 A/cm² (47 nm) | 3.22e5 | 4.0e5 × 37/46 | updated |

## 3. Quotations

All 33 claim texts were matched mechanically: 10 exact, 21 as words only (symbols and line breaks), 2 not found (B-09, D-04). Both were checked by eye on pp. 3 and 4 and are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; no verdict, severity or confidence differs between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The error bars (assumed resistivity) are large, so the line may still reach Tc | partly | answered with evidence: even the top of every bar gives 11.3 and 11.9 K | — |
| C-02 | Orlando's electron-phonon correction raises the Pauli field; the paper states it neglects paramagnetic and spin-orbit effects | partly | answered with evidence; still Major, because the paper goes on to quote 18-20 T as Hc2(0) | — |
| C-03 | Fig. 3 came from another cryostat or current | yes; Fig. 4 also agrees with Fig. 2b | answered with evidence | — |
| C-04 | The field slope matches that implied by Ref. 18 | no | added; still Major, since the zero-temperature comparison rests on C-01 | — |
| D-01 | V is above its own Tc at 7 K; p. 3 says the model omits proximity | yes, partly | none: the p. 3 caveat concerns the Tc and Hc2 model, and p. 4 still claims a lower bound on Jsw | — |
| D-02 | Thicknesses are upper bounds, so J is a lower bound | yes, via A-04 and D-01 | none | — |
| D-03 | Different probe spacing on B | partly | added: spacing alone would not change Jsw; still Major pending an explanation | — |
| A-04 | Dashed lines are guides; a Si-rich mixture from 18 nm Si is about 39 nm thick | partly | the review's support from the 47 nm stoichiometric value was overstated and is corrected; still Major for the B cross-section | — |
| E-04 | The claim says "can be retained", and Tc and slopes are similar | yes for Tc | none: Hc2(0) and Jsw remain to be shown | — |

No severity or verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-003 described one-sidedly | reworded, with an illustrative enhanced-Pauli estimate | group_C, ref_8, synthesis, citations | C-02 | no |
| 2 | 47 nm pure-V3Si value presented as confirming the TEM band | qualified; Si-supply limit stated; B band given as 46 nm | group_A, synthesis | A-04 | no |
| 3 | Error-bar reply to the fit not addressed | upper-bound crossings added | group_C, synthesis | C-01 | no |
| 4 | Fig. 4 evidence on the temperature mismatch unused | added | group_C, synthesis | C-03 | no |
| 5 | Matching field slopes not mentioned | added | group_C, synthesis | C-04 | no |
| 6 | Probe-spacing reply not addressed | added, with the constancy of B's slope | group_D, synthesis | D-03 | no |
| 7 | Ref. 18 also gives about 13 K | added | group_B, synthesis | B-06 | no |
| 8 | C-004 equation numbers wrong in note; years missing; WHH curve uncited | fixed | citations, group_C | C-01, C-02 | no |
| 9 | Panel labels clipped in both review figures | figures re-cropped from the paper | figures | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read as abstracts only, and the figure images of Ref. 18 were not reached.
