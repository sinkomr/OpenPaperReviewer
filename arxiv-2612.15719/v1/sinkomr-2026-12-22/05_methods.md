# Phase 5: Methods deep-dive

## Topic 1: Spectroscopy and resolution

**What the paper does.** TDS (≳0.3 cm⁻¹) and BWO (δν/ν 10⁻⁵–10⁻⁶) on the same device (p. 3, Fig. 4).

**What standard practice requires.** Instrument resolution well below the linewidth; BWO transmission methods are described in [C-013].

**Assessment.** Sound. The BWO resolution is far below every quoted width, the two instruments agree at 90 K, and the inset shows the TDS broadening directly. Transmission normalization and baseline are not described.

**Claims affected.** A-04, C-01, C-04.

**What would close it.** State the reference measurement used for normalization.

## Topic 2: From spectrum to Table I

**What the paper does.** Table I gives ν, Tr, FWHM, Q, F without a procedure (p. 6).

**What standard practice requires.** A stated line-shape fit, fitted curves over data, repeat sweeps, uncertainties (unverified judgement).

**Assessment.** Gap in reporting; the numbers themselves are consistent with the figure. BWO 5 K points of Fig. 4 were extracted from the PDF vector coordinates (x = (position − 352.41 pt)/3.392 pt per cm⁻¹; y linear, 16.48 pt per 0.02; the log panel (a) gives the same maxima). Coordinates are quantized at about 0.018 cm⁻¹.

| ν (cm⁻¹) | Tr, max plotted point | Tr, Lorentzian fit | Tr, Table I / Fig. 5 | FWHM, fits (cm⁻¹) | FWHM, Table I / Fig. 5 |
|---|---|---|---|---|---|
| 7.2 | 0.47% | 0.42–0.49% | 0.47% | 0.046–0.061 | 0.043 |
| 18.05 | 3.6% | 3.0–3.7% | 3.6% | 0.06–0.073 | 0.06 |
| 21.7 | 4.1% | 3.1–3.9% | ≈5.0% | 0.11–0.14 | ≈0.075 |
| 28.9 | 5.3% | 6.6–7.2% (apex unsampled; 5.3% if only ±0.07 cm⁻¹ is fitted) | 7.3% | 0.10–0.12 | 0.11 |
| 32.4 | 5.8% | 5.1–5.7% | 5.3% | 0.19–0.23 | 0.21 |

Fits are least-squares Lorentzians to all points, or to the per-position median or maximum, over several windows. Several sweeps overlap, so fitted widths can be inflated by sweep offsets. Table I is consistent with these fits within about 10–20%. The 21.7 cm⁻¹ point, plotted in Fig. 5 but not tabulated or used in a claim, is higher and narrower than the Fig. 4 data give. Modes at 10.8 and 14.4 cm⁻¹ are plotted but not tabulated, with no selection rule.

**Claims affected.** C-02, D-01, D-04.

**What would close it.** Data and fits for every mode; a stated selection rule.

## Topic 3: Consistency of the resonator with the film parameters

**What the paper does.** Extracts σ1, ε′ from the spectra (Fig. 2) and separately tabulates resonance parameters.

