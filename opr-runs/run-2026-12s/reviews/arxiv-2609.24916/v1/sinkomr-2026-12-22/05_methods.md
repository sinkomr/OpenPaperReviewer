# Phase 5: Methods

## Topic 1: Optical access and coupling

**What the paper does.** Apertures in both shields, TPX lens, quartz windows, external optics (pp. 2–4; Fig. 1).

**What standard practice requires.** A junction-voltage or field calibration [C-003].

**Assessment.** Sound: the design is described with dimensions and leaves the microscope mechanics unchanged, and working signals are obtained. Gap: no transmission or conversion figure; field values unexplained; beam much larger than the apertures.

**Claims affected.** A-01, A-04, A-08.

**What would close it.** Far-to-near-field conversion factor and focus scan.

## Topic 2: Thermal and mechanical stability

**What the paper does.** Base-plate temperature against shutter and THz field (Fig. 3).

**What standard practice requires.** Temperature, drift and noise under each illumination, against the unmodified instrument (unverified judgement).

**Assessment.** Sound: long time traces that resolve millikelvin steps. Gap: no optical-illumination data, no noise or drift data, no baseline.

**Claims affected.** B-02, B-03, B-05, B-06.

**What would close it.** Noise spectra and drift rates, shutter closed, THz on, 515/1030 nm on.

## Topic 3: Pulse characterization and time resolution

**What the paper does.** EOS (Fig. 2), PES at three biases (Fig. 4), cross-correlation (Fig. 5).

**What standard practice requires.** Linearity checks and agreement between samplings [C-001, C-002].

**Assessment.** Sound: three independent views of the pulse, bias dependence shown and discussed, 0.41 ps reproducible from the plotted points. Gap: one trace, no uncertainty; PES on Ag and cross-correlation on Au are not compared; the correlation lacks the negative lobe.

**Claims affected.** C-02, C-04, C-05.

**What would close it.** Cross-correlation and PES on the same tip and sample, at several gate amplitudes.

## Topic 4: THz imaging

**What the paper does.** One constant-height map with feedback off over a pre-characterized defect (Fig. 7).

**What standard practice requires.** Calibrated lateral scale, repeat or two-direction scans, reference lattice.

**Assessment.** Sound: feedback off removes height crosstalk; DC spectroscopy locates the defect; the lattice periodicity is present in the map (D-05). Gap: the periodicity is not displayed (no Fourier transform or filtered image); no noise level, repeat or control; repetition rate, pixel time and processing unstated; drawn cell undersized.

**Claims affected.** D-04, D-05, D-06.

**What would close it.** A Fourier-transform panel, a pristine-region map and a repeat scan.

## Topic 5: Data availability and reporting

**What the paper does.** No data statement.

**What standard practice requires.** Data or a reason for withholding.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit of the traces and map arrays.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | analysis repeatable | not enough detail to tell | Topic 4 |
| P-3 | uncertainties on headline numbers | departs | C-05; Topic 3 |
| P-4 | calibrations described | departs | A-08; Topic 1 |
| P-5 | baseline and control comparisons | departs | B-05, Topic 4 |
| P-6 | alternatives tested | departs | D-04, D-07 |
| P-7 | processing described | not enough detail to tell | Topic 4 |
| P-8 | conclusions match results | departs | A-01, B-05, D-05 |
| P-9 | values recompute | departs | C-06, A-08, B-02 |
| P-10 | figures show what text says | departs | Topic 4 |
| P-11 | number of traces and defects | not enough detail to tell | C-05, D-04 |
| P-12 | PES linearity and gate width | departs | C-02, C-04 |
| P-13 | weak-probe cross-correlation check | not enough detail to tell | C-05 |
| P-14 | junction field calibration | departs | A-01, A-08 |
| P-15 | lattice periodicity shown | departs (present in data, not displayed) | D-05, D-06 |
| P-16 | thermal data for each illumination | departs | B-05 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed D-04 and D-05 (see 07_verification.md).
