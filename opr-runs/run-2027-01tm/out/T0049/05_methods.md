# Phase 5: Methods

## Topic 1: Conductance mapping

**What the paper does.** STM at 4.2 K, cleaved at 4 K; dI/dV maps at 1 mV steps from −40 to +39 mV at 0 T and 14 T (p. 15–16, Figs. S5, S6).

**What standard practice requires.** Setpoint, lock-in modulation, pixel size and drift handling stated.

**Assessment.** Dense bias series at two fields is a strength. Gap: setpoint, modulation and pixel size are not given; which cleave each figure comes from is not stated.

**Claims affected.** B-01, B-02, B-04.

**What would close it.** A table of acquisition settings and field-of-view provenance.

## Topic 2: Demodulation and singularity finding

**What the paper does.** Gaussian-filtered demodulation at Q1D with radius 0.33 nm−1 (Eqs. 1–3); windings marked by dots.

**What standard practice requires.** Drift correction from the topograph [C-005]; amplitude shown with phase, since a dislocation is an amplitude zero [C-002].

**Assessment.** Sound: the filter is written down and its variation is shown (ED10), and defect-free controls are shown (ED3). Gap: no amplitude maps, no noise threshold, no edge exclusion, no rule for locating dots, no topograph analysis. With σr ≈ 3 nm on the paper's definition, structure in Fig. 4h below 1.5 nm is the local shape of a filtered field.

**Claims affected.** B-02, B-03, C-07.

**What would close it.** A(r) maps, signal-to-noise at each dot, topograph phase, and dot persistence across filters.

## Topic 3: Scales and figure consistency

**What the paper does.** Scale bars on most STM panels.

**What standard practice requires.** Consistent, calibrated real- and reciprocal-space scales.

**Assessment.** Gap: on the "1 nm−1" bars of ED2c,d the Q1D peak sits at about 2.6 nm−1, while the real-space panels give about 1.0–1.1 nm−1 and the stated 0.78 nm rows imply 1.28 nm−1. The filter radius is quoted on that reciprocal scale. Fig. 4c–g have no scale bars; bias and field for 4e–h are not given. The phase colour bar runs −π to π in Fig. 4 and π to −π in ED4, ED5.

**Claims affected.** B-01, B-06, C-04, C-09.

**What would close it.** Corrected scale bars with the unit convention (cycles or radians) stated.

## Topic 4: Scattering model

**What the paper does.** Two parabolic bands, impurity-level T-matrix with scalar and spin-orbit terms, asymptotic Hankel forms (p. 19–27).

**What standard practice requires.** Symmetry requirements and parameters stated; comparison with a scalar-only model [C-001].

**Assessment.** The model is transparent and analytically tractable. Gap: the spin-orbit term needs spin asymmetry (Eq. 16); parameters are incomplete; no scalar multi-orbital comparison; the rotation formula gives zero (Eq. 48); π/0.44 nm is 7.14 nm−1, not 7.07; 127 × 0.707² is 63.5 meV, not 63.64.

**Claims affected.** C-03, C-05, C-08.

**What would close it.** Full parameter list and code; a scalar control calculation.

## Topic 5: Quantitative analysis and uncertainty

**What the paper does.** Exponential fit of |∇φ| and mapping to tSO/t0.

**What standard practice requires.** Fit function justified by the physics of the singularity, window and uncertainty stated [C-002].

**Assessment.** Gap: see C-06 and C-07. The base of the logarithm in Figs. 4h and ED7 is not stated.

**Claims affected.** C-06, C-07.

**What would close it.** Analysis of the 1/d core anisotropy, or removal of the number.

## Topic 6: Statistics and availability

**What the paper does.** Four samples cleaved 15 times; examples shown; data promised on OSF on publication.

**What standard practice requires.** Counts of defects and windings, selection rule, data and code accessible.

**Assessment.** Gap: no counts; data not yet available; no code statement.

**Claims affected.** B-03.

**What would close it.** Release raw maps and analysis scripts with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on quantities | departs | C-07; Topic 5 |
| P-3 | Length and wavevector scales | departs | Topic 3 |
| P-4 | Defect-free control | complies | B-05 |
| P-5 | Alternatives tested by measurement | departs | C-02 |
| P-6 | Processing described and robust | departs | B-02; Topic 2 |
| P-7 | Evidence proportional to claims | departs | C-02, C-09, D-01 |
| P-8 | Text, equations, figures agree | departs | C-04, C-05, C-06 |
| P-9 | Counts and selection of examples | departs | B-03; Topic 6 |
| P-10 | Amplitude zero shown | departs | B-02 |
| P-11 | Filter width against read scales | not enough detail to tell | Topic 2, Topic 3 |
| P-12 | Structural and setpoint phase separated | departs | B-02, C-02 |
| P-13 | Spectroscopy settings given | departs | Topic 1 |
| P-14 | Scalar routes to dislocations | departs | C-01, A-05 |
| P-15 | Symmetry needed by spin-orbit term | departs | C-03 |

## Effect on verdicts

No verdict changed.
