# Phase 5: Methods

## Topic 1: T1 decay fitting

**What the paper does.** A single exponential fitted to one trace (Fig. 4a), and 188 repeats over 25 h (Fig. 4b).

**What standard practice requires.** A check that the decay is exponential; where it is not, a model that includes the fast component, for example quasiparticle fluctuations [C-010]. Repeats over time, because T1 fluctuates [C-011].

**Assessment.** Sound: the repeated measurement, which few single-device reports omit at no cost to their headline. Gap: the first points of Fig. 4a lie above the fit (about 0.29 and 0.11 in units of 1e-5, against an rms of 0.07 for the trace). Points digitized from the figure give T1 = 25.0 µs for all delays, 29–30 µs from 3 µs on, 21 µs up to 60 µs and 17 µs up to 40 µs. A two-exponential fit gives about 2–2.5 µs (19 % of the amplitude) and 31 µs, with rms 0.041 against 0.070; one exponential without the first two points does as well (rms 0.042).

**Claims affected.** C-01, C-02.

**What would close it.** Residuals, a two-component or quasiparticle model, delays to several hundred µs, and the raw traces.

## Topic 2: T1 statistics

**What the paper does.** Log-normal fit to the histogram, center 15.5 µs, σ = 0.15 (Fig. 4b).

**What standard practice requires.** A distribution that describes the data, or plain summary statistics, with any excluded fits stated.

**Assessment.** Gap: the 36 digitized bins sum to 188. No value lies below about 13.1 µs, while a log-normal with median 15.5 µs and σ = 0.15 would put about 25 of 188 there; the plotted curve peaks at 15.5 µs (its mode) and puts about 20 there. Sample median is about 16.1 µs and mean 16.6 µs. Successive values are probably correlated, which weakens any counting test. Whether fits were rejected is not stated.

**Claims affected.** C-06.

**What would close it.** State the rejection rule; give median and percentiles; show T1 against time.

## Topic 3: Spectroscopy and Hamiltonian fit

**What the paper does.** Fits Eqs. A.1–A.4 to the spectra; Tables 1, 2.

**What standard practice requires.** Stated free parameters, fitted data and uncertainties.

**Assessment.** Sound: this review diagonalized the Hamiltonian (charge basis ±13; resonator capacitance 634 fF, inferred from the design row, since the paper does not give it). Design parameters give f01 = 4.404 GHz, A = 760 MHz, fr = 8.274 GHz, g/2π = 81 MHz, 2χ/2π = 1.43 MHz; fitted parameters give f01 = 3.231 GHz, A = 796 MHz, fr = 8.077 GHz, g/2π = 42 MHz, 2χ/2π = 0.30 MHz, and f02 meeting the resonator near Φ/Φ0 = 0.479. These agree with Tables 1, 2 and Figs. 2, 3. Gap: no uncertainties; A, g and 2χ are model outputs; A moves by about 50 MHz for a 2 % change in α.

**Claims affected.** B-02 to B-06.

**What would close it.** Fit uncertainties and a direct f12 measurement.

## Topic 4: Comparisons between devices

**What the paper does.** Compares T1, footprint and Qi with [10], [11], [12].

**What standard practice requires.** Comparison at like frequency or as Q = 2πf·T1.

**Assessment.** Gap: Q is about 3.3e5 here (3.23 GHz, median 16.1 µs) against 6.8e5 in [10] (6.61 GHz, 16.3 µs) [C-001]. The footprint ratio 1/3100 agrees with an area of about 1.2e5 µm² read from Fig. 1b of [10] and a loop about 6 µm across; with the coupler of Fig. 1c (about 80 × 25 µm) the ratio is nearer 1/60 than 1/200.

**Claims affected.** A-05, C-03, C-05.

**What would close it.** Quality factors and stated footprint outlines.

## Topic 5: Dephasing and loss diagnosis

**What the paper does.** T2* = 0.52 µs, T2E = 3.4 µs, one trace each; Qi of one resonator.

**What standard practice requires.** Flux and photon-number dependence to identify the dephasing source [C-006]; resonator power dependence.

**Assessment.** Gap: T2E is about a sixth of the 21.5 µs of [10]; the source is not identified; Qi power is not stated, so tanδ = 1/Qi is the total resonator loss at an unstated drive.

**Claims affected.** B-07, C-05, D-02, E-02.

**What would close it.** T2 against flux bias and readout photon number; Qi against power.

## Topic 6: Samples, fabrication and availability

**What the paper does.** One device; process flow in Appendix B; wiring in Appendix C.

**What standard practice requires.** A stated number of devices and access to data.

**Assessment.** Sound: the process flow and wiring are described in useful detail. Gap: one qubit; no structural data on the films from this wafer; no data or code statement.

**Claims affected.** A-01, E-02, E-03.

**What would close it.** More devices and junction sizes; deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 3 |
| P-3 | Uncertainties given | departs | Topics 1, 3 |
| P-4 | Uncertainty propagation | departs | Topic 3 |
| P-5 | Control comparison | departs | C-05 |
| P-6 | Alternatives tested | departs | Topic 5 |
| P-7 | Fitting described | not enough detail to tell | Topic 3 |
| P-8 | Robust to fit window | departs | Topic 1 |
| P-9 | Conclusions match results | departs | E-02, C-04 |
| P-10 | Consistent and recomputable | complies | Topic 3; B-07 |
| P-11 | Figures match text | complies | B-01 to B-03; Fig. 3 caption label aside |
| P-12 | Independent samples stated | departs | Topic 6 |
| P-13 | Exclusions and scatter | not enough detail to tell | Topic 2 |
| P-14 | Exponential decay | departs | Topic 1 |
| P-15 | Repeated T1 | complies | Topic 2 |
| P-16 | Dephasing source | departs | Topic 5 |
| P-17 | Like-for-like comparison | departs | Topic 4 |
| P-18 | Hamiltonian reproduces values | complies | Topic 3 |

## Effect on verdicts

No verdict changed.
