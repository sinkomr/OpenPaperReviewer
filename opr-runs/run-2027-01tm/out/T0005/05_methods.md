# Phase 5: Methods deep-dive

## Topic 1: Growth and sample characterisation

**What the paper does.** PLD of a Sr2Ta2O7 target at 620 C, 1e-7 mbar O2 (Sec. II.1); XRD, phi scan, RSM, XRR (Fig. 1, S1).

**What standard practice requires.** Composition and valence for a metastable Ta4+ phase [C-009]; a statement of sample count.

**Assessment.** Sound for epitaxy and thickness. Gap: no composition, valence, octahedral-rotation (half-order reflections) or sample count. The ablation paragraph is printed twice.

**Claims affected.** A-01, E-04.

**What would close it.** XPS, RBS/EDS, half-order reflections, number of films measured.

## Topic 2: Where the current flows

**What the paper does.** Treats all conduction as that of a 19 nm film on SrTiO3.

**What standard practice requires.** For oxide films on SrTiO3 grown in reducing conditions, a control that excludes substrate conduction [C-003, C-001].

**Assessment.** Gap, and the largest one. No bare-substrate, insulating-substrate, back-contact or thickness control. Sheet resistance at 2 K is 0.105 Ohm per square. Substrate thickness is not stated; taking 0.5 mm (assumption) and mobility 1e4 cm2/Vs, that sheet resistance needs only n = 1/(R e mu t) = 1/(0.105 x 1.6e-19 x 1 m2/Vs x 5e-4 m) = 1.2e23 m^-3 = 1.2e17 cm^-3 in the substrate, within what vacuum annealing near 650 C is reported to provide [C-001], if the mobility is that high. The Hall angle is only 0.019 at 7 T, so a single electron channel would not reproduce the Hall data; substrate conduction would have to act together with a compensating channel.

**Claims affected.** B-02, B-05, C-01, C-03, C-06, E-01, E-02, E-03, E-04.

**What would close it.** The same growth on LSAT or GdScO3; a bare SrTiO3 substrate through the same thermal and pressure cycle.

## Topic 3: Transport analysis

**What the paper does.** Tensor inversion, two-band fit (Eqs. 4-6), power-law fits of MR, Kohler plot, Eq. (2) simulation.

**What standard practice requires.** Fits overlaid on the measured components with uncertainties; parameters that reproduce the data.

**Assessment.** Gap. The plotted parameters give MR(7 T, 2 K) = 4600% and rho_yx = 5.9 nOhm m against 1870% and 0.8 (C-07). Symmetrisation, contact geometry, fit ranges and alpha are not stated. The dMR/dB axis reads "10^-3 T^-1" while MR slopes at 7 T are of order 500 % per T (5 T^-1); the d rho/dT axis is labelled T^-1 rather than K^-1. The text cites Figs. S3 for the fits shown in S2 and Fig. 2(e, f) for panels (d, e).

**Claims affected.** C-06, C-07, C-08, C-10, B-06, B-07.

**What would close it.** Parameter table, model curves on rho_xx and rho_yx, code or data.

## Topic 4: Statistics and uncertainty

**What the paper does.** Error bars on n in Fig. 4(d); none on MR, rho, lattice parameter or exponents.

**What standard practice requires.** Stated origin of error bars; sample-to-sample variation.

**Assessment.** Gap. One film; n_e/n_h differences of 1% are read against n error bars of about 1% each.

**Claims affected.** C-08, B-07.

**What would close it.** Fit covariance and a second film.

## Topic 5: Density functional theory and Berry curvature

**What the paper does.** VASP GGA+U+SOC for energies and bands; Quantum ESPRESSO plus Wannier90 for Berry curvature (U and SOC not stated for it).

**What standard practice requires.** Symmetry-consistent topological diagnostics [C-004].

**Assessment.** Total energies and bands: described adequately and plausible. Berry curvature: symmetry-forbidden values (D-03). Only one U value.

**Claims affected.** D-03, D-04, E-04.

**What would close it.** Symmetrised Wannier model, degenerate-subspace treatment, Berry phase around the line, U dependence.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A statement of where data and inputs are.

**Assessment.** Gap.

**Claims affected.** C-07.

**What would close it.** Deposit raw transport data, fit code and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topic 3; B-06 |
| P-3 | values agree everywhere | departs | C-10, D-04, A-05 |
| P-4 | derived numbers reproducible | departs | C-07, B-03; C-02 complies |
| P-5 | figures readable, units | departs | Topic 3 |
| P-6 | panels show different data | complies | Figs. 2-4 compared |
| P-7 | null comparison | departs | Topic 2 |
| P-8 | alternatives tested | departs | E-01, E-03 |
| P-9 | tier-3 evidence strength | departs | E-04, B-07 |
| P-10 | independent measurements | departs | E-01, E-02 |
| P-11 | conclusions match results | departs | E-03, E-05 |
| P-12 | values beyond limits | departs | D-03, B-02 |
| P-13 | processing described | departs | Topic 3 |
| P-14 | unprocessed data shown | complies | Figs. 2(b), 3(a), 4(a) |
| P-15 | robustness to processing | not enough detail to tell | Topic 3 |
| P-16 | sample number | departs | Topic 1 |
| P-17 | effects against uncertainties | departs | C-08 |
| P-18 | spread plausible | not enough detail to tell | Topic 4 |
| P-19 | uncertainties given | departs | Topic 4 |
| P-20 | uncertainties propagated | departs | C-06 |
| P-21 | instrument calibration | not enough detail to tell | Topic 1 |
| P-22 | substrate conduction excluded | departs | Topic 2 |
| P-23 | fit reproduces data | departs | C-07 |
| P-24 | Kohler with n(T) | departs | C-05 |
| P-25 | Berry curvature and symmetry | departs | D-03 |
| P-26 | rotation observed | departs | Topic 1 |

## Effect on verdicts

No verdict changed in Phase 5.
