# Phase 5: Methods deep-dive

## Topic 1: Samples and devices

**What the paper does.** Melt-grown single crystals (p. 2), with composition and phase cited to [42]. The number of crystals, their dimensions, contacts and orientation are not given.

**What standard practice requires.** Each figure tied to a stated sample and geometry, and composition given where transport is sensitive to it [C-003].

**Assessment.** Gap. Fig. 5 shows rho at 2 T and 2 K below the zero-field residual value of Fig. 1a, which is not explained for one device.

**Claims affected.** A-01, A-05, D-04.

**What would close it.** A sample table with contacts, orientation and dimensions, and rho(T) of the device used for the angle sweeps.

## Topic 2: Two-band Hall analysis

**What the paper does.** Fits antisymmetrised rho_xy to 8.5 T (Fig. 1c).

**What standard practice requires.** Joint constraint by rho_xx or rho(0), with uncertainties.

**Assessment.** Gap. The parameters give rho(0) about 80 times too small (A-05). The antisymmetrisation is sound practice.

**Claims affected.** A-05, A-06, A-07, B-08, B-09.

**What would close it.** A joint conductivity-tensor fit.

## Topic 3: Magnetoresistance and crossover field

**What the paper does.** MR for B perpendicular and parallel to I to 14 T, derivative analysis for the perpendicular case, Bc from two lines.

**What standard practice requires.** Stated fit windows and uncertainties; a free intercept when testing proportionality; comparison with the model's prediction [C-005].

**Assessment.** The MR measurements and derivative analysis are clear. Gap in the scaling test.

**Claims affected.** B-02, B-08, B-09, B-10.

**What would close it.** Bc with error bars and a sample series.

## Topic 4: Planar Hall and AMR processing

**What the paper does.** Averages +B and -B, discusses cos^2 pickup (p. 5), fits Eqs. (1) and (2).

**What standard practice requires.** Raw and processed traces, all fit terms, and consistency between the transverse and longitudinal anisotropy [C-009].

**Assessment.** The symmetrisation idea is sound and the traces at 2 K are clean. Gaps: unexplained offsets, a phase shift at 200 K, and amplitudes three times apart.

**Claims affected.** D-02, D-04, D-07.

**What would close it.** Fit functions, offsets and raw data.

## Topic 5: Separating anomaly and orbital contributions

**What the paper does.** Argues from angular shape, field law, parametric plot and model.

**What standard practice requires.** A test that responds differently to the two mechanisms [C-010, C-011, C-012], and a current-jetting check for longitudinal geometry [C-012].

**Assessment.** Gap.

**Claims affected.** E-02, E-03, E-04, E-05, F-01.

**What would close it.** Fermi-level or disorder series, and an orbital-only multiband calculation.

## Topic 6: Modelling

**What the paper does.** Two-node Boltzmann calculation with OMM and Berry curvature, numerical, Lorentz force and tilt omitted (pp. 8-10).

**What standard practice requires.** Stated parameters and an overlay in physical units.

**Assessment.** The formalism is written out in detail and the sign change agrees with earlier theory [C-007]. Gap: no parameters, normalised units, 0-1 T against 2-14 T, one typographical error (C-09). The code is not available and the calculation was not reproduced in this review.

**Claims affected.** C-03, C-05, C-07, C-08, E-06, E-07, E-08.

**What would close it.** Parameters, code, and model curves against the data.

## Topic 7: Availability

**What the paper does.** No data or code statement; supporting information "available from the author".

**What standard practice requires.** Deposited data and an attached supplement.

**Assessment.** Gap.

**Claims affected.** B-04.

**What would close it.** Deposit both.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 1, 6 |
| P-3 | Control without effect | departs | claim E-04 |
| P-4 | Alternatives tested by measurement | departs | claims B-09, E-04 |
| P-5 | One value everywhere | departs | claims B-02, D-04 |
| P-6 | Numbers recompute | departs | claims A-05, B-05, D-03 |
| P-7 | Figures match text | departs | claims D-07, E-08 |
| P-8 | Separate panels, separate data | not enough detail to tell | 2 K and 10 K traces of Fig. 4c overlap closely, as expected physically; no duplication established |
| P-9 | Evidence in proportion | departs | claims E-04, F-01 |
| P-10 | Subtraction steps stated | departs | Topic 4 |
| P-11 | Samples identified | departs | Topic 1 |
| P-12 | Uncertainties and fit quality | departs | claims B-08, D-05 |
| P-13 | Hall parameters versus rho | departs | claim A-05 |
| P-14 | Mobility-fluctuation prediction | departs | claims B-08, B-10 |
| P-15 | PHE equals AMR anisotropy | departs | claim D-04 |
| P-16 | Orbital AMR excluded | departs | Topic 5 |
| P-17 | Current jetting and contacts tested | departs | claim C-01, Topic 5 |
| P-18 | Quantitative model comparison | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
