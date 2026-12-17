# Group A: Device and basic transport

### A-01: Superconducting window

**Check.** Fig. 1(b,c) shows the supercurrent region closing at about +-100 to 110 mT in both sweep directions (read +-10 mT), as stated. Routine and plain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1(b,c) shows the window at about +-110 mT in both sweeps.

### A-02: Hysteretic features and abrupt changes near +-25 mT

**Check.** Fig. 1(b,c) shows differently placed finite-resistance structure in the two sweep directions and abrupt changes near +-25 mT, as stated; the coercive scale is consistent with about 30 mT reported for related EuS wires [C-008]. Note: the Fig. 1 caption gives V_PG = -5 V, whereas the interferometer data use +5 V (P-15); this is a labelling point, not a conflict with the claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1(b,c) shows hysteresis and abrupt changes near +-25 mT.

### A-03: Gap of 110 ueV, roughly half the bulk Al gap

**Check.** SM Fig. S3 assigns peaks to MAR orders n = 2-5 and fits |V_n| = 2Delta/(en) to give Delta = (110 +- 3) ueV. Recomputed: n = 2 gives 110 uV, n = 5 gives 44 uV; the fit passes close to the markers as drawn. The tunnelling device of SM Fig. S4 (a different wire, same growth batch) shows peaks near +-120 uV, about 10 percent higher, which the text treats as agreeing approximately. The n = 1 feature (at 2Delta = 220 uV) is not shown. "Roughly half the bulk Al gap" is not given a bulk value; the paper's own simulation table (SM Table I, p. 12) lists Delta = 0.23 meV for the Al shell, against which 110 ueV is 0.48, and the related wires of [C-008] show about 230 ueV in tunnelling. The gap used is near zero field, in a junction whose Al is removed over about 100 nm, so a gap below the shell gap is expected from many causes. Two independent estimates agree within about 10 percent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** MAR peaks and a second device give 110-120 ueV; 110 ueV is 0.48 of the Al gap in SM Table I, no bulk value is cited.

### A-04: Reduced gap and hysteretic subgap structure highlight magnetic proximity

**Internal evidence.** The hysteresis of the subgap structure (Fig. 1b,c) is tied to the field history and so to the EuS. A reduced gap is not itself diagnostic: thin Al shells in InAs hybrids and the etched junction region can lower the gap without any ferromagnet, and no EuS-free wire's gap is shown (the reference wire is not measured on its own). **Literature.** Related EuS wires show a gap of about 230 ueV and EuS-induced splitting that depends on field history [C-008]. **Alternatives.** Thinner Al, field, and quasiparticle effects; the paper offers no measurement excluding them. **Strongest reading.** The hysteretic subgap structure reflects the EuS state; the size of the gap reduction is not shown to be a magnetic-proximity effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b,c); SM Fig. S3; C-008
- **Would settle it:** the gap of the same junction in a wire or junction without EuS (the reference wire measured alone), at zero field.
- **Summary:** The hysteresis points to the EuS; the gap reduction alone does not.

### A-05: Junctions defined by Al etch leaving EuS intact

**Check.** SM p. 9 gives the etch recipe "optimized to minimize the impact on the EuS layer", followed by Ar-ion cleaning (25 W, 9.5 min). The SEM of Fig. S1(b) shows the shell and the etched gap but cannot distinguish EuS in the gap region. The EuS-tied hysteresis in Fig. 1 arises from the shell-covered segments as well as the junction. Survival of the EuS in the junction is therefore stated and plausible, not directly shown; a missing optional characterisation is a note (it is carried to Topic 2 in `05_methods.md`).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Process described; EuS survival in the gap is stated, not imaged.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05 (B, D), A-03 (A-04)
- Registry changes made in this phase: none
