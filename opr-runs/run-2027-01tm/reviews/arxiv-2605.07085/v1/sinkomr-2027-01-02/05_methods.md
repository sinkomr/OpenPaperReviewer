# Phase 5: Methods

## Topic 1: Pressure-cell magnetotransport

**What the paper does.** Six-probe DC ρxx and ρxy in a clamp cell, 1.05–1.7 GPa, below 4.2 K, 0.1–10 µA, ±0.2 T (p. 3); σxx by tensor inversion.

**What standard practice requires.** Pressure determination with uncertainty, current-independence at the lowest temperature, and the sample count.

**Assessment.** Sound: σxx is built from both tensor components; the cusp is large and clear at all pressures. Gap: number of crystals, geometry factors, pressure calibration, current used at each point and any heating check are not given.

**Claims affected.** C-02, C-05, D-03.

**What would close it.** A table of crystal, pressure, current and temperature, with one current-dependence test at 1.05 GPa.

## Topic 2: HLN fitting (fit window and background)

**What the paper does.** Fits Eq. (1) "in a low-field region where a characteristic cusp structure is dominant" (p. 4); no window, background or uncertainties.

**What standard practice requires.** A stated window, a treatment of the other magnetoconductance terms, residuals and a test of parameter stability; the diffusive condition [C-012].

**Assessment.** Gap, and the largest one.

Method of this check (calculation by the reviewer): dots and red curves of Fig. 2b–g were read from the PDF's vector paths (page 6); axes from tick positions. Red curves were fitted with Eq. (1) (free σ0, α, Lφ). Data points were fitted for several windows, excluding |B| < 0.002 T, with σ0 held at the mean of the points inside that range or, for the four traces with none there (1.3 and 1.25 GPa at 1.1 K, 1.2 GPa at 0.5 and 1.5 K), at the published curve's zero-field value. p is the least-squares slope of ln Lφ against ln T; the ± is the fit's standard error from 3–4 points and is not a full uncertainty. The published curves give p = 0.29, 0.32, 0.38, 0.44, 0.42 at 1.1–1.3 GPa, close to Fig. 4c (0.30, 0.31, 0.37, 0.44, 0.46). The extraction is not the authors' raw data; 1.5 GPa (raster panel) and 1.05 GPa (overlapping curves) are left out.

| p (pressure, GPa) | 1.1 | 1.15 | 1.2 | 1.25 | 1.3 |
|---|---|---|---|---|---|
| published curves | 0.29 | 0.32 | 0.38 | 0.44 | 0.42 |
| data, \|B\| < 0.02 T | 0.21 | 0.32 | 0.09 | 0.49 | 0.38 |
| data, \|B\| < 0.04 T | 0.32 | 0.39 | 0.37 | 0.58 | 0.58 |
| data, \|B\| < 0.07 T | 0.43 | 0.54 | 0.58 | 0.81 | 0.82 |
| data, \|B\| < 0.1 T | 0.50 | 0.68 | 0.78 | 1.13 | 1.08 |

| Lφ at 0.5 K (nm) | 1.1 | 1.15 | 1.2 | 1.25 | 1.3 |
|---|---|---|---|---|---|
| published curves | 724 | 729 | 724 | 739 | 707 |
| data, \|B\| < 0.02 T | 535 | 571 | 361 | 487 | 471 |
| data, \|B\| < 0.04 T | 586 | 666 | 478 | 570 | 585 |
| data, \|B\| < 0.1 T | 833 | 1082 | 941 | 1245 | 1222 |

Sensitivity to σ0 (checked in Phase 7 with an independent extraction). Taking the nearest plotted point instead for those four traces changes 1.2 GPa to p = 0.00, 0.29, 0.49, 0.69 and Lφ(0.5 K) = 289, 415, 580, 817 nm (windows 0.02–0.1 T); other pressures change by at most 0.04 in p. Holding σ0 at the published curve's value for all traces gives the same pattern (p at 1.25–1.3 GPa 0.35–0.41, 0.51–0.53, 0.75, 1.0–1.04). With σ0 left free, many traces do not constrain Lφ for windows of 0.04 T and more (the fit runs to very large values), because the fitted field ħ/4eLφ² (about 0.3 mT at 0.5 K) lies below or near the first plotted field.

