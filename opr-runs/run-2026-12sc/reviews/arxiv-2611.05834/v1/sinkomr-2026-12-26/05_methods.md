# Methods deep-dive

## Topic 1: linewidth extraction and instrument resolution

**What the paper does.** Spectra taken with RBW 8 MHz, VBW 80 kHz, 50 averages (p. 9); FWHM values of 10-70 MHz (Figs. 3, 4). No lineshape fit or resolution correction is described.

**What standard practice requires.** A stated lineshape and either RBW much smaller than the line or a convolution with the measured filter response (unverified judgement).

**Assessment.** Gap. With an assumed Gaussian 8 MHz filter, a measured 10 / 12.5 / 20 / 40 MHz Voigt width corresponds to a Lorentzian of about 3.5 / 7 / 17 / 38 MHz (numerical convolution by this review). The Fig. 2b peak has wings between that Voigt and a pure Lorentzian, so the needed correction is unknown.

**Claims affected.** C-04, C-05, D-01, D-03.

**What would close it.** Repeat narrow lines at RBW of 1 MHz or less, or show the filter response and the fit.

## Topic 2: differential resistance and the linewidth formula

**What the paper does.** FWHM = 4 pi (2e/h)^2 (R_d^2/R_total) k T_el (p. 6); R_d values only as the abscissa of Fig. 3c.

**What standard practice requires.** R_d from the I-V curve at the bias where the line is measured, and the down-conversion factor (1 + I_c^2/2I^2) [C-002, C-003].

**Assessment.** Gap. The factor is omitted (about 1.18 at R = 3 Ohm, 5 GHz). The Fig. 3c abscissa (up to 11.4 Ohm) is not reproduced by Fig. 2d at 5 GHz (4-4.8 Ohm).

**Claims affected.** C-01, C-03, D-05.

**What would close it.** Tabulate bias current, V_JJ, R_d, R_total and FWHM per point.

## Topic 3: electron thermometry and its validation

**What the paper does.** Inverts the formula for T_el; compares with T_bath (Fig. 4b) at one gate setting; quantum-dot value of 110 mK from SI Fig. S3.

**What standard practice requires.** An independent temperature over the range of use (unverified judgement).

**Assessment.** Sound above about 0.5 K, where T_el = T_bath is a good test of the prefactor. Gap under heating conditions.

**Claims affected.** C-04, D-01, D-03.

**What would close it.** An on-chip thermometer read with the source biased.

## Topic 4: heat-balance model

**What the paper does.** Joule heating against Wiedemann-Franz diffusion and disordered-limit electron-phonon cooling (p. 6). Parameters not listed.

**What standard practice requires.** Stated coupling constant, volume and thermal conductances [C-001, C-005].

**Assessment.** Gap in reporting. This review's electron-phonon-only estimate (Sigma = 7.5e10 W K^-6 m^-3, V = 6.0e-17 m^3, P = V_JJ^2/R = 107 pW at 1 Ohm, 36 pW at 3 Ohm) gives T = 0.17 and 0.14 K, the plotted curve.

**Claims affected.** D-05, D-06.

**What would close it.** A parameter table.

## Topic 5: power calibration and power model

**What the paper does.** Background subtraction in watts, de-embedding (SI Fig. S1), integration; power-division model (SI Fig. S2).

**What standard practice requires.** Stated gain calibration with uncertainty and the model in the text (unverified judgement).

**Assessment.** Gap: S1 and S2 unavailable; no uncertainty on P; the Fig. 2f fit has about 68 fW at R = 0. Internally, digitized areas of Fig. 2b (46 fW at 2.6 uA) agree with Fig. 2c.

**Claims affected.** B-04, B-05.

**What would close it.** Supplementary material with calibration uncertainty and circuit values.

## Topic 6: statistics, devices, availability

**What the paper does.** Each FWHM point is a mean over peaks between 4.8 and 5.2 GHz with a standard deviation; one device described; no data statement.

**What standard practice requires.** Number of peaks per point, number of devices, data access (C-STATISTICS, C-AVAILABILITY).

**Assessment.** Gap. The spread (up to several-fold in T_el) is large compared with the trends interpreted, and its origin is not discussed.

**Claims affected.** C-05, D-05.

**What would close it.** N per point, standard error, and deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | Topics 1, 4 |
| P-3 | Same values everywhere | departs | claims C-03, D-04 |
| P-4 | Numbers recomputable | departs | claims C-03, B-05 |
| P-5 | Figures match text, units | departs | claim B-01 (colour bar) |
| P-6 | Separate data | complies | panels differ |
| P-7 | Control for effect | not enough detail to tell | claims A-01, B-03 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 6 |
| P-9 | Alternatives tested | departs | claims B-03, C-04, D-03 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claim |
| P-11 | Independent evidence | departs | Topic 3 |
| P-12 | Conclusions match results | departs | claims C-05, E-03 |
| P-13 | Values beyond limits | departs | claim B-01 (colour bar) |
| P-14 | Processing described | departs | Topic 1 |
| P-15 | Unprocessed data shown | departs | Topic 5 |
| P-16 | Robust to processing | not enough detail to tell | Topic 1 |
| P-17 | Number of samples | departs | Topic 6 |
| P-18 | Effect sizes with uncertainty | departs | claim D-05 |
| P-19 | Choices disclosed | not enough detail to tell | Topic 6 |
| P-20 | Scatter consistent | not enough detail to tell | Fig. 4b points scatter far less than the plotted standard deviations, which describe spread across frequency |
| P-21 | Uncertainty stated | departs | claims A-04, B-04 |
| P-22 | Uncertainty propagated | departs | claim D-01 |
| P-23 | Calibration described | not enough detail to tell | Topic 5 |
| P-24 | Resolution removed from width | departs | Topic 1 |
| P-25 | Down-conversion factor | departs | Topic 2 |
| P-26 | T_el validated in range of use | departs | Topic 3 |
| P-27 | R_d consistent with I-V | departs | Topic 2 |
| P-28 | Coupling constant and volume stated | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
