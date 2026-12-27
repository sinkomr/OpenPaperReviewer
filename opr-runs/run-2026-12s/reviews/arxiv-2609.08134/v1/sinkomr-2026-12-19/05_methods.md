# Phase 5: Methods deep-dive

## Topic 1: Intensity calibration of the RIXS data (self-absorption and d-d normalisation)

**What the paper does.** Corrects for self-absorption assuming an infinitely thick sample and a pi-polarised outgoing beam (SM S2A, Eqs. 1-4), then scales every spectrum so that the integrated d(3z2-r2) feature (2.85 to 3.5 eV) equals the single-site atomic-model intensity for that angle (SM S2B; Fig. 2 in the SM).

**What standard practice requires.** An angle-dependent intensity calibration with a stated, propagated uncertainty (C-UNCERTAINTY 2 and 3). The self-absorption correction is taken from Wang et al., J. Synchrotron Rad. 27, 979 (2020) [ref. 95 of the paper; not opened by this review].

**Assessment.** Gap. The approach is sensible and the standard candle is a good idea: the d(3z2-r2) line is localised and its angular dependence is calculable. SM Fig. 2 (read at 200 dpi and re-read at 800 dpi in Phase 7) shows corrected data within about +/-0.02 (10 to 15%) of the model, up to about 20% below it at q = +0.5 to +0.52 and 10 to 25% above it at q = -0.45 to -0.38, where the geometry is grazing at the large-|q| end; the correction factor itself is about 1.4 at q = +0.5 and 1.0 at q = -0.5. The same quantity enters nQFI linearly, and no uncertainty from it is in the error bars.

**Claims affected.** A-04, D-01, D-02, E-03, C-08.

**What would close it.** The spread of the d-d ratio in the region |q| > 0.4 stated and carried into the nQFI uncertainty; the same normalisation by a second feature or with the sample rotated about the surface normal.

## Topic 2: Elastic line and phonon subtraction

**What the paper does.** Gaussian fits of a quasielastic peak, phonons at 26 and 61 meV and a multiphonon band, with shared positions and widths and free amplitudes (SM S2C, SM Fig. 3); the remainder is called the spin response and integrated.

**What standard practice requires.** The fit model and robustness of the integrated result to it (C-PROCESSING 1 and 3). Hauke et al. [38] note that finite resolution and a limited frequency range lower the QFI [C-001].

**Assessment.** Gap at the headline momenta. The paper states that the non-magnetic features are separated from the continuum only for 0.12 <~ |q| <~ 0.4 r.l.u. At |q| = 0.48 the continuum lower edge (pi/2) J |sin 2 pi q| is 49 meV and at 0.497 it is 7 meV (calculations for J = 250 meV), inside an elastic line of sigma = 13 meV and the 26 and 61 meV phonons, at 35 meV resolution. A large part of f_Q near q = pi sits at low energy because the weight in the continuum is concentrated at its lower edge (Fig. 3a at q = -0.48 shows the main peak at about 0.07 eV on top of the 61 meV phonon). No alternative fit and no cumulative integral versus an energy cutoff are shown.

**Claims affected.** A-05, D-01, D-02.

**What would close it.** nQFI at |q| >= 0.45 for several fit models, with the phonon amplitude constrained by its q dependence away from the continuum, and the cumulative f_Q as a function of an integration cutoff.

## Topic 3: Theory-assisted projection onto S(q, omega)

**What the paper does.** ED of the RIXS cross section for the EHM on rings up to L = 16 (periodic) at the Cu L3 resonance with Gamma = 0.5 t_h, DMRG of S(q, omega) for L = 128 (open), and the ratio N(q, Gamma) of their energy-integrated intensities, applied to the measured intensity (Eq. 6, App. C, Figs. 2, A1, A2). SM S8 argues that N does not depend on U and V.

**What standard practice requires.** A model-based conversion should be benchmarked against an independent measurement of the same quantity, converged in size, and carry an uncertainty (benchmarks: Jia et al. [85] [C-006]; Ament et al. [61], not opened).

**Assessment.** Sound in design, with gaps in checks. The ED is a full calculation, not only the UCL expansion, and the paper reports N with different Gamma (Fig. A2). Gaps: no size convergence of N (L <= 16, momentum grid 1/16), no interpolation rule between grid points although N changes from 0.65 at q = 7/16 to 1.00 at q = 1/2, an independence argument from the UCL replacement that is outside its range for Gamma = 0.27 eV and spin energies up to 0.8 eV [C-006], no ED at other U and V, a Delta S = 1 projection at q = 0.5 that differs by about 10% between Gamma = 0.5 t_h and 1 t_h (1.14 and 1.03; Fig. A2) before the sum-rule rescaling, whose net effect cannot be computed from the paper, and no independent test in this geometry.

**Claims affected.** C-04, C-06, C-10, D-01, D-03, D-04, F-07.

**What would close it.** ED at larger L, other U, V and Gamma; N on a fine q grid; a check with polarisation-resolved Delta S = 1 data or neutron S(q, omega) on the same compound.

## Topic 4: Absolute scale of the QFI

**What the paper does.** Fixes the total inelastic spin weight over energy loss and the entire Brillouin zone to S(S+1)/3 (p. 4), in one sentence.

**What standard practice requires.** The neutron-scattering protocol of [40] sets the total-moment sum rule of the measured full-zone data [C-003]. The ranges and the treatment of unmeasured regions should be stated.

**Assessment.** Gap in disclosure. Data are shown for |q| from 0.09 to 0.5 only, up to about 0.8 eV, with four-spinon weight at q ~ 0 excluded from the QFI integral while the sum rule includes it. The paper does not say how the zone is completed, so it cannot be said whether the scale comes from the data or the model. nQFI is proportional to the scale: 1.2% moves 6.07 across 6.

