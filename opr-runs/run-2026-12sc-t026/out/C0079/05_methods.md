# Phase 5: Methods

## Topic 1: Circuit design and its consequences

**What the paper does.** Eqs. (1)-(3), Fig. 2; derivation deferred to the missing supplement.

**What standard practice requires.** A stated circuit model and values for every configuration measured.

**Assessment.** Sound for the ideal design; gap for the measured circuits. Derivation, with R = R_L, C = C_tot, L = L_RL = R^2 C and s the complex frequency (units: R in ohm, C in F, L = ohm^2 F = H):

- Load seen by the detector: Z = (R + 1/sC)(R + sL) / (2R + sL + 1/sC).
- R + 1/sC = (1 + sRC)/(sC). R + sL = R(1 + sRC).
- 2R + sR^2C + 1/sC = (s^2R^2C^2 + 2sRC + 1)/(sC) = (1 + sRC)^2/(sC).
- So Z = R(1 + sRC)^2/(sC) x sC/(1 + sRC)^2 = R ohm at every frequency.
- Amplifier voltage for a detector current change dI: the capacitor branch takes the fraction (R + sL)/(2R + sL + 1/sC) = sRC/(1 + sRC), so V = R sT/(1 + sT) dI, with T = RC (s).

So the detector's bias dynamics do not depend on C_tot, and C_tot sets only a first-order high-pass at the output. For 100 pF and 50 ohm, T = 5.0 ns; for 33 pF, T = 1.65 ns. For an exponential current pulse with tau_e = 10 ns and T = 5 ns the output is 2 exp(-t/T) - exp(-t/tau_e) in units of its peak: zero at 6.9 ns, minimum -0.125 at 13.9 ns, matching Fig. 2c.

**Claims affected.** A-02, A-04, C-04.

**What would close it.** List the fitted or measured C, R, L and amplifier input impedance for each trace.

## Topic 2: Count-rate and bias-limit measurements

**What the paper does.** SDE against bias at six rates (Fig. 4), and count rate against flux to 254 Mcps with threshold counting (Fig. 6).

**What standard practice requires.** A stated criterion for the maximum current, a calibrated flux, a counting method with its checks, and a control readout [C-002].

**Assessment.** Fig. 4 is a clear two-configuration comparison and its shift agrees with the DC-offset account [C-002]. Gaps: no branch-only or capacitor-only control; the criterion for "maximum applicable" current is not stated; Fig. 6 has no control readout, an uncalibrated (normalized) flux axis and no false-count check.

**Claims affected.** C-01, C-04, D-01, D-02, D-03.

**What would close it.** The control circuits, threshold and record details, absolute efficiency, and g2 or interval histograms at the highest rate.

## Topic 3: Timing jitter

**What the paper does.** 19.5 ps at 25 uA (Fig. 3c); jitter against rate at 0.92 of each maximum current, single-photon peak fitted (Fig. 5) [C-004 describes the fitting approach in related work].

**What standard practice requires.** Matched operating conditions or their difference quantified, threshold stated, rate-dependent effects separated [C-010].

**Assessment.** The data series are smooth and the separation is large. Gaps: fit procedure in the missing supplement, threshold not stated, no baseline or time-walk measurement, one device.

**Claims affected.** C-05, C-06.

**What would close it.** Jitter at equal bias as well as at 0.92 of maximum, baseline distributions, and the pulse-interval dependence of delay.

## Topic 4: Recovery measured by autocorrelation

**What the paper does.** g2 for both readouts (Fig. 3d), with a qualitative account of the difference.

**What standard practice requires.** A comparison of the measured recovery with tau = L_k/R [C-009].

**Assessment.** Gap. The difference is large (B-07) and is not fitted; the bias is not stated.

**Claims affected.** B-06, B-07.

**What would close it.** Fits of both curves and the bias used; repeat on the efficiency slope.

## Topic 5: Uncertainty, replication and availability

**What the paper does.** No error bars, no repeat counts, two devices, no data or code statement; supplement referred to but not supplied.

**What standard practice requires.** Stated uncertainties, number of devices and runs, accessible data or a reason.

**Assessment.** Gap. The main effects (Figs. 4, 5) are large compared with point-to-point scatter, so this limits precision and generality more than direction.

**Claims affected.** C-05, D-02.

**What would close it.** Supplement, data, and a second device for Figs. 4-5.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and detail to repeat | departs | Topic 5 |
| P-2 | Uncertainties on headline numbers | departs | Topic 5; C-05, D-02 |
| P-3 | Efficiency and flux calibration | not enough detail to tell | D-01; Topic 2 |
| P-4 | Control where effect absent | departs | C-04, D-03; Topic 2 |
| P-5 | Alternatives tested by measurement | departs | B-02, B-05, C-06 |
| P-6 | Processing steps described | not enough detail to tell | D-02; Topic 3 |
| P-7 | Abstract matches results | departs | D-03, E-01 |
| P-8 | Independent support for headlines | departs | C-04, D-03 |
| P-9 | Consistent with limits and estimates | departs | B-07, D-03 |
| P-10 | Consistent devices and values | complies | 00_extraction; A-03, A-04 |
| P-11 | Figures show what text says | complies | A-02, A-05 |
| P-12 | Devices, repeats, scatter | departs | Topic 5 |
| P-13 | Circuit values for each configuration | departs | A-02, B-02; Topic 1 |
| P-14 | Bias shift against DC-offset model | departs | C-03 (estimated here) |
| P-15 | Jitter at matched conditions, baseline separated | departs | C-05, C-06; Topic 3 |
| P-16 | Recovery against L_k/R | departs | B-07; Topic 4 |

## Effect on verdicts

No verdict changed.
