# Phase 5: methods deep-dive

## Topic 1: dual-gate transport and symmetry line

**What the paper does.** One Hall bar, maps of Rxx, Rxy at fixed B; P-Q chosen by reflection symmetry of sigma_xy with gate scales adjusted (Sec. II.A; SI C; Figs. S2-S5).

**What standard practice requires.** Stated geometry, conversion to conductivity, and a documented way of locating the symmetric condition.

**Assessment.** Sound. Raw maps, the conversion formula with r = 3 and the optimisation residual are all shown; dense gate steps.

**Claims affected.** A-01, A-02, A-03, B-01 to B-05.

**What would close it.** Optional: per-surface densities from oscillation frequencies, and an Rxx cut along P-Q.

## Topic 2: density calibration and what it can test

**What the paper does.** Fits n = a(Y - Y_CNP) to the transitions sigma_xy = (j + 1/2) e^2/h on P-Q (SI C, Fig. S6), then quotes nj and alpha~_j from intercepts on the same line (p.8).

**What standard practice requires.** A comparison with theory should use a quantity not fixed by the calibration.

**Assessment.** Gap. Positions of resolved transitions on P-Q are fixed by level degeneracy eB/h, so nj = 12 eB/h and alpha~_j = eB/2h are built in.

**Claims affected.** D-04, D-06, D-07, D-08.

**What would close it.** An energy-sensitive measurement of the gap at u = 0.

## Topic 3: k.p calculation

**What the paper does.** Eight-band kdotpy with BIA and non-axial terms, linear V(z), no self-consistency, adjusted EP and offset (SI D).

**What standard practice requires.** Stated parameters and the sensitivity of small splittings to them.

**Assessment.** Sound for the symmetry statements. Gap for magnitudes: alpha = 0.38 meV is given with no sensitivity to thickness, parameters or potential shape, and self-consistency is dismissed without a shown comparison.

**Claims affected.** C-02, C-07, D-08.

**What would close it.** alpha against thickness and potential profile; splitting with and without BIA.

## Topic 4: two-level model and fit

**What the paper does.** Eq. (6) in energy against k.p (Fig. 4a, b); Eq. (9) in density against data (Fig. 4c).

**What standard practice requires.** A stated mapping between fitted variables, residuals and uncertainties.

**Assessment.** The energy-space test against k.p is sound, with intermediate dV testing parameters fixed at the limits. The density-space step has no derivation, residuals or uncertainty on s.

**Claims affected.** D-01, D-02, D-03, D-05, D-06, D-09.

**What would close it.** Transition densities computed from k.p with self-consistent electrostatics, overlaid without fitted parameters.

## Topic 5: scales that compete with the splitting

**What the paper does.** Uses a single-particle picture; states a k.p broadening of 0.75 meV x B/1 T.

**What standard practice requires.** Comparison of the splitting with broadening and interaction scales.

**Assessment.** Gap. At 0.75 T the stated broadening (0.56 meV standard deviation) is comparable with 2 alpha = 0.76 meV, consistent with weak odd plateaus. The Coulomb scale e^2/(4 pi eps0 eps l_B), with l_B = 25.66 nm / sqrt(0.75) = 29.6 nm and eps = 21, is 2.3 meV; interactions are not discussed. This is judgement, not a sourced benchmark.

**Claims affected.** C-07, D-05.

**What would close it.** Activation gaps against B and tilt.

## Topic 6: replication and availability

**What the paper does.** One device; data set cited without an identifier.

**What standard practice requires.** A deposit with an identifier; conclusions worded to the sample count.

**Assessment.** Gap (minor). The symmetry argument is general, so one device supports an existence statement only.

**Claims affected.** E-06.

**What would close it.** DOI for Ref. [27]; a second thickness.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited with identifier | departs | E-06; Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | D-03; Topic 4 |
| P-3 | Uncertainties carried through | departs | A-04, D-03 |
| P-4 | Calibration independent of test | departs | D-04; Topic 2 |
| P-5 | Case without the effect | complies | B-04, E-02 |
| P-6 | Alternatives tested by measurement | departs | C-07, D-05 |
| P-7 | Robust to processing, raw shown | complies | A-02, B-05; Topic 1 |
| P-8 | Evidence proportionate, independent lines | departs | C-07, D-05 |
| P-9 | Conclusions match results | departs | C-08, D-09, E-01 |
| P-10 | Numbers agree and recompute | complies | A-02, D-02, D-07; E-05 |
| P-11 | Number of devices stated | complies | A-01; Topic 6 |
| P-12 | Hybridization identified, quantified | departs | C-07 |
| P-13 | Splitting energy measured | departs | D-04, D-06; Topic 2 |
| P-14 | Interactions considered | departs | C-07; Topic 5 |
| P-15 | k.p splitting sensitivity | departs | C-02; Topic 3 |

## Effect on verdicts

No verdict changed.
