# Scrutiny, group F: Qubit coherence

### F-01: Coherence times

**Claim (verbatim).** "transmon qubits integrated with this process reach relaxation and coherence times of T1 = (159 ± 14) µs and T2,echo = (294 ± 42) µs, respectively" (Abstract; Sec. V; Fig. 4; Table A2)

**Internal evidence.** Table A2(b) gives means of 158.8 and 294.0 µs; sample standard deviations 14.1 and 41.9. These ± use n−1, whereas the tilt, Table I and Qint ± use n.

**Literature.** None needed.

**Alternatives.** None material for a direct time-domain measurement with 100 repeats over 24 h.

**Standard practice.** Adequate. One device.

**Strongest reading.** As stated, for the niobium-facing flip-chip device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table A2
- **Summary:** Reproduced from Table A2.

### F-02: Comparable to planar devices

**Claim (verbatim).** "comparable to planar devices." (Abstract; Sec. V; Table A2a)

**Internal evidence.** Planar reference: T1 167 ± 34 µs, T2,echo (from Table A2a) 306 µs; flip-chip 159 and 294 µs.

**Literature.** None needed.

**Alternatives.** Whether the times imply equal loss is F-03.

**Standard practice.** Adequate for times.

**Strongest reading.** As stated for T1 and T2,echo.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table A2
- **Summary:** Mean times agree within the spread across qubits.

### F-03: Coherence preserved, no added loss

**Claim (verbatim).** "The comparable coherence performance between flip-chip and planar devices demonstrates that the asymmetric indium integration process preserves transmon coherence and does not introduce significant additional loss channels within the sensitivity of the present measurements." (Sec. V; Abstract ("coherence-preserving"))

**Internal evidence.** Flip-chip qubits average 3.75 GHz. The design places them at 4.5 GHz when planar (Sec. IV), about 4.4 GHz after the measured −2 % offset. Sec. VI describes the reference as qubits "fabricated without flip-chip integration", so apparently a separate sample. If it has that design, Q = 2πfT1 is about 4.6×10⁶ planar and 3.7×10⁶ flip-chip, a ratio of 1.23 (Welch test on the per-qubit Q, p ≈ 0.08). The paper does not give the reference frequency. App. G describes a design for before-and-after comparison, but Table A2 reports none labelled as the same qubits. No sensitivity figure is given.

**Literature.** None needed.

**Alternatives.** Loss with a frequency-independent T1 (for example quasiparticles) would make the T1 comparison fair; dielectric loss at fixed Q would not.

**Standard practice.** Compare quality factors, on the same qubits before and after, with the reference frequency stated (P-14).

**Strongest reading.** T1 and T2,echo after flip-chip integration are similar to those of planar qubits; a large loss channel (several-fold) is excluded, a change of some tens of percent in Q is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV design frequencies, Table A2
- **Would settle it:** Q1 for the same qubits before and after bonding, at stated frequencies.
- **Summary:** Equal T1 at a lower frequency means a lower Q; added loss near 25 % is not excluded.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03
- Registry changes made in this phase: none
