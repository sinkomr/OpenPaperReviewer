# Phase 5: Methods deep-dive

## Topic 1: Film structure by XRD

**What the paper does.** Specular scans of 3, 8, 20 nm films (Fig. 1a); three lattice spacings per film in Table I (Sec. II).

**What standard practice requires.** Stated wavelength and method for in-plane spacings, rocking curves or reciprocal-space maps, uncertainties [C-001; C-003].

**Assessment.** Gap. Fringe spacings agree with the nominal thickness of the three films shown. The wavelength, the method for d(001) and d(1-10), and uncertainties are not given; no scan of the 30 or 45 nm film.

**Claims affected.** A-01, A-02, A-04, A-10.

**What would close it.** Reciprocal-space maps for all films with fitted values and uncertainties.

## Topic 2: Transport

**What the paper does.** Normalized resistivity to about 1.62 K for five thicknesses; 50% criterion (Fig. 1b).

**What standard practice requires.** Geometry, current, base temperature, field dependence [C-001; C-003].

**Assessment.** Sound for the existence of transitions at 20 and 30 nm, which show zero resistance. Gap: no geometry or current, no field data, a base temperature that leaves "non-superconducting" films bounded only below 1.6 K, and Tc plotted as zero.

**Claims affected.** A-05, A-09, A-12.

**What would close it.** Measurements to 0.4 K or below with stated geometry.

## Topic 3: Structural relaxation and strain definitions

**What the paper does.** In-plane constants fixed to experiment, c′ and internal positions relaxed (Sec. IV; Tables II, III).

**What standard practice requires.** The same, with one reference lattice and input structures given.

**Assessment.** The procedure is sound and is what earlier studies also did [C-001; C-003]. Gap: three strain definitions (Table I/V, Table II, the 4.7% substrate value), a swapped c′ pair in Table II, wrong (100) strains in Table V.

**Claims affected.** A-02, B-02, D-04, C-03.

**What would close it.** Corrected tables and the input files.

## Topic 4: Phonons and electron-phonon coupling

**What the paper does.** DFPT, 4x4x6 q grid, 16x16x24 k mesh, Gaussian broadening 0.05 Ry (0.06 Ry for 3 nm); no interpolation or convergence test is reported.

**What standard practice requires.** Convergence of frequencies, λ and ω_log with k, q and smearing; minimum frequency over the zone [C-001; C-003]. Both sources used 20 meV smearing, on a coarser 2x2x3 DFPT q grid with Wannier interpolation.

**Assessment.** Gap, and the central one. 0.05 Ry is 0.68 eV, larger than the 0.2-0.45 eV between the flat bands and EF in the strained films. The smearing for the coupling delta functions is not stated. Phonon figures start at zero energy; no branch is seen to leave the frame on the plotted path. A different smearing for the 3 nm film breaks like-for-like comparison.

**Claims affected.** C-01, C-03, C-04, D-01, D-02.

**What would close it.** Convergence study down to about 20 meV smearing, with denser q grids, plotted with negative frequencies visible.

## Topic 5: Tc estimate and µ*

**What the paper does.** McMillan-Allen-Dynes formula with µ* = 0.25.

**What standard practice requires.** A µ* fixed independently, or a band of results [C-001].

**Assessment.** Eq. (3) reproduces Table V within the rounding of λ (sound). µ* is chosen with the compared data in view; the bulk result only requires µ* above about 0.215.

**Claims affected.** D-02, D-06.

**What would close it.** Ab initio µ* and error bars.

## Topic 6: Comparison of theory and experiment

**What the paper does.** Table V and Fig. 8.

**What standard practice requires.** The same numbers in text, table and figure, with all relevant data.

**Assessment.** Gap: Fig. 8(a) experimental points differ from Table V by about 0.5 K; Fig. 8(b) omits a superconducting 46 nm film of the source [C-003].

**Claims affected.** D-02, D-03.

**What would close it.** A corrected figure.

## Topic 7: Availability

**What the paper does.** No data or code statement; no input structures beyond lattice constants.

**What standard practice requires.** Data and inputs deposited or a statement.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit R(T), XRD and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and inputs available | departs | Topic 7 |
| P-2 | Uncertainties stated | departs | Topic 1; A-06, D-02 |
| P-3 | Control comparison | not enough detail to tell | A-11 |
| P-4 | Processing described | not enough detail to tell | Topic 1 |
| P-5 | Evidence matches claim | departs | E-03, C-07 |
| P-6 | Values agree throughout | departs | Topics 3, 6 |
| P-7 | Numbers recomputable | complies | Topic 5 (strain exceptions in Topic 3) |
| P-8 | Films per thickness | departs | A-09 |
| P-9 | Resistive transition evidence | departs | Topic 2 |
| P-10 | Lattice constants and method | departs | Topic 1 |
| P-11 | Convergence | departs | Topic 4 |
| P-12 | Imaginary modes excluded | departs | C-01 |
| P-13 | Independent µ* | departs | Topic 5 |
| P-14 | SOC, U, magnetism | departs | D-08; Topic 4 |

## Effect on verdicts

No verdict changed.
