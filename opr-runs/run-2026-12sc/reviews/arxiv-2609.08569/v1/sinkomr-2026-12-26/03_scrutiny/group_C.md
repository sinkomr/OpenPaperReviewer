# Phase 3: Group C, Measurement and extraction

### C-01: Four-wire 4.2 K measurement

**Check.** The circuit (Fig. 9) and Eq. (1) are described. The deposited raw traces [C-004], converted with the stated 1094 Ω and a voltage gain inferred from the curves, reproduce RN = 221 Ω of Fig. 11. The gain itself is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Circuit and bias equation are given.

### C-02: Ic obtained as κ times the gap current

**Claim (verbatim).** "the critical current can be determined by using the relation Ic = κIgap" (3, p.7)

**Internal evidence.** The text says κ is wafer-dependent and that the procedure of [10] "will be assumed". No κ value, switching-current histogram or uncertainty appears for wafer A or B. All Ic, jc and Vc values scale with κ. Figs. 10 and 11 both give Ic·RN = 1.40 mV.

**Literature.** In [C-001] κ was determined per batch from switching-current distributions of representative junctions, and IcRN was 1.7 mV. The relation Ic = κIgap itself is standard in that group.

**Alternatives.** In [C-001] κ = Ic/Igap is 0.60 (Table 1). Reading Igap·RN as about Vgap, as that table shows, the values here imply κ of about 0.5 (an estimate by this review). Vc may thus reflect a lower true IcRN, or a κ that does not belong to these wafers.

**Standard practice.** P-3: state κ, its uncertainty and its source.

**Strongest reading.** Ic values are proportional to the gap current with an unstated constant.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7; C-001
- **Would settle it:** κ for wafers A and B with the switching-current distributions behind it.
- **Summary:** κ is never given, nor the junctions or wafer on which it was determined.

### C-03: Rsg/RN as area-independent quality measure

**Check.** Using the subgap resistance at 2 mV is conventional [C-011, C-001]. Area independence holds for leakage distributed over the area; edge leakage would give a size dependence, which the paper could have plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard figure of merit, used the same way in the cited group baseline.

### C-04: IcRN as consistency test of the barrier

**Claim (verbatim).** "Vc = Ic RN , which indicates whether the tunnel barrier’s quality is consistent across the investigated junction areas" (3, p.7)

**Internal evidence.** Ic is not measured independently: it is κ times the current step at the gap (p.7). For a tunnel junction that step is set by Vgap and RN, so Igap·RN is fixed by the gap voltage (Figs. 15, 20 show it is nearly constant). Then Vc = κ·(Igap·RN) is area-independent by construction and cannot test barrier consistency.

**Literature.** [C-001] uses the same Ic definition.

**Alternatives.** A junction with pair-breaking defects would keep Igap·RN and could keep Vc, while its true Ic changed.

**Standard practice.** P-16: use an independently measured Ic (switching distributions) per junction.

**Strongest reading.** Vc constancy shows that the gap-current step scales with 1/RN, a consistency check of the IV analysis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.7, Figs. 10-11
- **Would settle it:** Vc from independently fitted switching-current distributions across sizes and wafer positions.
- **Summary:** With Ic = κIgap, Vc is κ·Igap·RN, two readings of the same quasiparticle branch, so it is nearly constant whatever the Cooper-pair barrier is.

### C-05: CMP pressure can damage the barrier

**Check.** The abstract of Yamamori et al. [C-008] concerns a voltage-standard array and its yield, not CMP damage; the full text was not reached (no open copy found). Nothing negative is concluded.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** The passage of [22] that reports CMP damage.
- **Summary:** Only the abstract of [22] was reached and it does not address this.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
