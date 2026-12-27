# Group E: Mechanism, method and significance

### E-01: Oscillations of both effects, evolving with temperature

**Claim (verbatim).** "both the non-magnetic spin Hall effect (NMSHE) and the magnetic spin Hall effect (MSHE) exhibit oscillations as the triangularly ordered magnetic moments of IrMn3 evolve with temperature" (Abstract)

**Internal evidence.** Ripples are shown only at 300 K. The 10 K data (Fig. 3) and 75 K data (Fig. 4, different current) are plotted on axes of 8-12 Ω (Py), where the ripple would be only about 1-3 pixels peak to peak. The Pt sweep at 10 K (Fig. 3(e)) is smooth on a finer axis, where the largest 300 K Pt ripple would be marginally visible; that ripple has no established period (D-04, D-05). No temperature series of the ripple exists. Magnetic order is not measured versus temperature.

**Literature.** The magnetic SHE is identified by its sign change on reversing the triangular moments, shown in Mn3Sn [C-003]. No such reversal is done here.

**Alternatives.** Temperature-dependent measurement noise or controller behaviour; ordinary magnetoresistance.

**Standard practice.** P-8, P-9, P-11.

**Strongest reading.** At 300 K, one IrMn3/Py device shows a periodic R(H) ripple at 0.1 mA.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4, 6
- **Would settle it:** The ripple amplitude versus temperature on one device at fixed current, with residuals.
- **Summary:** Ripples appear at one temperature only; the nulls elsewhere cannot resolve them, and no spin Hall term is isolated.

### E-02: Interface magnetism controls the oscillations

**Claim (verbatim).** "These oscillations are strongly influenced by the magnetic properties at the interface between IrMn3 and the adjacent material." (Abstract)

**Internal evidence.** The Py and Pt devices differ in ripple amplitude (more than ten times) and regularity, and also in AMR, resistance background and sheet conduction. One device of each.

**Literature.** None.

**Alternatives.** The Py AMR converts any magnetization or temperature disturbance into a larger R change than Pt does.

**Standard practice.** P-3, P-7.

**Strongest reading.** The R(H) ripple depends strongly on which metal is on the IrMn3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6a-6f
- **Would settle it:** Py and Pt on Cu-spaced and IrMn3-free controls, several devices each.
- **Summary:** Py and Pt bilayers give very different ripples, but the interface magnetic property responsible is not isolated.

### E-03: MSHE drives Py, NMSHE drives Pt

**Claim (verbatim).** "When permalloy is used as the adjacent layer, the oscillating magnetoresistance is primarily driven by the magnetic spin Hall effect (MSHE), whereas in the case of platinum, the non-magnetic spin Hall effect (NMSHE) dominates." (Conclusion, p. 14)

**Internal evidence.** No quantity in the paper is odd under reversal of the antiferromagnetic order, no current reversal, angle-resolved torque or thickness series is shown.

**Literature.** Kimata et al. identify the magnetic SHE by its sign change with moment switching [C-003]. Zhang et al. report a large spin Hall angle in IrMn3/Py from torque measurements [C-005]; that does not apportion the ripple here.

**Alternatives.** Neither effect need be involved.

**Standard practice.** P-9.

**Strongest reading.** None beyond material dependence (E-02).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4, 6; C-003
- **Would settle it:** Measurements after reversing the antiferromagnetic order, and both current polarities.
- **Summary:** No measurement separates the two effects.

### E-04: Spin torques sustain magnetization oscillations

**Claim (verbatim).** "spin torques act at the interface either unidirectionally or bidirectionally, leading to sustained oscillations of the interfacial magnetization" (Conclusion, p. 14)

**Internal evidence.** No frequency, linewidth, time trace or current threshold is measured. The period (about 4.3 kOe) is a period in field. Order of magnitude: for Py at 20-70 kOe in plane, resonance frequencies are of order 60-200 GHz (γ/2π ≈ 2.9 MHz/Oe), which DC resistance averages out. The current density cannot be computed (no width given); for 0.1 mA through an 18 nm stack of width w = 1, 10, 100, 1000 µm it is 5.6e5, 5.6e4, 5.6e3, 5.6e2 A/cm².

