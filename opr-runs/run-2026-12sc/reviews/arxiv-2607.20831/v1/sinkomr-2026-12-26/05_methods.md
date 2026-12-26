# 05 Methods deep-dive

## Topic 1: Ringdown measurement of Q and fr against flux bias

**What the paper does.** 200 flux points over 2 Φ0, calibration tone for |dV/dΦ|, ringdown 42 Hz off resonance, gain and averaging adapted to |dV/dΦ|, low-gain points excluded (p. 4).

**What standard practice requires.** Per-point uncertainties and the fitting procedure for τ and fr (P-2, P-5).

**Assessment.** Sound for the modulation of Q (scatter about 0.01×10⁶, periodic, confirmed by noise fits). Gap: no uncertainties; how fr is extracted is not stated; the fr scatter (about 5 mHz) is the only guide.

**Claims affected.** B-05, C-04.

**What would close it.** State the τ and fr fits and give uncertainties.

## Topic 2: Unbiased reference state

**What the paper does.** Q0 and fr,0 are taken with the SQUID unbiased, Q0 through a separate room-temperature loop (Fig. 1 caption) and with different output settings (Appendix A).

**What standard practice requires.** Reference and biased states through the same chain (P-13, unverified judgement).

**Assessment.** Gap. Q0 (±5 %) sets the zero of RSQ; fr,0 sits 0.3 Hz above every biased fr, three times the flux-dependent swing, and is treated as an offset for fr only. An offset large enough to affect fr could also affect Q0.

**Claims affected.** B-03, B-04, C-02, C-03, C-05.

**What would close it.** Measure the reference through the biased-state chain, for example at the zero-gain bias with a larger drive.

## Topic 3: Equivalent-circuit inference of SQUID impedance

**What the paper does.** Fig. 6 and Appendix A: series RSQ and LSQ in the readout loop, expanded to first order.

**What standard practice requires.** Separation of intrinsic dynamic impedance from output-to-input feedback (P-12) [C-008]; a test of the model against a changed circuit (P-14, unverified judgement).

**Assessment.** The algebra is correct and the approximation RSQ ≪ ω(Lr + LSQ) holds (8 mΩ against 0.95 Ω). Gap: the attribution to the SQUID input is untested, and the filter paragraph is in tension with it.

**Claims affected.** C-01 to C-05.

**What would close it.** Repeat the sweep with a known added resistance or with the filter and compare with the prediction.

## Topic 4: Noise thermometry of the resonance

**What the paper does.** 2.2 h per bias point; per-trace Lorentzian fits; 2σ MAD rejection on Q, fr, Teff and floor; PSD average and refit (p. 6).

**What standard practice requires.** A calibrated coupling with uncertainty (P-3), retained and rejected counts (P-9), and uncertainties on Teff (P-2).

**Assessment.** Eq. (4) reproduces the plotted peaks and the 307 mK expectation; the shielding, battery biasing and EMI precautions are good practice. Gap: Min is unsourced [C-002]; no uncertainty; number of traces (at most about 88 per point) and rejected fraction not given; rejection on Teff can bias it; the flux-noise floor is higher (0.69 against 0.39 µΦ0/√Hz) at the point of higher gain without comment.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** In-situ Min calibration; report counts and the result without rejection.

## Topic 5: Controls for the source of excess noise

**What the paper does.** Compares two bias points; adds a current filter.

**What standard practice requires.** A comparison in which the proposed source is absent (P-4), and a size estimate for back-action (P-11) [C-007].

**Assessment.** Gap. The bias comparison confounds noise source with damping; the filter changes damping and input noise together; its data are not shown.

**Claims affected.** D-03, D-07, E-01, E-02.

**What would close it.** Report force-noise power 4 kB Teff R against bias, repeated and interleaved, and against temperature.

## Topic 6: Consistency and availability

**What the paper does.** Table I, text and appendix quote the constants and changes; no data or code statement.

**What standard practice requires.** Agreement of values (P-8) and availability (P-1).

**Assessment.** Table I, R0, Q0, the calibration sweep (Mfb) and the noise model agree. Gaps: δQ/Q0 and δfr/fr,0 as quoted; 44 nH against 49 nH; unequal axes in Fig. 2b; thermometer location; no data or code.

**Claims affected.** A-03, B-04, B-05, C-04, D-05.

**What would close it.** Corrections and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | Topic 6 |
| P-2 | Uncertainties propagated | departs | Topics 1, 4; C-02 |
| P-3 | Calibrations described | departs | Topic 4; D-01 |
| P-4 | Controls and alternatives | departs | Topic 5; D-03 |
| P-5 | Processing described and robust | not enough detail to tell | Topic 1; C-04 |
| P-6 | Conclusions match results | departs | A-04 |
| P-7 | Two kinds of measurement | complies | A-01, B-01; Teff rests on one (D-02) |
| P-8 | Values agree and recompute | departs | Topic 6 |
| P-9 | Counts and exclusions stated | departs | Topic 4 |
| P-10 | Scatter fits noise | complies | B-01 (no sign of over-smooth data) |
| P-11 | Coupling calibrated, back-action compared | departs | D-01, D-03 |
| P-12 | Feedback separated | departs | C-01 |
| P-13 | Same-chain reference | departs | Topic 2 |
| P-14 | Model tested on changed circuit | departs | C-01, Topic 3 |

## Effect on verdicts

No verdict changed.
