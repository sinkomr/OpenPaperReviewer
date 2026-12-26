# Group E: Memory performance

### E-01: 16 states with separation

**Claim (verbatim).** "16 distinct programmed states corresponding to 4-bit memory were obtained, spanning more than three orders of magnitude in drain current with clear separation between states." (Results, p19; Fig. 7b; Abstract)

**Internal evidence.** Fig. 7b shows 16 non-crossing traces from about 1e-5 to 3e-2 µA/µm. Closest neighbours differ by about 1.2 times (3.0e-3 and 3.7e-3), and some traces drift by several tens of percent. No repeated programming of the same level, no second device, and no pulse amplitude/width table. ON currents differ about tenfold between devices (Fig. 6a).

**Literature.** None.

**Alternatives.** One-off programming order can give 16 distinct traces without 4-bit write precision.

**Standard practice.** 4-bit storage needs level distributions over cycles and devices (P-13).

**Strongest reading.** One device can be set to 16 currents that stay ordered for several hundred seconds.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7b, Fig. 6a
- **Would settle it:** Distributions for each of the 16 levels over many write cycles and several devices, with pulse conditions.
- **Summary:** Sixteen distinct traces in one unidentified device; margins against cycle and device variation are not shown.

### E-02: Retention of states

**Claim (verbatim).** "All states remained distinguishable over the measured 700 s without signs of degradations, demonstrating the nonvolatile memory behavior of the p-FeFET." (Results, p19; Fig. 7b; Abstract)

**Internal evidence.** Fig. 7b traces stay ordered to about 700 s (some to 1000 s); several drift downward or upward. The caption says 300 s, the text 700 s, Table 1 at least 1e3 s, and p5 'without any signs of decay over a very long time'. No extrapolation or elevated temperature.

**Literature.** None.

**Alternatives.** Slow charge relaxation would look similar on this time scale.

**Standard practice.** Memory retention is normally followed much longer with extrapolation (P-13).

**Strongest reading.** Zero-bias states persist, with modest drift, for some hundreds of seconds in one device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7b; p5, p19, p22
- **Would settle it:** Retention to at least 1e4-1e5 s, preferably at elevated temperature.
- **Summary:** Short-term nonvolatility is shown; several traces drift and nothing beyond about 1e3 s is measured.

### E-03: Nondestructive readout

**Check.** The retention traces are read repeatedly at VGS = 0, VDS = 0.5 V without collapse over about 700 s, which supports nondestructive read on that time scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Currents persist under repeated zero-gate-bias reading in Fig. 7b.

### E-04: Endurance beyond 1e7

**Claim (verbatim).** "The devices exhibit endurance beyond 107 switching cycles and programming times as short as 100 ns." (Conclusion; Abstract; Fig. 7d,e)

**Internal evidence.** Endurance part only. Fig. 7e, ON/OFF at VG = 0: about 390 (1e2), 320 (1e4), 1200 (1e6), 90 (1e7). Nothing beyond 1e7 is shown, the memory window after cycling is not reported, and cycling uses ±3.5 V while window claims use ±3.8 V. Methods give 4 V, 100 kHz and one reading per decade, against ±3.5 V and every two decades.

**Literature.** Ref 87 [C-009] studies fatigue and recovery in HZO capacitors, not in these transistors.

**Alternatives.** Recovery or device selection; one device.

**Standard practice.** Window versus cycles on several devices (P-13).

**Strongest reading.** The device still switches after 1e7 cycles at ±3.5 V with a degraded read ratio. The paper itself reports the degradation (p20), but abstract and conclusion still say 'beyond' 1e7, where nothing was measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7e; p20; p25
- **Would settle it:** Window and read ratio versus cycles on several devices at the write voltage claimed.
- **Summary:** Cycling was followed only to 1e7, where the read ratio is about 12 times below its 1e6 value and 4 times below its 1e2 value.

### E-05: Fatigue assigned to the HZO stack

**Claim (verbatim).** "The degradation after 107 switching cycles is associated with fatigue induced at the HZO stack due to prolonged bias stressing, as verified by the gate stack P-V loop and I-V endurance" (Results, p20; Supp. Fig. S6)

**Internal evidence.** Only S6 carries the verification.

**Literature.** Ref 87 [C-009] is about HZO capacitors.

**Alternatives.** Contact or MoS2 degradation under cycling.

**Standard practice.** P-13.

**Strongest reading.** Not judgeable here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p20
- **Would settle it:** Fig. S6.
- **Summary:** The verifying data are not supplied.

### E-06: Programming with 100 ns pulses

**Claim (verbatim).** "our MoS2 p-FeFET can be programmed using pulse widths as short as 100 ns." (Results, p21; Fig. 7f; Abstract)

**Internal evidence.** Fig. 7f: after 100 ns pulses the current at VDS = 0.5 V is about 0.02 (-3 V) to 0.2 µA/µm (-4 V), from an erased level near 1e-6. Yet Fig. 7a gives about 1.2e-2 µA/µm at VG = 0 after a ±3.8 V sweep at VDS = 2 V, four times the drain bias; Fig. 4e currents at 0.5 V are near 1e-5 (different protocol, before wake-up). The paper does not explain why pulse-programmed reads exceed these. Across the 45 devices of Fig. 6a, zero-gate currents at VDS = 2 V reach only a few 0.01 µA/µm, below the -3.8 and -4 V pulse reads. Devices are not identified. The main text gives no edge times or gate waveform; the pulse protocol and I-t traces are in Figs S7-S10, not supplied.

**Literature.** None.

**Alternatives.** Longer effective pulses from slow edges or instrument timing; pulse overshoot.

**Standard practice.** Verify the waveform and show the device and read conditions (P-14).

**Strongest reading.** A large current change follows pulses nominally 100 ns long, at three amplitudes with a reset before each (p20; Fig. 7f). What is not established is that these data measure 100 ns switching of the same device states as the transfer curves: that needs the read level explained and the gate waveform shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7f, Fig. 7a, Fig. 4e; p25
- **Would settle it:** Scope traces of the gate pulse, and pulse-programmed states compared with transfer curves on the same device.
- **Summary:** Current changes by orders of magnitude after nominal 100 ns pulses, but the read currents are unexplained against the transfer curves and the gate waveform is not shown.

### E-07: Erase slower than programming

**Claim (verbatim).** "This indicates that erasing requires longer pulses than programming." (Results, p21; Fig. 7f)

**Internal evidence.** Erase at 100 ns takes the current from the programmed level (about 0.1 µA/µm) to about 5e-6, more than four decades; the floor near 1e-6 is reached by about 1 µs (text: 10 µs). Programming at 100 ns also gets within about a factor 2-3 of its long-pulse current.

**Literature.** None.

**Alternatives.** Comparison depends on the threshold chosen for 'complete'.

**Standard practice.** Define a common criterion (P-5).

**Strongest reading.** The last part of the erase (below about 5e-6) needs longer pulses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7f
- **Would settle it:** A common switching criterion for both polarities.
- **Summary:** Full erase takes microseconds, but most of the current drop happens within 100 ns.

### E-08: Cycle-to-cycle threshold distributions

**Check.** Fig. 7c: LVT near -2.9 V for all ranges; HVT near -1.1, -0.25, +0.55 and +1.25 V with small overlap at most. Ten repeats, one device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 7c shows exactly this for 10 sweeps per range.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-04
- Registry changes made in this phase: none
