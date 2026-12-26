# Phase 5: Methods deep-dive

Calculations marked "recomputed" were done for this review from the deposit [C-007], by re-implementing the authors' plotting code in Python (series resistance 5490 Ω, excitation 5 nA x 0.95, Savitzky-Golay window 49 points where used, RN averaged beyond the peak or beyond 20 nA).

## Topic 1: Transport measurement and calibration

**What the paper does.** Two-terminal lock-in dV/dI with about 5.5 kΩ in series, subtracted using MAR positions (S-I.A).

**What standard practice requires.** Stated excitation calibration and an uncertainty on the subtraction (unverified judgement).

**Assessment.** Sound in outline: R0 is zero at low field after correction. Gap: the junction resistance (about 0.7-1 kΩ) is a small remainder of about 6.5 kΩ, and the zero relies on an unstated 0.95 excitation factor. No uncertainty on Rs. Appendix B gives a 2.5-5 nA excitation while Fig. S6 states 10 nA for Device D.

**Claims affected.** A-04.

**What would close it.** State the excitation calibration and the Rs uncertainty; the four-terminal device already avoids the problem.

## Topic 2: Data processing

**What the paper does.** Describes series-resistance subtraction only.

**What standard practice requires.** Every filter, offset and mask stated (unverified judgement; checklist C-PROCESSING).

**Assessment.** Gap. Recomputed: Fig. 2 is filtered with a 49-point window (73 nA in current for 2a, 98 mT in field for 2b) and shown as absolute value; Fig. 3 is filtered over about 11 nA; gate runs have current offsets of up to 9 nA removed and one field masked. None is stated. The 1L skew and the R0/RN shifts survive removal of the filter.

**Claims affected.** A-02, A-03, E-05.

**What would close it.** Unfiltered maps, or the filter parameters in the captions.

## Topic 3: Extracting Ic with the Ambegaokar-Halperin relation

**What the paper does.** Inverts Eq. (1) from R0/RN; sets Te = 460 mK against the 1L peak.

**What standard practice requires.** The model should describe the measured I-V shape, or Te be known independently (unverified judgement).

**Assessment.** Gap. Recomputed: with Ic = 34.3 nA and Te = 460 mK the AH peak is at 49 nA and 1.13 RN; measured 32-34 nA and about 1.6 RN. Bath temperature is 250 mK.

**Claims affected.** C-01, C-02, C-03, C-04.

**What would close it.** An independent Te, or a junction model with excess current and heating that fits the whole curve.

## Topic 4: Model fitting

**What the paper does.** Five stated parameters; lead parameters from Joule spectroscopy.

**What standard practice requires.** All adjusted constants listed, a fit criterion, and parameter ranges (unverified judgement).

**Assessment.** Gap. An extra factor 0.8 multiplies the calculation (in Fig. 3d equivalent to raising Te from 460 to 575 mK); there is no misfit measure or uncertainty. Sound: independent lead parameters, a saved depleted-core control, and deposited code that lets all of this be checked.

**Claims affected.** D-03, D-04, D-05, D-06.

**What would close it.** Unscaled curve, residuals, and a parameter map.

## Topic 5: Controls and alternatives

**What the paper does.** Uses 0L and high-temperature data as symmetric references; depleted-core calculation.

**What standard practice requires.** A measurement that separates the mechanism from the alternatives (unverified judgement).

**Assessment.** Partly sound: the high-temperature symmetry argues against a field offset. Gap: no up/down field sweeps, although lobe-transition hysteresis has been reported [C-002]; no test that changes the core contribution independently and tracks the skew.

**Claims affected.** B-05, E-02, E-03.

**What would close it.** Both sweep directions; skew against radius or lobe index without refitting.

## Topic 6: Replication and availability

**What the paper does.** Four devices and several gate voltages; Zenodo deposit.

**What standard practice requires.** Data for all replicates and a number for each shift.

**Assessment.** Replication is a strength: a rightward 1L shift appears in every device shown. Gap: no shift values or uncertainties; Devices B-D not identifiable in the deposit; the 2L leftward shift is not reproduced at 20 and 25 V.

**Claims affected.** A-05, E-04, E-05.

**What would close it.** A table of lobe shifts with uncertainties for every device and gate, with data deposited.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs (Devices B-D) | A-05 |
| P-2 | Analysis repeatable from text | departs | Topic 2, 3 |
| P-3 | Uncertainties stated | departs | Topic 4, C-03 |
| P-4 | Uncertainty propagation | departs | Topic 3 |
| P-5 | Calibration described | departs (excitation) | Topic 1 |
| P-6 | Symmetric control | complies | B-04, D-07 |
| P-7 | Fit rules fixed | not enough detail to tell | D-04 |
| P-8 | Alternatives measured | departs | Topic 5 |
| P-9 | Processing stated | departs | Topic 2 |
| P-10 | Raw data available | complies (main device) | A-05 |
| P-11 | Robust to processing | complies for 1L and R0/RN | B-01, B-02 |
| P-12 | Proportionate evidence | departs for exclusive claims | E-02 |
| P-13 | Independent second evidence | departs (peak and R0 from one sweep) | C-01 |
| P-14 | Conclusions match results | departs | E-02, E-03, D-06 |
| P-15 | g within reported values | slightly above; acknowledged | D-05 |
| P-16 | Same values throughout | departs (minor) | A-06 |
| P-17 | Numbers recomputable | departs (Fig. 3c against S8) | D-03 |
| P-18 | Figures show what text says | departs (Fig. 2 filtering) | A-02 |
| P-19 | Separate data labelled | departs | A-03 |
| P-20 | Number of devices stated | complies | E-04 |
| P-21 | Effect sizes given | departs | B-01 |
| P-22 | Exclusions disclosed | departs (30 V run, masked point) | E-05 |
| P-23 | Scatter fits noise | complies | B-01 |
| P-24 | AH fits the curve | departs | C-01 to C-03 |
| P-25 | Both sweep directions | departs | B-05 |
| P-26 | Field zero checked | complies | B-04 |
| P-27 | Parameter constraint shown | departs | D-04 |

## Effect on verdicts

No verdict changed.
