# Phase 5: Methods deep-dive

## Topic 1: ARPES on two terminations

**What the paper does.** Micro-ARPES at 34 eV (20 meV resolution) and laser ARPES at 6.994 eV (1.5 meV), terminations assigned by work function and STM (pp. 5, 14).

**What standard practice requires.** Photon-energy dependence to separate surface from bulk states, since k perpendicular is not conserved [C-015].

**Assessment.** Sound for the two-probe design and the termination contrast. Gap: the kz, orbital and polarization data are all in supplementary figures not supplied; the number of cleaves is not stated.

**Claims affected.** A-03, C-03, C-04, D-03.

**What would close it.** Supply the supplement; state samples and cleaves.

## Topic 2: Processing and presentation

**What the paper does.** Second derivatives for the flat bands, Fermi-Dirac division (Fig. 4c), composite-looking panel (Fig. 2d,e).

**What standard practice requires.** Parameters stated; composites marked.

**Assessment.** Gap. No derivative or smoothing parameters; an unexplained rectangle in Fig. 2d,e; dividing resolution-broadened data (20 meV) by a bare Fermi-Dirac function gives unreliable values within about 20 meV of EF (the upturn in Fig. 4c); no q scale on QPI maps.

**Claims affected.** B-07, C-02, E-02.

**What would close it.** Captions that state processing; raw EDCs; the unmodified panel.

## Topic 3: Widths, gaps and velocities

**What the paper does.** Quotes 5 meV, 30 meV, 76 meV, gaps to 0, vF with ±0.15%.

**What standard practice requires.** Fit model, momentum range, uncertainty and upper limits.

**Assessment.** Gap. Only vF carries an uncertainty. Gaps in Fig. 3h do not match EDC maxima in Fig. 3g.

**Claims affected.** B-02, C-02, D-04, D-06, D-07.

**What would close it.** EDC fits with parameters for every point.

## Topic 4: STM and QPI

**What the paper does.** dI/dV and QPI at 4.2 K with stated set-points.

**What standard practice requires.** QPI compared with a joint or T-matrix density of states [C-014].

**Assessment.** Sound: STS gives a clear independent S/In contrast. Gap: QPI comparison by shape only.

**Claims affected.** B-01 (supported by STS), E-02, E-03.

**What would close it.** JDOS/T-matrix simulation on a common q scale.

## Topic 5: Calculations and topological argument

**What the paper does.** PBE+SOC, Wannier surface Green functions, 5x5x2 k mesh; invariants quoted from reference 12.

**What standard practice requires.** Convergence stated; protection argued for the measured face [C-002].

**Assessment.** Gap: slab/termination model not described; k mesh coarse compared with the 11x11x11 used in [C-001] (no convergence shown); protection not analysed.

**Claims affected.** B-04, B-05, E-01.

**What would close it.** Mirror Chern number and connectivity analysis; convergence test.

## Topic 6: Availability

**What the paper does.** Raw data and codes on request; supplementary information referred to but not posted.

**Assessment.** Gap.

**Claims affected.** All claims marked Cannot Evaluate.

**What would close it.** Post the supplement and deposit data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in repository | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topic 3; D-06 |
| P-3 | Uncertainties stated | departs | Topic 3 |
| P-4 | Uncertainty carried through | departs | D-04 |
| P-5 | Calibration described | not enough detail to tell | EF from Au stated; momentum and STM bias not |
| P-6 | Absent-effect comparison | complies | B-01 |
| P-7 | Alternatives tested | departs | B-05, C-03, D-07 |
| P-8 | Processing described | departs | Topic 2 |
| P-9 | Unprocessed data shown | not enough detail to tell | C-01, C-05 |
| P-10 | Robust to processing | not enough detail to tell | C-02 |
| P-11 | Tier-3 evidence | departs | B-05, C-06, D-07 |
| P-12 | Second independent measurement | complies | B-01, E-03 (TSFB only) |
| P-13 | Conclusions match results | departs | D-05, A-02 |
| P-14 | Values against benchmarks | departs | D-05 |
| P-15 | Same values everywhere | departs | B-02 |
| P-16 | Numbers recompute | departs | D-06 (vF complies, D-04) |
| P-17 | Figures show what text says | departs | B-07, E-01 |
| P-18 | Panel is one measurement | not enough detail to tell | B-07 |
| P-19 | Number of samples | departs | Topic 1 |
| P-20 | Disclosed choices, scatter | not enough detail to tell | Topic 3 |
| P-21 | kz dependence and bulk bands | not enough detail to tell | D-03 |
| P-22 | CD at several photon energies | not enough detail to tell | D-12 |
| P-23 | QPI against JDOS | departs | E-02 |
| P-24 | Invariants guarantee states on face | departs | B-05 |
| P-25 | Degeneracy allowed by symmetry | departs | D-07 |

## Effect on verdicts

No verdict changed.
