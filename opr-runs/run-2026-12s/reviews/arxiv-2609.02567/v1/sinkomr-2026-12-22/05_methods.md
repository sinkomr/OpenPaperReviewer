# Phase 5: Methods deep-dive

## Topic 1: Structural characterisation
**What the paper does.** Constant-current topographs at several biases, lattice parameter with uncertainty, commensurate-cell assignment (pp. 5-6).
**What standard practice requires.** Calibrated images and a stated cell assignment.
**Assessment.** Sound. Calibration is not described in the main text; island and edge counts are absent.
**Claims affected.** A-02, A-07.
**What would close it.** Overview images and edge-orientation statistics.

## Topic 2: Edge spectroscopy and dI/dV maps
**What the paper does.** dI/dV spectra at three "rows" and a bulk square; maps at 1.42 V (Fig. 3).
**What standard practice requires.** Stated stabilisation condition; awareness that constant-current data shift peaks, shapes and map patterns, with normalisation or constant-height data [C-003].
**Assessment.** Gap. No set point for spectra, no modulation amplitude, no off-peak map, no normalisation. The first-row/bulk ratio rises from about 0.9 (1.31 V) to 1.6 (1.585 V), although the absolute edge excess is largest near 1.42 V.
**Claims affected.** D-02, D-03, D-04, D-05.
**What would close it.** Normalised or constant-height spectra and maps at several biases on several edges, with a non-zigzag edge as control.

## Topic 3: Numerical differentiation
**What the paper does.** d3I/dV3 obtained by differentiating dI/dV twice (Fig. 3 caption).
**What standard practice requires.** Smoothing and window stated; features checked against noise.
**Assessment.** Gap for the weaker features (1.48, 1.17 V).
**Claims affected.** B-06, D-10.
**What would close it.** Parameters, raw repeats, or direct third-harmonic data.

## Topic 4: Tight-binding model
**What the paper does.** Nearest-neighbour ribbon with DFT-derived couplings, no substrate, identical on-site energies (p. 9).
**What standard practice requires.** Stated Hamiltonian and sign convention; broadened LDOS for comparison; robustness to edge parameters.
**Assessment.** Band positions and edge states reproduce independently (sound). Gap: convention and on-site energy unstated; no edge-potential test; no broadened LDOS comparison.
**Claims affected.** C-02, C-07, D-05, D-10.
**What would close it.** An edge on-site energy from DFT on Pb(111) and simulated dI/dV(x, V).

Method of the independent recalculation: 6 sites per cell, zigzag ribbon 30 cells wide, couplings +0.141 eV (intra) and +0.096 eV (inter) as matrix elements, on-site -2.473 eV (fixed by the -2.17 eV Dirac point); node-resolved LDOS with Lorentzian broadening over 401 ky points; edge test with 60 cells and a shift U on the unpaired arm at both edges. Tunneling matrix elements were taken as equal on all sites.

## Topic 5: Consistency between theory and experiment
**What the paper does.** Assigns features after an unspecified rigid shift (pp. 9-10).
**What standard practice requires.** A stated shift and quantitative comparison.
**Assessment.** Gap: the lower-manifold assignment is loose (midpoints differ by about 0.08 V) and not unique; flat bands unresolved.
**Claims affected.** D-10, D-11, E-02.
**What would close it.** A fitted table of predicted and measured energies with widths.

## Topic 6: Replication, data and supplement
**What the paper does.** One island or edge per panel; no data or code statement; supplement not available to this review.
**What standard practice requires.** Counts of independent edges; accessible data.
**Assessment.** Gap, or not assessable where it may be in the supplement.
**Claims affected.** A-07, D-04, D-08, D-09.
**What would close it.** Counts, deposited spectra and maps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | analysis reproducible | not enough detail to tell | Topics 3, 4 |
| P-3 | uncertainties on energies, lengths | departs (energies) | Topics 1, 5 |
| P-4 | calibration described | not enough detail to tell | Topic 1 |
| P-5 | control without edge peak | departs | D-03, D-04 |
| P-6 | alternatives to edge contrast | departs | D-04 |
| P-7 | processing parameters and robustness | departs | B-06 |
| P-8 | evidence proportional to wording | departs | D-04, C-07 |
| P-9 | independent second line | departs (theory only) | D-04 |
| P-10 | conclusions match results | departs | E-02, C-07 |
| P-11 | internal consistency | departs (island size; "Z(ky)" label) | A-02 |
| P-12 | number of islands, edges | departs | Topic 6 |
| P-13 | selection of shown data | not enough detail to tell | Topic 6 |
| P-14 | stabilisation condition | not enough detail to tell (may be in SI) | Topic 2 |
| P-15 | quantitative TB comparison | departs | D-05, D-10 |
| P-16 | Zak phase implies in-gap state | departs | C-07 |

## Effect on verdicts

No verdict changed.
