# Methods deep-dive

## Topic 1: controls for the cooling mechanism
**What the paper does.** Shows T1 of the first excited manifold across the resonance at one bias (Fig. 2d), and lifetimes at resonance operating points (Figs. 3, 4).
**What standard practice requires.** A comparison with the claimed cause removed at otherwise matched settings (checklist card C-CONTROLS).
**Assessment.** Gap. No TX without cooling at matched Δ and n̄, no TX simulation with and without the exchange, and no narrow resonance feature in Fig. 3a (a broad plateau on the filter side, which falls off at higher drive).
**Claims affected.** C-01, C-02.
**What would close it.** Constant-n̄ detuning cuts through the resonance lines; a master-equation TX model using the fitted g21, κb, T1 and nth with g21 switched off for comparison.

## Topic 2: photon-number calibration
**What the paper does.** Two-parameter two-mode fit to spectroscopy, K-based error, transmission-simulation check (S3).
**What standard practice requires.** An independent calibration with propagated uncertainty (C-UNCERTAINTY).
**Assessment.** Sound in outline. The K-driven error bars are shown. A mismatch of several MHz between δb + 2Δ (Fig. S12, S6) and L (Table S1) at the same nominal bias is unexplained.
**Claims affected.** B-02.
**What would close it.** State ωa for each dataset.

## Topic 3: lifetime measurement and scaling fit
**What the paper does.** Exponential fits with zero offset; unweighted straight-line fit of ln TX over two resonance families and many biases.
**What standard practice requires.** Stated repetitions and hold ranges; per-point device parameters (C-STATISTICS).
**Assessment.** The fit reproduces from digitized data (sound). Scatter (0.4 decade rms) far exceeds error bars and is attributed to bias-dependent parameters; repetitions and hold ranges for the long points are not stated. n̄ and Δ/K are tied along the sampled ray.
**Claims affected.** C-05, C-06, C-07.
**What would close it.** A table per point (flux, L, K, T1, g21, hold range, shots, TX) and one sweep at a single bias.

## Topic 4: click records and readout
**What the paper does.** Threshold counting, interval sweep, Poisson likelihood, inflation for excess scatter, readout-spectrum diagnostics (S4).
**What standard practice requires.** Counting with exposure and interval dependence [C-004].
**Assessment.** Sound. Flip counts reproduce 448 s; the excess scatter in pflip is disclosed and carried into the error.
**Claims affected.** C-03, D-07, D-08.
**What would close it.** Nothing needed for the claims as written; a second cooldown would test stability.

## Topic 5: phase-flip measurement
**What the paper does.** Ramsey with gates at a lower amplitude; cross-check with a second gate at one point (354 ± 45 vs 351 ± 67 ns).
**What standard practice requires.** Comparison with the loss limit using T1 at the same settings (C-UNCERTAINTY).
**Assessment.** Cross-check is sound. The band uses one averaged T1; several points lie above T1/2n̄ and one well below.
**Claims affected.** D-01, D-02, D-03.
**What would close it.** Per-bias T1 and normalised rates.

## Topic 6: availability
**What the paper does.** Data and code on request.
**What standard practice requires.** A public repository (C-AVAILABILITY).
**Assessment.** Gap.
**Claims affected.** None directly.
**What would close it.** Deposit lifetime traces, click records and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | public data and code | departs | Topic 6 |
| P-2 | analysis described enough | complies | Methods; S3, S4 |
| P-3 | uncertainties on quantities | complies | Figs. 3–5 |
| P-4 | uncertainty propagation | not enough detail to tell | Topic 3; C-06 |
| P-5 | photon-number calibration | complies | Topic 2 |
| P-6 | cooling-absent comparison | departs | Topic 1; C-01 |
| P-7 | detuning alternative tested | departs | C-01 |
| P-8 | processing steps stated | complies | S3, S4 |
| P-9 | raw data shown | complies | Figs. 3b, S5, S6 |
| P-10 | tier-3 evidence strength | complies | C-03, C-05; departs for C-01 |
| P-11 | independent lines of evidence | complies | A-01; B-05 weaker |
| P-12 | conclusions match results | departs | C-08, E-03 |
| P-13 | values beyond limits | departs | D-03 |
| P-14 | consistency across sections | departs | B-02 |
| P-15 | recomputable numbers | complies | C-03, C-06, D-04, D-05 |
| P-16 | sample sizes, replication | departs | Topic 3; one device |
| P-17 | selection of operating points | complies | Methods (minimum-n̄ rule) |
| P-18 | scatter against errors | departs | C-05, D-02 |
| P-19 | fixed or reported parameters | departs | Topic 3 |
| P-20 | per-point T1 for limit | departs | D-03 |
| P-21 | idle rate separated by interval sweep | complies | C-03, D-07 |

## Effect on verdicts

No verdict changed.
