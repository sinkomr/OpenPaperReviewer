# Methods deep-dive

## Topic 1: Charge sensing, level assignment and filtering

**What the paper does.** rf reflectometry, PCA per run, EM fit of level and transit components, nearest-level assignment, single-sample filter except state 4 (SM App. 5-6).

**What standard practice requires.** Missed events and their effect on the detected statistics are quantified or corrected [C-006].

**Assessment.** Sound: the procedure is described, includes samples taken during jumps, and was run through ten emulations with known rates. Gap: the miss rate on the data is not given; the integration time (5 ms) differs from the emulation, which averages each sample over the full 17.2 ms; the fraction of transit samples is 13 %, 2.6 % and 18 % in the three runs without comment; the time assigned to a discarded sample is not stated.

**Claims affected.** C-01, C-02, C-04, E-01.

**What would close it.** Miss-rate estimate, filter and threshold variations, emulation with the actual detector response.

## Topic 2: Does the observer have the observable

**What the paper does.** Q̂ on edge 1-3 is evaluated from the four-state trajectory (p. 4).

**What standard practice requires.** An inference method demonstrated on data uses only what the stated observer records.

**Assessment.** Gap: the demonstration is an emulation that uses left-dot information.

**Claims affected.** C-06, D-08.

**What would close it.** A measurement channel that labels right-barrier crossings, or a statement that the demonstration uses full information.

## Topic 3: Statistics and independence

**What the paper does.** Binomial and permutation tests, bootstrap of excursions, conservative limits for small counts.

**What standard practice requires.** Independence of the resampled units shown for the data.

**Assessment.** Sound: exact small-count limits at negative bias, the benchmark rate's Poisson uncertainty is carried there, and first-crossing p-values are flagged. Gap: independence rests on an argument valid for ideal sampling; the positive-bias benchmarks have no uncertainty.

**Claims affected.** C-02, C-03, D-02, D-04, D-05.

**What would close it.** Serial correlation of (q, t); block bootstrap.

## Topic 4: Benchmarks and validation

**What the paper does.** Fits a generator to the same trace; compares on emulations.

**What standard practice requires.** A benchmark independent of the data under test, or a statement that it is not.

**Assessment.** Sound: the paper says σΔt is not σ and that the Γ3π3 = K match is by construction. Gap: the generator shares the jump counts (D-07). No equilibrium or zero-bias record is analysed as a null. In the emulations both σΔt and σ̂exc are far below σ.

**Claims affected.** D-06, D-07.

**What would close it.** A zero-bias trace through the same pipeline; fit and estimate on disjoint halves.

## Topic 5: Operating point and run selection

**What the paper does.** Quotes DQD bias 0.855 V, −0.955 V, 0.705 V and 180 mK.

**What standard practice requires.** Voltages at the sample, gate settings and a stability diagram; how runs were chosen.

**Assessment.** Gap. Taken literally, 0.855 V is about 5.5×10⁴ kT at 180 mK (kT ≈ 15.5 µeV) and far above meV-scale charging energies typical of such dots (the latter from background knowledge, not checked). Speculation: it is the source setting before a voltage divider. The text should give the voltage at the device.

**Claims affected.** C-01.

**What would close it.** Divider ratio, stability diagram, list of all runs.

## Topic 6: Availability

**What the paper does.** Points to a GitHub repository.

**What standard practice requires.** Data and code retrievable.

**Assessment.** Not judged: the repository was not opened in this review.

**Claims affected.** E-04.

**What would close it.** An archived release with a DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code identified | not enough detail to tell | E-04; Topic 6 |
| P-2 | Uncertainties on derived values | departs | positive-bias benchmarks; Topic 3 |
| P-3 | Sensor and assignment described | complies | Topic 1 |
| P-4 | Null control | departs | D-03; Topic 4 |
| P-5 | Alternatives tested | departs | C-01, E-01 |
| P-6 | Processing described | complies | Topic 1 (discarded-sample time unstated) |
| P-7 | Robust to processing | departs | C-05 |
| P-8 | Conclusions match results | departs | D-08 |
| P-9 | Values beyond limits | not enough detail to tell | Topic 5 |
| P-10 | Recomputable values | complies | D-04 to D-07; B-06 departs |
| P-11 | Figures match text | complies | D-02 (0.083 against 0.09) |
| P-12 | Independence | departs | C-02 |
| P-13 | Analysis choices disclosed | not enough detail to tell | Topic 5 |
| P-14 | Markov property of detected events | departs | C-02 |
| P-15 | Missed events | departs | Topic 1 |
| P-16 | Positioned against prior estimators | departs | A-01 |
| P-17 | Bounds proven for sampled data | departs | C-03, C-04 |
| P-18 | Observer can form the observable | departs | C-06, D-08 |

## Effect on verdicts

No verdict changed.
