# Phase 5: Methods deep-dive

## Topic 1: parametric gain and its calibration

**What the paper does.** A two-pump-photon process couples |e,0⟩ and |f,1⟩ (p.2). ggain is set from the Stark shift of the g-e line (SI V.A) and checked against time-domain traces (Figs. 2, S8).

**What standard practice requires.** An independent check of the calibrated rate; this one has it.

**Assessment.** Sound in the main: traces over two decades of ggain agree with simulation. Gaps: three readout contrasts are free per trace (p.31), and Eq. (S79) gives twice the width that two pump photons allow.

**Claims affected.** A-03, A-04, B-01, B-03, B-05, B-06.

**What would close it.** Correct Eq. (S79) and overlay the full simulation on Fig. S7.

## Topic 2: relaxation measurement, steady state and leakage

**What the paper does.** Fits single exponentials to |f⟩ and |g⟩ decays (Fig. 3) and compares time constants with a Lindblad simulation (Fig. S9).

**What standard practice requires.** For a driven, multilevel system, comparison of steady-state populations and a measure of leakage, as well as time constants. This is the reviewer's judgement; no outside benchmark was verified.

**Assessment.** Gap. The reviewer solved Eqs. (S80)-(S81) with Table S2 values (4 transmon levels, 2 cavity levels). The solution reproduces the paper's time constants (0.99, 1.47, 2.99 ms at 48, 65, 133 kHz; paper about 1.0, 1.5, 3). At 133 kHz it ends with f at 0.54, g at 0.44, h at 0.013. Fig. 3d ends near f = 0.12 ± 0.03 (end level −1.90 mV, g −2.37 mV, f +1.2 mV). Table S3 also contradicts the statement that exponential and 1/e times differ little.

**Claims affected.** C-07, C-09, C-10, E-02.

**What would close it.** Level-resolved readout against pump duration.

## Topic 3: coherence and slow drift

**What the paper does.** Interleaves all measurements over four days and compares the average with 84 single runs (Fig. S10).

**What standard practice requires.** Reporting both, and a time series of the drifting parameter.

**Assessment.** Reporting both is sound. No time series of qubit frequency or pump power is shown, and per-run fits are noisy, with a bias visible at low gain.

**Claims affected.** D-03, D-04, D-05, D-06, D-07.

**What would close it.** Fitted frequency and pump power per run.

## Topic 4: gate benchmarking

**What the paper does.** Quotes one fidelity per gain from RB (Fig. 4c).

**What standard practice requires.** Decay curves and the protocol; the method takes the error from the fitted decay [C-006].

**Assessment.** Gap: no curves, sequence numbers, gate decomposition or definition of F. The drive frequency under the Stark shift is not stated.

**Claims affected.** E-02, E-03, E-04, E-05.

**What would close it.** Publish curves, protocol and drive settings.

## Topic 5: ancilla simulations

**What the paper does.** Simulates parity and GKP stabilizer readout with loss and gain only (SI VI).

**What standard practice requires.** Compared schemes get the same number of repetitions, and each claimed improvement is shown against the same scheme without the gain.

**Assessment.** The single-shot backaction comparison is sound. The three-repetition comparison is against one undriven measurement, and the GKP Vp reduction is not improved by gain (Fig. S14b). Dephasing and thermal excitation are left out, as the paper says.

**Claims affected.** G-01, G-05, G-06, G-07.

**What would close it.** Equal-repetition undriven curves; measured parameters with dephasing and thermal excitation.

## Topic 6: statistics, availability and samples

**What the paper does.** One device; uncertainties are one standard deviation of fits; data and code on request.

**What standard practice requires.** A public archive and a statement of how uncertainties were obtained.

**Assessment.** One device is normal for a demonstration and bounds what can be said about reproducibility. Shots per point and the origin of uncertainties are not stated. Data are only on request.

**Claims affected.** None changes verdict.

**What would close it.** Deposit traces and simulation scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code and analysis detail | departs | Topics 4, 6 |
| P-3 | Consistent values | departs | B-01, G-07 |
| P-4 | Recomputable numbers | departs | C-10; Table I ratios agree |
| P-5 | Figures match text | departs | C-04, D-06, G-06 |
| P-6 | Separate data in panels | complies | Figs. 2, 3, S3, S4 show distinct traces |
| P-7 | Effect-absent comparison | complies | C-01 |
| P-8 | Expectation bias | not enough detail to tell | interleaving stated; no other measure |
| P-9 | Alternatives measured | departs | C-07, C-08 |
| P-10 | Evidence in proportion | complies | headline claims, A-01, F-01 |
| P-11 | Independent evidence | complies | Stark shift and time traces |
| P-12 | Conclusions match results | departs | G-01, G-02, G-03 |
| P-13 | Values beyond limits | not applicable | none found |
| P-14 | Processing described | departs | E-02; readout processing unstated |
| P-15 | Raw traces shown | complies | Figs. 3d, 3f |
| P-16 | Robust to fit form | departs | C-09, C-10 |
| P-17 | Sample size stated | complies | one device; 84 runs |
| P-18 | Effect sizes with uncertainty | complies | Table I |
| P-19 | Analysis choices disclosed | not enough detail to tell | D-04, D-07 |
| P-20 | Scatter fits noise | not enough detail to tell | D-06 |
| P-21 | Uncertainty stated | departs | C-05 has values; method of estimate unstated |
| P-22 | Uncertainty propagated | departs | ggain carries statistical error only, B-03 |
| P-23 | Calibration described | complies | B-03 |
| P-24 | Pump-frequency selectivity | departs | B-05, B-06 |
| P-25 | Steady state and leakage | departs | C-07, B-02 |
| P-26 | RB protocol | departs | E-03 |
| P-27 | Simulation against steady state | departs | C-07 |
| P-28 | Equal resources in comparisons | departs | G-05, G-06 |

## Effect on verdicts

No verdict changed.
