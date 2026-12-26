# Group E: Significance and outlook

### E-01: Protected point reduces critical-current noise

**Claim (verbatim).** "allowing us to reduce the strong critical current noise susceptibility of superconductor-semiconductor hybrid devices."

**Internal evidence.** Fig. 3e shows a stationary f02(VG). The only dephasing measurement is one Ramsey trace at VG* (T2R = 144 ns). No T2 is reported at any other gate voltage, flux or device, so no reduction in dephasing is shown; the reduction shown is in the first-order slope of the frequency. With T1 of about 6.6 us the pure dephasing rate is about 1/144 ns - 1/(2 x 6.6 us), or 6.9e6 /s, so dephasing dominates at the protected point.

**Authors' best reply.** Susceptibility is the slope of the frequency, not a coherence time: Eq. (4) and Fig. 3a,e give df02/dVG = 0 while df01/dVG is large, hence df02/dEJ = 0 (C-06), and the sentence says first-order. This establishes the narrower statement (D-05, C-02). It does not establish a benefit for hybrid devices: critical-current fluctuations that are not equivalent to a change of the single EJ are not covered, and no measurement shows that the device dephases less there.

**Literature.** In gatemons at a gate sweet spot no appreciable difference in T2R from a sloped point was found [C-004], so a stationary spectrum does not guarantee a gain.

**Alternatives.** The short T2R could come from flux noise (but half flux is also a flux sweet spot), second-order gate noise, a gate set off the stationary point, or fluctuations in the junction that the first-order argument does not cover. The paper does not separate these.

**Standard practice.** T2R and echo versus VG through VG*, showing a peak (P-5).

**Strongest reading.** The f02 frequency is first-order insensitive to gate voltage at VG* (D-05), so the frequency is less susceptible to slow gate-voltage fluctuations to first order. A reduction in dephasing, or in critical-current noise susceptibility as felt by the device, is expected from that but not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Conclusions; C-004
- **Would settle it:** T2 Ramsey and echo versus gate voltage across VG*.
- **Summary:** The spectrum is first-order insensitive, but no measurement shows a coherence gain; the one Ramsey time there is 144 ns.

### E-02: Missing component for coupling conjugate variables

**Claim (verbatim).** "broadens the toolbox of superconducting circuits with a critical missing component that enables the coherent coupling of conjugate variables."

**Internal evidence.** Figs. 2-4 show a classical gate voltage driving one mode. The conclusions say the native quantum interaction has yet to be realized, so the limitation is stated.

**Literature.** The two-mode quantum coupling is the proposal of [24] [C-001].

**Strongest reading.** The device realizes the drive (classical-source) limit of that coupling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusions; C-001; C-005
- **Would settle it:** A two-mode experiment showing an avoided crossing or exchange mediated by the gate.
- **Summary:** What is shown is a classical parametric drive of cos phi; coupling of two quantum variables is left to future work, as the conclusions say.

### E-03: Three near-term applications

**Claim (verbatim).** "it can facilitate interactions between fixed-frequency modes, grant symmetry-selective control of otherwise dark transitions, and govern the switching between transverse and longitudinal readout methods."

**Internal evidence.** Dark-transition control is shown (D-01). No two-mode or readout-switching measurement or calculation is given.

**Literature.** Parametric gates between gatemons by ac modulation of EJ have been simulated [C-005], which makes the first application plausible; it is not shown here.

**Strongest reading.** Control of a parity-forbidden transition is shown; the other two are prospects.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusions; C-005
- **Would settle it:** Relabel the other two as prospects or cite calculations.
- **Summary:** Symmetry-selective control is demonstrated; the other two applications are prospects not shown here.

### E-04: Quantum version rate 100 kHz to 1 MHz

**Check.** Ref. [24] Appendix A 6, Figs. 5-7, plots |g/h| from about 0.01 to 10 MHz across junction types and gate voltages, with nanowire and 2DEG peaks near 0.1 to 2 MHz [C-001]. The figures concern gatemon-based data, not a transmon-pad design as such.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The cited estimates for nanowire and 2DEG junctions fall in about this range.

### E-05: Primitive for non-reciprocity and protected modes

**Check.** [C-001] designs a gyrator from this coupling and mentions protected states as a further route.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Stated as a prospect; [24] works out the non-reciprocal case.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
