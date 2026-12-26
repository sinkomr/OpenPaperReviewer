# Phase 5: Methods deep-dive

## Topic 1: Powder preparation and composition

**What the paper does.** VIGA atomization, double sieving into five fractions, 1173 K / 6 h anneal and water quench, ICP-OES per fraction, EDX (Sec. 2, Table 1, Fig. S1).

**What standard practice requires.** Composition per fraction with uncertainty, and a measure of particle-to-particle spread when single particles are compared (reviewer's judgement).

**Assessment.** Sound for fraction means; gap for particle-level spread. Annealing each fraction after sieving and avoiding milling are strengths. The quoted master alloy "Ni50Mn50" reproduces the measured composition if the 4.30 kg is read as equal masses of Ni and Mn rather than equal atoms (reviewer's arithmetic: equal atoms gives Ni 51.0, Mn 35.4, Sn 13.6 at.%; equal masses gives Ni 49.9, Mn 36.6, Sn 13.6); the units of the subscripts are worth stating.

**Claims affected.** A-01, C-05, C-17, F-01.

**What would close it.** Per-particle composition on the magnetically measured particles.

## Topic 2: Microstructure (EBSD, single-particle diffraction)

**What the paper does.** EBSD on polished sections, grain-size histograms, Table S1; diffraction on two particles (Figs. S6, S7).

**What standard practice requires.** Stated misorientation threshold, number of grains and particles, weighting of averages, and a caveat for 2D sections (reviewer's judgement).

**Assessment.** Gap. None of these is stated, grains per particle are not counted, and the magnetically measured particles have no microstructure data.

**Claims affected.** A-02, A-03, C-10, C-13, F-02.

**What would close it.** Grain counts per particle; microstructure of the measured particles.

## Topic 3: Single-particle and powder magnetometry

**What the paper does.** VSM at 1 T, 2 K/min; 28 single particles; powders of about 25 mg; widths by tangents, hysteresis from derivative extrema.

**What standard practice requires.** Selection rule for particles, repeatability, resolution, and a thermal-lag check (reviewer's judgement; Zhang et al. measured 126 particles [C-001]).

**Assessment.** Sound in design: single particles next to their powders, repeat cycles for two particles. Gaps: selection rule not given; sizes above 100 µm are two particles; zero-field extrapolation not described; field sweep rate and temperature stability absent for the M(H) runs.

**Claims affected.** C-07, C-12, C-14, C-15, C-16, D-02, D-04, E-02.

**What would close it.** A per-particle data table, more particles above 100 µm and at 38-50 µm, a rate series.

## Topic 4: XRD and DSC

**What the paper does.** Synchrotron XRD with Rietveld phase fractions; DSC at 5 K/min.

**What standard practice requires.** Fitted line widths before strain statements; a correct entropy integral (thermodynamic definition).

**Assessment.** Phase identification and lattice parameters are sound and support the magnetometry trends independently. Gaps: line shapes are compared by eye; Eq. 1 lacks 1/T.

**Claims affected.** B-03, B-06, B-07, B-11.

**What would close it.** Fitted widths with instrumental function; corrected equation.

## Topic 5: In-situ microscopy

**What the paper does.** Optical microscopy of embedded 150-75 µm sections; BSE-SEM of one 12 µm particle (supplement S5).

**What standard practice requires.** Enough temperature steps and particles to resolve the nucleation sequence, and grain maps for any grain-boundary statement (reviewer's judgement).

**Assessment.** Useful direct evidence of gradual growth in large particles and of surface-first martensite in sections. Gap: no grain maps, four frames for one small particle.

**Claims affected.** D-06, D-07, F-04, F-05, F-06.

**What would close it.** EBSD-registered in-situ imaging.

## Topic 6: Data processing and energy analysis

**What the paper does.** Tangent temperatures, derivative extrema, zero-field extrapolation, Eqs. 3-4, line fit in Fig. 9b.

**What standard practice requires.** Each step repeatable, with uncertainties (C-PROCESSING).

**Assessment.** Gap: extrapolation, the Δst used and the fit are not specified; one Fig. 9 point does not follow from the plotted hysteresis.

**Claims affected.** E-01 to E-04.

**What would close it.** Data table and fit report.

## Topic 7: Internal consistency and availability

**What the paper does.** Values are repeated across text and figures; no data or code statement.

**What standard practice requires.** One value per quantity; accessible data.

**Assessment.** Gap: powder hysteresis (C-03), 127 µm widths (C-06), 58 µm hysteresis (C-09), "full" transformation (B-05), "other particles" (D-03). The supplement supplied with the preprint is complete for the items cited.

**Claims affected.** B-05, C-03, C-06, C-09, D-03.

**What would close it.** Correct the text; deposit the per-particle and powder data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties with stated origin | not enough detail to tell | Topics 3, 6; C-15 |
| P-3 | Calibrations described | not enough detail to tell | Topic 4; no calibration is described |
| P-4 | Size separated from grain number | departs | F-02 |
| P-5 | Alternatives tested | departs | F-03, F-05, E-05 |
| P-6 | Processing steps described | departs | Topic 6; E-02 |
| P-7 | Conclusions match results | departs | F-02, F-03, F-06 |
| P-8 | Independent techniques | complies for trends; departs for mechanism | C-12, F-04 |
| P-9 | Consistent values | departs | Topic 7 |
| P-10 | Derived numbers recomputable | departs | B-11, E-03 |
| P-11 | Particle numbers and selection | departs | Topic 3; C-13 |
| P-12 | Single-particle width resolution | complies | C-07 |
| P-13 | Enough particles per size range | complies for hysteresis trend; departs above 100 µm | C-14, C-15 |
| P-14 | Entropy integral form | departs | B-11 |
| P-15 | EBSD counting and stereology | departs | Topic 2 |
| P-16 | Line broadening quantified | departs | B-03, B-06 |
| P-17 | Branch versus full cycle | departs | E-01 |

## Effect on verdicts

No verdict changed.
