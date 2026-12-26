# Phase 5: Methods deep-dive

## Topic 1: Gap spectroscopy and energy resolution

**What the paper does.** dI/dV at 5 mK base temperature, Vrms = 5 µV, set point −1 mV and 100 pA, resolution stated as better than 20 µeV (p. 8, Fig. 2).

**What standard practice requires.** A fitted electron temperature or broadening from a reference superconductor [C-001, C-002].

**Assessment.** Sound in part: the modulation is small and the flat bottom and sharp gap edge are resolved. Gap: no calibration spectrum, so the instrumental share of the 4.5% floor is not bounded. Thermal population cannot explain it: for Δ = 0.29 meV and kT = 14.6 µeV (170 mK), exp(−Δ/kT) ≈ 2×10^-9. A 20 µeV resolution corresponds to about 3.5 kT at T ≈ 66 mK.

**Claims affected.** A-02, B-02, B-04.

**What would close it.** A reference spectrum with the same tip and wiring.

## Topic 2: Selection and replication

**What the paper does.** Five samples (two high-RRR, three lower-RRR), multiple regions; one representative spectrum per batch; one vacancy pair.

**What standard practice requires.** Counts, spreads and the rule for choosing examples.

**Assessment.** Gap: no counts or distributions of line shape or floor. The line cut of Fig. 2(f) already shows floors of 4.8–6.3% away from vacancies, against 4.5% quoted.

**Claims affected.** A-03, B-01, D-01, D-03.

**What would close it.** A histogram of zero-bias conductance by sample and region.

## Topic 3: Batch comparison as a disorder test

**What the paper does.** Compares two growth recipes (different flux, crucible, maximum temperature) with RRR measured on one unmeasured-by-STM crystal each.

**What standard practice requires.** One variable changed at a time, or local correlation of spectra with defect density.

**Assessment.** Gap: disorder is confounded with batch chemistry. The vacancy densities (0.3%, 3.2%) are a useful local measure.

**Claims affected.** D-03.

**What would close it.** Spectra against local vacancy density within one batch, or irradiation.

## Topic 4: Shoulder analysis

**What the paper does.** Curvature-located shoulder above a two-point linear background (p. 8).

**What standard practice requires.** A stated, repeatable procedure.

**Assessment.** Sound. Re-running it on the plotted curves with a 30–40 µeV smoothing window reproduces the quoted ranges; narrower windows move several points. The smoothing width is not given.

**Claims affected.** C-01, C-02.

**What would close it.** State the smoothing.

## Topic 5: Search for 4×4 charge order

**What the paper does.** Real-space sinusoid fits at calculated q, a noise level from 300 random q, thresholds by injection (p. 8, Fig. 4). Maps at ±0.15 mV with Vrms = 100 µV, set point −10 mV and 1 nA.

**What standard practice requires.** Drift correction before Fourier analysis [C-003]; a lock-in amplitude small against the features imaged; injection that resembles the expected signal.

**Assessment.** Sound: an explicit noise level and an injection test are a clear, quantitative way to report a null. Limits: injected signals are perfectly coherent (at random wave vectors); no drift correction is described; thresholds are not tabulated; 100 µV rms gives a ±141 µV excursion, so each "±0.15 mV" map averages from near zero to near the coherence peak; no gap map was taken. The 4a0 direction is excluded, which is stated.

**Claims affected.** E-02, E-03, E-04.

**What would close it.** Drift-corrected data, injection with finite correlation length, a threshold table, and a gap map.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Spectra and maps deposited or a reason why not.

**Assessment.** Gap. The vector spectra in the PDF allowed several numbers to be checked, which the maps do not.

**Claims affected.** none.

**What would close it.** Deposit spectra, topographs, maps and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline numbers | departs | claims B-01, C-02 |
| P-3 | Resolution calibration | departs | claim A-02; Topic 1 |
| P-4 | Control or positive case | not enough detail to tell | claim E-02; injection test only |
| P-5 | Alternatives tested by measurement | departs | claims B-02, D-03 |
| P-6 | Processing stated and robust | departs (smoothing, drift) | Topics 4, 5 |
| P-7 | Proportionate, independent evidence | departs | claims B-03, C-05 |
| P-8 | Conclusions matched to results | departs for "fully open"; complies for null's limits | claims B-02, E-05 |
| P-9 | Consistency and recomputation | complies | claims A-01, B-05, D-02 |
| P-10 | Replication and selection | departs | claim A-03; Topic 2 |
| P-11 | Floor against broadening | departs | Topic 1 |
| P-12 | Lock-in amplitude on maps | departs | Topic 5 |
| P-13 | Drift and short-range order | departs | claim E-03 |
| P-14 | Gap-map PDW test | departs | claim E-04 |

## Effect on verdicts

No verdict changed.
