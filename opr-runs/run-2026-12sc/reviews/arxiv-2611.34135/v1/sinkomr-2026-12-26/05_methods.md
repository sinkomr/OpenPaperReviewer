# Phase 5: Methods deep-dive

## Topic 1: Delay-scan characterization and its TDC reference

**What the paper does.** Scans the laser-clock delay, differentiates the count rate and compares it with a TDC histogram (Sec. II, Fig. 3).

**What standard practice requires.** A reference that does not share the element under test, and confusion probabilities for the discrimination [C-010], [C-003].

**Assessment.** Sound for one against two or more photons: in the released data the one-photon fraction is 0.384 both ways and the minimum between the peaks is about 1 % [C-001]. Gap: the TDC trace is taken through the same front end with the gate bypassed (plot script), its axis is shifted by hand, and no confusion probabilities are given. The plot script also smooths the count rate (Savitzky-Golay, 10 points, third order) before differencing, which the paper does not state; it does not drive the two-photon broadening.

**Claims affected.** B-02, B-04, D-01, D-04, C-07.

**What would close it.** A bypass of amplifier and trigger for the reference; a table of P(m|n); the smoothing stated.

## Topic 2: Latency calibration

**What the paper does.** Photodiode substitution plus reflection measurements (Sec. II).

**What standard practice requires.** Stated reference planes, threshold and uncertainty components [C-002].

**Assessment.** Sound procedure, reproduced to 13.84 to 13.86 ns from the released traces [C-001]. Gap: the ± 0.3 ns has no stated derivation and the threshold convention is not given.

**Claims affected.** B-09, B-10, B-12.

**What would close it.** The uncertainty budget.

## Topic 3: Heralded photon statistics, correction and errors

**What the paper does.** Two signal-arm SNSPDs as two-photon-resolving detectors, POVM correction, g(2) against mean photon number with a simulation (Sec. III, App. B).

**What standard practice requires.** A well-posed unfolding, errors propagated from counts, integration times, heralding rates [C-005], [C-004].

**Assessment.** Sound: an all-click control at matched brightness; the direction of the effect holds raw and corrected. Gaps [C-001]: (i) the correction is a pseudo-inverse of a 5 × 20 matrix; at the highest power it moves g(2) from 0.83 to 0.93; (ii) the error function keeps only the last term of the sum and uses rates as counts, so the error bars in Fig. 4c and the ± 5 % are not meaningful as written; (iii) corrected data lie about 5 % above the simulation at the two highest powers (0.925 against 0.883, 0.809 against 0.775 at the highest), a difference the paper does not discuss; (iv) herald rates, integration times and pump repetition rate are not stated.

**Claims affected.** C-03, C-04, C-09.

**What would close it.** Maximum-likelihood unfolding, Poisson errors from counts, a table of rates.

## Topic 4: Power budget

**What the paper does.** U·I of the supplies (Table I, App. D).

**What standard practice requires.** A budget that adds up, with uncertainties.

**Assessment.** Gap: the total is reproduced, the split between logic and transmission cannot be derived from Table I and appendix D, and the CMOS current (3 ± 1 mA) dominates an unstated uncertainty of about ± 4 mW. The conclusion against 200 mW is unaffected.

**Claims affected.** B-07, B-08.

**What would close it.** A reconciled table.

## Topic 5: Detector characterization

**What the paper does.** Bias scan and calibrated efficiency (App. C, Fig. 6).

**What standard practice requires.** Calibration uncertainty, operating point, repetition rate and device geometry [C-005].

**Assessment.** Gap: ± 5 % unexplained; operating bias (42 ± 5 µA in Table I, beyond the 40 µA end of Fig. 6) not discussed; geometry and inductance of the detector not given.

**Claims affected.** A-05, A-06.

**What would close it.** Those numbers.

## Topic 6: Data and code

**What the paper does.** Zenodo deposit with raw time tags and scripts.

**What standard practice requires.** Card C-AVAILABILITY.

**Assessment.** Sound, and it allowed the latency, the ratios and the g(2) values to be recomputed [C-001]. The analysis needs the vendor's TimeTagger software to replay raw streams.

**Claims affected.** none.

**What would close it.** Nothing required.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | complies | Topic 6 |
| P-2 | Uncertainties stated and propagated | departs | B-07, B-09, C-04; Topics 2, 3, 4 |
| P-3 | Controls and alternatives | complies | A-01, C-01, D-02 |
| P-4 | Processing described and robust | departs | C-09; Topics 1, 3 |
| P-5 | Conclusions matched to evidence | departs | C-07, D-04 |
| P-6 | Consistency and recomputation | departs | B-07, C-12, D-03 |
| P-7 | Sample size, scatter, disclosure | not enough detail to tell | Topic 3: one device; integration times unstated |
| P-8 | Confusion probabilities quantified | departs | B-02, D-04; Topic 1 |
| P-9 | Reference independent of circuit | departs | D-01; Topic 1 |
| P-10 | Brightness, efficiency, herald rate | departs | C-03, C-04 |
| P-11 | Like-for-like literature comparison | departs | C-06, C-07 |
| P-12 | Latency definition and comparison | departs | B-09, B-10 |

## Effect on verdicts

No verdict changed.
