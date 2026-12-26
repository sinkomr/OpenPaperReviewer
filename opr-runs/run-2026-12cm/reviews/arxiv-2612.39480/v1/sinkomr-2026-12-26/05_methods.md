# Methods deep-dive

## Topic 1: Dose-response photoluminescence
**What the paper does.** One count rate per irradiation group from five 20×20 µm scans, background = dark counts plus an unirradiated average, ND-filter and dead-time correction, log-log fits (§2.4, §3.2).
**What standard practice requires.** A dose response with a measured detection floor, replicate specimens and a check that the signal scales with the dose that can create the defect [C-005].
**Assessment.** Gap. The AIF series behaves sensibly; the Rabbit series is far above what its dose can create, the two diamonds per group are not shown separately, error bars are undefined, and no filter factors are given. Depth control, five scan positions and the back-reflection refocus are sound.
**Claims affected.** B-03, B-04, B-05, B-06, B-07, B-08, B-09.
**What would close it.** Pre-irradiation maps of every plate, Rabbit spectra, both diamonds shown, filter table with raw rates.

## Topic 2: Samples and controls
**What the paper does.** Commercial HPHT plates; native NV and P1 unmeasured, growth sectors unspecified, one unirradiated control per anneal batch (§2.1, §2.3).
**What standard practice requires.** Plate-specific baselines when the effect is small against plate variation [C-005].
**Assessment.** Gap, stated in part by the paper. It matters for every Rabbit point and for the two-diamond groups.
**Claims affected.** B-06, B-07, B-08.
**What would close it.** Before/after measurement of the same plate.

## Topic 3: EPR quantitation
**What the paper does.** Double-integrated NV- lines at [110], two calibrations against a plate with about 2 ppm NV- (§2.6, Table 2).
**What standard practice requires.** Spin standard of matched geometry, stated uncertainties, consistency of the calibrations [C-005][C-008].
**Assessment.** Identification is sound (line positions, angle dependence, clean control). Quantitation has gaps: the two calibrations differ 2.8–3.7 times, the quoted P1 RSD does not follow from Table 2, and no uncertainty, reference thickness or mass is given.
**Claims affected.** D-04, D-05, D-06, D-07, D-08.
**What would close it.** Publish integrals, masses and geometry; replicate the 1e16 measurement.

## Topic 4: Damage and recoil calculations
**What the paper does.** Folds measured 620-bin spectra with NRT and arc cross sections; PHITS with 1e8 histories (§2.7, §2.8).
**What standard practice requires.** Stated nuclear data, spectrum source and uncertainty [C-003].
**Assessment.** Sound arithmetic and clearly stated data sets; Table 1 is self-consistent. Spectrum uncertainty is absent, the spectra come from an internal memo, and recoil averages include sub-threshold events.
**Claims affected.** A-04, A-05, A-06, A-07.
**What would close it.** Deposit the binned spectra; apply an E_d cut to the recoil statistics.

## Topic 5: ODMR and Raman
**What the paper does.** Zero-applied-field CW ODMR contrast from minima (Eq. 3); 785 nm Raman, peak over total area.
**What standard practice requires.** Line-shape fits with errors and fixed powers for contrast [C-011].
**Assessment.** Sound that laser and microwave settings are stated and that the Raman normalization caveat is given. Gap: no contrast or shift uncertainties; explanations are untested.
**Claims affected.** C-02, C-05, C-06, C-07.
**What would close it.** Fitted contrasts with errors; field nulling; Raman widths at high resolution.

## Topic 6: Availability
**What the paper does.** Data on reasonable request; no code statement (p.17).
**What standard practice requires.** A repository for the data behind the main results.
**Assessment.** Gap. Count rates, filter factors, EPR integrals and spectra are needed to resolve the main findings.
**Claims affected.** B-03, D-04.
**What would close it.** A public deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | B-07, C-05, D-05 |
| P-3 | Calibration uncertainty carried through | departs | B-04, D-05 |
| P-4 | Calibrations described | departs | B-03, Topic 3 |
| P-5 | Null control | departs | B-06, Topic 2 |
| P-6 | Randomization or blinding | not enough detail to tell | not stated |
| P-7 | Alternatives tested | departs | B-06, C-07 |
| P-8 | Processing steps described | departs | B-03, C-01 |
| P-9 | Unprocessed data | departs | Topic 6 |
| P-10 | Robust to processing | not enough detail to tell | D-06 |
| P-11 | Evidence proportional | departs | E-02 |
| P-12 | Independent evidence | complies | D-08 |
| P-13 | Conclusions match results | departs | B-08, E-02 |
| P-14 | Values beyond limits | departs | B-06 |
| P-15 | Same samples everywhere | departs | A-01: one point shown for two diamonds |
| P-16 | Numbers recompute | departs | D-04; A-04 and A-06 recompute |
| P-17 | Figures show what text says | departs | C-02; "Fast" symbols undefined |
| P-18 | Separate data shown separately | complies | D-01 |
| P-19 | Replication stated | departs | A-01, B-07 |
| P-20 | Effect sizes with intervals | departs | B-04, B-05 give fit intervals only |
| P-21 | Exclusions disclosed | not enough detail to tell | A-01 |
| P-22 | Scatter fits measurement | not enough detail to tell | error bars undefined |
| P-23 | EPR spin standard and P1 consistency | departs | D-04, D-05 |
| P-24 | PL to defect response | departs | B-06, Topic 1 (absorption caveat stated) |
| P-25 | ODMR powers and errors | departs | C-05 (powers stated, errors absent) |
| P-26 | Signal against available vacancies | departs | B-06 |

## Effect on verdicts
No verdict changed.
