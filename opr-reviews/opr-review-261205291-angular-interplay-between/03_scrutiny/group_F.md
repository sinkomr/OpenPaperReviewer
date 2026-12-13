# Group F: Device demonstration and significance

Passages re-read: Sec. II.D (pp. 9–10), Fig. 4 rendered at 110 dpi, Sec. III (p. 12), Sec. IV (pp. 12–13).

### F-01: Reversible switching of the rectified output by current direction and amplitude

**Claim (verbatim).** "At Ia.c. = 650 μA, alternating ϕ between 90°and 180°reversibly switches the device between negative and near-zero rectification (Fig. 4(b)). Increasing Ia.c. to 850 μA activates a distinct window, rotates the active rectification direction by 90°and produces a positive output (Fig. 4(c)). Repeated cycling confirms stable and reversible control." (Sec. II.D, p. 10)

**Internal evidence.** Fig. 4(b) shows ϕ toggled between 90° and 180° for about 22 min (800–822 min) with Vd.c. alternating between ≈ −6 mV and ≈ 0 mV over roughly 20 cycles without visible drift; Fig. 4(c) shows, at 850 μA (830–857 min), Vd.c. alternating between ≈ +5 mV at 180° and ≈ 0 at 90°. Both are consistent with the map in Fig. 2(c) (negative at 90° near 650–700 μA; positive near 150°–210° at 850–950 μA). The caption and text agree. Only selected cuts at one temperature are shown, as the text itself says.

**Literature.** None needed.

**Alternatives.** None that would change the observation; the mechanism question is in Groups D and E.

**Standard practice.** Repeated cycling is shown; endurance over longer times and switching speed are not, which are optional for this claim.

**Strongest reading.** As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: Current-vector programming gives reconfigurable field-free rectification

**Claim (verbatim).** "Programming the current vector further selects the nonreciprocal polarity and operating window, enabling reconfigurable field-free superconducting rectification." (Abstract)

**Internal evidence.** F-01 and Fig. 2(c) show that the sign and presence of the rectified output are selected by the amplitude and direction of the applied current at zero applied field. "Field-free" here means no applied field, which is what the demonstration requires; whether a residual field contributes (B-06) does not affect that the device operates without an applied field. The rectification occurs in the superconducting state's switching regime (C-05), so "superconducting rectification" is a fair description.

**Literature.** None needed.

**Alternatives.** Not applicable to the demonstration.

**Standard practice.** Shown for one device at 2 K; reproducibility across devices is not shown (P-37), which is a note for a device claim at this stage.

**Strongest reading.** As stated, for one device at 2 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-03: Hardware count of the demultiplexer in [48]

**Check.** [48] [C-006], read in full, reports "three signal splitting levels … involving 14 JoFETs …, one input line …, eight output lines … and six control lines". The formula gives U = 2^(M+1) − 2 = 2^4 − 2 = 14 for M = 3 and O = 2^3 = 8, so U = 2O − 2 = 14. Correct.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-04: A single anisotropic rectifying node could replace much of a switching network

**Claim (verbatim).** "By encoding the output address in the direction of a current vector, our concept could allow a single anisotropic rectifying node to select different branches, potentially replacing much of the switching network with one device [46–48]." (Sec. II.D, p. 10)

**Internal evidence.** The demonstration (F-01) shows one output voltage taking three values (negative, zero, positive) at one node; routing to separate branches (Fig. 4d) is a concept, not shown. The comparison is with [48] [C-006], whose demultiplexer routes non-dissipative supercurrents of ±2 μA at 50 mK. Here the output is a dissipative d.c. voltage of ~5 mV produced at 0.65–0.85 mA and 2 K, which implies a dissipation of order 5 mV × 0.85 mA ≈ 4 μW per node (reviewer's estimate), and an output that is a voltage rather than a routed supercurrent. Neither difference, nor operation at millikelvin temperatures, is discussed, and the number of distinguishable addresses for one node is not analysed.

**Literature.** [C-006] for the comparison device.

**Alternatives.** Not applicable.

**Standard practice.** A device proposal of this kind normally gives the output states available, the dissipation, the operating temperature and the compatibility with the circuits it would serve.

**Strongest reading.** A single node offers current-vector selection of three rectified output states; whether this can replace part of a qubit-control switching network is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D pp. 9–10; Fig. 4; C-006
- **Would settle it:** a demonstration of routing to two or more separate output branches, with dissipation and operating temperature compared with existing cryogenic demultiplexers.

### F-05: The findings support an order-parameter framework for nonreciprocity

**Claim (verbatim).** "Our findings support an order-parameter framework that organizes diverse mechanisms of superconducting nonreciprocity around phase coherence, pairing, and their coupling." (Abstract)

**Internal evidence.** The "framework" is presented as the schematics of Figs. 1(a,b), which group known mechanisms (finite-momentum pairing, asymmetric current–phase relations, vortex dynamics) under the order parameter Δ = |Δ|e^(iθ). No model, equation or prediction of the framework is given, so its content is not testable as stated (rubric: a statement too vague to test is not established). The experimental support offered is D-09, which holds only in its narrower form.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A framework claim would be testable if it predicted, for example, how each window's anisotropy should scale with Js and |Δ|, or which mechanism dominates in which regime.

**Strongest reading.** The data are consistent with the idea that different current regimes of the nonreciprocal response relate to different superconducting thresholds (the narrower form of D-09). The framework itself, as stated, has no testable content in the paper, so by the rubric's rule for statements too vague to test it is not established; the experimental part of the claim is judged in D-09.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(a,b) (schematics only); Sec. IV; Abstract
- **Would settle it:** a stated model of the framework with quantitative predictions tested against the angle- and current-resolved data.

## Group F summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