**Literature.** Spin-torque and spin-Hall oscillations are established through microwave-frequency signals from nanoscale magnets above a current threshold [C-001, C-002].

**Alternatives.** Temperature-controller oscillation during a constant-rate field sweep (Py R changes about 0.5 Ω/K between 10 and 300 K, so 0.04 Ω is about 0.1 K); magnet-supply or field-step artefacts; contact or lock-up periodicity of the meter. These are hypotheses; nothing in the paper excludes them.

**Standard practice.** P-3, P-8.

**Strongest reading.** An unexplained periodic R(H) ripple exists in one Py device.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-001; C-002
- **Would settle it:** Microwave spectrum or time trace under DC bias; repeat at another sweep rate with temperature logged.
- **Summary:** A DC resistance ripple against field does not show magnetization dynamics.

### E-05: Spin Hall effects control the response

**Claim (verbatim).** "both the magnetic and non-magnetic spin Hall effects provide effective means to control the AMR response, and thus the oscillation behavior" (Sec. II, p. 14)

**Internal evidence.** Current is not varied while the ripple is measured.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-8, P-9.

**Strongest reading.** Nothing on control is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-08, E-03
- **Basis:** paper: p. 14
- **Would settle it:** A current and polarity series.
- **Summary:** No control parameter tied to either effect is varied.

### E-06: Pioneering, validated phenomenon

**Claim (verbatim).** "Such experimental analyses demonstrate the pioneering nature of this phenomenon, which is validated through magnetoresistance measurements performed under different experimental conditions." (Abstract)

**Internal evidence.** Novelty is not argued against prior work on spin-Hall oscillators; validation across conditions would need the ripple under more than one temperature or current.

**Literature.** Spin-Hall-driven oscillations detected electrically are prior work [C-002].

**Alternatives.** Not applicable.

**Standard practice.** P-3.

**Strongest reading.** A DC field-sweep ripple is reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Abstract; Fig. 6
- **Would settle it:** Reproduction across devices, currents and temperatures.
- **Summary:** The phenomenon is shown under one condition per device, with no repeat or control.

### E-07: New method for observing oscillations

**Claim (verbatim).** "we demonstrate a new method for observing oscillations based on magnetoresistance measurements" (Conclusion, p. 14)

**Internal evidence.** The 'method' is a DC R(H) sweep. It is not compared with an independent detection of dynamics, and no control shows it returns null when there is none.

**Literature.** Electrical detection of current-driven oscillations exists and uses the oscillating resistance at microwave frequency [C-002].

**Alternatives.** The same ripple could arise from the measurement system.

**Standard practice.** P-3, P-8.

**Strongest reading.** DC magnetoresistance sweeps record a ripple in one Py device.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: Fig. 6; C-002
- **Would settle it:** Comparison with spectral detection on the same device.
- **Summary:** That the recorded ripple reports magnetization oscillations is not validated against any known signature.

### E-08: IrMn3 spin Hall angle

**Claim (verbatim).** "its large spin Hall angle, reaching values up to ~0.35 along the [001] direction [3]" (Introduction, p. 2)

**Internal evidence.** Imported value.

**Literature.** Zhang et al. report an effective spin Hall angle up to about 0.35 in (001)-oriented IrMn3 coupled to Py, reached for about 3 nm films after perpendicular field annealing; as-deposited (001) values are about 0.20 [C-005]. The reference's title belongs to a New J. Phys. paper.

**Alternatives.** Not applicable.

**Standard practice.** State the conditions.

**Strongest reading.** Effective spin Hall angles of 0.2-0.35 have been reported for (001) IrMn3 thin films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Already settled by the source; correct the citation.
- **Summary:** The source gives an effective value up to 0.35 for thin (001) films after field annealing; the cited title is another paper.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