**What standard practice requires.** The two should agree through thin-film optics (the paper's Eqs. B1, B2).

**Derivation.** Films of thickness d ≪ skin depth have dimensionless sheet admittance y = Z0 σ d = y1 + i y2 (Z0 = 376.7 Ω; σ in S/m; d in m). From the substrate (index n, lossless), r = (n − 1 − y)/(n + 1 + y), t12 = 2/(n + 1 + y), t23 = 2n/(n + 1 + y). At resonance the round-trip phase cancels arg r², so Tr = |t12 t23|² / (1 − |r|²)². Now |n+1+y|² − |n−1−y|² = (n+1+y1)² − (n−1−y1)² = 4n(1+y1), so 1 − |r|² = 4n(1+y1)/|n+1+y|². With |t12 t23| = 4n/|n+1+y|²:

Trpeak = 1/(1 + y1)² (dimensionless).

For σ1 = 12.2×10³ S/cm = 1.22×10⁶ S/m and d = 30×10⁻⁹ m: y1 = 13.8, Trpeak = 0.46% (Table I: 0.47%). At 90 K, σ1 = 5.5×10³ S/cm gives 1.9% (Fig. 4: about 1.8%).

**Widths.** Full transfer calculation, n = 3.07, d2 = 0.45 mm, ε′ = −(5196/ν)², σ1 from Fig. 2:

| ν (cm⁻¹) | 7.2 | 18.05 | 21.7 | 28.9 | 32.4 |
|---|---|---|---|---|---|
| FWHM model (cm⁻¹) | 0.041 | 0.108 | 0.120 | 0.150 | 0.190 |
| Q model | 173 | 166 | 179 | 191 | 170 |
| Tr model | 0.46% | 2.6% | 4.5% | 8.8% | 8.2% |

With the open-circle ε′ values of Fig. 2b instead (−0.8×10⁵ at 21.7, −0.4×10⁵ at 28.9) the widths there become 0.062 and 0.099 cm⁻¹, so the check does not decide those two modes. At 18.05 cm⁻¹ both choices give about 0.10 cm⁻¹ against 0.06 tabulated. Reading uncertainty of ±0.1×10⁵ in ε′ changes that width by about ±20%. Model transmittances at 28.9 and 32.4 exceed both table and plot, so σ1 there is uncertain at the tens of percent level.

**Assessment.** Sound at 7.2 and 32.4 cm⁻¹ for width; a gap at 18.05 cm⁻¹.

**Claims affected.** C-02, C-06, E-04, E-05.

**What would close it.** Overlay the thin-film calculation on each measured resonance.

## Topic 4: Samples and film characterization

**What the paper does.** One resonator; a separate control film for R(T) and thickness (p. 2–3).

**What standard practice requires.** Characterization of the device films or a shown equivalence (unverified judgement).

**Assessment.** Gap: no R(T), XRD or per-face data shown; the control is described as grown under identical conditions, and whether it had two films is not stated. Growth conditions themselves are given in useful detail.

**Claims affected.** A-02, A-03, B-06.

**What would close it.** Show R(T) and XRD; characterize each face.

## Topic 5: Uncertainty, replication and availability

**What the paper does.** No uncertainties, repeat count, or data statement.

**What standard practice requires.** Uncertainties on headline quantities and accessible data.

**Assessment.** Gap. Ratios such as 9.1 and 4.6 are quoted to two figures with no uncertainty.

**Claims affected.** C-02, D-01, D-04.

**What would close it.** Uncertainties from fits and repeats; data deposit.

## Topic 6: Cross-device comparison

**What the paper does.** Compares with the MoRe device on silicon from [12].

**What standard practice requires.** Differences other than the mirror film stated and allowed for (unverified judgement).

**Assessment.** Largely sound: the substrates are stated, and the large differences above the MoRe gap exceed what substrate differences could give. Gap: one MoRe entry matches no mode.

**Claims affected.** D-01, D-03, D-07.

**What would close it.** Give the MoRe mode frequencies actually measured.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties carried through | departs | Topic 5; C-02 |
| P-3 | Calibration description | not enough detail to tell | Topic 1 |
| P-4 | Film and substrate controls | departs | Topic 4; A-02, A-03 |
| P-5 | Extrinsic loss alternatives | departs | B-06 |
| P-6 | Processing steps described | departs | Topic 2 |
| P-7 | Unprocessed data visible | complies | Fig. 4; Topic 2 |
| P-8 | Conclusions match results | departs | D-07 |
| P-9 | Independent support for values | not enough detail to tell | Topic 3 |
| P-10 | Values beyond established limits | complies | Topic 3; Q at 18.05 is above the thin-film estimate, not a fundamental limit |
| P-11 | Same values everywhere | departs | Topic 2; D-03, C-07 |
| P-12 | Derived numbers recompute | departs | D-03; other rows recompute |
| P-13 | Device and sweep counts | departs | Topic 5 |
| P-14 | Mode selection disclosed | departs | Topic 2 |
| P-15 | Stated line-shape fit | departs | Topic 2 |
| P-16 | Thin-film consistency | departs | Topic 3 |
| P-17 | Comparison confounds | complies | Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 revised Topic 2 and the verdicts on C-02, D-01 and D-04.
