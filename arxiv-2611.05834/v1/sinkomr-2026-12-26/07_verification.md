# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error. Those that could not be opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Likharev and Semenov 1972 | none | could not open | - | kept unverified; C-01 rests on C-002 and C-003 |
| C-007 | Dahm et al. 1969 | metadata | could not open | - | kept unverified; no verdict rests on it |
| C-008 | Spietz et al. 2003 | metadata | could not open | - | kept unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources).

Record lookup (`verify_citations.py`): 7 records match; C-006 has no identifier. The five supporting quotations were matched against the downloaded arXiv versions (C-003 by eye, its two-column text interleaves line numbers). Equation (6) of C-002 was checked on the rendered page: no extra factor of 2. The Sigma value, wire thickness and T_e^6 >> T_p^6 statement of C-001 and the Au coupling row of C-005 were read in the text. The Phase 4 open copies were used; no new search was needed.

## 2. Numbers

Figure values were re-measured from the embedded raster images (`pdfimages`, composited with their soft masks) at native resolution, independently of the Phase 3 digitization.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1; Fig. 2b widths | about 10 MHz | 9.4, 10.4, 11.1 MHz | half-maximum crossings, 0.33 MHz per pixel | yes |
| C-04; Fig. 2b wing at 10 MHz | 0.16 of peak | 0.17 | 2.6 uA trace | yes |
| B-06, C-03, I-2; Fig. 2e widths | 23, 48, 72 MHz | 21, 46, 70 MHz | half-maximum crossings, 1.3 MHz per pixel | within 2 MHz; restated as about 22, 47, 71 |
| C-03, I-2; R_d at 10.3 uV, V_tg,sh = -1.8 V | 3.5-3.7 Ohm | 3.7-3.8 Ohm | linear fit of the dark curve of Fig. 2d, 8-12.5 uV; bias 4.24 uA | widened to 3.5-3.8 |
| C-03, I-2; x = R_d^2/R | 4-4.6, RSJ 4.7 | 4.6-4.8; RSJ 4.6 | 3.71^2/3.0; 3.0 x (1 + (3.0 x 2.5/10.34)^2) | no: now 4-4.8 and 4.6 |
| C-03; voltage giving x = 11.4 | 4.6 uV, 2.2 GHz | 4.5 uV, 2.17 GHz | I_c R / sqrt(11.4/3 - 1) with I_c R = 7.5 uV | yes (rounded to 4.5) |
| C-03; FWHM/x from Fig. 3c | 10 to 6.3 MHz/Ohm | 9.1 to 6.3 | 9.6/1.05; 71.7/11.42 | no: now about 9 |
| D-05, I-2; T_el at largest R if x = 4.6 | 0.39 K | 0.385 K; 0.33 K with factor 1.18 | 72/(40.6 x 4.6); /1.18 | yes; factor added |
| Fig. 3c against 3d (not used in a finding) | - | 3c widths and abscissae give T_el about 1.13 times the 3d values at most points | 71.7/(40.6 x 11.42) = 0.155 K against 0.137 K | noted only; per-peak averaging could explain it |
| D-05; data range in Fig. 3d | 0.21 to 0.14 K | 0.23 to 0.14 K | marker positions | corrected |
| D-03, D-04; Fig. 3b, 3d, 4b | 0.25-0.29, 0.20-0.23, 0.31 K | same | marker positions | yes |
| C-01; prefactor, factor at 3 Ohm | 40.6 MHz/(Ohm K); 1.18 | 40.56; 1.18 | 4 pi (2e/h)^2 k_B; 1 + 2.5^2/(2 x 4.2^2) | yes |
| D-05, D-06; electron-phonon estimate | 0.17, 0.14 K | 0.170, 0.141 K | (V^2/(R Sigma Omega))^(1/6), Omega = 6.02e-17 m^3 | yes |
| Topic 1, I-1; Gaussian 8 MHz convolution | 10, 12.5, 20, 40 give 3.5, 7, 16.6, 38 MHz | 3.48, 7.2, 16.6, 38.3 | own numerical convolution, bisection on the Lorentzian width | yes |
| C-04; wing heights of model lines | Voigt 0.10, Lorentzian 0.19 | 0.099, 0.194 | same | yes |
| B-05, I-3; current-divider power ratio 3.0 to 0.9 Ohm | 8x (RSJ 7x); synthesis 7-8 | 10.3x (RSJ 8.5x) | ((3/53)/(0.9/50.9))^2; RSJ first harmonic at V = 10.34 uV with R parallel 50 Ohm | no: corrected |
| B-05; series reactance | 3.7 Ohm, 0.12 nH | 3.55-3.7 Ohm; 0.11-0.12 nH | from the 1.6 ratio, or 68/5 of the fit | yes |
| B-05; size of power with that reactance | not stated | about 900 fW at 0.9 Ohm | (2.5 uA)^2 x (0.81 + 13.6)/(2 x 50) | added |
| B-04; spread of P/I_c^2 | within about 10% | 5.86 to 8.1 against slope 7.1 (-17%, +14%) | Fig. 2c markers | no: now about 20%, 10% above 2 uA^2 |
| E-03, I-4; width at 50 Ohm | 500 MHz, 50-fold | 507 MHz at fixed T; about 260 MHz if T_el falls as (1/50)^(1/6) | 40.6 x 0.25 x 50; 40.6 x 0.13 x 50 | partly: heating change added, 25-50 fold |
| E-03; 10x volume | 32% narrower | 32% | 1 - 10^(-1/6) | yes |
| C-07; shot-noise width | 0.235 MHz/(Ohm^2 uA) | 0.235 | 2 pi e (2e/h)^2 | yes |
| B-03; fourth harmonic | -25 dB | -25 dB | 20 log10(0.383^3) | yes |

