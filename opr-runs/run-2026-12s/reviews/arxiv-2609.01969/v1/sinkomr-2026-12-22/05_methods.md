# Phase 5: Methods deep-dive

## Topic 1: X-ray data and density reconstruction

**What the paper does.** 38 keV, 100 K, d > 0.29 Å, high-angle refinement, core-differential Fourier synthesis with model phases (pp. 21–22).

**What standard practice requires.** Reflection statistics, extinction/absorption handling and an estimate of map noise; practice reference C-008 was not opened.

**Assessment.** Gap. Sound: high resolution, R near 1 %, second crystal reported, explicit thermal-motion argument. Missing in the main text: map uncertainty, reflection counts, R_merge.

**Claims affected.** C-01, B-05.

**What would close it.** Error map or difference density; data statistics; a synthetic spherical-atom data set passed through the same pipeline.

## Topic 2: Orbital-model fit

**What the paper does.** Five-parameter angular fit at r0 = 0.25 Å (Eqs. 7–9).

**What standard practice requires.** Identifiable parameters with uncertainties.

**Assessment.** Gap: s is exactly degenerate with na, ne1, ne2 (rank 4 of 5); the ionic c1 is mis-stated; no uncertainties.

**Claims affected.** D-04, D-05, G-01.

**What would close it.** A stated normalisation, or fit of the radial dependence with a fixed electron count; correlation matrix.

## Topic 3: Separation of calculation and measurement

**What the paper does.** Multipole magnitudes and reconstructions in Fig. 4g–k come from DFT/Wannier; Fig. 4a,b are data.

**What standard practice requires.** Model and measured quantities labelled and quantified separately.

**Assessment.** Gap. The caption and text do say that Fig. 4g comes from the symmetry-adapted Wannier formalism; the abstract's 'quantification' and the section title do not carry that distinction, and no experimental electric coefficient is given.

**Claims affected.** E-04, E-06, H-03.

**What would close it.** Multipole projection of the experimental density with uncertainties.

## Topic 4: Polarized-neutron refinement

**What the paper does.** D3 flipping ratios at 300 K, 0.5 T; extinction and displacement parameters from D9; Mag2Pol multipole refinement (pp. 24–25).

**What standard practice requires.** Number of reflections, goodness of fit, parameter correlations, domain population (C-004 shows a field-cooled case).

**Assessment.** Sound in design: independent extinction data, even-l reflections isolate the anisotropic term, correlation of C00 with Z disclosed. Gap: unweighted R_FR only; no chi-square or reflection count; domain fraction not separated from moment.

**Claims affected.** F-03, F-04, F-05.

**What would close it.** Weighted R and chi-square, N, joint refinement including domain fraction.

## Topic 5: Controls and consistency between techniques

**What the paper does.** Two XRD crystals, DFT comparison, XRD and neutrons on CrSb.

**What standard practice requires.** A control where the signal should differ (temperature across TN, isostructural reference).

**Assessment.** Gap for magnetism-related wording; the electric term is expected on both sides of TN by the paper's own crystal-field account. Experiment and theory densities are shown on different scales (C-04).

**Claims affected.** C-04, E-05, H-05.

**What would close it.** Data above TN or on a nonmagnetic isostructural compound; equal-scale comparison.

## Topic 6: Availability

**What the paper does.** v1 has no data or code statement; SI is referenced but not attached to the arXiv posting.

**What standard practice requires.** Structure factors, flipping ratios and analysis code or an equivalent description.

**Assessment.** Gap in v1. The publisher page of the later version states a Zenodo deposit and an SI, which this session could not reach.

**Claims affected.** B-04, B-05, D-05, G-02, H-02.

**What would close it.** Deposit linked from the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, SI availability | departs (v1) | Topic 6 |
| P-2 | Uncertainties stated and carried | departs for VED and fit | D-04, E-06, Topic 1 |
| P-3 | Null or control | departs | Topic 5, B-03, B-04 |
| P-4 | Processing described and robust | not enough detail to tell | C-04, Topic 1 |
| P-5 | Evidence matches claim | departs for some claims | C-03, H-05 |
| P-6 | Internal consistency | departs | B-01, D-02, D-04, G-03 |
| P-7 | Sample numbers and fit statistics | departs | F-02, F-04, Topic 4 |
| P-8 | Density-map noise, extinction | not enough detail to tell | Topic 1 |
| P-9 | Fit identifiability | departs | D-04 |
| P-10 | Domain population independent of moment | departs | F-05 |
| P-11 | Model versus measured kept distinct | departs in abstract | E-06 |

## Effect on verdicts

No verdict changed.
