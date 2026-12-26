# Methods deep-dive

## Topic 1: FFA SWAP spectroscopy and T1 fitting

**What the paper does.** DC bias sets f01; short predistorted net-zero pulses for preparation and readout; 48 delays, 4 ns to 500 µs; exponential fit (p. 2, S1).

**What standard practice requires.** Fit model stated (offset, amplitude), and non-exponential behaviour handled near coherent TLS [C-003].

**Assessment.** Sound in design; gap in disclosure. The fit is called exponential but its offset and amplitude parameters are not stated; shots per delay and the duration of a sweep are not given (the three interleaved experiments of Fig. 2, equal in time and repeated every 9 h, bound it at about 3 h). The frequency step is not stated; 3,000 points over 2.7 GHz imply about 0.9 MHz. Klimov et al. saw T1 jumps on 15-minute scales [C-004], so the duration decides what one sweep averages over. The interleaving of the three experiments every 9 h is good practice.

**Claims affected.** B-01, C-01, A-04.

**What would close it.** Sweep duration, shots per delay, full fit function and example decays.

## Topic 2: Quality filters and selection

**What the paper does.** Keeps fits with χ²r < 20 and T1 uncertainty below T1; tests χ²r < 2 (S2). For Fig. S3 keeps points passing in all eight sweeps.

**What standard practice requires.** Selection rules stated with the number removed, and robustness under a selection that does not depend on the compared value.

**Assessment.** Gap. The fraction removed by the main filters is not stated. The stricter cut removes 8 to 30 % of points, unequally between cycles, so it moves medians toward each other by construction (D-05). The effect of the all-eight-sweeps intersection on D is not quantified.

**Claims affected.** B-04, C-05, D-04, D-05.

**What would close it.** Removed fractions per sweep and filter; masking common frequency intervals instead of cutting on χ²r.

## Topic 3: Distribution statistics

**What the paper does.** KS distance between repeats with a permutation floor of 300 replicates; medians and box plots (S3).

**What standard practice requires.** A null that respects the dependence in the data; a replicate unit matching the claim; uncertainties on differences.

**Assessment.** Sound for repeatability: an empirical floor is better than the independent-sample law, and the ratios 26, 8.3 and 1.4 are large contrasts. Gaps: point-wise permutation ignores correlation between neighbouring frequencies (narrowband step about 17 kHz) [C-001]; die comparison has no qubit-level null (E-01, E-04); no uncertainty on any median or difference.

**Claims affected.** C-06, E-01, E-04.

**What would close it.** Block permutation; regrouping of the six qubits for the die test.

## Topic 4: Controls on setup and device

**What the paper does.** One qubit for Figs. 1–3 over four cooldowns, one of them partial and the last in another refrigerator; six qubits on two dies for Fig. 4.

**What standard practice requires.** Separating a setup change from the effect studied; independent replicates.

**Assessment.** Gap. The only cycle that departs is also the only one in another refrigerator (D-01, D-06). No other device crosses the two setups.

**Claims affected.** D-01, D-06, F-01, F-02.

**What would close it.** Return to the first refrigerator, or carry a reference qubit.

## Topic 5: Internal consistency

**What the paper does.** Values in text, Figs. 2–4 and Tables S1–S2.

**What standard practice requires.** Text and figures agree.

**Assessment.** Mostly sound: spreads, cycle medians and table values recompute. Two die-comparison statements are stronger than the numbers (E-03, E-04).

**Claims affected.** E-03, E-04.

**What would close it.** Rewording to "at most 10 %" and giving all die and repeat distances.

## Topic 6: Availability

**What the paper does.** No data or code statement found.

**What standard practice requires.** Data for the main results, or a stated reason.

**Assessment.** Gap. Q(f) arrays for the 17 + 12 sweeps would let a reader test D-06 and E-01 directly.

**Claims affected.** None changed.

**What would close it.** Release of per-point T1, uncertainty and χ²r.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 6 |
| P-2 | Analysis reproducible from text | not enough detail to tell | Topic 1 |
| P-3 | Same samples and values | complies | Topic 5 |
| P-4 | Numbers recompute | departs | E-03, E-04; Topic 5 |
| P-5 | Figures show what text says | departs | D-02 |
| P-6 | Separate data are separate | complies | C-02; d1 q2 reuse is declared |
| P-7 | Control where effect absent | departs | E-04, F-01 |
| P-8 | Choices fixed in advance | departs | D-06 window choice |
| P-9 | Alternatives measured | departs | D-01 |
| P-10 | Evidence in proportion | departs | F-01 |
| P-11 | Independent lines of evidence | departs | D-01, F-01 |
| P-12 | Conclusions match results | departs | F-02, F-03 |
| P-13 | Processing described | not enough detail to tell | Topics 1, 2 |
| P-14 | Raw data shown | complies | Fig. 1a P1 map |
| P-15 | Robust to processing choices | departs | D-05 |
| P-16 | Replication unit stated | departs | E-04; Topic 4 |
| P-17 | Effect sizes with uncertainty | departs | Topic 3 |
| P-18 | Selection disclosed | departs | Topic 2 |
| P-19 | Scatter as expected | complies | Topic 3 |
| P-20 | Uncertainties stated | departs | Topic 3 |
| P-21 | Uncertainties propagated | departs | Topic 3 |
| P-22 | Calibration described | not enough detail to tell | Topic 1 |
| P-23 | Sweep duration against TLS dynamics | not enough detail to tell | Topic 1 |
| P-24 | Fit adequacy and cut robustness | departs | Topic 2 |
| P-25 | Device difference against qubit scatter | departs | E-04 |
| P-26 | Floor for correlated data | departs | C-06; Topic 3 |
| P-27 | Prior snapshot results compared | not enough detail to tell | F-01 |

## Effect on verdicts

No verdict changed.
