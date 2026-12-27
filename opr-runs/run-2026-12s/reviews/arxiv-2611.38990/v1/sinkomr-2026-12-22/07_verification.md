# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by script; source texts read from the copies downloaded during this run)

## 1. Sources

No source was found in error. C-008 was not opened beyond its record; it stays unverified and only the reference list rests on it.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Souza et al., ErCoSn | metadata | could not open | - | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). verify_citations.py: 9 records match. The recorded quotations of the 8 were matched against the source texts. C-007's quotation did not show the statement it supports (the two resistivity powers); it was replaced by one that does.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05 high-field Hall slope | 5.7e-10 ohm m/T | 5.8e-10 (data), 6.0e-10 (model curve) | pixel fit of Fig. 6b at 600 dpi, 3.5-5.9 T, both polarities | yes within +/-0.2; wording updated |
| E-06 terms at 6 T | +0.113, -0.108 micro-ohm cm | same | 6e-4 x 4.76e-6 x 39.7; -120 x (4.76e-6)^2 x 39.7 (ohm cm) | yes |
| E-06 maximum anomalous term | +0.030 | 0.030 | alpha^2/(4 abs(beta)) x 39.7 | yes |
| E-06 curve with R0 = 6.0e-10, 2.2 T | not stated | -0.183 (plotted -0.181) | -0.132 + (6e-4 x 8.35e-6 - 120 x (8.35e-6)^2) x 15.2 x 1e6 | new; changes the finding |
| E-06 missed branch | about 0.07 | 0.05-0.07 | model minus down-sweep branch at 2.2 and 2.5 T | yes |
| E-08 | about 240 /(ohm cm); 2300 from stated R0 | 238; 2340 | 5.4e-9 / (4.76e-6)^2; 0.053e-6 / (4.76e-6)^2 | yes |
| C-09 power-law tau0, Tg 2.0-4.0 K | 1e3 to 6e-5 s; rms 0.014-0.029 | 1.1e3 to 5.6e-5 s; rms 0.015-0.029 | linear fit of ln tau, five points | rms corrected |
| C-09 Arrhenius | 149 K, 4e-13 s, rms 0.016 | 149 K, 4.3e-13 s, rms 0.017 | ln tau against 1/Tf | rms corrected |
| C-12 rate at 10 K | order 1e6 /s | 8e5 /s | 1/(4.3e-13 x exp(14.9)) | yes |
| D-04 entropy above TN | about 14 J/mol-K | 14.3 | 21.0 - 6.7 from Fig. 5b | yes |
| D-02, A-04 | 199.5; 0.86 | 199.5; 0.855 | 3 x 8 x 8.314; 6.5/7.6 | yes |

## 3. Quotations

All 55 claim texts were matched against the paper's text: 53 exact. A-02 (spacing in "(TN )") and E-08 (in the supplement, not the main text) were checked by hand and are verbatim. The other quoted phrase used against a claim ("three states involved", D-04) is in the paper.

## 4. Consistency

claims.json, rebuilt from the registry and blocks, showed no difference from the delivered file before corrections. After corrections the synthesis table was updated for C-09, C-10 and E-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 Major | No peak at 1.5 T shifts (Fig. 4a, S4a); amplitude changes are not what was meant | yes | none | - |
| C-07 Major | "Slow dynamics" means a resolvable dispersion; history effects are first-order hysteresis | yes: hysteresis, ZFC-FCW split and loss at 3 K are non-equilibrium behaviour | none | - |
| C-09 Major | tau0 is secondary; the shift itself shows slow relaxation | partly | severity lowered to Minor | Fig. 4c and Sec. 3.3 p.6 show the shift; Conclusion p.10 states slow dynamics from it without tau0, so that conclusion stands once tau0 is withdrawn |
| C-10 Major | The conclusion drawn (slow relaxation at the second step) is right whatever tau0 is | yes, in the block | severity lowered to Minor | Conclusion p.10, "The frequency-dependent ac susceptibility shows slow spin dynamics at the second metamagnetic transition"; rests on Fig. 4c |
| C-12 Major | Only one step disperses, on two crystals | yes: compared at different temperatures | none | - |
| E-05 Major | A misstated number; the plotted curve is right | no | severity lowered to Minor (verdict stays Contradicted) | Fig. 6b(ii): the curve has slope about 6.0e-10 and reproduces the data with the printed alpha, beta; the electron-like sign and the AHE reading survive the correction; only S6 (E-08) changes |
| E-06 Major | The curve reproduces the peaks in both polarities; with R0 corrected it follows the printed parameters | partly; the review had said the curve cannot be reproduced | finding rewritten; severity kept (one sweep branch is missed by about as much as the spike, and the paper states no such caveat) | - |
| E-07 Major | The claim is hedged ("may") and related work supports it [C-004, C-005] | yes; the reproduction with constant coefficients strengthens the point | none | - |
| E-12 Major | It states a field coincidence | yes: a dc feature does not confirm different dynamics | none | - |
| G-02 Major | The steps differ in transport (MR sign, spike) | yes; a judgement, since "character" is read as dynamical, as in the Conclusion (Medium confidence) | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | I-3 said the decomposition cannot be reproduced from the printed numbers | It can with R0 about 6.0e-10; rewritten as I-2 around the misprinted or inconsistent R0, the missed branch and the missing fit procedure | group_E, 06, 05 | E-05, E-06, E-07, E-08 | no |
| 2 | E-05 rated Major | Minor | group_E, 06, claims.json | E-05 | no |
| 3 | C-09, C-10 rated Major | Minor; former I-2 moved to Section 4 | group_C, 06, claims.json | C-09, C-10 | no |
| 4 | rms residuals of the refits slightly off | 0.015-0.029 and 0.017 | group_C, 06 | C-09 | no |
| 5 | Literature range for anomalous Hall conductivity given as 1e4-1e5 | about 5e4 to 1.5e5 | group_E, 06 | E-08 | no |
| 6 | C-007 quotation did not show the cited statement | replaced | citations.json | E-06 | no |

Severity counts now: 7 Major, 19 Minor, 1 Cosmetic, 28 none. Verdict counts unchanged.

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (record only; reference list). Journal versions of C-001 to C-004 and C-006 were not compared with the preprints read.
