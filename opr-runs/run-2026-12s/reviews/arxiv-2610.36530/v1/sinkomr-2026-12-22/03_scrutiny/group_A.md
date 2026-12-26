# Group A: Design and model

### A-01: shape anisotropy

**Check.** Standard magnetostatics for a 0.5 × 8 µm ellipse; the two-branch AMR loops with switching near ±3.2 mT (Fig. 2a) are consistent with it, and crossed ellipses are reported as biaxial in [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shape anisotropy of elongated ellipses is standard and consistent with the measured loops.

### A-02: anisotropy-field estimate

**Claim (verbatim).** "For a typical value of Msat = 1 MA m−1 this gives µ0 HK = 5 mT, which agrees well with experimental observation as will be shown later." (p. 2)

**Internal evidence.** The review computed in-plane demagnetizing factors for an ellipsoid with semi-axes 4000 nm, 250 nm and t/2 (Osborn/Carlson integral). N_b − N_a = 0.0039 for t = 2 nm (4.9 mT at 1 MA/m), 0.0078 for 4 nm (9.8 mT) and 0.0117 for 6 nm (14.6 mT). The stated 4×10⁻³ therefore corresponds to 2 nm of magnetic material, while the stack has Py(2)/Co(2)/Gd(2). A lower net magnetization (Gd antiparallel) would reduce the 6 nm figure; no Msat is measured. The experimental 6.4 mT is itself inferred as 2 × Hswitch (B-05). Separately, Supp. Sec. 2 writes HK = 2K/µ0Msat², which is dimensionally wrong (it should be 2K/µ0Msat).

**Literature.** No citation given.

**Alternatives.** The agreement may be coincidental: thickness, net Msat and the reversal mechanism are all free.

**Standard practice.** State the magnetic thickness and measure Msat of the film (P-2).

**Strongest reading.** The estimate gives the right order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 2; Supp. Sec. 2
- **Would settle it:** Magnetometry of the full film (net Msat) and the thickness used in the estimate.
- **Summary:** The coefficient matches a 2 nm film, not the 6 nm trilayer; only order-of-magnitude agreement is shown.

### A-03: micromagnetic check

**Claim (verbatim).** "This is indeed the 90◦ switched state we are looking for, confirming that the 90◦ switching mechanism should work." (Supp. Sec. 1)

**Internal evidence.** Fig. S1 shows relaxation to a rotated centre after the arms of one ellipse are reversed by hand. The model is a 2 nm Py layer with K = 0, not the Py/Co/Gd ferrimagnetic stack; heating and the shield are not modelled; damping is not stated.

**Literature.** MuMax3 is cited [30].

**Alternatives.** In the real stack, incomplete or multidomain reversal could give a different end state.

**Standard practice.** Simulate the net magnetization and thickness of the actual stack, and state damping (P-12).

**Strongest reading.** In an idealised Py cross, shape anisotropy alone takes an imposed one-arm-pair reversal to a 90°-rotated centre.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Sec. 1
- **Would settle it:** The same run with the trilayer's thickness, net Msat and a stated damping.
- **Summary:** Shows plausibility in an idealised 2 nm Py cross, not in the fabricated stack.

### A-04: settling time

**Claim (verbatim).** "About 2 ns is predicted by the simulation to be enough to stabilize the magnetization in the rotated state, capping the repetition rate at 500 MHz." (Supp. Sec. 1)

**Internal evidence.** The settling time depends on the Gilbert damping, which is not given, and on the Py-only parameters of A-03. Cooling time between pulses is not considered.

**Literature.** None.

**Alternatives.** Thermal recovery may set a lower limit than magnetization settling.

**Standard practice.** State damping and show the sensitivity to it.

**Strongest reading.** The idealised simulation settles in about 2 ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Sec. 1
- **Would settle it:** Damping value and a thermal estimate, or pump-probe data.
- **Summary:** A simulation output with unstated damping; it is not a demonstrated repetition-rate limit.

### A-05: PHE slope formula

**Claim (verbatim).** "f ∆ρ/2 for ρxy , where f is the fraction of the signal that comes from the overlap region" (Fig. 3 caption; also Eq. 1b, Table I)

**Internal evidence.** The paper's own model (Eqs. S1–S4) gives a different coefficient. For M→ with field along y, each ellipse rotates by δ = h/√2 (from −2h cos(θ−90°) − cos²(θ−45°) minimised: sin 2δ = √2 h). Both rotate the same way, so θc = (θ1+θ2)/2 = h/√2. The arm terms sin 2θ1 + sin 2θ2 = cos 2δ − cos 2δ = 0. Eq. S4 then gives ρxy = (Δρ/2)·f·sin 2θc = fΔρ·h/√2. The review also minimised Eqs. S1–S4 numerically: the slope is 0.7071·fΔρ, not 0.5·fΔρ. The ρxx slope (1−f)Δρ/√2 and the offsets check out.

**Literature.** None needed.

**Alternatives.** A different definition of θc or h could change the factor; none is stated, and Eq. S3 with the same definitions reproduces Eq. 1a exactly.

**Standard practice.** Derivation shown for both channels (P-7).

**Strongest reading.** The sign and linearity of the PHE response are right; the magnitude is low by √2. With one Δρ, as in Eqs. S3–S4, taken from AMR (0.022 %, p. 3), the corrected f estimates are 0.16, 0.26 and 0.19, so correcting the formula leaves f ≈ 0.2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Sec. 2, Eqs. S1–S4
- **Would settle it:** Recompute Eq. 1b and redo the PHE-based f.
- **Summary:** The paper's own Eqs. S1–S4 give a PHE slope of fΔρ/√2; the stated fΔρ/2 is low by √2.

### A-06: one component per state and channel

**Check.** Within the macrospin model (identical arms, current along x, uniform field, small h) symmetry gives one non-zero first-order slope per state for each of ρxx and ρxy; the next sentence of the paper says the geometry selects which. Read as a model statement it holds; it is not an experimental test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the symmetry of the stated model for each measurement geometry.

### A-07: tip cancellation in PHE

**Claim (verbatim).** "The PHE response on the other hand comes only from the center of the ellipses because the canting of the magnetization in the tips always cancels out." (p. 4)

**Internal evidence.** First-order cancellation follows from Eq. S4 for two identical arms in the same uniform field with uniform current along x. It does not hold "always": a field gradient over the 8 µm arms, unequal arms (one is under gold, the other has been laser-switched) or a current direction that follows the arms breaks it. Fig. 4a and 4c, where the model predicts zero, show slopes (C-03).

**Literature.** Crossed-ellipse PHE sensors are reported to sense in the overlap region [C-011].

**Alternatives.** Residual arm signal would look like a central signal.

**Standard practice.** Measure the response to a local or gradient field.

**Strongest reading.** For an ideal symmetric cross in a uniform field the first-order arm terms cancel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Sec. 2; Fig. 4a, 4c; C-011
- **Would settle it:** PHE response to a field applied over one arm only.
- **Summary:** Cancellation is a property of an ideal symmetric cross in a uniform field, not shown for the device.

### A-08: AMR weighted to tips

**Check.** With f ≈ 0.2 from the paper's three estimates (all below 0.3 even after A-05), most of the field-dependent AMR signal comes from outside the overlap. This rests on the same model whose offsets disagree with the data (B-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** All three f estimates put most of the signal outside the overlap.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-07, A-08
- Registry changes made in this phase: none
