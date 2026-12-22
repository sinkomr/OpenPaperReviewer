# Phase 5: Methods deep-dive

## Topic 1: ToF-ERDA as used

**What the paper does.** 45 MeV iodine, 40.6 degree scattering angle, about 5 mm2 area; profiles in Figs. 2 and 3 (pp. 4 to 6).

**What standard practice requires.** A stated depth resolution at the depth of interest, a depth and energy calibration, and, for Li in batteries, a test for beam damage, which TOF-ERDA can cause more than other ion-beam methods [C-003].

**Assessment.** Sound in using a multi-element recoil method that sees Li and Co together. Gap: no resolution, fluence, damage test, spot policy, detector efficiency or depth-conversion assumption.

**Claims affected.** A-06, A-07, C-01, C-13, C-11, D-01.

**What would close it.** Report these, and show a fluence series at 0 V on one spot.

## Topic 2: agreement between NDP and ERDA

**What the paper does.** NDP gives 2.21 ± 0.08e16 Li/cm2 before bias (p. 4); the 9.3% is converted with it (p. 5).

**What standard practice requires.** NDP counts 6Li [C-014]; a total needs the isotopic fraction, and two techniques on one sample should be compared.

**Assessment.** Gap, the largest scale error in the paper. The ERDA profiles integrate to 3.3e17 (Fig. 2) and 5.1e17 (Fig. 3, 0 V) Li/cm2. A 6Li-only NDP number would explain much of the factor (hypothesis). The Fig. 2 and Fig. 3 pristine profiles also differ from each other: integral 3.3e17 against 5.1e17, mean depth about 2200 against 2960e15.

**Claims affected.** A-04, C-06, C-12, B-01.

**What would close it.** NDP spectrum, isotope treatment, ERDA areal densities, and one stated relation between Figs. 2 and 3.

## Topic 3: controls for the bias-induced change

**What the paper does.** Four profiles in the order 0 V, +1 V, 0 V, -1 V (Fig. 3).

**What standard practice requires.** Something that should not change (an immobile element), repeats, and the same measurement under both polarities.

**Assessment.** Sound: the second 0 V run is a useful return check and shows a repeat scatter of about 1 at.% rms. Gap: no Co, P, Ge or Cu profile under bias, no repeat of +1 V. The +1 V curve can be reproduced from the 0 V curve, to within the 0 V repeat scatter, by giving part of it a one-sided exponential depth tail (two fitted parameters, calculated in this review); a symmetric Gaussian broadening fits less well. Falsification test: if Co and Cu stay fixed while Li moves in the +1 V run, the instrumental explanation is ruled out.

**Claims affected.** C-01, C-13, C-05, C-09, C-10, D-01, D-02.

**What would close it.** All element profiles for all four states, plus repeated cycles and a stack without LAGP.

## Topic 4: biasing and electrochemistry

**What the paper does.** "+1 V to the anode", removal, then -1 V (pp. 4, 6).

**What standard practice requires.** How and when voltage was applied, current and charge, open-circuit voltage, and agreement of polarity with electrode potentials [C-002, C-010].

**Assessment.** Gap. No electrical data, hold times or statement whether bias was held during ERDA. A positive anode should drive Li+ toward the cathode, while the +1 V profile moves toward the anode. LAGP is reduced near 2.4 V vs Li/Li+ [C-009]. The amount of charge cannot be uncompensated at 1 V, and no electrical record says how it was compensated (claim D-02).

**Claims affected.** C-01, C-06, D-02, D-06.

**What would close it.** Current-time records, voltage convention, and a voltage series.

## Topic 5: integration and derived numbers

**What the paper does.** Integrates Li "across the LCO and LAGP layers" and gives 9.3% (p. 5).

**What standard practice requires.** Limits, method and uncertainty.

**Assessment.** Gap. The 9.3% is reproducible to the right size from digitised curves, but conservation depends on the window (-6% to +2.6%). The arithmetic from 9.3% to 1.7e-5 C is correct.

**Claims affected.** C-03, C-04, C-05.

**What would close it.** Published integrals with limits and counting errors.

## Topic 6: sample characterisation and replication

**What the paper does.** One stack, described by design (Fig. 1); about 450 nm.

**What standard practice requires.** Structural check of the layers and a stated number of devices.

**Assessment.** Gap: amorphousness, layer thicknesses and continuity are not shown, and the number of devices is not given.

**Claims affected.** A-01, E-05.

**What would close it.** XRD or TEM and several devices.

## Topic 7: availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Raw ERDA and NDP spectra and the conversion procedure.

**Assessment.** Gap. Neither can be re-analysed, and the figures are low-resolution images.

**Claims affected.** C-05, A-04.

**What would close it.** Deposit the spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw data available | departs | Topic 7 |
| P-2 | Analysis described to repeat | departs | C-05; Topic 5 |
| P-3 | Uncertainties stated | departs | C-03, C-05; Topic 5 |
| P-4 | Uncertainty propagation | departs | C-06 |
| P-5 | Calibrations described | departs | Topic 1; A-04 names SRM 2137 only |
| P-6 | Control or reference element | departs | Topic 3 |
| P-7 | Blinding or fixed analysis | not enough detail to tell | Topic 3 |
| P-8 | Alternatives measured | departs | C-01, D-01, D-02 |
| P-9 | Processing steps described | departs | Topic 1 |
| P-10 | Unprocessed spectra shown | departs | Topic 7 |
| P-11 | Robust to limits, calibration | departs | C-03; Topic 5 |
| P-12 | Evidence for exceptional claims | departs | D-02, E-05 |
| P-13 | Independent lines of evidence | departs | D-02; Topic 2 |
| P-14 | Conclusions match results | departs | C-09, C-10 |
| P-15 | Values against limits | departs | D-02 |
| P-16 | Same samples and values | departs | Topic 2; B-01 |
| P-17 | Numbers recomputable | complies | C-06 (arithmetic) |
| P-18 | Figures show what text says | departs | B-01, C-11 |
| P-19 | Separate data separate | complies | Fig. 3 curves differ in fine detail; C-07 |
| P-20 | Sample and repeat numbers | departs | Topic 6 |
| P-21 | Effect sizes with uncertainty | departs | C-09 |
| P-22 | Selections disclosed | not enough detail to tell | Topic 3 |
| P-23 | Scatter fits noise | not enough detail to tell | curves look smoothed; smoothing not described |
| P-24 | Depth resolution stated | departs | A-06 |
| P-25 | Beam damage tested | departs | Topic 1; D-01 |
| P-26 | 6Li fraction, NDP vs ERDA | departs | Topic 2 |
| P-27 | NDP in biased states | departs | C-12 |
| P-28 | Charge or current recorded | departs | Topic 4 |
| P-29 | Polarity, voltage, window | departs | Topic 4; A-03 |

## Effect on verdicts

No verdict changed.
