# Phase 5: Methods deep-dive

## Topic 1: Circuit construction and its model point

**What the paper does.** 4×4 board, listed components and tolerances, grounded boundary replicas, 4.94 kHz, γ = 1 (Sec. III, Methods, SM S1).

**What standard practice requires.** Match of components to the model and attention to component spread and losses [C-001].

**Assessment.** Sound construction: the wiring in S1 reproduces the intended Laplacian and an independent nodal model reproduces the paper's calculated impedances (1.9 Ω rms). Gap: inductor series resistance is not given. γ = 1 makes the matrix defective, which the main text does not say (SM S1 does).

**Claims affected.** B-01, B-04.

**What would close it.** Measured L, series resistance and C spread; a statement of the exceptional point in the main text.

## Topic 2: Impedance measurement and eigenmode reconstruction

**What the paper does.** Measures all two-point impedances, symmetrizes, and builds J using nominal boundary shunts (Fig. 3).

**What standard practice requires.** A described inversion with its error sensitivity (unverified judgement).

**Assessment.** Gap. Two different measurement set-ups are described (Methods p. 10: one source and a 1470 Ω reference resistor; SM S3: two sources in opposition). The symmetrization and inversion are not described. Near the designed exceptional point eigenvectors are very sensitive to error. The impedance data themselves agree with theory to about 2%.

**Claims affected.** B-03, B-04, B-05.

**What would close it.** One measurement description, the reconstruction algorithm, and an error ensemble.

## Topic 3: Driven response

**What the paper does.** Two phase-locked outputs on one cell, voltage maps at two cells and three inputs (Fig. 4).

**What standard practice requires.** Comparison with a calculation (unverified judgement).

**Assessment.** Sound measurement: the phase reversal and second cell act as controls, and the maps agree with a parameter-free circuit model (rms 0.009–0.026 of the source amplitude, recomputed). Gap: the paper shows no such comparison, no profile against distance, and does not state demodulation, sampling or channel-skew correction.

**Claims affected.** C-01 to C-04, D-03.

**What would close it.** Model overlay or residual maps; acquisition details.

## Topic 4: Statistics, uncertainty and replication

**What the paper does.** One board, no repeats stated, no uncertainties.

**What standard practice requires.** Stated uncertainties and number of repeats.

**Assessment.** Gap, but the qualitative results (which quadrant responds) are far larger than any plausible error, so no verdict depends on it. The mode count in B-05 does.

**Claims affected.** B-05.

**What would close it.** Repeat measurements and a tolerance ensemble.

## Topic 5: Simulations for the generalized model

**What the paper does.** Time evolution for the router (Figs. 5(b), S4, S5); steady state for pattern recognition (Figs. 5(c,d), S6); ideal components.

**What standard practice requires.** Simulate the object that is claimed, with its losses.

**Assessment.** The pattern-recognition solve matches the proposed circuit and its directions reproduce. The router is evolved in time; a solve of the proposed circuit (made here) separates the same outputs but shows no edge accumulation.

**Claims affected.** E-05, E-06, E-07.

**What would close it.** The circuit solve of the router shown in the paper; tolerance study.

## Topic 6: Consistency and availability

**What the paper does.** Figs. 3(c) and SM number rows from the bottom; Fig. 4 labels its y axis with 1 at the top. SM S3 has a garbled sentence on zero eigenvalues ("define G(ω) as the inverse of J(ω) instead"). Sec. I repeats one sentence. No data or code statement.

**What standard practice requires.** One convention; available data.

**Assessment.** Gap, cosmetic apart from availability.

**Claims affected.** none.

**What would close it.** Corrections and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainty and calibration | departs | Topic 4 |
| P-3 | Control where effect absent | complies | claim C-01; Topic 3 |
| P-4 | Alternatives tested | not enough detail to tell | claim D-01 |
| P-5 | Processing described | departs | Topic 2 |
| P-6 | Conclusions match results | departs | claim C-04 |
| P-7 | Independent lines of evidence | departs | claim D-01 |
| P-8 | Consistency across paper | departs | Topic 6; Topic 2 |
| P-9 | Figures show what's said | departs | claim C-04 |
| P-10 | Boards and repeats stated | departs | Topic 4 |
| P-11 | Losses and tolerances | departs | Topic 1 |
| P-12 | Quantitative comparison with calculation | departs | claims B-03, D-03 |
| P-13 | Eigenmode stability | departs | claim B-04; Topic 2 |
| P-14 | Accumulation profile versus source | departs | claim C-04 |

## Effect on verdicts

No verdict changed.
