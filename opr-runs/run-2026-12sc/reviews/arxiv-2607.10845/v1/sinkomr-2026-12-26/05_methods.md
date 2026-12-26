# Methods deep-dive

## Topic 1: Jupiter map fitting and antenna temperature

**What the paper does.** Circular 2D Gaussian plus constant per KID and scan; amplitude over diluted Jupiter temperature, opacity corrected (Sect. 3.1, Eq. 1).

**What standard practice requires.** A published planet temperature [C-003], the measured beam, and an opacity model.

**Assessment.** Sound. The Jupiter chain is described, an example map and residual are shown, and the 50 mK estimate is self-consistent. Small gaps: the temperature convention of 170.7 K, and the fit uncertainty of single amplitudes.

**Claims affected.** A-05, A-07, A-08.

**What would close it.** State the RJ conversion and tabulate per-scan amplitudes.

## Topic 2: Flat field, array average and statistics

**What the paper does.** Median-ratio relative responses F_k; per-epoch median of R_k/F_k; scaled MAD as error bar (Sect. 3.2, Eq. 2). Weighted linear fit to five of eight epochs.

**What standard practice requires.** Separate the scatter among detectors from the uncertainty of their median, and state fit ranges in advance.

**Assessment.** Gap. The error bar is detector scatter, not the uncertainty of the median, and the 4.4 mm range was chosen from the data. All eight points fit one line. The flat-field procedure itself is sound, and the fit values reproduce.

**Claims affected.** B-04, B-05, B-06, B-07.

**What would close it.** A stated criterion for the range, or a model comparison; more epochs above 4.4 mm.

## Topic 3: Atmosphere: radiometer PWV and opacity

**What the paper does.** Furuno radiometer every 17 s; am opacity; single layer at 283 K for loading.

**What standard practice requires.** Radiometer calibration against a reference; an earlier paper by the collaboration did this against the Izaña station [C-001].

**Assessment.** Gap: the paper does not say whether its PWV values are corrected. The size of the opacity correction (about 0.94 to 0.85 in the Fig. 5 to Fig. 6 ratio) is far smaller than the Jupiter trend.

**Claims affected.** B-07.

**What would close it.** State the PWV correction used.

## Topic 4: Moon calibration

**What the paper does.** Responsivities from an earlier thesis [C-008], opacity corrected; lunar model of Ref. 29 for them and of Ref. 30 for the antenna temperature; Gaussian beam over a uniform disk (Sect. 4).

**What standard practice requires.** One lunar model, a disk-beam coupling consistent with the beam, a stated signal definition and detector set; phase response within its range [C-002], [C-004].

**Assessment.** Gap, and the most serious one. The antenna temperatures exceed what the beam coupling allows; the implied phase amplitudes exceed 2π for the brighter scans; dates, KIDs and method of the Moon data are not given.

**Claims affected.** C-03, C-05, C-07, C-08, C-10.

**What would close it.** Publish per-observation amplitude, T_B, coupling, PWV and KID set from one pipeline.

## Topic 5: Consistency between figures

**What the paper does.** Plots Moon responsivities in Fig. 5 against PWV and in Fig. 6 against load.

**What standard practice requires.** The same values in both.

**Assessment.** Gap: Fig. 6 Moon ordinates are lower than Fig. 5 by a PWV-dependent factor, two points are absent and one is extra; the high-illumination fit line of Fig. 5 is not the least-squares line of its points. Jupiter values agree between Figs. 3 and 6.

**Claims affected.** C-02, C-06, C-07.

**What would close it.** Regenerate both figures from one table and print the table.

## Topic 6: Validation and availability

**What the paper does.** No held-out test; no data or code statement.

**What standard practice requires.** A test on independent data and a pointer to data.

**Assessment.** Gap. The paper names Venus, Saturn and skydips as future checks, which is the right list.

**Claims affected.** B-07, B-09.

**What would close it.** Held-out Jupiter scans; a second source; release of per-epoch, per-KID values.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties on quantities | complies | A-07, A-10; Table 1 |
| P-2 | Uncertainty propagation | departs | B-07, D-03 |
| P-3 | Calibration inputs described | not enough detail to tell | A-08, B-12; Topics 3, 4 |
| P-4 | Same values across figures | departs | C-06; Topic 5 |
| P-5 | Statistics follow from data | departs | C-02, A-09; B-05 complies |
| P-6 | Independent test | departs | B-09; Topic 6 |
| P-7 | Alternatives tested | departs | C-10, C-11 |
| P-8 | Number of observations | complies (stated; small) | B-03 |
| P-9 | Cuts fixed or disclosed | departs | A-06, B-06 |
| P-10 | Processing described | not enough detail to tell | C-03; Topic 4 |
| P-11 | Conclusions match results | departs | B-07, B-09, C-10 |
| P-12 | Physical limits | departs | C-03, C-05 |
| P-13 | Data and code available | departs | Topic 6 |
| P-14 | Phase linearity over amplitude | departs | C-03, C-09 |
| P-15 | Lunar model and coupling | departs | C-05, C-10 |
| P-16 | Planet temperature | complies | A-08 |

## Effect on verdicts

No verdict changed.
