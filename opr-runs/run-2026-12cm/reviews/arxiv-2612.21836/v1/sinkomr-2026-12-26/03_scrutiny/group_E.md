# Phase 3: Group E, First-principles calculations

### E-01: DFT reproduces oscillation and sign change

**Claim (verbatim).** "First-principles calculations qualitatively reproduce the oscillatory decay and sign change of the IL-DMI." (Abstract)

**Internal evidence.** Fig. 6(b): D_y ≈ 0.7, 2.6, 0.00, 0.5, 0.00, −0.08 meV for 1–6 Ir layers. The measured bias reverses between 0.45 and 0.60 nm; DFT gives +2.6 at 0.47 and about 0 at 0.70. The negative value is 3% of the maximum, with no convergence estimate.

**Literature.** The shift-to-bridge procedure follows the paper's [28] [C-015].

**Alternatives.** Numerical noise around zero for the small entries. The model has no Pt, one top Co layer and the Co lattice constant.

**Standard practice.** Convergence with k points and a sensitivity to the imposed shift.

**Strongest reading.** A positive D_y at thin Ir that decays non-monotonically.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6(b), Fig. 5(a)
- **Would settle it:** Convergence test of the small values, and calculations with the structure as grown (Pt side, strain).
- **Summary:** Decaying oscillation appears, but the only negative value is −0.08 meV at 1.4 nm, not where the measured bias reverses.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
