# Phase 3: Group A, Samples, model and field alignment

### A-01: Model Chern numbers at ΔU = −14 meV

**Claim (verbatim).** "At 1.2°, the flat band carries a Chern number C = 3, which changes to C = 4 as the twist angle is raised to 1.4°." (Results, p. 3; Fig. 1b; Methods, continuum model)

**Internal evidence.** The claim is made for ΔU = −14 meV. I rebuilt the Hamiltonian exactly as written (Nt = 2, Nb = 4, vF = 6306.2 meV Å, v3 = v4 = 0.04 vF, t1 = 400, t2 = 0, w0 = 88, w1 = 110 meV) and computed the Chern number of the first conduction band with the lattice method of [C-012] (plane-wave cutoff 4–5 |q1|, 18×18 to 30×30 k grid). At ΔU = +14 meV: C = 3.000 at 1.2° and 4.000 at 1.4° (direct gaps 1.2 and 3.9 meV). At ΔU = −14 meV: |C| = 1.0 at both angles. So the two numbers are reproduced only with the opposite sign of ΔU (or an equivalent difference in layer ordering). The same calculation shows that C also depends on ΔU at fixed angle: at 1.2°, C = 4 at ΔU = 8 and 11 meV and 3 at 14 meV; at 1.4°, C = 4 from 8 to 17 meV.

**Literature.** A continuum model of the same stack by the same research group at θ = 1.38°, with different hopping parameters, also gives a ΔU-driven change between C = 4 and C = 3 at positive ΔU [C-001]. The cited source [C-011] tabulates γ0, γ1, γ3, γ4, which give vF, t1 and, approximately, v3 and v4; w0 and w1 were not found. Its γ3, γ4 leave the four signs and |C| unchanged.

**Alternatives.** An error in my implementation: the fact that the same code returns exactly 3 and 4 at +14 meV argues against it, but I did not have the authors' code. The cited model paper [C-010] writes the interlayer matrix for the opposite stacking chirality; with both stacks in that form, |C| = 3 and 4 again appear at +14 meV and not at −14 meV.

**Standard practice.** P-23: one value of ΔU is shown; no scan.

**Strongest reading.** The stated model gives a C = 3 band at 1.2° and a C = 4 band at 1.4° at ΔU = +14 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods continuum model, Fig. 1b; C-012; C-001; C-010; C-011
- **Would settle it:** The code, or a statement of the sign and layer ordering of ΔU actually used.
- **Summary:** The stated equations give C = 3 and 4 at ΔU = +14 meV, not at the stated −14 meV.

### A-02: Stacking verification

**Check.** The verification is stated but no image or spectrum is shown, including the post-stacking Raman check. The observed phenomena are those expected of rhombohedral stacks, so there is no sign it is wrong.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, device fabrication
- **Would settle it:** Infrared images and Raman spectra of the four devices, before and after stacking.
- **Summary:** No infrared images or Raman spectra of the devices are shown.

### A-03: Calibration of filling and twist angle

**Check.** From ED Fig. 7, θ = 2 arcsin(a/2λ) with a = 0.246 nm and λ = 10.095 nm gives 1.396°. The C = 4 slope at that density, Δν = C (e/h) B / n(ν=1) with n(ν=1) = 1.13×10^16 m^-2, is 0.34 at 4 T, matching the dashed line of Fig. 1g. Brown–Zak data are shown for 2+5 only, and no uncertainty on θ is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 7, Fig. 1g
- **Summary:** For 2+5, λ = 10.095 nm gives 1.396°, and fan slopes agree; other devices not shown.

### A-04: Compensation of in-plane field misalignment

**Check.** 1 % of B∥ = 2 T is 20 mT, larger than the critical perpendicular fields of about 10 mT (Fig. 5b). How Bz was chosen at each B∥, and its residual error, are not given. Rxx(B⊥) of Fig. 5a and the dV/dI maps are centred near zero, which limits the error for the states shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, electrical transport; Fig. 5b
- **Would settle it:** The compensation procedure and its residual, for example Rxx(B⊥) centred at zero at several B∥ for one state.
- **Summary:** The uncorrected component can exceed the measured critical fields, and the calibration of the correction is not described.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
