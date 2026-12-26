# Methods deep-dive

## Topic 1: Rabi-drive extraction of the Purcell limit

**What the paper does.** Drives Q1 through the readout chain, converts Rabi frequency to decay rate with Γ = Ω²ħω/4P, with P fixed at 4.22 GHz (Sec. III, Fig. 3).

**What standard practice requires.** A delivered power known against frequency, or a bound on its variation [C-001].

**Assessment.** Sound in principle, and the data follow the simulation over about five decades. Gap: flatness of the line is not reported.

**Claims affected.** B-02, B-03, B-04.

**What would close it.** A transfer-function measurement and an error band on T1,P.

## Topic 2: Measured range against simulated range

**What the paper does.** Plots measurement, extraction and simulation together and quotes 4.7–5.9 GHz.

**What standard practice requires.** Stating which part of a quoted range is measured.

**Assessment.** Gap: the qubit reaches 5.664 GHz at most.

**Claims affected.** B-04, D-02.

**What would close it.** Quote the measured span, or measure a higher-frequency qubit.

## Topic 3: Reset characterisation

**What the paper does.** Chevron, two line cuts, single-shot histograms at 100 ns, with and without high-pass filters (Figs. 4, 10).

**What standard practice requires.** Residual against duration around the operating point, shot number and uncertainty [C-007].

**Assessment.** The single-shot comparison with and without reset, including the ground-state control, is sound. Gaps: no fit of the time trace; the envelope quoted does not match the data; shot number and uncertainty are not given; the cooldown comparison changes more than the filters.

**Claims affected.** C-02, C-04, C-05, C-06, C-07, C-08.

**What would close it.** A damped-swap fit and a high-statistics residual against duration.

## Topic 4: Noise-injection dephasing

**What the paper does.** White noise on a coherent tone into each resonator, spin echo, linear fit (Fig. 4(e)) on a separate sample.

**What standard practice requires.** Calibration of the added photon number and comparison of the slope with the dispersive formula [C-002], [C-003].

**Assessment.** The linear response is clear. Gaps: calibration, readout parameters of the sample and the theory comparison are absent; the reset slope is about 23 times the formula.

**Claims affected.** C-09, C-10, C-11.

**What would close it.** Stark-shift calibration and a parameter table for that sample.

## Topic 5: Multi-qubit behaviour

**What the paper does.** Shows a five-site chip; reports one qubit plus a separate dephasing sample.

**What standard practice requires.** Claims about interaction or multiplexing need at least two qubits or a circuit calculation.

**Assessment.** Gap.

**Claims affected.** B-05, C-01, D-02.

**What would close it.** ZZ, exchange, simultaneous readout and reset.

## Topic 6: Uncertainty, statistics, availability

**What the paper does.** Quotes single values without uncertainties; gives no shot numbers and no data or code statement.

**What standard practice requires.** Uncertainties on headline values and a data statement.

**Assessment.** Gap; it matters most for C-06 and C-09.

**Claims affected.** C-06, C-09.

**What would close it.** Uncertainties, shot numbers and deposited traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | Topic 6 |
| P-3 | Calibrations described and propagated | departs | Topics 1, 4 |
| P-4 | Controls where effect absent | not enough detail to tell | C-06, C-08 |
| P-5 | Alternatives tested by measurement | departs | C-07, B-07 |
| P-6 | Processing and fits described | departs | C-02, A-04 |
| P-7 | Conclusions no stronger than results | departs | B-04, D-02 |
| P-8 | Values agree across the paper | departs | A-03, B-06, C-02 |
| P-9 | Shots and devices stated | departs | C-06 |
| P-10 | Drive-line flatness shown | departs | B-03 |
| P-11 | Residual against duration | complies | Figs. 4(c), 10; no uncertainties (C-04) |
| P-12 | Photon calibration and theory slope | departs | C-09 |

## Effect on verdicts

No verdict changed.
