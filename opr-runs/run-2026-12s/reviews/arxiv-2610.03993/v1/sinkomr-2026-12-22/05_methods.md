# Methods deep-dive

## Topic 1: Deconvolution and resolution
**What the paper does.** Higley-type iterative deconvolution with measured and fitted kernels (Fig. 8, λ = 1e-5, 1e5 or 5e5 iterations); a second setting for Fig. 9 (λ = 1e-2, 500 iterations); unstated settings for Fig. 11f.
**What standard practice requires.** Performance tested on known input and across settings [C-003]; caution on features sharper than the data support [C-002].
**Assessment.** Gap. Measured and fitted kernels are compared (sound), but no setting scan, known-input test or error bars.
**Claims affected.** D-04, D-05, D-11, E-06.
**What would close it.** Simulated and elastic-only deconvolutions with matched counts, with a parameter scan.

## Topic 2: Forward-model benchmark against grating data
**What the paper does.** Convolves published CaCuO2 data with the measured converter response (Fig. 8a–c).
**What standard practice requires.** Same quantity compared without inversion; normalization stated; matched temperature and polarization or the difference stated [C-001].
**Assessment.** Sound design; gap in that normalization and background are not described and the temperature difference is not mentioned.
**Claims affected.** D-01, D-02, D-03.
**What would close it.** State scaling and background; show residuals.

## Topic 3: Momentum mapping
**What the paper does.** Geometry (Fig. 6), simulated optics (Fig. 7), three detector regions (Fig. 10).
**What standard practice requires.** A measured position-to-angle calibration; dispersion claims compared with the precision [C-001].
**Assessment.** Gap.
**Claims affected.** B-01, D-09, D-10.
**What would close it.** Grid image; the same regions on an elastic scatterer; fitted positions with errors.

## Topic 4: ARPES and the combined demonstration
**What the paper does.** Fermi surface, dispersions and k_z stacks; one PAX spectrum from the same crystal.
**What standard practice requires.** Surface doping of cleaved YBCO determined [C-007]; V0 stated for k_z.
**Assessment.** ARPES maps are clear; gaps in k_z bookkeeping, surface doping and in the absence of any joint analysis.
**Claims affected.** E-03, E-08.
**What would close it.** Doping from Fermi-surface areas; corrected k_z labels.

## Topic 5: Energy calibration and resolution budget
**What the paper does.** Graphite or carbon-tape references set the zero; bandwidth and analyzer settings stated per dataset.
**What standard practice requires.** A consistent budget in which measured widths include each contribution.
**Assessment.** Mostly sound (Au and Ag widths agree with quadrature). The Pt 100 meV statement does not fit the budget.
**Claims affected.** C-03, C-04.
**What would close it.** Fit of the Pt edge.

## Topic 6: Availability
**What the paper does.** "Data are available upon request"; no code.
**What standard practice requires.** Deposited data and processing parameters.
**Assessment.** Gap: the headline width depends on processing that cannot be rerun.
**Claims affected.** D-05, D-11.
**What would close it.** Deposit raw spectra, kernels and the deconvolution script.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code or recipe available | departs | Topic 6 |
| P-3 | Uncertainties on headline numbers | departs | D-04, D-05 |
| P-4 | Uncertainties propagated | departs | Topic 1 |
| P-5 | Calibrations described | departs | Topic 3 |
| P-6 | Reference measurement | complies | Topics 2, 5 |
| P-7 | Protection against expectation | departs | parameters chosen after seeing data, p.18 |
| P-8 | Alternatives tested | departs | D-11, D-09 |
| P-9 | Processing described | departs | Fig. 11f settings, curve scaling |
| P-10 | Unprocessed data shown | complies | Figs. 8, 10, 11e |
| P-11 | Robust to parameters | departs | Topic 1 |
| P-12 | Evidence proportional | departs | D-05, E-08 |
| P-13 | Independent evidence | complies | D-01, D-08; not for D-11 |
| P-14 | Conclusions match results | departs | D-05, D-11 |
| P-15 | Values beyond limits | complies | none found beyond a limit; C-04 is inconsistent with the budget |
| P-16 | Consistency of values | departs | B-04, D-10, E-03 |
| P-17 | Derived numbers recompute | departs | C-02, C-04, E-03, D-10 |
| P-18 | Figures match text | departs | Fig. 9(c) labels, Fig. 11(e) reference curve |
| P-19 | Separate data | not enough detail to tell | Fig. 9(c) reuses Fig. 9(a) traces, as expected |
| P-20 | Sample and run numbers | departs | one spectrum per condition; counts not stated |
| P-21 | Effect sizes with errors | departs | D-09 |
| P-22 | Analysis choices disclosed | departs | settings given for Figs. 8, 9, not why they differ |
| P-23 | Scatter fits measurement | complies | Figs. 8, 10, 11e raw data look count-limited |
| P-24 | Deconvolved resolution tested | departs | D-05 |
| P-25 | Quantitative PAX comparison | departs | D-07 |
| P-26 | Dispersion above precision | departs | D-09 |
| P-27 | Surface doping established | departs | E-08 |

## Effect on verdicts
No verdict changed.
