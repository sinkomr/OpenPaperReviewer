# Group D: AC rectification and absolute diode

### D-01: QP half-wave current rectification

**Claim (verbatim).** "In the quasiparticle diode regime, a sinusoidal voltage bias … applied alongside the biharmonic drive at θ = π/2 yields clean half-wave current rectification. The output current remains within the noise floor during the suppressed half-cycle" (p. 7)

**Internal evidence.** Fig. 4a: a ±10 µV, 61 Hz voltage bias gives current pulses of ≈ 8 nA in one half-cycle and ≈ 0 in the other, reversing with θ. The 8 nA amplitude at 10 µV is consistent with the static forward branch of Fig. 2c (tens of nA at 10–20 µV), so the AC response tracks the DC curve as stated. Ext. Fig. 7 (101 Hz) and Ext. Fig. 8d (Device 2, ±15 µV, ≈ 10 nA) agree. The suppressed half-cycle shows a residual of ~0.5 nA with structure (a shoulder after each pulse in the green trace); the noise floor is not quantified, so "within the noise floor" is asserted rather than shown (P-34). Traces are averages of 500 oscilloscope sweeps (Methods).

**Literature.** QP AC rectification was demonstrated in [C-002] for a spin-filter tunnel junction.

**Alternatives.** Capacitive or inductive pickup at 61 Hz would be symmetric and θ-independent; the polarity reversal excludes it as the main signal. No measurement with the biharmonic drive off is shown (P-36), which would quantify the background.

**Standard practice.** Noise floor and gain calibration statements (P-34, P-35) are missing; optional for this qualitative demonstration.

**Strongest reading.** Clear half-wave rectification of a ±10 µV signal with θ-controlled polarity; residual reverse current below ~1 nA.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Frequency independence and reproducibility over samples

**Claim (verbatim).** "Equivalent half-wave rectification was also recorded at different fbias (Extended Data Fig. 7) and across different devices (Extended Data Fig. 8), confirming frequency independence over low-bias bandwidth and reproducibility over different samples." (p. 7)

**Internal evidence.** Two bias frequencies (61 Hz in Fig. 4a and Ext. Fig. 8d, 101 Hz in Ext. Fig. 7) and one additional device for the QP regime. Two frequencies 1.7× apart do not establish frequency independence over a bandwidth; they show the response is quasi-static at tens of Hz, which is expected given the DC measurement chain. "Different devices" is one device (Device 2); Device 3 appears only in a calibration map. Device 2's driven I–V (Ext. Fig. 8b) is labelled Vac = 0.002–0.012 Δ/e, three orders of magnitude below the QP regime, which is unexplained. Whether Devices 1–3 come from separate fabrication runs is not stated (P-31, P-32). The supercurrent diode is shown on one device only.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** State the number of devices measured and how many showed the effect; sweep fbias over a decade or more (P-17, P-31).

**Strongest reading.** QP half-wave rectification is seen at 61 and 101 Hz on Device 1 and at 61 Hz on a second device.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Ext. Figs. 7, 8; Fig. 4a
- **Would settle it:** rectification over a decade-wide range of fbias and a count of devices measured and showing the effect.

### D-03: Supercurrent half-wave voltage rectification

**Check.** Fig. 4b: a ±0.45 µA, 10 Hz current bias gives voltage pulses of ≈ 10 µV in one half-cycle and ≈ 0 in the other, polarity set by θ. Consistent with the static I–V of Fig. 3d,e (≈ 12 µV on the dissipative branch at 0.45 µA). Biharmonic-drive supercurrent rectification was also shown in [C-001]. The ≈ 2 µV scatter on the zero-voltage half-cycle is visible; the effect is well above it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: Hysteretic square-wave output clipped at 2Δ/e

**Check.** Fig. 4c (left) shows the hysteretic static I–V (switching ≈ 450 nA, retrapping ≈ 50 nA; arrows give the sweep direction), and (right) an output that is 0 in the forward half-cycle and ≈ ±380 µV ≈ 2Δ/e in the reverse half-cycle, flat-topped, reversing with θ. The mechanism given (switching in the weak direction, retrapping only near zero current) matches the static curve. Ir/Isw = 50/450 ≈ 0.11 as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: "Absolute diode": zero forward resistance with strongly suppressed reverse conduction

**Claim (verbatim).** "Finally, we implement a proof-of-concept “absolute diode” that combines zero forward resistance with strongly suppressed reverse conduction." (Abstract)

**Internal evidence.** The paper defines the absolute diode as RFWD = 0 and RREV → ∞, "eliminating dissipative losses in the off-state" (p. 2, Fig. 1c). The demonstration (Fig. 4c) is under AC current bias: the source imposes the same ±0.45 µA in both half-cycles (Fig. 4c, top right). In the reverse half-cycle the full imposed current flows at V ≈ 2Δ/e ≈ 380 µV, i.e. a static reverse resistance of ≈ 380 µV / 0.45 µA ≈ 840 Ω ≈ 5 RN and a dissipation of ≈ 0.17 nW at the peak, not a suppressed conduction or infinite resistance. The output is a voltage clamped at the gap, which the paper itself describes as "voltage-clipped" and compares to resolving a "voltage-divergence constraint". Zero forward resistance is shown (V = 0 in the forward half-cycle). Strongly suppressed reverse conduction is shown only in the separate voltage-biased QP regime (Fig. 4a), where there is no zero-resistance forward state; the two properties are not shown together in one operating point.

**Literature.** No source opened reports an absolute diode; nothing to compare.

**Alternatives.** The square-wave output is the ordinary behaviour of any hysteretic underdamped Josephson junction whose switching current is near zero in one direction: it switches to the gap voltage and stays there until retrapping. This is a well-known latching response; the new element is that the asymmetry is drive-induced (C-03).

**Standard practice.** To show suppressed reverse conduction, the reverse current must be measured under a bias that allows it to vary (voltage bias or a source impedance comparable to the junction), together with the forward zero-resistance state (P-10, P-12).

**Strongest reading.** A latching rectifier with zero forward resistance and a reverse voltage clamped at ≈ 2Δ/e, producing square-wave output.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2 and Fig. 1c (definition); Fig. 4c and caption; p. 8–9
- **Would settle it:** an I–V or AC measurement in one operating point, with a bias circuit that lets the reverse current vary, showing V = 0 for forward current and reverse current suppressed (|I| ≪ V/RN) up to a stated reverse voltage.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03 (F-08); D-04 (D-05)
- Registry changes made in this phase: none
