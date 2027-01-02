# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and characterization

**What the paper does.** CVT crystals; XRD, core levels, EDS maps, STEM (pp. 22–26). One exfoliated 22 nm flake for transport, checked by AFM.

**What standard practice requires.** Composition, phase and structure established with stated parameters and uncertainties.

**Assessment.** Gap. EDS composition and mapping are sound. The XRD positions do not form one (0k0) family, no wavelength or lattice fit is given, two axis conventions are mixed, and one flake carries all transport results.

**Claims affected.** A-01, A-02, A-03, A-04

**What would close it.** Raw diffractogram with refinement; one axis convention; a second device.

## Topic 2: ARPES acquisition and band identification

**What the paper does.** BL13U, 20–33 eV, 15 meV, 0.2°, 8 K; cuts with hand-drawn guide lines and one second-derivative image; no calculated overlay (pp. 7–8).

**What standard practice requires.** Band assignments from momentum and energy distribution curves, a kz determination, and for Rashba or hourglass claims the degeneracy pattern along named paths [C-001, C-002, C-003]; spin resolution for spin claims [C-007].

**Assessment.** Gap. The data show dispersing bands and an anisotropic constant-energy map, which is sound. The hourglass, Rashba and nodal-line identifications lack the analysis that would establish them. Figs. S4a and S4b contradict each other.

**Claims affected.** B-01, B-02, B-03, B-05, B-06, B-07, B-08

**What would close it.** MDC/EDC fits, kz assignment, overlaid DFT, spin-resolved data.

## Topic 3: Nonreciprocal measurement protocol

**What the paper does.** AC first and second harmonic with two lock-ins; “forward and backward” obtained by shifting the lock-in phase by 180°; DC angle scans (pp. 10–14, 23).

**What standard practice requires.** DC current reversal or second-harmonic detection with linearity in I and B and an angular form matched to the polar axis [C-009].

**Assessment.** Gap. The second-harmonic field reversal (Fig. 3e) is the sound element. A 180° phase shift does not create a reversed current; no current-amplitude or field dependence of R_2ω is shown; Fig. 2e cannot be what it is described as.

**Claims affected.** D-01, D-02, D-06, D-08

**What would close it.** R_2ω(I, B, θ) with linear fits; DC ±I comparison.

## Topic 4: Controls for thermal and geometric signals

**What the paper does.** None reported.

**What standard practice requires.** Estimate or measurement of Joule-heating voltages [C-008], field-tilt calibration (C-009 quotes below 1°), contact permutation.

**Assessment.** Gap. Nernst voltages share the parity and angle dependence of the claimed signal; DC angle scans are exposed to Hall pickup from tilt.

**Claims affected.** D-06, D-09, F-05

**What would close it.** Thickness or gate series; substrate variation; tilt scan; contact swap.

## Topic 5: Hall and multiband analysis

**What the paper does.** Two-band fit to σxy only, with a printed formula whose signs are wrong (p. 9, Fig. S6c–e).

**What standard practice requires.** Joint fit of σxx and σxy (or ρxx and ρxy) with the fitted curve shown on both and uncertainties [C-005].

**Assessment.** Gap. The Hall sign is sound. The fitted densities and mobilities do not reproduce ρxy, MR or R(T).

**Claims affected.** C-05, C-06, C-07, C-08

**What would close it.** Refit and overlay on both tensor components.

## Topic 6: Consistency of scale between measurements

**What the paper does.** R(T) (Fig. 2c), MR (Figs. 2d,e, S6a), ΔMR (Fig. S6f), angle scans (Fig. 3).

**What standard practice requires.** The same quantity agrees wherever it appears.

**Assessment.** Gap, the most pervasive one: MR from R(T) and R(B) differ by an order of magnitude; ΔMR differs by 1000; Figs. 3c and 3d differ about twofold at identical conditions; absolute resistances imply an implausible resistivity; Fig. 3b,c have irregular tick labels.

**Claims affected.** C-02, C-03, D-03, D-07

**What would close it.** Replot all transport data from raw files with units and geometry.

## Topic 7: DFT

**What the paper does.** VASP, PAW, 600 eV, SOC, 8×6×4, WannierTools surface spectra (p. 23).

**What standard practice requires.** Functional and structure stated; invariants for topological statements.

**Assessment.** Largely sound for bulk bands and surface spin splitting. The functional is not stated, no invariant is computed, and no overlay with ARPES is shown.

**Claims affected.** F-01, F-02, F-03, F-04

**What would close it.** State functional; compute indices; overlay.

## Topic 8: Availability

**What the paper does.** Raw data said to be at doi:10.58132/6XKAS5; no code statement.

**What standard practice requires.** Deposited data with an identifier; analysis described.

**Assessment.** A deposit is declared, which is good practice. Its host could not be reached from the review environment, so contents were not inspected.

**Claims affected.** none

**What would close it.** Include fit scripts and lock-in raw files in the deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | not enough detail to tell | Topic 8 |
| P-2 | uncertainties and calibration | departs | A-02, C-07, Topic 6 |
| P-3 | control where effect vanishes | departs | D-06, Topic 4 |
| P-4 | alternatives tested by measurement | departs | D-09, F-05 |
| P-5 | processing described and robust | departs | B-06, Topic 5 |
| P-6 | evidence proportionate to claim | departs | F-05, B-07 |
| P-7 | independent support for headlines | departs | B-01, F-04 |
| P-8 | values beyond established limits | departs | C-02, C-07 |
| P-9 | agreement across text and figures | departs | Topic 6 |
| P-10 | derived numbers recomputable | departs | C-02, C-07 |
| P-11 | figures and axes match text | departs | B-06, D-04, D-05 |
| P-12 | number of devices stated | departs | D-01, Topic 1 |
| P-13 | Rashba degeneracy and offset | departs | B-02 |
| P-14 | hourglass connectivity resolved | departs | B-01, B-05 |
| P-15 | spin polarization measured | departs | B-03 |
| P-16 | 2ω linearity and thermal controls | departs | D-01, D-08, D-09 |
| P-17 | invariant behind topological surface | departs | F-02 |

## Effect on verdicts

No verdict changed in Phase 5.
