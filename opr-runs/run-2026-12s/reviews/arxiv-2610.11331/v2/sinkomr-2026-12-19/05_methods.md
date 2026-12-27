# Phase 5: Methods deep-dive

## Topic 1: PYS acquisition, the Au reference and time structure

**What the paper does.** AC-5 spectrometer in air, 3.8–6.2 eV in 0.05 eV steps (N = 49), about 8 min per spectrum, 60 consecutive spectra per Si sample (about 8 h) and 10 for a rolled Au plate under the same conditions (p. 5, S1).

**What standard practice requires.** A diagnostic of residual structure assumes the points of one spectrum are measured under the same conditions. For a surface that changes under illumination in air the acquisition order and the time per spectrum matter; a control with the energy sweep reversed, or CPD immediately after a scan, separates drift from a spectral misfit. No source is needed for this; it is a matter of logic.

**Assessment.** Gap. The Au series is a sound single-component control for the instrument response over 3.8–6.2 eV (DW 2.15, mean). It does not carry the surface changes that the paper's own Table S3 documents for PL (Φ falls by about 0.36 eV after one scan). Whether the 49 points are taken in a monotone sweep, and how the lamp flux is normalised, are not stated.

**Claims affected.** B-01, C-04, D-07, F-01.

**What would close it.** Spectra with reversed and with randomised energy order on PL, and CPD taken immediately after a scan.

## Topic 2: Estimation by the 1/n-Scan and Akaike weights

**What the paper does.** A continuous scan of n from 0.5 to 4.0 in steps of 0.01–0.05, a 3-parameter exReLU MAE fit in 1/n space, AIC in the original space under a Laplace error model, weights from ΔAIC, P × Δn as the width (Sec. 2.1–2.2).

**What standard practice requires.** An uncertainty measure is validated against repeat scatter or simulated truth; Akaike weights measure relative support among candidates under an assumed likelihood (C-006, abstract only).

**Assessment.** Sound as a procedure that is fully specified (Eqs. 1–4; the jumps from local minima are shown in Fig. 2; the constant shift of AIC by the error-scale parameter is correct, A-04; P × Δn independent of step width is correct, A-05). Gap as an uncertainty: on the Au reference the repeat scatter of n (s.d. 0.10) is about 1.5 times the width from the weights (0.066) (A-06).

**Claims affected.** A-04, A-05, A-06, A-07.

**What would close it.** Simulation of spectra with known n and the measured noise, with coverage of n̂ − n compared against P × Δn.

## Topic 3: Residual metrics and criteria from the Au reference

**What the paper does.** NMAE, RMR (normalised so Gaussian noise gives 1.00), ΔR² and P × Δn criteria set 5–20 % above the Au means; DW bound from tables (Sec. 2.3, 4.1, S6).

**What standard practice requires.** Thresholds for decisions come from a reference distribution with a stated error rate (no source needed).

**Assessment.** Sound for the definitions and for the null simulations of DW and RMR (reproduced in this review: P(DW < 1.46) = 0.140 against 0.138; mean RMR 1.55 against 1.55). Gap for the criteria: ten spectra of one plate, set near the mean, so that 6 of 10 reference spectra exceed at least one criterion and 4 of 10 fail the data-quality check (Fig. S3, B-07). The NMAE criterion also depends on the fraction of baseline points, which the Au threshold (about 5.0 eV) and the Si thresholds (4.4–5.1 eV) do not share (stated in Sec. 5 as a dependence).

**Claims affected.** B-01, B-07, B-08.

**What would close it.** A reference distribution from many spectra and more than one single-component material, with thresholds at a stated percentile.

## Topic 4: Durbin–Watson as a misfit detector and the series rule

**What the paper does.** DW over all 49 points, bound dL = 1.46 (N ≈ 50, 5 % one-sided, [7, 8]); a moving median over ten spectra below dL flags the series; DW treated as an indicator, not a formal test (Sec. 2.3–2.4, 5; S6).

