# Phase 0: Extraction

## 1. Bibliographic header

- Title: Optimization of Piezo Operation for Superconducting TESLA Cavities at EuXFEL
- Authors (as printed): M. Grecki, J. Branlard, M. Diomede, M. Herrmann, C. Schmidt (DESY, Hamburg)
- Server and version: arXiv:2611.31086v1 [physics.acc-ph], 23 Nov 2026. Publicly available.
- Published version: Proc. IPAC2025 (Taipei, Jun. 2025), paper THPS040, pp. 3051-3053, doi:10.18429/JACoW-IPAC2025-THPS040, CC BY 4.0. Opened; its running text matches v1 (differences are page headers and figure lettering).
- Notices: none found on the arXiv abstract page or the DOI landing page.

## 2. Abstract (verbatim, from the PDF)

"Superconducting cavities with high Q-factor require precise tuning to match the RF frequency, ensuring stable electromagnetic fields and minimizing RF power consumption. At the European XFEL (EuXFEL) accelerator, TESLA cavities are tuned using slow tuners (step motors) for coarse adjustments and fast tuners (piezoelectric actuators) for fine-tuning and compensating disturbances such as Lorentz Force Detuning (LFD) and microphonics. Piezo actuators, critical to this system, require high-voltage (up to 100 V) and high-current (up to 1 A) driving signals for effective LFD compensation. However, they are vulnerable to overvoltage, overcurrent, and overheating, and their protection is crucial since replacing damaged piezos in fully assembled modules is infeasible. Additionally, piezo-induced vibrations can affect the machine's stability. Optimizing piezo excitation—by reducing voltage, current, and current slope while ensuring effective LFD compensation—improves equally efficiency, reliability and machine stability. This paper explores the optimization of piezo excitation at EuXFEL, detailing methods and results applicable to other facilities with superconducting cavities as well."

The listing abstract writes "high-Q factor" for "high Q-factor" and uses commas for the dashes. No other difference.

## 3. Figures, tables, equations

- Fig. 1 (p. 1): three single-period pulses A, B, C, piezo voltage against t in ms. Read from the embedded image: successive maxima at t = -1.74 ± 0.02 and -0.49 ± 0.02 ms, minimum at -1.11 ± 0.02 ms, so period 1.25 ± 0.03 ms. Extremes about +15.9 and -14.2 V about a DC offset of 0.8 V.
- Fig. 2 (p. 1): detuning against time for one unnamed cavity, piezo off and on; flat top about 750-1400 µs. Off: about +33 to -35 Hz over the flat top. On: about -9 to +2 Hz.
- Fig. 3 (p. 2): sine onset against the two spline onsets; time axis in units that match the sine period (unlabelled), amplitude normalised.
- Eq. (1) (p. 2): u(t) = p(t) for -T0 ≤ t ≤ T/4, sin(ωt) for T/4 < t ≤ 2T, else 0.
- Eq. (2) (p. 2): J = w·T0²(t4) + (1-w)·(max p_t(t4))².
- Fig. 4 (p. 3): required amplitude against frequency, 200-400 Hz, pulses A, B, C (single period), B2, C2 (double). Cavity or averaging not stated. Read values (±0.2 V):

| Pulse | minimum V (at Hz) | at about 275 Hz |
|---|---|---|
| A | 17.4 (340) | 18.8 |
| B | 15.5 (230) | 17.9 |
| C | 18.7 (310) | 19.3 |
| B2 | 12.4 (280) | 12.6 |
| C2 | 9.6 (275-280) | 9.6 |

- Fig. 5 (p. 3): energy per cavity, single and double pulse, modules M1-M4, C1-C8. Bars are present for 30 of 32 positions (none at M3 C7 and M4 C4). Digitised from the embedded image (about ±0.01 mJ per bar): single mean 0.955 mJ (sd 0.49), double mean 0.441 mJ (sd 0.25); ratio of totals 2.17; per-cavity ratio median 2.32, range 0.88-7.6; double exceeds single at M4 C1 and M4 C3; ratio below 2 at 11 of 30.
- Table 1 (p. 3), "32 Cavities of Station A23": settling time [s] 119.3 (±2.6) without, 119.9 (±0.4) with smooth start; energy [mW] 0.71 (±0.45), 0.71 (±0.46); max. inrush [mA/s] 200 (±63), 33 (±8).

## 4. Methods

- Samples: 32 cavities of RF station A23.L3 (abstract: none named; p. 2: "all 32 cavities powered by a single RF station (A23.L3 at EuXFEL)"; Table 1: "32 Cavities of Station A23"; Fig. 5: "EuXFEL A23.L3", 30 with bars).
- RF conditions: 650 MV vector sum, standard EuXFEL pulse (p. 2).
- Procedure: scan of piezo frequency; at each, iterative adjustment of amplitude, timing and DC offset by a PI scheme until static, linear and curvature detuning are each below 10 Hz; amplitude recorded (p. 2).
- Smoothing: cubic spline replacing the start of the sine; knot t4 free; w = 0.5 (p. 2).
- Default frequency 275 Hz (p. 3).
- Left unstated: how energy and inrush are obtained; what the ± values are; repetition rate; piezo capacitance and temperature; which cavity or average Fig. 4 shows; which frequency, timing and pulse the single-pulse bars of Fig. 5 use; why two positions of Fig. 5 are empty; whether Table 1 used single or double pulses; the T0 that w = 0.5 gave; settling-time definition.

## 5. Supplementary material

None supplied and none referred to. No arXiv ancillary files listed.

## 6. Data and code availability

No statement.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Optimised excitation improves efficiency, reliability and machine stability | Abstract | 2 |
| Pulse configuration changes the required amplitude by tens of percent | Results | 2 |
| Double-period pulses are the most effective | Results | 2 |
| Required amplitude falls by about a factor of two | Results | 2 |
| Net piezo energy falls by about a factor of two | Results, Conclusion | 2 |
| Smoothing cuts inrush by about 80 % | Results, Conclusion | 2 |
| Stress is lowered; stability and sustainability enhanced | Conclusion | 2 |

## 8. Open questions

- Q-1 (p. 1): Why does Fig. 1 show a 1.25 ms period when the search and default frequencies are 200-400 Hz?
- Q-2 (p. 1): Should "demonstrated in Fig. 1" read Fig. 2?
- Q-3 (p. 3): Why does Fig. 5 show 30 cavities when 32 are stated?
- Q-4 (p. 3): How can 200 mA/s be the current rate of a pulse lasting milliseconds?
- Q-5 (p. 3): How does 0.71 "mW" relate to the mJ values of Fig. 5?
- Q-6 (p. 3): Against which single-period pulse is the factor of two in amplitude and energy taken?
- Q-7 (p. 2): Is Eq. (2) dimensionally consistent, and does it penalise current slope?
- Q-8 (p. 2): In what units are linear and curvature detuning compared with 10 Hz?
- Q-9 (p. 3): What data show that optimal frequency hardly depends on the piezo?
- Q-10 (p. 3): What data show no negative impact on the machine, or improved reliability?
- Q-11 (p. 1): Can piezo temperature be taken as constant when the drive itself heats it?
