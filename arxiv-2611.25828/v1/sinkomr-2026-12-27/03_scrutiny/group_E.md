# Phase 3: Group E

### E-01: dipolar helices inferred

**Claim (verbatim).** "the torsional strain in these structural helices necessarily also causes dipolar helices to form, inferred through consideration of pertinent piezoelectric tensors and flexoelectric coefficients." (Abstract)

**Internal evidence.** S9 applies LiNbO3 piezoelectric constants to the modelled strain for a head-to-head profile and finds in-plane piezoelectric polarisation up to about 0.2 C/m². The order is right: 2 × 3.7 C/m² × a shear strain of about 0.02 to 0.03 gives 0.15 to 0.2 C/m².

**Literature.** The piezoelectric constants are quoted from a handbook that was not opened; e15 = 3.7, e22 = 2.5, e33 = 1.3 C/m² are the familiar values (recollection).

**Alternatives.** Free carriers at a conducting charged interface [C-001] would screen fields, not remove strain-induced dipoles.

**Standard practice.** A model inference, clearly labelled as inferred; no measurement of the polarisation is claimed (P-15).

**Strongest reading.** As written: a transverse, sense-carrying polarisation accompanies the torsion and, added to P_z, gives twisted field lines. It inherits the amplitude uncertainty of the structure (C-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S9, Fig. S9.1
- **Summary:** Given the torsional strain, piezoelectric polarisation in LiNbO3 follows; the claim is stated as an inference.

### E-02: polarisation rotates with depth

**Claim (verbatim).** "which rotates on moving away from the interface in concert with the structural helical rotation." (p.5)

**Internal evidence.** In Eq. S6.4 the displacement is a fixed in-plane pattern times exp(−q_m z). Every strain component then decays with the same factor, so the piezoelectric polarisation at a given (x,y) changes in magnitude, not direction. The anisotropic numerical solution may add some rotation, but no figure shows the polarisation at different depths.

**Alternatives.** Not applicable.

**Strongest reading.** The strain-induced polarisation decays with depth. Field lines of P_z plus this component still twist around the cell axis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S6 Eq. S6.4; Figs. S9.1
- **Would settle it:** Plot the in-plane polarisation direction at fixed (x,y) against z from the anisotropic solution.
- **Summary:** No depth series is shown, and the paper's simplified solution keeps the direction fixed with depth.

### E-03: flexoelectric part opposes piezoelectric

**Claim (verbatim).** "Flexoelectricity generates a somewhat similar polarisation contribution, but in an opposing sense and smaller by an order of magnitude (fig. 2d)." (p.5-6)

**Internal evidence.** S9.2 is p = μ_L∇(∇·u) − μ_R∇×(∇×u) = (μ_L − μ_R)∇(∇·u) + μ_R∇²u. For the transverse mode of S6.4, ∇·u = 0 and ∇²u = (−q² + q²)u = 0, so the term is identically zero. What Fig. S9.1c shows therefore comes from the assumed 2 pm longitudinal part, elastic anisotropy and numerical error. S9 itself calls the pattern illustrative, and Fig. 2d's flexoelectric arrows are not visibly vortical.

**Alternatives.** A real trigonal flexoelectric tensor could give a transverse response of either sign; it is unmeasured, as S9 says.

**Standard practice.** A sensitivity range for an unknown tensor (P-15). The size uses f = 10 V, ε = 40: μ = ε0·40·10 = 3.5×10⁻⁹ C/m (checked).

**Strongest reading.** Flexoelectric polarisation is probably smaller than piezoelectric here; its sense is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S9 Eq. S9.2; S6 Eqs. S6.2–S6.4
- **Would settle it:** Compute the flexoelectric term with a stated anisotropic tensor, or show how sense and size vary with μ_L and μ_R.
- **Summary:** The sense comes from an assumed isotropic tensor under which the main transverse mode contributes nothing.

### E-04: same handedness for both charged interfaces

**Claim (verbatim).** "even in tail-to-tail or head-to-head interfaces, the handedness of structural distortions and dipolar patterns is the same." (p.6)

**Internal evidence.** S9 finds the piezoelectric circulation opposite between head-to-head and tail-to-tail, while P_z also reverses; the product that sets helicity is unchanged. The structural sense is set by the twist sign.

**Alternatives.** This is a model symmetry statement; no tail-to-tail data are shown (A-04).

**Strongest reading.** As a statement about the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S9, p.32
- **Summary:** Reversing c flips both P_z and the piezoelectric circulation, leaving helicity unchanged.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
