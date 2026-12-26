# Phase 5: Methods deep-dive

## Topic 1: Adaptive Γ1 estimator

**What the paper does.** Two-parameter Bayesian update, τ = c/Γ̂1 with c = 0.1, 30 or 40 probes, prior reset per point (p. 2).

**What standard practice requires.** State prior, readout errors, the reason for c and the resulting precision; Ref. [27] motivates c ≈ 0.51 [C-005].

**Assessment.** Gap. α, β, prior and posterior widths of map points are not given. A Fisher-information estimate (A-02) gives about 60% relative error per point at c = 0.1, N = 30. Sound: the time per estimate, the interleaved frequency check and prior reset keeping points independent.

**Claims affected.** A-02, C-02.

**What would close it.** Repeated estimates at one point; comparison with full decay fits.

## Topic 2: Processing of the telegraph data

**What the paper does.** 1 px Gaussian smoothing, subtraction of the median over time per frequency, band scores, hysteresis and HMM (SM II).

**What standard practice requires.** A baseline that does not contain the signal; decoded states compared with raw data.

**Assessment.** Gap. The median contains the on-level of a state occupied more than half the time. Reconstruction used by this review: the 3704×900 image of Fig. 2(a) embedded in the PDF was converted to darkness (1 − luminance), flipped to put high frequency on top, and box-averaged to 500 rows × 1022 columns. (a) Column means over 4.82–4.87 and 4.71–4.76 GHz with Otsu thresholds: occupancy 0.73 and 0.24, correlation −0.69, direct-count τsw 1.3–1.8 s. (b) The paper's S.2–S.6 on it: ρ = −0.33, 100 switches, upper-state fraction 0.52 (paper: ρ = −0.36, 106 switches, upper state 0.48), τsw 3.9 s (paper 3.59 s). (c) Without median subtraction: ρ = −0.79, upper fraction 0.82, τsw 4.4 s. (d) Two-state full-covariance HMM on the band scores: 3.0 s unsmoothed and 4.5 s smoothed (3.3 and 4.6 s without subtraction). The subtraction therefore changes the populations and ρ, not materially τsw. Limits: colour scale clipped at 20–40 kHz, rendering not the raw array.

**Claims affected.** B-03, B-04, B-05, B-06.

**What would close it.** Redo with an off-signal baseline; publish the array.

## Topic 3: Spectral-diffusion extraction

**What the paper does.** Viterbi tracker with jump penalty, MSD, OU fit, block bootstrap, 27-point grid (SM III).

**What standard practice requires.** A model comparison with discrete jumps (the two regimes of [C-001]); a tracker validated on known input.

**Assessment.** Gap: no discrete-level alternative (C-01); λ unitless and unvalidated, track touches the window edge (C-02). Sound: block bootstrap in place of least-squares covariance, and a reported grid. This review's tracker test on the Fig. 2(b) image (100 rows × 1005 columns, 4.800–4.828 GHz window, 1 px smoothing) gave D = 2.7, 1.15, 0.96, 0.56 MHz² s⁻¹ at λ = 0.15, 0.3, 0.4, 0.8 kHz per MHz (0.48 at 1.5).

**Claims affected.** C-01, C-02, C-03.

**What would close it.** Synthetic-data recovery and an N-state model comparison.

## Topic 4: Cross-study comparison

**What the paper does.** Converts prior diffusivities to a short-time convention and takes a ratio (p. 4).

**What standard practice requires.** Same quantity at comparable lags [C-001, C-002].

**Assessment.** Gap (C-04). The unit conversion is right under σ = 2D√t; the lags differ by about three orders of magnitude and no conversion formula is printed.

**Claims affected.** C-04, C-05, C-06, F-01.

**What would close it.** Downsample the present data to 15 min-equivalent analysis, or measure the same defect slowly.

## Topic 5: Randomized benchmarking and controls

**What the paper does.** Interleaved RB and Γ1, 5 s averages, circular-shift p-value, off-TLS run (p. 5, SM IV).

**What standard practice requires.** Relaxation-limited error per gate tΓ1/3 [C-006]; a control.

**Assessment.** Sound, with limits: one on and one off run at different times; relaxation is a minor share of the error; Fig. S9 labels disagree with the text.

**Claims affected.** E-01 to E-04.

**What would close it.** Alternated on/off operating points and a stated regression slope.

## Topic 6: Selection, replication and availability

**What the paper does.** Shows chosen features from three qubits of Device A and one of Device B.

**What standard practice requires.** How many were screened and how the shown ones were chosen; data and code.

**Assessment.** Gap: no selection rule, no data or code statement.

**Claims affected.** D-01, F-01.

**What would close it.** A screening count and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | Topics 2, 3 |
| P-3 | Uncertainties on estimates | departs | A-02; Topic 1 |
| P-4 | Analysis uncertainty carried | departs | B-03, C-02 |
| P-5 | Readout calibration stated | departs | Topic 1 |
| P-6 | Null control | complies | E-03; Topic 5 |
| P-7 | Alternatives tested | departs | C-01 |
| P-8 | Processing parameters stated | not enough detail to tell | C-02 (units of λ) |
| P-9 | Processed matches raw | departs | B-04; Topic 2 |
| P-10 | Evidence for novelty | departs | C-04, F-01 |
| P-11 | Discussion follows results | complies | F-02 |
| P-12 | Values consistent | departs | E-04; A-01 time step |
| P-13 | Numbers recomputable | departs | C-05, F-03 |
| P-14 | Sample and selection | departs | Topic 6 |
| P-15 | Scatter against noise | not enough detail to tell | Topic 1 |
| P-16 | Wait-time rule justified | departs | A-02 |
| P-17 | State occupancy against map | departs | B-04 |
| P-18 | Jumps versus diffusion | departs | C-01 |
| P-19 | Like-for-like diffusivity | departs | C-04 |
| P-20 | RB formula and comparison | complies | E-01 |

## Effect on verdicts

No verdict changed.
