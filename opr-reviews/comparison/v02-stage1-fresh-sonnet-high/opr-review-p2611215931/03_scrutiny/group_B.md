# Group B: Device and basic transport

### B-01: junction definition leaving EuS intact

**Check.** Fabrication steps are described in the SM (TMAH etch at 50 C for 23 s "optimized to minimize the impact on the EuS layer"; Fig. S1b micrograph). The paper gives no direct structural check (for example electron microscopy or spectroscopy of the EuS in the junction). The hysteretic behaviour of the junction (Fig. 1) shows magnetism acting on the junction, but the EuS under the Al leads is also magnetic, so it does not show the EuS in the 100 nm gap is intact. For this method the same step was reported to leave the film intact in a related paper (C-004, which states "leaving the thin EuS film intact"). Whether the gap EuS matters for the claims is itself open, since the simulations treat the leads.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard etch with stated parameters; EuS integrity is asserted, not measured, and consistent with the hysteresis.

### B-02: superconducting window of about +/-110 mT

**Check.** Fig. 1(b,c) shows a window with supercurrent from about -105 to +105 mT in both sweep directions (read +/-5 mT), consistent with the quoted value. Caption gate setting VPG = -5 V differs from other figures (Q-1); the claim is independent of it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1(b,c) shows the window at about +/-110 mT in both sweeps.

### B-03: gap of 110 ueV from multiple Andreev reflections

**Check.** Fig. S3 assigns peaks to MAR orders n = 2-5 and fits |V_n| = 2 Delta/(e n) giving 110 +/- 3 ueV. Recomputed: with Delta = 110 ueV the n = 2 peak sits at 110 uV, n = 3 at 73 uV, n = 4 at 55 uV, n = 5 at 44 uV, matching the markers within the reading of the plot (about +/-8 uV). The n = 1 feature at 2 Delta/e = 220 uV is not identified. The tunnelling device (Fig. S4) gives peaks near +/-120 uV, a different junction. "Roughly half the bulk Al gap": the paper's own Table I uses 0.23 meV for Al (citing Chang et al. [23]); 110/230 = 0.48, so the phrase is consistent. Additional peaks outside the MAR sequence are acknowledged. An uncertainty of +/-3 ueV is a fit uncertainty on peaks that are positioned by eye in a field-averaged trace.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** MAR peaks n = 2-5 fit 2 Delta/(en) with 110 ueV; the ratio to the Table I value 0.23 meV is 0.48.

### B-04: magnetic proximity from reduced gap and hysteretic subgap structure

**Claim (verbatim).** "The reduced superconducting gap and hysteretic subgap structure highlight the influence of magnetic proximity on superconducting transport in the hybrid junction." (p. 2)

**Internal evidence.** Fig. 1(b,c) show subgap structure that depends on sweep direction; Fig. S3 gives the gap. The hysteresis follows the sweep direction and has abrupt changes near +/-25 mT, which is evidence for a magnetic origin of the field dependence.

**Literature.** For comparison, related EuS devices show hysteretic windows near coercivity (C-004, C-001).

**Alternatives.** The gap is "reduced" relative to bulk Al (0.48 of Table I's value for the Al shell); a thin 20 nm Al shell on InAs with a hybridized interface and a field present would also lower the gap, and no EuS-free control wire with the same 20 nm Al is given (the reference wire has 7 nm Al). So the gap reduction by itself is not attributed to the magnetic shell by a control.

**Standard practice.** A same-batch EuS-free control with the same Al thickness for the gap value (P-6).

**Strongest reading.** The hysteresis of the transport shows that the EuS magnetization influences the junction; the reduced gap is consistent with, but not shown to come from, magnetic proximity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b,c); Fig. S3
- **Would settle it:** the gap of a same-batch EuS-free wire with a 20 nm Al shell.
- **Summary:** Hysteresis shows magnetic influence; the reduced gap has no EuS-free control.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (B-04)
- Registry changes made in this phase: none
