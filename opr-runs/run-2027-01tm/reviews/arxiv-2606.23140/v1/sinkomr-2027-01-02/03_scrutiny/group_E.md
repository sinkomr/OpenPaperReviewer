# Group E: Anisotropy, electronic structure and first principles

### E-01: anisotropy, claim

**Claim (verbatim).** "At 2 K, ρxx for I ∥ c is about 12 times higher than that for I ∥ a, indicating a significant anisotropy" (Sec. III C, Fig. 3b)

**Check.** Ratio 600/48.5 = 12.4 (calculation). No geometry or uncertainty is given, so the absolute ratio carries the geometric-factor error of two contact layouts.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3b reads 600 against 48.5 uOhm cm.

### E-02: anisotropy, claim

**Claim (verbatim).** "The observed anisotropy in longitudinal resistivity and magnetoresistance underscores the very nature of the Fermi surface of the EuAuAs, as confirmed by first-principles calculations." (Abstract; Secs. III C, IV, V)

**Internal evidence.** Fig. 8d shows nearly cylindrical sheets. No velocity average or Boltzmann conductivity is computed. rho_c/rho_a is about 430/74 = 5.8 at 300 K and 12 at 2 K (Fig. 3a), so a temperature-independent band shape cannot be the whole explanation; magnetic scattering changes it by a factor of two. The Fermi surface is computed for one of two nearly degenerate helices.

**Literature.** Ref. [45] computes a different (A-type) ground state [C-001].

**Alternatives.** Anisotropic spin-disorder scattering, stacking faults or flux inclusions along c.

**Standard practice.** Compute sigma_zz/sigma_xx with constant relaxation time and compare.

**Strongest reading.** The measured anisotropy has the sign a quasi-2D Fermi surface would give.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 8d
- **Would settle it:** Boltzmann transport on the computed bands; quantum oscillations or ARPES.
- **Summary:** A quasi-2D computed Fermi surface is consistent with the anisotropy, but no conductivity is computed.

### E-03: anisotropy, claim

**Claim (verbatim).** "This pronounced mobility anisotropy is due to the cylindrical nature of the FS of EuAuAs, with its principal axis along kz . Such a geometry leads to enhanced scattering for transport along the out-of-plane direction" (Sec. III D)

**Check.** The mobility ratio (11) essentially repeats the resistivity ratio, since n is similar. A cylinder gives heavy c-axis transport (small v_z); the claim of enhanced scattering is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III D, Fig. 8d
- **Would settle it:** Computed effective masses.
- **Summary:** Band shape sets effective masses, not by itself the scattering rate, and neither is computed.

### E-04: anisotropy, claim

**Check.** Consistent with the measured metallic resistivity and with the Eu 4f states placed below E_F.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 8 shows bands crossing E_F near Gamma.

### E-05: anisotropy, claim

**Claim (verbatim).** "our detailed theoretical calculations reveal that a helical spin structure is energetically more stable." (Sec. I; Sec. IV, Table I)

**Internal evidence.** Table I gives h-60 at -0.05, h-120 at 0, AFM-A at +0.73 meV/Eu. The margin over collinear order is small; no convergence test or uncertainty is given, and h-60, not the h-120 used for the bands, is lowest. The U = 6 eV statement has no numbers.

**Literature.** Ref. [45] compared collinear states only and found A-type order [C-001].

**Alternatives.** Incommensurate q, dipolar and single-ion terms are outside the set.

**Standard practice.** Energies against q for several U with convergence.

**Strongest reading.** Within the tested set at U = 5 eV, 60 and 120 degree helices are lowest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; C-001
- **Would settle it:** E(q) at several U with convergence tests.
- **Summary:** Among six commensurate states at U = 5 eV helices are lowest by 0.73 meV per Eu.

### E-06: anisotropy, claim

**Claim (verbatim).** "Upon increasing the Hubbard U , the relative stability of the two magnetic configurations changes, and for U = 6 eV the h-AFM-120 state becomes energetically more favorable than the h-AFM-60 state." (Sec. IV)

**Check.** No table or figure gives the U = 6 eV result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Table of energies at U = 6 eV.
- **Summary:** No U = 6 eV energies are given.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
