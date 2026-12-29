# Phase 5: Methods deep-dive

## Topic 1: Incident-power calibration

**What the paper does.** Integrates a Bose-Einstein spectrum through measured or modelled filter curves (Eq. 3, Fig. 1).

**What standard practice requires.** A stated mode count, passband, source thermometry and uncertainty; photon noise as an independent check of efficiency [C-001, C-002].

**Assessment.** Gap. The photon-noise check is done and is a strength. N_m, thermometry and an uncertainty are missing; temperatures in the text and Fig. 5 differ; the passband extends above the TM01 cutoff of the guide.

**Claims affected.** C-04, C-05, E-01, E-02, D-06.

**What would close it.** A table of T, P_inc and N_m; a passband measurement; an error budget.

## Topic 2: Optical response and noise measurement

**What the paper does.** Per-KID R0, P0 fits, white noise near 10 Hz, NEP by Eq. 9; a single-tone comparison (Fig. 4).

**What standard practice requires.** The same, with quadrature spectra to separate amplifier noise [C-001].

**Assessment.** Sound in construction: NEP uses only measured noise and optical responsivity, the two readouts agree where shown, and the medians follow floor plus photon noise at all ten loads. Gap: tone power, tone count and fit failures are not reported.

**Claims affected.** D-01 to D-06, F-02, F-03.

**What would close it.** Tone count and power plan; fraction of fits that failed at each load.

## Topic 3: Selection and exclusions

**What the paper does.** Keeps 490 of 759 yielded KIDs by a 100 kHz isolation rule.

**What standard practice requires.** Losses counted at each cut and coverage shown.

**Assessment.** Gap. No coverage map; no behaviour of excluded KIDs; outliers not classified.

**Claims affected.** A-05, F-01, F-02, F-04.

**What would close it.** A cut-flow table and a focal-plane and frequency map.

## Topic 4: Thermal-response analysis

**What the paper does.** Fits median df/f, then predicts dQ (Fig. 2).

**What standard practice requires.** Fit and state the parameters; treat readout power as a controlled variable [C-001, C-003].

**Assessment.** Partly sound: predicting dQ from the frequency fit is a real consistency test. It fails by 40-55% and the cause is not tested.

**Claims affected.** B-02, B-03, B-04, F-07.

**What would close it.** dQ(T) at two or more low tone powers.

## Topic 5: Requirement and benchmark comparison

**What the paper does.** Plots LW and SW limit lines (Fig. 5); compares response and efficiency with J23.

**What standard practice requires.** The requirement's value, loading and reference plane; like-for-like NEP comparison.

**Assessment.** Gap. No value is stated in the text, the caption and the plotted line disagree, and detector NEP is never compared with J23.

**Claims affected.** D-07, D-08, D-09, D-10, F-01.

**What would close it.** A short paragraph defining the requirement and a single-pixel comparison.

## Topic 6: Uncertainty and availability

**What the paper does.** Gives a spread for Qc only; no data or code statement.

**Assessment.** Gap. K and eta have no uncertainty; R0, P0 are not tabulated; data cannot be re-analysed.

**Claims affected.** D-06, E-01.

**What would close it.** Population percentiles, fit uncertainties and a per-KID data table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties on headline numbers | departs | D-06, E-01; Topic 6 |
| P-3 | controls separating noise sources | not enough detail to tell | D-03, B-07; Topic 2 |
| P-4 | processing and exclusions described | departs | Topics 2, 3 |
| P-5 | conclusions no stronger than results | departs | B-03, F-01 |
| P-6 | internal consistency | departs | B-05, C-04, D-10 |
| P-7 | sample, selection, spread | departs | A-05; Topic 3 |
| P-8 | incident power definition | departs | C-05; Topic 1 |
| P-9 | efficiency inputs stated | departs | E-01 |
| P-10 | requirement stated | departs | D-08; Topic 5 |
| P-11 | pass fraction and cut losses | departs | D-08, F-04 |

## Effect on verdicts

No verdict changed.
