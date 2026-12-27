# Phase 5: Methods

## Topic 1: Structure refinement
**What the paper does.** Two TOF banks refined together in R-3 and R-3m (p. 2-4).
**What standard practice requires.** Parameters and fit statistics for both models.
**Assessment.** Sound; R-3m parameters are not shown.
**Claims affected.** A-03.
**What would close it.** Tabulate the R-3m refinement.

## Topic 2: Bulk magnetization and the anisotropy
**What the paper does.** 500 Oe chi(T), M(H) at 1.8 K, two Curie-Weiss windows, linear 5-7 T subtraction (Fig. 2).
**What standard practice requires.** Demagnetization and alignment statement; Van Vleck term handled consistently in fits.
**Assessment.** Gap. Demagnetization is not mentioned; theta is fitted without removing Van Vleck terms; low-field and high-field anisotropies differ.
**Claims affected.** B-01, B-02, B-03, C-04.
**What would close it.** Correction factors, crystal shape, and chi(T) below 1.8 K.

## Topic 3: Heat capacity
**What the paper does.** Debye fit above 6 K, subtraction, entropy from about 0.055 K.
**What standard practice requires.** A stated low-T extrapolation and, for Er, a statement on the nuclear term.
**Assessment.** Gap. Neither is stated.
**Claims affected.** B-05.
**What would close it.** Give both, or data to lower temperature.

## Topic 4: Crystal-field analysis
**What the paper does.** 16 Stevens parameters fitted by CMA-ES to INS and bulk data (Table II).
**What standard practice requires.** Fit quality, g tensors, spread of acceptable solutions.
**Assessment.** Gap, partly acknowledged: the paper calls the set representative and underconstrained.
This review's independent diagonalization (own Stevens-operator matrices, J = 15/2, g_J = 6/5, field along c or a) gives: site 1 levels 0, 4.23, 6.00, 10.30, 15.66, 17.58, 25.41, 27.82 meV, g (ab, c) = (5.63, 8.24); site 2 levels 0, 3.61, 12.39, 15.31, 52.01, 69.16, 93.62, 106.62 meV, g = (4.81, 5.79). Site-averaged moments at 1.8 K: 7 T c 5.20, ab 4.62 muB; 500 Oe c 0.257, ab 0.148 muB. At 7 T these match the plotted fit curves.
**Claims affected.** C-04, C-05, C-07.
**What would close it.** A constrained refit and independent g values.

## Topic 5: Magnetic diffraction
**What the paper does.** Five (0,0,L) reflections; (1,1,L) and other non-observations (Fig. 4, Note 1).
**What standard practice requires.** Statement of what the reflections determine; scale factor, R factor; limits from noise.
**Assessment.** Gap. No unpolarized Bragg reflection of this k gives interference between the Er1 and Er2 sublattices, so intensities constrain |M1perp|^2 + |M2perp|^2; the collinear stacking implied by k is ++−−, as in Fig. 4e, not simple A-type. Scale factor and R factor are not given. The selection-rule argument for an in-plane component is sound, as is the field and temperature tracking.
**Claims affected.** D-03, D-05, D-06.
**What would close it.** A description that states the sublattice degeneracy, with the scale and R factors.

## Topic 6: Dipolar sums
**What the paper does.** K matrix for one pattern, two moment directions (Sec. IV, Fig. 5).
**What standard practice requires.** Comparison across ordering vectors (Luttinger-Tisza or equivalent) before naming a ground state.
**Assessment.** Numbers sound; scope gap. This review summed one triangular layer with a circular cutoff of 240 lattice constants: E = (C S^2/2) G D(q) G, C = mu0 muB^2/(4 pi kB) = 0.6228 K A^3, S = 1/2, D(q) = sum cos(q.r)(I/r^3 - 3 rr/r^5). At g = (5.5, 8.5): in-plane FM -0.0848 K; c-axis FM +0.405; c-axis stripe -0.0677; 120-degree wavevector c component -0.0858 (a bound). At g = (7.56, 10.7): -0.160, +0.642, -0.107, -0.136. Annealing of classical anisotropic spins on 6x6 and 12x12 periodic cells gave in-plane FM at both g sets (best Ising-c states -0.067 and -0.107 K). Phase 7 repeated these sums and the annealing with separate code.
**Claims affected.** E-03, E-04, E-05.
**What would close it.** Zone-wide analysis with exchange included.

## Topic 7: Availability and uncertainties
**What the paper does.** No data or code statement; uncertainties on lattice, rotation angles, moment; none on TN, gap, g or saturation moments.
**What standard practice requires.** A data statement and uncertainties on headline numbers.
**Assessment.** Gap.
**Claims affected.** none.
**What would close it.** Deposit data and the CEF code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 7 |
| P-2 | analysis reproducible | not enough detail to tell | Topic 4; C-05 |
| P-3 | headline uncertainties | departs | Topic 7; B-02 |
| P-4 | propagation to derived values | departs | D-05, C-04 |
| P-5 | calibration and scale | not enough detail to tell | D-06, B-01 |
| P-6 | effect absent where expected | complies | D-07; Fig. 4b |
| P-7 | alternatives measured | departs | D-03, E-04 |
| P-8 | processing described | complies | B-03; Topic 2 |
| P-9 | raw data shown | departs | C-02 |
| P-10 | robustness to choices | departs | D-05, B-02 |
| P-11 | evidence proportionate | departs | E-04 |
| P-12 | independent evidence | complies | B-04; C-04 |
| P-13 | conclusions match results | departs | E-04, D-03 |
| P-14 | values beyond limits | not enough detail to tell | B-05 |
| P-15 | consistency of values | departs | B-01, C-04 |
| P-16 | recomputable numbers | complies | E-01, E-02 |
| P-17 | figures match text | departs | B-01, C-05 |
| P-18 | separate panels separate data | complies | Figs. 2b and 3f replot one measurement, as intended |
| P-19 | sample numbers | not enough detail to tell | 00_extraction |
| P-20 | fit quality | departs | A-03, C-05, D-06 |
| P-21 | choices disclosed | complies | Note 1 states excluded reflections |
| P-22 | scatter fits noise | complies | Fig. 4 |
| P-23 | nuclear heat capacity | departs | B-05 |
| P-24 | CEF reproduces data | departs | C-05, C-07 |
| P-25 | what reflections constrain | departs | D-03 |
| P-26 | competing dipolar configurations | departs | E-03, E-04 |

## Effect on verdicts
No verdict changed.
