# Methods

## Topic 1: Films and patterning
**What the paper does.** Two growth classes; SEM widths; TEM on two films (p.11).
**What standard practice requires.** A transport–microwave comparison needs both structures to share the film and its processing [C-004 shows that annealing changes R_n].
**Assessment.** Gap: the Al feedline and ground-plane layer is named but its process is not described.
**Claims affected.** A-02, A-03, A-04, A-05.
**What would close it.** A layer-by-layer process flow.

## Topic 2: Transport
**What the paper does.** Four-terminal R(T), R_n at 4 K, logistic midpoint (p.12).
**What standard practice requires.** A stated T_c convention and its sensitivity.
**Assessment.** Sound for the midpoint, with the sensitivity disclosed. Gap: the fit model misses the data by about 4% at 4 K.
**Claims affected.** B-06 (the midpoints of B-01 agree with the data).
**What would close it.** Model-free crossing temperatures.

## Topic 3: Inductance extraction
**What the paper does.** Eight lengths per chip, measured widths, conformal-map C′ and L′_g, C_c from Q_c.
**What standard practice requires.** Coupling and open-end capacitances included or bounded; coupling shifts of a few percent have been neglected elsewhere [C-004].
**Assessment.** Sound: the model was recomputed (C and D frequencies match Fig. 2; Table 1 transport values and ratios follow). Gap: open-end capacitance (≈2–3%) and permittivity (±2%) are outside the error bars, as stated.
**Claims affected.** B-02, B-03, B-11.
**What would close it.** EM simulation, or the resistance-ratio test of Eq. (4).

## Topic 4: Temperature-dependence analysis
**What the paper does.** Baseline-referenced suppression, pure power law or activated MB form, window scan, jackknife.
**What standard practice requires.** The disordered-superconductor work it compares with fits power law plus activated term [C-001].
**Assessment.** The window scan and the statement that no exponent is established are sound. Gap: the additive form is not fitted.

Review refit (calculation by this review). Data: marker centres read from the vector graphics of Fig. 4, median over resonators per temperature; axes calibrated on the gridlines. Model: u = c + MB(T) + A·T^b, with MB from Eq. (8), unweighted least squares, windows from the base temperature. With c + A·T^b alone this reproduces the paper's exponents within 0.1.

| Film | Window end (K) | b, pure power law | rms (kHz) | b with MB, Δ = 1.764kT_c | rms (kHz) | b with MB, Table 2 Δ | rms (kHz) |
|---|---|---|---|---|---|---|---|
| C | 0.30 / 0.40 | 3.09 / 3.79 | 5.0 / 23 | 2.58 / 1.00 (search bound) | 11 / 71 | 2.80 / 2.06 | 7.7 / 26 |
| D | 0.30 / 0.40 | 2.99 / 3.66 | 4.9 / 32 | 2.76 / 2.51 | 0.8 / 13 | 2.67 / 2.14 | 2.3 / 31 |
| E | 0.30 / 0.40 | 3.38 / 3.90 | 4.6 / 26 | 3.12 / 2.67 | 1.7 / 22 | 3.01 / 2.23 | 2.9 / 41 |

So the additive form improves D and E at a fixed weak-coupling gap but not C, and no variant gives one stable exponent. Limits: medians, not individual resonators; kHz conversion uses one frequency per film; only positive suppressions appear in Fig. 4 (in C only one resonator at 0.1 K; dropping that point changes b by less than 0.05).
**Claims affected.** C-02, D-01, D-02, D-03.
**What would close it.** Per-resonator additive fits on the raw frequencies.

## Topic 5: Statistics and uncertainty
**What the paper does.** Error budget for Table 1, χ², AIC, assigned frequency floors.
**Assessment.** Six films are the independent units and the paper calls its statistics descriptive; excess scatter is disclosed. Caveat, stated by the paper: absolute χ²ν values rest on an assigned floor.
**Claims affected.** B-04, B-05, C-04, C-05.
**What would close it.** Measured frequency noise as weights.

## Topic 6: Controls and alternatives
**Assessment.** Films A, B, F give a same-method comparison without the excess at 0.3 K; within-film frequency dependence is tested; TLS has the wrong sign [C-002]. Power independence is shown only as a statement, at base temperature; chip thermometry is not described.
**Claims affected.** C-01, C-07, D-05.
**What would close it.** Power sweeps at 0.3 K; resonators of different frequency on one film.

## Topic 7: Availability
**Assessment.** Gap: data and code on request only; raw sweeps are shown for two resonators.
**Claims affected.** none.
**What would close it.** Deposit frequencies versus temperature, R(T) and the fit code.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code reusable | departs | Topic 7 |
| P-2 | Analysis rewritable | complies | A-01, C-13 |
| P-3 | Consistent samples, values | departs | A-05, C-10 |
| P-4 | Numbers recompute | complies | B-02, C-05 |
| P-5 | Figures match text | complies | C-08, D-08 |
| P-6 | Separate panels, separate data | complies | Figs. 4, 5 differ |
| P-7 | Control without the effect | complies | C-01, Topic 6 |
| P-8 | Alternatives measured | not enough detail to tell | Topic 6 |
| P-9 | Choices fixed or disclosed | complies | B-06 |
| P-10 | Evidence proportionate | complies | no tier-3 claim |
| P-11 | Two methods per headline | departs | temperature results rest on resonator frequencies alone |
| P-12 | Conclusions match results | complies | D-03, B-09 |
| P-13 | Values beyond bests | complies | E-02 |
| P-14 | Processing described | complies | C-02 |
| P-15 | Raw data shown | departs | Supp. Fig. 4 only, no raw temperature sweeps |
| P-16 | Robust to choices | departs | B-01, B-06 |
| P-17 | Independent units stated | complies | B-02 |
| P-18 | Effect sizes given | complies | C-04 |
| P-19 | Scatter fits errors | departs | B-05, C-04 |
| P-20 | Uncertainties carried | departs | B-11 |
| P-21 | Calibrations described | not enough detail to tell | thermometry, SEM scale |
| P-22 | Coupling and open ends | departs | Topic 3 |
| P-23 | Equivalent films shown | departs | A-02 |
| P-24 | Additive fit | departs | Topic 4 |
| P-25 | TLS and granular models | complies | C-09, C-11 |

## Effect on verdicts
No verdict changed.