Adding a B² background term over the full range gives p = 0.49, 0.67, 0.75, 1.04, 1.08, so one smooth background does not remove the dependence.

**Claims affected.** B-03, B-04, C-01, C-03, C-05, C-06.

**What would close it.** Raw σxx(B), an explicit window and background model, and p and Lφ shown against both.

![Data and fits, and exponent against window](figures/fig2_refit.png)

## Topic 3: Dephasing-exponent analysis

**What the paper does.** Power law through 3–4 temperatures per pressure (Fig. 3a).

**What standard practice requires.** A range of about a decade or more, error bars, and saturation and dimensionality checks [C-013].

**Assessment.** Gap: the T range is a factor ≤ 3.6.

**Claims affected.** C-02 to C-05, D-03, D-04.

**What would close it.** Data from ~0.1 K to 4 K at more temperatures.

## Topic 4: Consistency of scales

**What the paper does.** Estimates D, τφ and E_SO from literature vF and τtr (pp. 9–10).

**What standard practice requires.** l ≪ Lφ for diffusive formulae; σ□ ≫ e²/h for a perturbative correction.

**Assessment.** Gap. l = 3.15 µm against Lφ ≈ 0.7 µm (field limit ħ/4el² ≈ 17 µT). σc per layer (c = 1.7×10⁻⁷ cm): 0.0075×1.7×10⁻⁷ = 1.3×10⁻⁹ S = 3×10⁻⁵ e²/h at 1.05 GPa; 38×1.7×10⁻⁷ = 6.5×10⁻⁶ S = 0.17 e²/h at 1.7 GPa.

**Claims affected.** B-03, C-04, F-01 to F-03.

**What would close it.** A measured mean free path and an estimate of the conducting fraction.

## Topic 5: Controls and alternative explanations

**What the paper does.** Argues from persistence and smoothness against first-order transition, phase separation and mass gap (p. 9).

**What standard practice requires.** A measurement whose outcome differs between the alternatives.

**Assessment.** Gap: no local probe, hysteresis, size, current or angle test. Sound: the pressure series across the transition on a fine grid (eight pressures) is a useful design.

**Claims affected.** D-07, E-03, E-04.

**What would close it.** Gap measurement, pressure or thermal hysteresis, angle dependence, local probe.

## Topic 6: Availability and disclosure

**What the paper does.** No data or code statement; symmetrization is not mentioned, although the extracted points at ±B coincide exactly in the three panels checked.

**What standard practice requires.** Data availability and description of processing.

**Assessment.** Gap.

**Claims affected.** B-03.

**What would close it.** Deposit raw ρxx(±B), ρxy(±B) and fit parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topic 2 |
| P-3 | uncertainties stated | departs | C-01, C-05, Topic 2 |
| P-4 | propagation | departs | F-02, F-03 |
| P-5 | calibration | not enough detail to tell | Topic 1 |
| P-6 | control without effect | departs | Topic 5 |
| P-7 | alternatives measured | departs | D-03, D-07, E-04 |
| P-8 | processing described | departs | Topic 6 |
| P-9 | processing robustness | departs | Topic 2 |
| P-10 | evidence for tier 3 | departs | D-03, D-04 |
| P-11 | independent lines | departs | D-04, D-07 |
| P-12 | conclusions match results | departs | D-07, E-02, F-05 |
| P-13 | values beyond limits | departs | Topic 4 |
| P-14 | same values everywhere | departs | C-01, C-06 |
| P-15 | recomputable numbers | departs | C-07, F-02, F-03 |
| P-16 | figures match text | departs | B-05, C-05 |
| P-17 | separate data per panel | complies | Figs. 1, 2 show distinct curves |
| P-18 | sample count | departs | Topic 1 |
| P-19 | effect sizes with intervals | departs | C-05 |
| P-20 | choices disclosed | departs | Topic 2 |
| P-21 | scatter vs noise | not enough detail to tell | Topic 2 |
| P-22 | diffusive condition | departs | B-03, Topic 4 |
| P-23 | saturation excluded | departs | D-03 |
| P-24 | dimensionality tested | departs | A-05, B-01 |

## Effect on verdicts

No verdict changed.