## 3. Quotations

All 29 claim texts were matched against the paper text: 28 exactly; E-03 not matched because of a line-break hyphen ("on-chip"), verbatim on hand check. The other paper quotations spot-checked (p. 4 "by fine-tuning", the p. 6 disordered-limit phrase) were verbatim. Page locations were checked against the PDF: the spectrum-analyzer settings are on p. 9, not p. 10; the Fig. 2c and 2f text is on p. 5; the E-02 sentence runs over pp. 2-3; the Conclusions cited for E-03 are on p. 8.

## 4. Consistency

No verdict, severity or confidence differed between the blocks, the synthesis table and `claims.json`. The "claims that other groups depend on" lines of the five group summaries were wrong and were corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Major) | Fig. 3c may use another bias frequency than assumed, and then abscissa and widths are consistent | yes: stated as possibly a difference of conditions; the paper gives no frequency for 3c, and the agreement is still not independent of the data | none | - |
| C-04 (Major) | Fig. 4 tests the formula with an independent temperature; Fig. 3a,b show no I_c dependence | yes, in I-1; neither reaches the conditions where T_el is unknown | none | - |
| C-05 (Major) | The hedge "within our experimental resolution", and agreement at high T_bath leaves no room for excess noise | partly | answered with evidence: high-T data limit a constant Lorentzian excess but not Gaussian-type broadening. The hedge does not carry into the thermometry claims | - |
| D-01 (Major) | T_el = T_bath over a wide range shows the thermometer works | yes: only above about 0.5 K at one gate setting | none | - |
| D-03 (Major) | The paper's own heat balance requires heating above a 20 mK bath | yes: the estimate gives about 0.17 K, half the saturation value | none | - |
| D-05 (Major) | Model and data agree within every error bar, with no adjusted parameter | yes: error bars are spreads that would also allow a constant; abscissa issue in I-2; parameters unlisted | none | - |
| B-05 (Major) | The power-division model of SI Fig. S2 includes reactances that give the intercept | yes; size estimate added | answered with evidence | - |
| E-03 (Major) | Higher resistance means less Joule power and a colder resistor; a clear pathway is only an outlook | partly | answered with evidence: with cooling included the line is still about 25 times wider. No passage answers the objection, so severity is unchanged | - |

No verdict or severity was lowered or raised. Re-rated on the rubric's tests, each of the eight remains Major: a headline claim or conclusion survives only in narrower form (C-04, C-05, D-01, D-05), lacks evidence it needs (B-05), or must be weakened (C-03, D-03, E-03).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Current-divider power ratio 8x / 7x / "7-8" | 10x / 8.5x / "8-10"; size estimate for the series-reactance alternative added | group_B, synthesis | B-05 | no |
| 2 | P ∝ I_c^2 "to about 10%" | about 20% overall, 10% above 2 uA^2 | group_B, synthesis, claims.json | B-04 | no |
| 3 | R_d, x and RSJ values; FWHM/x start value | 3.5-3.8 Ohm, 4-4.8, 4.6, 4.5 uV, about 9; down-conversion variant of T_el added | group_C, group_D, synthesis, methods | C-03, D-05 | no |
| 4 | Fig. 2e widths | about 22, 47, 71 MHz; third point compared too | group_B, group_C, synthesis | B-06, C-03 | no |
| 5 | Fig. 3d data range | 0.23 to 0.14 K | group_D | D-05 | no |
| 6 | Fig. 4 reply not addressed; correction at 20 MHz not stated | added | group_C, synthesis | C-04, C-05 | no |
| 7 | 50 Ohm linewidth ignored the lower Joule heating | about 260 MHz case added; 25-50 fold | group_E, synthesis, claims.json | E-03 | no |
| 8 | Support of C-001 for D-07 stated without its limit | noted that its film phonons were above bath temperature | group_D | D-07 | no |
| 9 | Page locations | p. 9, p. 5, pp. 2-3, p. 8, p. 3 | extraction, registry, scrutiny, methods, synthesis, claims.json | B-04, B-05, B-06, A-02, E-02 | no |
| 10 | Group summary dependency lines | corrected | group_A to group_E | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Likharev and Semenov) and C-007 (Dahm et al.), cited by the paper for the linewidth formula and shot-noise limit; the review's check of the formula rests on C-002 and C-003 instead. C-008 (Spietz et al.), mentioned in D-01 as not opened. No verdict or severity rests on any of the three.
