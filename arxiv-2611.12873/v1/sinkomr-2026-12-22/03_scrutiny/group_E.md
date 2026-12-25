# Scrutiny: Group E, Calculations

### E-01: DFT magnetic ground state

**Claim (verbatim).** "DFT identifies an interlayer antiferromagnetic ground state with the Ce moments oriented along the [110] direction, preserving the tetragonal structure" (p. 5)

**Internal evidence.** SM III B: at U = 0.5 eV [110] is favoured over [100] by about 0.2 meV; at U = 1 eV the order reverses, [100] being more stable by about 5 meV, "and this trend is maintained up to U = 2 eV". The main text states the opposite as the ground state with no U. Also, SM III A says only internal atomic positions were relaxed from the experimental lattice parameters, which would not allow the reported orthorhombic lattice distortion.

**Literature.** Symmetry: in-plane moments along [110] allow εxy (ref. 26 [C-001] reaches this for (m,m) order), so a tetragonal result for [110] moments suggests the cell shape was constrained (hypothesis).

**Alternatives.** The authors' best reply is that U = 0.5 eV is the physical value, where SM III B does find [110] lowest. The paper does not say so or give a reason to prefer it, and the main text states no U.

**Standard practice.** Report total energies for all U and configurations, the relaxed cell (including the angle between a and b) and the choice of U.

**Strongest reading.** At U = 0.5 eV the [110] configuration is lowest by 0.2 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM III A, B; p. 5
- **Would settle it:** Full cell-shape relaxation for [110] moments and an energy table against U.
- **Summary:** The supplement says [100] is more stable than [110] from U = 1 to 2 eV (about 5 meV at 1 eV); [110] wins only at U = 0.5 eV, by 0.2 meV.

### E-02: [100] moments favour B1g

**Claim (verbatim).** "whereas moments pointing along the [100] favor a B1g orthorhombic distortion" (p. 5)

**Internal evidence.** Fig. S4 shows δ for [100] moments growing with U to about 2.2e-3, four orders above experiment at large U. The methods describe internal-position relaxation only.

**Literature.** Symmetry allows B1g strain for [100] moments [C-001].

**Alternatives.** None.

**Standard practice.** State the cell relaxation.

**Strongest reading.** For [100] moments the calculation gives a B1g distortion, under relaxation settings that need to be stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM III, Fig. S4
- **Would settle it:** State which lattice degrees of freedom were relaxed.
- **Summary:** A B1g distortion for [100] moments is symmetry-allowed and plotted, but the stated relaxation procedure could not produce it.

### E-03: B2g not from dipoles alone

**Claim (verbatim).** "This suggests that the experimentally observed B2g distortion cannot be driven by only dipolar magnetic degrees of freedom." (p. 5)

**Internal evidence.** The argument rests on E-01. The paper's own introduction says the leading coupling is εxy Mx My, so that moments along [110] drive B2g strain (p. 2).

**Literature.** Ref. 26 [C-001]: for the (m,m) antiferromagnetic state "it is the B2g irreducible representation of the tetragonal system that transforms trivially in this magnetic phase and εB2g can be finite".

**Alternatives.** The DFT null result for [110] may come from a fixed cell shape or the U choice (hypothesis). The sentence is hedged ("This suggests", p. 5) and at U = 0.5 eV the [110] state is tetragonal and lowest (SM III B), so the data do not rule the claim out; a symmetry-allowed coupling also does not show that it is large enough. The claim is therefore not established rather than disproved. A DFT calculation is not shown to resolve a strain of order 1e-7.

**Standard practice.** Test with a calculation that lets the cell shear.

**Strongest reading.** The DFT presented does not decide whether dipolar order alone can drive the B2g distortion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** C-001; paper: p. 2, SM III
- **Would settle it:** Cell-shear relaxation with [110] moments.
- **Summary:** Dipoles along [110] may couple bilinearly to B2g strain, as the cited analysis and the paper's introduction state, and the DFT does not show that the coupling is negligible.

### E-04: momentum-dependent B2g response

**Check.** Fig. 5a-b shows alternating sign; a B2g expectation value must change sign between diagonals.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Sign changes are visible and required by B2g symmetry.

### E-05: zone-boundary sheet less sensitive

**Check.** In Fig. 5a-b the boundary pockets are grey. The sentence concerns the B2g perturbation only; under B1g the same pockets respond most in Fig. 5d, which is worth saying. The sheet identification relies on ref. 27.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Under B2g the boundary pockets are near zero in both planes shown.

### E-06: Γ sheet prefers B2g

**Claim (verbatim).** "exhibit a much stronger overall sensitivity to the B2g perturbation than to the B1g perturbation" (p. 6)

**Internal evidence.** Fig. 5b vs 5d: strong B2g response on the star-shaped Γ sheet, weak B1g. Fig. 5a vs 5c: the outermost Γ-centred contour is coloured for B1g and grey for B2g. No integrated measure is given.

**Literature.** Sheet labels rely on ref. 27.

**Alternatives.** Which contour is the "onion" in each plane is not labelled.

**Standard practice.** Give a Fermi-surface average of |δE| per sheet.

**Strongest reading.** Peak sensitivity on the large sheet is higher for B2g.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Tabulate Fermi-surface averaged shifts for both perturbations.
- **Summary:** This holds in the top plane; in the basal plane the large outer contour responds to B1g and not to B2g.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
