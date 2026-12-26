# Phase 5: Methods deep-dive

## Topic 1: Multislice ptychography acquisition and reconstruction

**What the paper does.** EMPAD 4D-STEM, about 10 nm overfocus, 1 ms dwell, 20 pA; phaser with Adam and SGD updates, parameters "tuned empirically" (pp. 16-17). Energy, convergence angle, scan step and slice thickness are in Table S1, not supplied.

**What standard practice requires.** Dose, thickness, depth resolution and lateral information limit for the data analysed, since resolution depends on dose [C-002] and single-projection depth resolution is 2-3 nm [C-008].

**Assessment.** Gap. The main text gives no dose per area or depth resolution, and does not state the zone axis; the axes of Fig. 4a indicate a [110]-type beam direction. The method itself is well suited to the problem, and the depth separation in Figs. 1c and 2b is a real strength.

**Claims affected.** C-01, C-05, D-04, D-06.

**What would close it.** State those parameters in the main text; report a measured depth profile across a sharp interface.

## Topic 2: Fourier separation of the two lattices

**What the paper does.** Masks remove Si spatial frequencies or select {111} peaks (Figs. 2e,f, 3, 4, 5b); details in Supplementary Note 2.

**What standard practice requires.** Mask definitions and a test on a ground truth containing the features claimed (unverified judgement; no benchmark source).

**Assessment.** Gap. The separation presupposes two periodic lattices and can alter exactly the aperiodic features (antisites, vacancies, boundaries) that are read from the result. Unfiltered slices are shown for some panels (Figs. 2d, 3b, 5a), which is good practice.

**Claims affected.** D-01, D-02, D-04, D-06, E-09.

**What would close it.** Filter a simulated reconstruction with planted faults, antisites and vacancies; vary mask radius on the data.

## Topic 3: Strain by non-rigid registration

**What the paper does.** elastix NRR with near-surface slices as reference; simulated validation with an r^-3 field (p. 17).

**What standard practice requires.** A reference independent of the effect, a noise floor at experimental dose, uncertainties; depth resolution limits what per-slice strain means [C-004].

**Assessment.** Partly sound. Validating against simulation, including an unstrained case, and saying where azimuthal strain deviates, are good practice. Gaps: the reference is itself depth-dependent data, experimental noise is not simulated, no error bars, and validation errors (0.064-0.083% RMS, 0.33% maximum) are comparable to the reported radial signal.

**Claims affected.** F-01, F-03, F-05, F-07, F-08, F-09.

**What would close it.** Simulate at experimental dose with surface damage; repeat with other reference slices and particles.

## Topic 4: Particle strain and orientation from Fourier transforms

**What the paper does.** Plane spacings from FT peaks, pixel size calibrated to Si {111} assumed relaxed (pp. 10-11).

**What standard practice requires.** Peak-fit uncertainties and calibration error carried through.

**Assessment.** Gap. No uncertainties; peaks are broad (particles of a few nm); assumption of relaxed Si is in tension with the matrix strain the paper reports.

**Claims affected.** E-03, E-06, E-07, E-08.

**What would close it.** Fitted positions with errors, or real-space fits of the separated SiC lattice.

## Topic 5: Particle sample and specimen preparation

**What the paper does.** Two preparation routes (wedge polishing; FIB), both Ar milled; particles shown in Figs. 1-5; no total count (p. 16).

**What standard practice requires.** A count and selection rule for any size trend (C-STATISTICS).

**Assessment.** Gap for trends; adequate for existence statements. Stating which preparation each figure used is good practice.

**Claims affected.** E-01, E-05, E-08.

**What would close it.** A particle table: size, depth, orientation, defects, preparation.

## Topic 6: Supplementary material, data and code

**What the paper does.** Data on reasonable request; packages named; Figures S1-S6, Table S1, Notes 1-2 referenced.

**What standard practice requires.** Deposited data and analysis code.

**Assessment.** Gap. The supplement was not available with the preprint, so EELS, depth simulations, the filtering control and acquisition parameters cannot be checked.

**Claims affected.** A-02, A-03, B-01, B-02, B-03, D-01, F-06.

**What would close it.** Post the supplement, raw 4D-STEM data, masks and registration parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Processing steps repeatable | not enough detail to tell | Topics 1, 2 |
| P-3 | Unprocessed beside processed | not enough detail to tell | D-02, E-09; Topic 2 |
| P-4 | Robust to processing choices | not enough detail to tell | D-01, F-08 |
| P-5 | Uncertainties and calibration | departs | E-06, E-07, F-03; Topic 4 |
| P-6 | Controls or nulls | not enough detail to tell | D-01, F-01 |
| P-7 | Alternatives tested | departs | D-03, D-04, F-09 |
| P-8 | Particle count and trends | departs | E-01, E-08; Topic 5 |
| P-9 | Selection rule for examples | departs | A-01; Topic 5 |
| P-10 | Conclusions match results | departs | E-08, G-01 |
| P-11 | Internal consistency | departs | E-01, E-04, F-04, D-02 |
| P-12 | Dose, thickness, depth resolution | departs | C-05; Topic 1 |
| P-13 | Point-defect contrast calibrated | departs | D-04 |
| P-14 | Filter validated on ground truth | not enough detail to tell | D-01; Topic 2 |
| P-15 | Strain reference and noise floor | departs | F-03, F-09; Topic 3 |

## Effect on verdicts

No verdict changed.
