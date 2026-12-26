# Phase 5: Methods

## Topic 1: Pulsed time-domain control and readout

**What the paper does.** Readout–pulse–readout cycles, 500 µs integration, 25 ns ramps, 2000–4000 repetitions, conditional probabilities (p. 24–26, ED1–ED3).

**What standard practice requires.** Demonstration of resolved states and lifetimes against readout time, as in the earlier readout work [C-004]; control about two axes and idle coherence for a qubit [C-002] [C-003].

**Assessment.** Readout sound. Gap: no fidelity, no second axis, no Ramsey.

**Claims affected.** E-03, A-01.

**What would close it.** Assignment fidelity; Ramsey and z-rotation sequences.

## Topic 2: Fitting and uncertainties

**What the paper does.** Damped-cosine fits with scaled residuals; f = K/(V0−V_C) (Methods VI, ED7m).

**What standard practice requires.** Stated fit ranges, goodness of fit, and errors that include reproducibility.

**Assessment.** Headline traces refit correctly (106.9 MHz, 26.2 ns; K = 156.6, V0 = 11.285). Gaps: the inverse-detuning fit has reduced χ² ≈ 89; long T2 values come from low-amplitude traces; run-to-run spread of f (about 10 %) is not quoted.

**Claims affected.** B-02, B-03, B-04, C-02.

**What would close it.** Amplitude or goodness-of-fit cuts, χ²-scaled errors, repeated runs.

## Topic 3: Controls and alternatives

**What the paper does.** Flux dependence, two parity manifolds, eight detuning configurations (Fig. 2–4).

**What standard practice requires.** A case where the effect is absent and controls matching what is claimed.

**Assessment.** Sound for the oscillation and its parity dependence. Gap: the charge-qubit comparison is not a separately configured control and the scan does not reach decoupled dots.

**Claims affected.** B-01, C-01, D-05.

**What would close it.** A far-detuned or gated-off outer-dot measurement.

## Topic 4: Model comparison

**What the paper does.** Quasistatic-noise simulations with assumed lever arms and hand-chosen noise (Methods VII, ED10, ED11, Table 1).

**What standard practice requires.** Comparison on the same axes, with parameters measured or fitted and predictions tested on data not used to choose them.

**Assessment.** Gap: visual similarity only.

**Claims affected.** E-01, B-05.

**What would close it.** Overlays of widths, f and T2 with measured lever arms.

## Topic 5: Tuning stability and dataset selection

**What the paper does.** Retunes before every two-dimensional sweep; reports phase and charge jumps; a second tuning is shown for the even manifold only (Methods III, ED9).

**What standard practice requires.** Disclosure of retuning and of the number of devices.

**Assessment.** Disclosed well. One device; how representative traces were chosen is not stated.

**Claims affected.** C-02 (drift limits the equality test).

**What would close it.** Interleaved acquisition.

## Topic 6: Data and code

**What the paper does.** Zenodo deposit of raw data, figure datasets, notebooks, theory code [C-006].

**What standard practice requires.** A public, identified deposit.

**Assessment.** Sound.

**Claims affected.** E-07.

**What would close it.** Nothing needed.

## Procedure of this review's reanalysis

Figure datasets only [C-006]. Fits as in the heading of group B; visibility widths as in the heading of group D. Lever arm α = 0.03 eV/V is the paper's assumption, not a measurement. The widths are sensitive to the metric at about the factor-of-two level for single-dot and outer-pair sweeps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | complies | E-07 |
| P-2 | Analysis reproducible | complies | Topic 2 |
| P-3 | Uncertainties stated | departs | B-03 |
| P-4 | Propagation and model comparison | departs | E-01 |
| P-5 | Calibrations described | not enough detail to tell | Topic 4 |
| P-6 | Absent-effect comparison | departs | B-06, D-05 |
| P-7 | Alternatives measured | complies | B-01, C-01 |
| P-8 | Processing described | complies | Topic 1 |
| P-9 | Robustness and raw data | complies | Topic 6 |
| P-10 | Evidence for tier-3 claims | departs | E-03 |
| P-11 | Conclusions match results | departs | C-02, E-01 |
| P-12 | Consistency across sections | departs | C-02, C-08 |
| P-13 | Numbers recomputable | complies | B-02, B-03 |
| P-14 | Figures match text | departs | D-03 |
| P-15 | Devices, repetitions, selection | not enough detail to tell | Topic 5 |
| P-16 | Scatter against error bars | departs | B-03, B-04 |
| P-17 | Two-axis control | departs | E-03 |
| P-18 | Ramsey coherence | departs | E-03 |
| P-19 | Frequency difference as overlap measure | departs | C-02 |
| P-20 | Quadratic-protection reading of detuning | complies | D-01, D-02 |
| P-21 | Noise model tested independently | departs | B-05, E-01 |

## Effect on verdicts

No verdict changed.
