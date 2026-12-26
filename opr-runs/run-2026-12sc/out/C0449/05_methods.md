# Methods deep-dive

## Topic 1: X-ray diffraction

**What the paper does.** 2θ-ω from 36° to 42° and a TiN 111 rocking curve over ±0.01° (Fig. 1c,d).

**What standard practice requires.** Instrument resolution stated, a rocking curve wide enough to show any diffuse component, a φ scan and a wide 2θ-ω scan for in-plane and phase statements [C-011] [C-001].

**Assessment.** Sound for the width of the central peak and the film thickness. Gap: no resolution, no wide rocking scan, no φ scan, and the 2θ range stops short of TiN 200.

**Claims affected.** A-01, A-03, A-04.

**What would close it.** Those three scans and the diffractometer configuration.

## Topic 2: Electron microscopy

**What the paper does.** HAADF and multislice ptychography (Figs. 1b, 2, 3c).

**What standard practice requires.** Defect identification by Burgers circuit on stated slices and more than one field of view (review judgement, no source).

**Assessment.** Sound for showing crystalline material, columnar contrast and the etched sidewall. Gap: the defect pair rests on one reconstruction; boundary chemistry is not measured.

**Claims affected.** A-07, A-08, A-10.

**What would close it.** Slice series, circuits, several regions, spectroscopy.

## Topic 3: Resonator measurement and fitting

**What the paper does.** Hanger λ/4 resonators at 10 mK, DCM fit, Qi against photon number (Fig. 4).

**What standard practice requires.** Real part of 1/Qc in the Qi formula [C-008]; Qc close to Qi or its effect propagated [C-013]; stated photon-number calibration.

**Assessment.** Sound wiring description and a good example fit (Qi/Qc near 5). Gap: Qc, φ, photon-number formula and fit uncertainties are not given; very high Qi values carry large error bars.

**Claims affected.** C-02, C-09.

**What would close it.** A table of f0, Qc, φ and Qi with uncertainties for every resonator.

## Topic 4: Statistics and sampling

**What the paper does.** Averages over the plotted resonators (5 of 8 per chip), one chip per stripper.

**What standard practice requires.** n, the spread measure and the reason for missing resonators (review judgement, no source).

**Assessment.** Means reproduce from the figure. Gap: the ± values are undefined and do not equal the sample standard deviations (0.71 against 0.45; 6.6 against 1.13); one resonator sets the high-power mean; no chip replication.

**Claims affected.** C-01, C-02, C-03, C-05, C-06, D-01, D-02.

**What would close it.** Per-resonator table, exclusion reasons, replicate chips.

## Topic 5: Benchmarking

**What the paper does.** Fig. 5 compares selected literature values.

**What standard practice requires.** A stated selection rule and like statistics (review judgement, no source).

**Assessment.** Surface treatment is marked, which helps. Gap: no selection rule; the plotted Gao value (3.0) is not that source's average; "This work" (1.11) matches neither chip mean; caption scaling is inverted.

**Claims affected.** D-04, D-05, D-06.

**What would close it.** A table of the plotted values with statistic, gap, substrate and treatment.

## Topic 6: Availability

**What the paper does.** No data or code statement; a supplement is cited and not provided.

**What standard practice requires.** The supplement with the paper; data for headline figures.

**Assessment.** Gap: fabrication recipe, dislocation discussion and participation simulations cannot be read.

**Claims affected.** A-07, C-10.

**What would close it.** Post the supplement and resonator fit data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis reproducible | not enough detail to tell | C-09 |
| P-3 | Uncertainties defined | departs | C-05, C-06; Topic 4 |
| P-4 | Calibration of photons, XRD | departs | Topics 1, 3 |
| P-5 | Stripper control | departs | D-01 |
| P-6 | Alternatives tested | departs | A-07, D-01 |
| P-7 | Processing and raw traces | not enough detail to tell | Topics 2, 3 |
| P-8 | Evidence proportional | departs | A-02, C-01, C-02 |
| P-9 | Internal consistency | departs | A-04, C-04, D-02, D-04, D-06 |
| P-10 | Sample size | departs | Topic 4 |
| P-11 | Wide rocking curve | departs | A-03; Topic 1 |
| P-12 | φ and wide scans | departs | A-04 |
| P-13 | Coupling matched | not enough detail to tell | C-02 |
| P-14 | Real part of 1/Qc | not enough detail to tell | C-09 |

## Effect on verdicts

No verdict changed.
