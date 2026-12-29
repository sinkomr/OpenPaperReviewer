# Phase 5: Methods deep-dive

## Topic 1: ARPES and the emergent band

**What the paper does.** He-lamp ARPES (20 meV, about 0.2°), in situ K dosing, six doses, intensity and symmetrized curvature (Fig. 2a, b; Methods p. 7).

**What standard practice requires.** A claimed narrow band is quantified from the spectra with an uncertainty; [C-001] quotes an ARPES bandwidth this way.

**Assessment.** Gap. Raw intensity is shown next to curvature, which is sound. No EDCs or MDCs, band positions against momentum, bandwidth, curvature-processing parameters, or densities per panel. The computed 8.2 meV width is below the stated resolution.

**Claims affected.** B-03, B-04, C-05, G-01.

**What would close it.** Fitted E(k) with uncertainties for the emergent feature, at higher resolution, including a dose at the magic density.

## Topic 2: The self-consistent calculation and independent recomputation

**What the paper does.** SWMcC 17-layer Hamiltonian with Hartree potential (Methods p. 7; Note 1).

**What standard practice requires.** Stated parameters and convergence checks.

**Assessment.** Sound at the magic density; a gap at high density, and an unstated density axis in Fig. 2d. The review rebuilt the calculation (NumPy): Eqs. S1–S3 and Eq. 2 with the printed parameters, spin-valley degeneracy 4, K = e²d/(ε0 ε⊥) = 0.303 eV per 10^13 cm^-2, neutrality at U = 0, potential zero set by the mean of layers 15–17, kT = 2 meV, Gauss–Legendre radial nodes on 0 to k_cut (26) and midpoint angles (9) over 2π/3 with weight 3. The quadrature rule is the review's choice; Note 1 gives only node counts. Agreement:

- potential profile at 4.72912×10^13 cm^-2: within 0.013 meV on all 17 layers, µ = 0.028908 eV;
- q_c = 0.05132 Å^-1, W_c = 8.218 meV (paper 0.051317, 8.220);
- minimal model: 22.89, -26.58, -104.13, -36.37 eV Å^2; V_c = 0.653, 1.103, 2.206 eV.

Valley-centre energies relative to µ (eV; surface, d1+, d1-):

| n (10^13 cm^-2) | surface | d1+ | d1- |
|---|---|---|---|
| 0 | -0.028 | 0.410 | -0.365 |
| 0.74 | -0.282 | 0.206 | -0.579 |
| 0.8 | -0.298 | 0.194 | -0.592 |
| 2.1 | -0.508 | 0.061 | -0.748 |
| 3.59 | -0.627 | 0.006 | -0.838 |
| 4.45 | -0.695 | -0.017 | -0.887 |
| 4.73 | -0.708 | -0.023 | -0.897 |
| 6.0 | -0.813 | -0.089 | -0.989 |
| 8.1 | -0.955 | -0.168 | -1.111 |
| 8.5 | -0.980 | -0.179 | -1.132 |
| 10.3 | -1.078 | -0.223 | -1.217 |
| 11.5 | -1.164 | -0.266 | -1.293 |

The six open circles of Fig. 2d have the model's energies at n_next ≈ 0, 0.74, 3.6, 8.5, 10.3 and 11.6, but are plotted at 0.5, 1.15, 3.3, 7.5, 9.05 and 10.75. For the five doped points the plotted value equals k_F²/π of the surface-derived band (outer crossing along q_y) in the model: 1.16, 3.31, 7.55, 9.11 and 10.62. The neutral point is not reproduced (1.0 against 0.5). This was found and checked in Phase 7 with a second implementation (composite-midpoint radial grid, 60 nodes, 8 angles).

Cutoff test (U1 in eV):

| n | k_cut 0.18 | 0.24 | 0.30 | 0.35 | 0.45 |
|---|---|---|---|---|---|
| 4.73 | -0.679 | — | -0.678 | — | — |
| 10.3 | -1.050 | — | -1.055 | -1.041 | — |
| 14.0 | -1.885 | -1.239 | -1.235 | -1.234 | -1.232 |

Values at different cutoffs also use different node numbers (26 to 96 radial); at k_cut = 0.18, 104 radial and 18 angular nodes still give -1.885.

**Claims affected.** C-01, C-02, C-03, C-04, F-03; E-01, E-02 confirmed.

