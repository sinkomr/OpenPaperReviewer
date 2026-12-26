# Phase 5: methods

## Topic 1: detection threshold

**What the paper does.** Protocol A: d_IQ is the mean of the ten largest distances on the I-Q circle; threshold where the fit exceeds the baseline by 5 % (pp. 5, 16, 19). Protocol B: max minus min of phase; threshold where A√n_w meets the standard deviation of the lowest points (p. 20).

**What standard practice requires.** A threshold at a stated signal-to-noise ratio or confidence against the measured distribution with no signal [C-009].

**Assessment.** Gap. Both statistics are extrema, so they have a positive bias with no signal and a skewed scatter. Neither criterion is an SNR. The drawn lines do not follow the 5 % rule (C-03).

**Claims affected.** C-01, C-02, C-03, D-01, F-01, G-03.

**What would close it.** Repeated acquisitions at n_w = 0, a phase-referenced estimator (the sine and cosine amplitude at the known phase), and a threshold at a stated false-alarm rate.

## Topic 2: photon-number calibration

**What the paper does.** Room-temperature settings and nominal attenuations, converted by Eqs. (2)-(14).

**What standard practice requires.** In-situ calibration from the circuit's ac-Stark shift [C-011].

**Assessment.** Gap. A possible 2π in Eq. (14), 69 against 93 dB, no uncertainty, although Fig. 1b offers an in-situ handle.

**Claims affected.** A-07 and every n_w value.

**What would close it.** Fit the shift per photon, derive n_a and n_w from it, and propagate the uncertainty.

## Topic 3: controls

**What the paper does.** A circuit-free amplifier calibration with the Ramsey drive at 5.5 GHz, one 4 µs sequence (Fig. 11).

**What standard practice requires.** The claimed gain shown against the same measurement without it, at matched integration time [C-009].

**Assessment.** Partly sound: a control was taken. Gap: it was not repeated at the integration times of the headline thresholds, and its threshold (10 photons in the text, about 0.3 in the figure) cannot be compared cleanly.

**Claims affected.** E-01, E-02, E-04.

**What would close it.** Protocol A at 400 ms with the circuit far detuned.

## Topic 4: comparison with quantum limits and other detectors

**What the paper does.** Compares one W/√Hz number with two photon counters (p. 6).

**What standard practice requires.** A common task and the quantum limit of a linear receiver [C-009, C-010].

**Assessment.** Gap. No limit is computed; the comparison mixes coherent phase-referenced amplitude detection with incoherent counting.

**Claims affected.** D-01, D-02, D-03, E-01.

**What would close it.** Compute the ideal linear-receiver threshold for the same window and photon scale; compare detectors for an unknown-phase signal of finite coherence time.

## Topic 5: consistency and reporting

**What the paper does.** Two protocols, several insets and appendices.

**What standard practice requires.** One value and one definition per quantity [logic].

**Assessment.** Gap. Fig. 4 protocol label, 25/150 ns against 30/250 ns, 400 against 600 ms, Fig. 5 line against caption, axis units, inset colour scales, the K_aq wording, n_q.

**Claims affected.** A-03, A-05, A-06, B-03, F-02, G-03.

**What would close it.** A table of conditions per figure and corrected captions.

## Topic 6: what is sound

Phase-dependent signals are shown in raw form (Figs. 2a, 2b, 2d, 3a, 5a) with clear sinusoids. The 1/t behaviour of the thresholds is shown over more than three decades. Pump-power, probe-frequency, readout-frequency and circuit-drive dependences are documented (Figs. 10, 14-17). The wiring and pulse sequences are given in useful detail.

## Topic 7: data and code availability

No data or code statement. **Gap.** **Claims affected:** all quantitative claims. **What would close it:** deposit of the I-Q records and the threshold script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 7 |
| P-2 | analysis repeatable | departs | C-03, D-01 |
| P-3 | headline uncertainties | departs | C-01 |
| P-4 | calibration uncertainty carried | departs | A-07 |
| P-5 | calibrations described | not enough detail to tell | A-07, B-04 |
| P-6 | matched control | departs | Topic 3 |
| P-7 | protection against expectation | not enough detail to tell | Topic 1 |
| P-8 | ordinary alternatives | departs | E-01, E-03 |
| P-9 | processing described | complies | p. 19, Fig. 2a caption |
| P-10 | raw data shown | complies | Figs. 2, 3a, 5a |
| P-11 | robust thresholds | departs | C-03 |
| P-12 | tier-3 evidence | departs | E-01, E-02 |
| P-13 | second line of evidence | departs | C-06 |
| P-14 | conclusions match results | departs | H-01, G-04 |
| P-15 | values beyond limits | departs | A-05 |
| P-16 | consistent values | departs | Topic 5 |
| P-17 | recomputable numbers | departs | A-03, C-04, D-01 |
| P-18 | figures match text | departs | F-03, F-04 |
| P-19 | separate data in panels | complies | Fig. 3c inset and 12b share data, a repeat the appendix framing implies; colour scales differ (B-03) |
| P-20 | repetitions stated | not enough detail to tell | N given for Fig. 2d and t for Fig. 3; phase points not stated |
| P-21 | effect against noise | departs | C-01, F-01 |
| P-22 | analysis choices disclosed | departs | C-03 |
| P-23 | scatter as expected | not enough detail to tell | floors scatter strongly, no error model (C-01) |
| P-24 | linear quantum limit | departs | E-01 |
| P-25 | detection at stated SNR | departs | Topic 1 |
| P-26 | in-situ photon calibration | departs | Topic 2 |
| P-27 | cross-Kerr consistency | departs | A-03 |
| P-28 | signal coherence time | departs | H-01, H-02 |

## Effect on verdicts

No verdict changed.
