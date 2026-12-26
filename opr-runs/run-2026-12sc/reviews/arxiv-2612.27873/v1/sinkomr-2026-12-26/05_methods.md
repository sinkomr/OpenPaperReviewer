# Methods deep-dive

## Topic 1: AC susceptibility and the definition of Tc

**What the paper does.** Two coils on the sample, lock-in detection; Tc is the midpoint (Fig. 3 caption). Drive frequency, amplitude and background treatment are not given (p. 2).

**What standard practice requires.** With broad transitions, onset, midpoint and signal size reported together. No outside benchmark was verified for this; it is the reviewer's judgement.

**Assessment.** Sound for sharp transitions: the traces are shown, both components, with little noise, and NCCO at 16 GPa stays sharp. Gap above 12 GPa: the transition spreads over more than 10 K, is incomplete at 5 K at 16 and 17 GPa, and onset and midpoint tell different stories.

**Claims affected.** B-02, B-06, B-07, C-02.

**What would close it.** A table of onset, midpoint and 5 K signal at all eighteen pressures.

## Topic 2: Pressure generation and calibration

**What the paper does.** Cubic anvil cell with Apiezon N for Tc; diamond anvil cell with helium and ruby for XRD (p. 2).

**What standard practice requires.** The pressure scale and its uncertainty, and the gradient in the medium [C-010 for fluid media; grease is not covered].

**Assessment.** The cell type is established for hydrostatic work [C-005], and helium is a good medium for the XRD. Gap: calibration of the cubic cell, anvil size and pressure uncertainty are not stated, so the two pressure axes cannot be compared closely.

**Claims affected.** A-02, A-04, A-08.

**What would close it.** Calibration method, temperature of calibration, and uncertainty.

## Topic 3: Replication and controls

**What the paper does.** One multidomain PCCO piece and one NCCO single crystal for AC data; resistivity on single crystals in the supplement.

**What standard practice requires.** Independent repetition for an unusual feature.

**Assessment.** NCCO is a useful comparison measured by the same method. Gap: no repeat of the dome, no decompression data, unmatched specimen forms.

**Claims affected.** B-04, B-05, C-02.

**What would close it.** A PCCO single crystal loaded independently, with decompression.

## Topic 4: Structural characterization

**What the paper does.** Room-temperature powder XRD to 30 GPa, Rietveld refinement (p. 2, Fig. 2).

**What standard practice requires.** Patterns, refinement residuals and uncertainties; conditions close to those of the property explained [C-002].

**Assessment.** The pressure range exceeds that of the transport work and the refined lattice contracts smoothly on the large scale. Gap: room temperature only, patterns not available, no error bars, unexplained flat step at 8–10 GPa.

**Claims affected.** A-04, A-05, A-06, A-08, D-09.

**What would close it.** Low-temperature diffraction with patterns.

## Topic 5: Inversion for u

**What the paper does.** Inverts Eq. (1) with calculated t1, fits u linearly over 1–6 GPa and extrapolates (Fig. 3).

**What standard practice requires.** Validation of the relation for the material class, and uncertainty and fit-window tests [C-003].

**Assessment.** The procedure is stated and the deviation from the data is shown openly in an inset. Gap: electron-doped transfer untested, no uncertainties, F_SC and t1 only in the supplement.

**Claims affected.** D-03 to D-08.

**What would close it.** Direct calculation for PCCO and NCCO under pressure.

## Topic 6: Availability

**What the paper does.** No data or code statement; much of the method is in a supplement that is not on arXiv.

**What standard practice requires.** Data and supplement accessible.

**Assessment.** Gap.

**Claims affected.** A-06, B-09, B-11, D-07, D-12.

**What would close it.** Posting the supplement and the Tc data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 5; D-07 |
| P-3 | Same values everywhere | departs | B-01, B-07 |
| P-4 | Numbers recompute | departs | B-01, B-02; A-03 complies |
| P-5 | Figures match text | departs | B-07, A-04 |
| P-6 | Panels show separate data | complies | Fig. 1: traces at different pressures differ in noise and shape |
| P-7 | Comparison without effect | departs | NCCO unmatched, C-02 |
| P-8 | Protection against expectation | departs | D-04 |
| P-9 | Alternatives measured | departs | D-09, D-10 |
| P-10 | Tier-3 evidence strength | departs | B-04 |
| P-11 | Independent method | not enough detail to tell | B-11 |
| P-12 | Conclusions match results | departs | B-07, A-08 |
| P-13 | Beyond established limits | complies | no value found beyond known limits |
| P-14 | Processing described | not enough detail to tell | Topic 1 |
| P-15 | Unprocessed data shown | departs | Fig. S6 missing; B-09 |
| P-16 | Criterion and window robustness | departs | B-06, D-04 |
| P-17 | Samples and runs | departs | Topic 3 |
| P-18 | Effect sizes with uncertainty | departs | A-05 |
| P-19 | Selection disclosed | complies | six pressures shown, all eighteen in Fig. 1(c) |
| P-20 | Scatter and errors | departs | A-04: no error bars |
| P-21 | Uncertainties stated | departs | Topics 2, 4 |
| P-22 | Uncertainty propagated | departs | Topic 5 |
| P-23 | Pressure calibration | departs | Topic 2 |
| P-24 | Hydrostaticity shown | not enough detail to tell | A-02 |
| P-25 | Onset, midpoint, fraction | departs | Topic 1 |
| P-26 | Reproducibility shown | departs | Topic 3 |
| P-27 | XRD patterns and phases | not enough detail to tell | Topic 4 |
| P-28 | XRD conditions match | departs | A-08 |
| P-29 | Scaling validated | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
