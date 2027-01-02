# Phase 5: Methods deep-dive

## Topic 1: SQUID measurement, noise and calibration

**What the paper does.** A 48 mm magnetometer in the PTB ZUSE room, two digitizers, DAQ noise at least 10 times below sensor noise, test-field calibration from 10 kHz to 4 MHz (p.10–11).

**What standard practice requires.** A noise spectral density and a calibration with uncertainty (core card; sensor noise model in [C-002]).

**Assessment.** Sound in design: the stated floor agrees with the per-bin baseline of Fig. 17 (B-01) and DC coupling is used where it matters. Gap: no spectral density plot, no calibration uncertainty, no calibration below 10 kHz, and no statement that the roll-off is applied.

**Claims affected.** B-01, B-03, E-02.

**What would close it.** Plot the spectral density and the response from 10 Hz to 4 MHz with uncertainties.

## Topic 2: Transduction model

**What the paper does.** Closed spherical shell with eddy currents and two μ(f) choices (p.8–9, App. B).

**What standard practice requires.** A transducer whose response sets the limit is normally checked against a measurement ([C-001] measured a shield response; [C-002] fitted wall noise).

**Assessment.** The model mathematics is sound: the reviewer's independent solution reproduces it (A-06). Gap: no measurement of the response of this room, no uncertainty on T, and material values taken from another room with a stated caveat.

**Claims affected.** A-07, A-08, A-09, E-02.

**What would close it.** Apply known fields with external coils at several frequencies (this tests the real-field problem that the same model solves), or fit wall noise in this room, and propagate a range into the limits.

## Topic 3: Combination and limit setting

**What the paper does.** Matched filter, per-run velocity weights, noise moments from neighbouring frequencies, moment-matched gamma, CLs (p.11–12, App. A).

**What standard practice requires.** Include signal stochasticity [C-006]; verify the distributions; show coverage.

**Assessment.** Largely sound and unusually explicit: the noise–signal cross term and amplitude fluctuations are derived and checked by injection (C-01, E-04). Gaps: gamma shown at one frequency with a shape that does not match an 11-run sum (C-03); the similar-weights argument does not hold across bins (C-04); Eq. (A120) as printed is wrong (C-05); no systematic uncertainty (C-06).

**Claims affected.** C-02 to C-06.

**What would close it.** Toy-experiment coverage at several frequencies using the real weights.

## Topic 4: Candidate search and cuts

**What the paper does.** A 95% global threshold, a width cut, a persistence cut and a shape comparison (p.4–5).

**What standard practice requires.** Signal efficiency of the candidate pipeline characterised with simulated signals, with hardware injections as a check, as in HAYSTAC [C-009].

**Assessment.** The final shape comparison is sound (D-04). Gap: the width cut rejects strong signals (D-02) and no efficiency is given (D-03, D-05).

**Claims affected.** D-02, D-03, D-05, C-07.

**What would close it.** Injection through all cuts; shape fits to rejected clusters.

## Topic 5: Reporting of limits and comparisons

**What the paper does.** Fig. 4 shows a mean line and a band; the text quotes the lowest value and "up to two orders".

**What standard practice requires.** A typical limit with the band defined, and comparisons within the same assumptions.

**Assessment.** Gap: see E-02, E-03, F-05.

**Claims affected.** E-02, E-03, F-05, F-06.

**What would close it.** A table of median limits and band-by-band factors; a noise budget for projections.

## Topic 6: Availability

**What the paper does.** No data or code availability statement.

**Assessment.** Gap: the cuts and weights cannot be reproduced exactly; outlier removal and persistence criteria are not defined.

**Claims affected.** D-02, D-03, C-05.

**What would close it.** Release of the combined spectra and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | analysis reproducible | departs | Topic 6; D-03 |
| P-3 | headline uncertainties | departs | B-01, E-02 |
| P-4 | systematics propagated | departs | C-06; Topic 2 |
| P-5 | calibration described | departs | B-03; Topic 1 |
| P-6 | null or control | not enough detail to tell | D-05; no control room or off-time data; persistence cut used |
| P-7 | protection from expectation | not enough detail to tell | D-02; no blinding statement |
| P-8 | alternatives tested | complies | D-04 for final candidates |
| P-9 | processing described | departs | C-05 |
| P-10 | unprocessed data shown | complies | Figs. 2, 17 |
| P-11 | robust to choices | not enough detail to tell | D-02 |
| P-12 | evidence proportional | departs | E-02, F-05 |
| P-13 | independent evidence | not applicable | single-instrument limit |
| P-14 | conclusions match results | departs | E-02, E-03, F-05 |
| P-15 | values beyond limits | complies | no value beyond established bounds |
| P-16 | consistency | departs | F-01, C-04; otherwise consistent |
| P-17 | numbers recomputable | complies | A-01, A-05; exceptions A-10, C-02 |
| P-18 | figures match text | departs | C-03; Fig. 4 band unlabelled (E-02) |
| P-19 | separate data distinct | complies | no duplicated panels seen |
| P-20 | sample numbers stated | complies | B-02 |
| P-21 | effect sizes, not only thresholds | complies | limits given as curves |
| P-22 | cuts disclosed | departs | D-03; outlier rule |
| P-23 | scatter fits measurement | departs | C-03 |
| P-24 | pipeline efficiency | departs | D-02, D-05 |
| P-25 | stochasticity included | complies | C-01, E-04 |
| P-26 | transduction measured | departs | Topic 2 |
| P-27 | material parameters | departs | A-07 |

## Effect on verdicts

No verdict changed in this phase.