**What standard practice requires.** The Durbin–Watson bounds hold for linear least squares with Gaussian errors and a fixed regressor set (C-005 and C-007, metadata only; the paper states the same limitation).

**Assessment.** Sound in how the limitation is handled: the null distribution is simulated (14 % of single spectra below dL under shot noise; median of ten below 10⁻³), and both numbers reproduce. Gaps: (a) the series rule needs ten spectra (80 min here), so a per-spectrum decision in an autonomous loop is not what the rule gives; (b) NL's individual DW values lie below dL in 33 % of spectra, against 14 % expected, a 4.3σ excess that the series rule hides (C-05); (c) the simulated null assumes independent noise and a fit at the true n, not drift.

**Claims affected.** B-03, B-04, B-05, B-06, C-05, F-01.

**What would close it.** A synthetic test set with drift and with weak overlap, giving the detection probability of the rule.

## Topic 5: The two-component verification fit

**What the paper does.** A linear sum of two power laws with exponents fixed at 1 and 2.5, free thresholds and amplitudes, a background (k = 5), fitted by MAE to spectrum 30 of PL; a constrained fit with the indirect term at or below the direct threshold; ΔAIC 56 against the single law (Sec. 4.3, S5, S4.3).

**What standard practice requires.** An AIC comparison is informative about cause when competing models have equal flexibility (no source needed).

**Assessment.** Sound for what it shows: the single law is inadequate for PL, the gain is structural (same k as the constrained fit), and the constrained fit fails. Gap: fixed exponents, one spectrum shown in a figure, no uncertainties on thresholds, no model of equal flexibility and single origin, and the per-spectrum series results are stated, not shown (C-09).

**Claims affected.** C-09, D-01 to D-07, F-01.

**What would close it.** Free-exponent and broadened-onset single-origin models of equal k; thresholds with confidence intervals over all 60 spectra.

## Topic 6: Samples, preparation and replication

**What the paper does.** Four Si(100) wafers (PH, PL, NH, NL), acetone and ethanol, 2 min HF, water rinse, measurement within 3 h; one continuous series per wafer; PL and NL from Irvin's curves at < 0.02 Ω cm, "on the order of 10¹⁸–10¹⁹ cm⁻³" (Sec. 3, S1).

**What standard practice requires.** Independent samples and repeats on fresh surfaces for claims about a doping class (C-STATISTICS card; no source beyond the card).

**Assessment.** Gap. One wafer and one series per type. The conclusions are worded for "heavily doped p-type Si" in the abstract; they rest on one wafer and one 8-hour exposure. HF concentration, PH and NH resistivities and wafer details are not stated. Since the PL claims are observations of one series, they are Supported as stated (C-03), but their generality is not tested.

**Claims affected.** C-03, C-05, C-06.

**What would close it.** A second wafer per type and a second series on a fresh surface.

## Topic 7: CPD, XPS and the work-function relations

**What the paper does.** Kelvin probe CPD with the probe calibrated against the PYS threshold of rolled Au (absolute scale from an assigned Au value per series); Si 2p by monochromated XPS calibrated to adventitious C 1s at 284.9 eV; Ith − Φ relations and band diagrams (Sec. 4.4, S1, S2, S4, Fig. S6).

**What standard practice requires.** Fermi-level inference from XPS needs a Fermi-level reference and a stated uncertainty (C-008, metadata only, as a pointer).

**Assessment.** Sound for the relative CPD statements between three samples in one series (agreement within 0.1 eV, 0.05 eV remount error; Ith following Φ to about 0.1 eV, E-01, E-05). Gap for PL: Φ changes by about 0.36 eV within one to five scans, so a Φ taken before the series does not give Ith − Φ at the time of the scan, and Ith − Φ moves by 0.58 eV over the series (E-04). Gap for the XPS inference: no uncertainty, C 1s referencing (E-02).

**Claims affected.** E-01 to E-05, D-07.