**Claims affected.** C-07, C-08, D-01, D-02.

**What would close it.** The steps and ranges used for the scale, with the nQFI recomputed under alternative choices.

## Topic 5: Statistics, uncertainty and internal consistency of the nQFI values

**What the paper does.** Error bars from Poisson statistics propagated through the integral (captions of Figs. 3 and 4). No systematic component.

**What standard practice requires.** An uncertainty with all components [JCGM 100:2008, the benchmark of C-UNCERTAINTY], and values for the same quantity that agree between figures.

**Assessment.** Gap. The nQFI at the zone boundary reads 6.07 +/- 0.39 (q = +0.497), 4.13 +/- 0.33 (q = -0.50) and 6.5 +/- 0.45 (q = -0.48, Fig. 4c), with 2.6 at q = -0.475 in Fig. 3c, so the same 35 K quantity ranges from 2.6 to 6.5 within about 0.03 r.l.u. of the zone boundary, and the +/-q pair differs by 3.8 standard errors. The paper does not state whether the points are separate measurements or what momentum resolution is used for the theory curve.

**Claims affected.** D-01, D-02, D-03, D-04.

**What would close it.** A table of the nQFI points with all uncertainty components, the momentum resolution, and the +q and -q data analysed separately.

## Topic 6: Temperature dependence (220 K)

**What the paper does.** Measures all momenta at 35 and 220 K and four momenta at 35 to 300 K; applies the same projection and normalisation at 220 K (SM S4, S2C).

**What standard practice requires.** Detailed balance must be respected for the integral over positive and negative energy loss (Hauke et al. [38] [C-001]); the model factor should be evaluated at the measured temperature.

**Assessment.** Gap, minor. The projection is for the ground state (Eq. 9); the gain side is subtracted as a constant plus a phonon peak; no theory curve is shown at 220 K. The conclusions that need only a depth of at least 4 at 220 K are supported (E-04).

**Claims affected.** E-03, E-04.

**What would close it.** A finite-temperature N(q, Gamma, T) and the 220 K theory curve with resolution.

## Topic 7: Samples, measurement description, availability

**What the paper does.** One crystal growth described in detail, XRD and Laue characterisation, XAS monitoring of the surface, the geometry and resolution (App. A, B). Data availability: "available on request"; no code statement.

**What standard practice requires.** Data for the main results with an identifier, code or a description to repeat the analysis (C-AVAILABILITY; FAIR principles and the reproducibility manifesto).

**Assessment.** Partly sound. The sample, geometry, resolution and processing steps are described well. The number of crystals and cleaves, counting times and photon numbers are not given, and the points of Figs. 3c and 4c are not tabulated.

**Claims affected.** A-02, D-01.

**What would close it.** A table or repository of the spectra and the nQFI points with counts, and the analysis code.

## Topic 8: The witness itself

**What the paper does.** Applies the QFI criterion with S = 1/2 generator widths and a sum rule over S(q, omega) (Eqs. 2-5; SM S6).

**Assessment.** Sound. The criterion is the published one (Hyllus [C-002], Hauke [C-001]); the single-component normalisation matches the neutron work (Laurell [C-004]); finite resolution gives a lower bound. This is the strongest part of the paper.

**Claims affected.** B-01, B-02, B-03, B-04, B-05.

**What would close it.** Nothing needed.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7; claim D-01 |
| P-2 | analysis reproducible | departs | Topics 4, 7; C-07 |
| P-3 | uncertainty on headline | departs | Topic 5; D-01 |
| P-4 | uncertainty propagated | departs | Topics 1-5; A-04, C-04 |
| P-5 | calibration described | departs | Topic 1; A-04 |
| P-6 | control where effect absent | not enough detail to tell | Topic 3; C-10 |
| P-7 | analysis fixed beforehand | not enough detail to tell | Topics 2, 4; A-06, C-05 |
| P-8 | alternatives tested | departs | D-01, F-05 |
| P-9 | steps described | departs | Topic 4; C-07 |
| P-10 | raw and processed shown | complies in part | Topic 2; A-05 |
| P-11 | robust to processing choices | departs | Topic 2; A-05, C-08 |
| P-12 | evidence for tier 3 | departs | D-02 |
| P-13 | independent lines | departs | F-07 |
| P-14 | conclusions match results | departs | C-10, D-02, F-07 |
| P-15 | values beyond limits | complies | F-01; F-03 |
| P-16 | consistent samples and values | departs | Topic 5; D-05, Q-13 |
| P-17 | numbers recomputable | complies in part | D-05, E-05 |
| P-18 | figures match text | departs | D-01, D-03 |
| P-19 | separate measurements, separate data | not enough detail to tell | Topic 5; D-01 |
| P-20 | number of samples | departs | Topic 7 |
| P-21 | effect size with uncertainty | departs | D-01, D-02, E-03 |
| P-22 | choices disclosed | departs | Topics 2, 4 |
| P-23 | scatter fits measurement | not enough detail to tell | Topic 5; D-01 |
| P-24 | spin-flip extraction supported | departs | C-10; Topic 3 |
| P-25 | calibration over the whole q range | departs | Topic 1; A-04 |
| P-26 | threshold applied correctly | complies | B-01, B-02 |
| P-27 | measured quantity with uncertainty | departs | C-10 |
| P-28 | projection converged and independent | departs | Topic 3; C-04, C-06 |
| P-29 | agreement a test, not a construction | departs | Topic 3; D-03, D-04 |

## Effect on verdicts

No verdict changed.