**What would close it.** The definition of the equivalent density, with n_next for every point; cutoff convergence at high density.

## Topic 3: Density calibration

**What the paper does.** Matches k_F of the surface-derived band to the model (Methods).

**What standard practice requires.** The measured k_F, its uncertainty and the resulting density; [C-003] calibrates dosing against gating and calculation.

**Assessment.** Gap. The Methods give n_eq as the transferred density of the matching solution, but the plotted model points sit at k_F²/π (Topic 2). Reading Fig. 2b crossings gives 0.047, 0.086, 0.126, 0.139, 0.17 Å^-1 (± about 0.008), whose k_F²/π (0.7, 2.4, 5.1, 6.2, 9.2) agrees with the labels within reading error. At those labels the model's transferred density would be about 1.7, 5.1, 6.8 and 9.2 (×10^13 cm^-2, panels 3 to 6).

**Claims affected.** A-03, C-02.

**What would close it.** Table of k_F, the formula for n_eq, and n_next with uncertainties.

## Topic 4: Sample

**What the paper does.** Growth by the method of [23].

**What standard practice requires.** Thickness and stacking established for the measured area; [C-002] itself notes local variation.

**Assessment.** Gap: no characterization of this film is shown, and the number of samples or positions measured is not given.

**Claims affected.** A-02.

**What would close it.** Characterization of the measured film.

## Topic 5: Selection of the magic state and robustness

**What the paper does.** Selects a state on finite-window bandwidth in an undefined "primary magic region"; does the same per thickness.

**What standard practice requires.** A stated objective and its variation with the control parameter.

**Assessment.** Gap. In a recomputed scan the flat window at N = 17 is narrow (about 4.4 to 5.0×10^13 cm^-2). It also depends on the assumed ε⊥: smallest W(Q = 0.05 Å^-1) is 5.8, 10.4 and 15.1 meV for ε⊥ = 2, 3, 4 (scan 3.5 to 12×10^13 cm^-2 in steps of 0.25, coarse momentum grid). On the reading of Topic 3, the measured panels correspond to n_next of about 1.7 and 5.1 on either side of the window.

**Claims affected.** E-03, F-01, G-01.

**What would close it.** Plot of the objective against density and ε⊥, and the densities of the N = 4–16 states.

## Topic 6: Availability

**What the paper does.** Raw data and code on request.

**What standard practice requires.** Deposited data and code (FAIR principles).

**Assessment.** Gap, minor for the calculation because the Hamiltonian is fully printed.

**Claims affected.** None.

**What would close it.** A repository with raw spectra and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | recomputation detail | complies for 17 layers; departs for N series | Topic 2; F-01 |
| P-3 | uncertainties given | departs | A-03, B-03 |
| P-4 | uncertainty propagation | departs | E-02, Topic 5 |
| P-5 | calibrations described | not enough detail to tell | Topic 3 |
| P-6 | comparison without effect | complies (pristine) | B-01 |
| P-7 | selection safeguards | departs | E-03 |
| P-8 | alternatives measured | departs | B-03, C-04 |
| P-9 | processing described | departs (curvature, energies) | Topic 1 |
| P-10 | raw data shown | complies | B-01, B-02 |
| P-11 | processing robustness | not enough detail to tell | Topic 1 |
| P-12 | tier-3 evidence | departs | G-01 |
| P-13 | independent evidence | departs | C-04, C-05 |
| P-14 | conclusions match results | departs in part | G-01, G-02 |
| P-15 | values beyond limits | departs for gating | G-03 |
| P-16 | consistent values | departs (density axis) | C-02, A-03 |
| P-17 | numbers recompute | complies (model numbers) | Topic 2 |
| P-18 | figures match text | departs in part (panel densities) | C-01 |
| P-19 | separate data differ | complies | Fig. 2 panels differ |
| P-20 | replication stated | departs | Topic 4 |
| P-21 | effect sizes | departs | B-03, B-04 |
| P-22 | choices disclosed | departs | E-03 |
| P-23 | scatter fits measurement | complies: differences are visible and stated | C-03 |
| P-24 | bandwidth from spectra | departs | B-03 |
| P-25 | thickness established | departs | A-02 |
| P-26 | dosing calibration checked | departs | A-03 |
| P-27 | numerical convergence | departs at high density; complies at 4.73 | F-03, E-01 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 revised Topics 2, 3 and 5 and several verdicts (07_verification.md).
