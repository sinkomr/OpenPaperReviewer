# Phase 5: methods deep-dive

## Topic 1: dual-edge time-over-threshold readout
**What the paper does.** Splits one RF line four ways; rising edge at 15 mV or CFD, falling edge at 25 mV; Δt = t_fall − t_rise (p. 3).
**What standard practice requires.** State thresholds and place the method against earlier implementations [C-001] [C-003].
**Assessment.** Sound measurement; the click classes are visibly separated at 8 MHz. Gap: earlier dual-edge readout is not presented as such.
**Claims affected.** B-01, B-05, B-06.
**What would close it.** A comparison paragraph with [19] and later work.

## Topic 2: photon-number (click-number) assignment model
**What the paper does.** Three EMGs, prior weights, Bayes posterior, boundaries, leakage (pp. 4–5).
**What standard practice requires.** Residuals, a stated click model for the pixelated detector, per-class error, validation independent of the fit [C-001] [C-005].
**Assessment.** The boundaries reproduce: curves digitized from Fig. 4a at 400 dpi and refitted (EMG, log residuals, rms 0.004 dex) give b12 = 6.475 and b23 = 9.529 ns with area weights, and a leakage at T = 0.99 of 5.4–6.9×10^-5, close to the plotted 9×10^-5. Gaps: valleys and tails exceed the model (data/model 1.4, 1.5, 4 in 5.5–7.0, 9.2–9.8, 11–12 ns); area ratios A2/A1 = 0.0356 and A3/A2 = 0.0123 do not give the stated μ = 0.12 under a Poisson (0.071, 0.037) or uniform three-pixel model (0.105 and 0.109); per-class figures and event numbers are not given. The refit uses the plotted curves, not the data, so it checks internal consistency only.
**Claims affected.** C-01, C-03, C-04, C-07, C-08, C-09.
**What would close it.** Binned counts, fit parameters, a pixelated click model, leakage per class at several μ.

## Topic 3: arrival-time jitter and delay, edge against CFD
**What the paper does.** Groups events by Δt, fits EMG, reports FWHM and mean delay (p. 5–6).
**What standard practice requires.** Uncertainties, event counts, system response, a threshold scan and a common analogue chain [C-007].
**Assessment.** The large single-photon difference and the CFD delay stability are clear. Gaps: no error bars; n = 3 is a small sample; only one edge level (43 % of the single-photon pulse); the CFD channel alone has an extra amplifier, inverter and high-pass filter; time walk from the previous pulse not isolated.
**Claims affected.** D-01, D-03, D-04, D-06, D-07, D-09.
**What would close it.** Threshold scan on the edge channel with the same chain; previous-pulse sorting; jitter uncertainties.

## Topic 4: pulse characterization
**What the paper does.** 1500 events per n on an oscilloscope without the splitter (Sec. V A, Fig. 7).
**What standard practice requires.** Values with scatter, as given.
**Assessment.** Amplitude and rise time sound. Fall time at n = 3 differs from the text's "constant within uncertainty". The text quotes a 20 mV level for t_fall while the Fig. 1 main panel draws about 25 mV.
**Claims affected.** A-02, A-03, A-04, A-05.
**What would close it.** Fall times per n quoted in the text, and the level labelled in Fig. 1.

## Topic 5: availability and reporting
**What the paper does.** No data or code statement; no r_count, bin width, event numbers, fit parameters or system jitter.
**Assessment.** Gap.
**Claims affected.** C-02, C-07, D-01, D-02.
**What would close it.** Deposit the time-tag data and the analysis script.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis reproducible | departs | Topic 2 |
| P-3 | Uncertainties on quantities | departs | D-01, D-02 |
| P-4 | Propagation | departs | Topic 2 |
| P-5 | System response described | departs | D-02, B-03 |
| P-6 | Control measurement | departs | C-09 |
| P-7 | Alternatives tested | departs | D-04, D-08 |
| P-8 | Processing steps described | not enough detail to tell | Topic 2 |
| P-9 | Robust to processing choices | complies | C-05, C-06 |
| P-10 | Evidence in proportion | departs | E-02 |
| P-11 | Conclusions match results | departs | A-03, E-03, E-04 |
| P-12 | Values consistent | departs | A-02, A-03 |
| P-13 | Numbers recomputable | departs | C-02, C-03 |
| P-14 | Figures match text | departs | A-03, A-05 |
| P-15 | Event numbers stated | departs | Topic 5 |
| P-16 | Effect sizes with uncertainty | departs | D-01 |
| P-17 | Choices disclosed | not enough detail to tell | D-04 |
| P-18 | Scatter fits noise | complies | C-01 |
| P-19 | Beyond established limits | complies | jitter values are ordinary |
| P-20 | Click versus photon number | departs | C-08 |
| P-21 | Per-class, validated error | departs | C-07, C-08 |
| P-22 | Trigger level justified | departs | D-04 |
| P-23 | Same analogue chain | departs | D-03 |
| P-24 | Time walk quantified | departs | D-07 |
| P-25 | Earlier dual-edge work | departs | B-06 |
| P-26 | Fit model justified | not enough detail to tell | C-01 |
| P-27 | Latency measured | departs | E-02 |

## Effect on verdicts
No verdict changed.
