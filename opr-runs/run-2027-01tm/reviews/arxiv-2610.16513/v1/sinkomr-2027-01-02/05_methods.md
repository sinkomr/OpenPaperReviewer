# Phase 5: Methods deep-dive

## Topic 1: XRD and the a(x, T) model

**What the paper does.** Single-crystal XRD at 100-300 K, five compositions, average of four reflections; Eq. 1 (p. 11-12).

**What standard practice requires.** Uncertainties on a and x and the number of crystals (benchmark [C-007], not opened).

**Assessment.** Sound for the trend: Eq. 1 reproduces the data and the quoted values. Gap: no uncertainty on x or ac, error bars only as max and min of four reflections.

**Claims affected.** A-01 to A-04.

**What would close it.** Per-point uncertainties, x from EDX with error, propagation into ac.

## Topic 2: tr-ARPES momentum metrology

**What the paper does.** Lorentzian MDC fits at 0.19 eV, then Gaussian-convolved exponential fits of δk(t) (p. 13).

**What standard practice requires.** Uncertainties on fitted positions, and tests for pump-induced fields including negative delays and spot or fluence dependence [C-005], [C-006].

**Assessment.** The separation signal is clear. Gap: the midpoint shift (about 4×10⁻⁴ Å⁻¹) is below the stated resolution, has no uncertainty, and no opposite-X̄ or negative-control test. S3d's legend reads δk− − δk+ where the plotted quantity is their mean.

**Claims affected.** C-01, C-03, C-05, C-06.

**What would close it.** Measure both X̄ points; repeat scans; show MDC fits.

## Topic 3: conversion of band shifts into strain

**What the paper does.** Applies the equilibrium ∆k(a) line to pumped data (Fig. S3b).

**What standard practice requires.** A structural probe, or a demonstration that the calibration holds out of equilibrium; and a strain geometry consistent with the pump footprint [C-003], [C-004].

**Assessment.** Gap, and decisive: in-plane strain is clamped over 10 ps, and electron-phonon effects move bands at fixed a in equilibrium [C-001], as non-equilibrium populations may also do.

**Claims affected.** C-02 to C-05, C-07, C-08, D-04.

**What would close it.** Time-resolved diffraction.

## Topic 4: excitation conditions and controls

**What the paper does.** One composition, one temperature, one fluence (incident, 0.5 mJ/cm²).

**What standard practice requires.** Absorbed energy, excitation density, lattice temperature estimate, fluence dependence, and a control where the effect should be absent (benchmark [C-008], not opened).

**Assessment.** Gap: none of these is given. The paper itself names fluence dependence and longer delays as future work.

**Claims affected.** C-08, D-05.

**What would close it.** Fluence series and a normal-insulator sample.

## Topic 5: excited-state DFT and tight binding

**What the paper does.** VCA, PBE, 240 eV, non-self-consistent energy combination; telluride tight binding with x as proxy for a.

**What standard practice requires.** Spin-orbit treatment, convergence, shown band order, δ matched to experiment (unverified judgement, P-21).

**Assessment.** Gap. The total-energy curves are sampled every 0.1 Å (Fig. S8b) to resolve changes of a few mÅ; no precision is stated. The stated Fig. 5c trend differs from the figure.

**Claims affected.** C-09, C-10, D-02, D-03.

**What would close it.** Convergence data, spin-orbit calculation, bands and charge analysis.

## Topic 6: availability and consistency

**What the paper does.** No data or code statement. Small slips: Fig. 3e caption (t < 1.1 ps); S1 caption swaps region colours; S3d legend; Eb-k axis labelled ky in Fig. S2a.

**What standard practice requires.** Deposited data and code (benchmark [C-009], not opened).

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** A repository with delay-resolved spectra and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Same samples and values | departs | B-06; x = 0.35 static vs 0.33 pumped |
| P-2 | Numbers recomputable | complies | A-02, A-03, C-04, C-05 |
| P-3 | Figures match text | departs | D-02; Topic 6 |
| P-4 | Panels show separate data | complies | Figs. 2a, 4c are the same stated high-statistics set |
| P-5 | Control for the effect | departs | Topic 4 |
| P-6 | Alternatives tested by measurement | departs | C-03, C-06 |
| P-7 | Evidence fits claim size | departs | C-04, D-03 |
| P-8 | Independent lines | departs | C-05 |
| P-9 | Conclusions match results | departs | A-04, D-05 |
| P-10 | Values beyond limits | departs | in-plane strain in 1 ps, C-03 |
| P-11 | Processing described | not enough detail to tell | Topic 2 |
| P-12 | Number of samples and runs | not enough detail to tell | Topic 1 |
| P-13 | Effect sizes with uncertainty | departs | C-01, C-03 |
| P-14 | Uncertainty carried through | departs | Topic 1 |
| P-15 | Calibrations described | not enough detail to tell | Topic 2 |
| P-16 | Data and code available | departs | Topic 6 |
| P-17 | Strain geometry | departs | C-03 |
| P-18 | Pump-induced fields | departs | C-06 |
| P-19 | Calibration out of equilibrium | departs | C-02 |
| P-20 | Lattice heating estimate | departs | C-08 |
| P-21 | DFT settings and bands | departs | D-02, D-03 |

## Effect on verdicts

No verdict changed.
