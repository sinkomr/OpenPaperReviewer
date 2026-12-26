# Group F: Charge-trap alternative

### F-01: Charge traps are ruled out

**Claim (verbatim).** "the simulations rule out charge traps at any of these locations because the gate-referred voltage shift of the charge trap is found to be at least 2.4 mV, which is an order of magnitude higher than the experimentally measured value of 200 µV[15]" (Appendix A, p.7)

**Internal evidence.** Fig. 5: 2420 to 2460 µV at 0.1 nm below the gate, 2600 to 3100 µV at 1 nm; 2.4 mV is 12 times 0.2 mV. The 0.1 nm shift is nearly uniform over the area and barely below the 1 nm one. A trap exchanging an electron with a gate is a charge plus its mirror charge, a dipole of about 2h. The paper's TLF (0.35 e·nm) gives about 10.6 µeV (200 µV), so a trap at 0.1 nm (about 0.2 e·nm) should give about 0.1 mV, and one at 1 nm about 1 mV, not 2.4 and 2.6 to 3.1 mV. Including the image of the TLF itself, which roughly doubles its effective far-field dipole next to a gate, lowers these two estimates by a further factor of about 2 (about 0.06 and 0.6 mV; Phase 7 recomputation); the gap to the paper's values is then a factor of about 40 at 0.1 nm and about 4 to 5 at 1 nm. The scale-free point does not depend on these estimates: a shift of 2.4 mV at 0.1 nm and 2.6 to 3.1 mV at 1 nm is nearly independent of depth, whereas an image dipole grows in proportion to the depth.

**Literature.** [16] (C-005) describes the same mirror-charge scaling and finds tunnelling to the metal gives shifts too large for the noise "unless defect is less than 0.2 nm away from the metal", where the shift is of order 10 µeV, as measured here. The devices differ, so this flags rather than refutes; [15] (C-001) argues on other grounds that the TLF is not a simple trap. [3] (C-003) models TLFs as charges trapped in the oxide and screened by a nearby metal, "equivalent to a dipole oriented perpendicular to the 2DEG"; a trap about 0.2 nm below a gate would have the 0.35 e·nm effective dipole the paper infers for its fluctuator, which makes the 12-fold excess in Fig. 5 harder to read as physics.

**Alternatives and practice.** A numerical artefact near a gate, a charge added without its image, or partial screening could give a larger shift; a result this far above a screening estimate should be checked against the analytic charge-near-a-plane limit (P-16, P-26). None is given.

**Strongest reading.** In the paper's simulation, traps at three depths give at least 2.4 mV; its accuracy near the gate is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Appendix A p.7; C-005; C-001
- **Would settle it:** the simulated trap shift for depths 0.05 to 5 nm against the analytic charge-plus-image result.
- **Summary:** The near-gate shift looks too large against the paper's own TLF numbers, an image estimate and [16].

### F-02: A trap must be within tunnelling distance of a reservoir or gate

**Check.** This is the standard definition of a trap that switches (electron exchange with a reservoir), as in [15] (C-001) and [16] (C-005); the paper offers it as a premise, and it is fair.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Appendix A p.7; C-001; C-005
- **Summary:** A standard premise for a switching trap.

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01 (D-05, in the sense that the oxide-host reading would be affected if traps remained possible)
- Registry changes made in this phase: none