**What would close it.** CPD directly after each PYS scan on the same mount; XPS referenced to a Fermi edge.

## Topic 8: Data, code and what was available to this review

**What the paper does.** Python code on GitHub, raw Au spectra and Si measurements 1–60 as sample data; the rest "upon publication" in the NIMS repository (p. 10). The paper declares AI assistance in writing the analysis code (p. 9).

**What standard practice requires.** Data and code behind the headline results (FAIR, C-AVAILABILITY card).

**Assessment.** Sound as a stated plan: the spectra shown in the main figures are said to be on GitHub. This review could not open the repository (network refused), so availability is as declared and nothing was recomputed from raw spectra; the claims that depend on series-level numbers (C-05, C-09) were checked only against figures and stated numbers.

**Claims affected.** C-09, D-01.

**What would close it.** Open the repository; recompute ΔAIC and thresholds for NL and PL spectra 1–60.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw spectra available | not enough detail to tell | stated on GitHub and MDR; not opened here; Topic 8 |
| P-2 | Code or precise description | complies | Topic 2, 8; A-03 |
| P-3 | Uncertainty on reported quantities | departs | A-06, D-03, E-04; no uncertainties on n, thresholds, Φ comparisons |
| P-4 | Uncertainty carried into Ith − Φ | departs | E-04, Topic 7 |
| P-5 | Calibration described | departs | E-02, F-04; Topic 7 (assigned Au value; C 1s) |
| P-6 | Control where effect should be absent | complies in part | Au reference (C-01); no known-answer test; B-01, F-01 |
| P-7 | Criteria and choices fixed before the data | not enough detail to tell | B-07; selection of spectrum 30 not explained; Topic 3 |
| P-8 | Alternatives tested | departs | B-01, D-07, F-01; drift, equal-flexibility models not tested |
| P-9 | Processing steps described | complies | A-03, D-05; Topic 2 |
| P-10 | Raw and processed data side by side | complies in part | Figs. 2, 4 show data and fits; series results for C-09 and F-03 are not shown |
| P-11 | Robustness to processing choices | departs | A-05 (step), D-03 (exponents), B-07; no sensitivity to window, N or exponent pairs |
| P-12 | Tier-3 claims | not applicable | the paper has none |
| P-13 | Independent lines of evidence | departs | C-04, D-04, F-01: the DW flag and the AIC gain use the same residuals |
| P-14 | Conclusions match results | departs | C-05, F-01 |
| P-15 | Values beyond limits | complies in part | E-04: Ith below the pre-series Φ for PL (−0.20 eV), explained by a Φ change |
| P-16 | Same values everywhere | complies | main text and SM counts for PH, NH, PL, NL agree; B-08 omits two exceedances |
| P-17 | Recomputable statistics | complies | A-04, A-05, B-05, B-06, D-01, E-05 |
| P-18 | Figures show what text says | complies | Figs. 2–4, S3 checked at 300 dpi |
| P-19 | Separate panels show different data | complies | Figs. 3, S3, S5 show distinct traces |
| P-20 | Independent samples and unit of replication | departs | Topic 6: one wafer and one series per type |
| P-21 | Effect sizes with uncertainties | departs | C-05, D-03 |
| P-22 | Analysis choices disclosed | departs | spectrum 30; fixed exponents; D-03, E-04 |
| P-23 | Scatter fits the measurement | complies in part | A-06: scatter of n on Au is about 1.5 times the weights' width |
| P-24 | Akaike weights and ΔAIC rules under the stated error model | departs | A-06, D-04; the iid likelihood is violated by the flagged spectra |
| P-25 | DW bounds valid for this fit | complies in part | B-04, B-05; stated as an indicator; simulated null reproduced |
| P-26 | Exponents and two-component model used as in the theory | complies in part | A-01, A-02, D-06; exponents fixed; source not opened |
| P-27 | XPS referencing valid for comparing samples | departs | E-02; unverified judgement (C-008 metadata only) |

## Effect on verdicts

No verdict changed.
