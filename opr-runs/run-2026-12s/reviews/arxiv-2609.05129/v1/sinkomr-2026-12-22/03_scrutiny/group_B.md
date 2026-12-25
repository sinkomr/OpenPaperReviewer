# Phase 3: Group B, phonon calculations

### B-01: imaginary branches

**Claim (verbatim).** "Phonon calculations show imaginary branches with instability around the Γ point as well as at finite wave vectors approaching 𝒒 ⃗ 𝒃 ∼ 0.5" (Sec. 2.3, Fig. 3a)

**Internal evidence.** Fig. 3a shows about −70 cm^-1 at Γ and at both boundary points. With a 1×2×1 supercell only q = 0 and q_b = 1/2 are computed directly; other points are interpolated.

**Literature.** No independent calculation was opened.

**Alternatives.** Insufficient k sampling, smearing or relaxation could produce imaginary modes; no convergence test is shown (this qualifies the meaning, not what was computed).

**Standard practice.** Convergence tests with larger supercells (P-12).

**Strongest reading.** Within these settings, the harmonic calculation has imaginary branches at Γ and q_b = 1/2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Figure shows imaginary branches at Γ and at the zone boundary.

### B-02: link to q_CDW

**Claim (verbatim).** "this finite-𝑞 instability occurs close to the experimentally reported CDW modulation vector, ⃗ 𝑪𝑫𝑾 ≈(0, 0.483, 0), suggesting a direct connection" (Sec. 2.3)

**Internal evidence.** The imaginary branch is as deep at Γ as at the boundary (about −70 cm^-1), and a 1×2×1 supercell samples only q_b = 0 and 1/2. No minimum at 0.48 is shown.

**Literature.** ARPES finds no states linked by q [C-005], so a lattice origin is plausible, but this calculation does not locate the wave vector.

**Alternatives.** A numerical or structural instability of the computed cell would give both features.

**Standard practice.** Supercells or DFPT q points able to resolve q_b near 0.48, with convergence (P-12).

**Strongest reading.** The harmonic structure is unstable at some wave vectors including the zone boundary.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; SI Sec. I.G
- **Would settle it:** Converged phonons on a q grid fine enough to locate the softest q_b.
- **Summary:** An equally deep Γ instability and a commensurate supercell grid cannot single out q = 0.483.

### B-03: Γ instability supports e-ph

**Claim (verbatim).** "The calculated Γ-centered phonon instability, together with anisotropic low-dimensional Fermi surface topology comprising electronic pockets near the Γ-point, reinforces the significance of e-ph coupling." (Introduction p3)

**Internal evidence.** The observed CDW is at q_b = 0.483 and the phase above 61 K is C2/m, yet the computed C2/m structure is unstable at q = 0 to a Bg mode (−70.51 cm^-1), which would lower the symmetry uniformly. The paper does not reconcile this.

**Literature.** None cited.

**Alternatives.** Imaginary modes arise from anharmonic stabilization, unconverged settings or an unrelaxed cell, without any e–ph mechanism.

**Standard practice.** Convergence tests, then finite-temperature or e–ph calculations (P-12).

**Strongest reading.** The calculation flags an instability of uncertain origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Sec. 2.3
- **Would settle it:** Converged phonons, smearing dependence, and e–ph linewidths.
- **Summary:** A q = 0 instability is not the observed modulation and does not by itself measure e-ph coupling.

### B-04: Ta(2)-Se dominate instability

**Claim (verbatim).** "the unstable low-frequency vibrational region, which is dominated primarily by contributions from the Ta (2)-Se sublattice" (Sec. 2.3, Fig. 3b-d)

**Internal evidence.** Below zero, Fig. 3b shows a very small Ta2 weight above Ta1. In Fig. 3d neither Se curve is distinguishable from zero there, and at low positive frequency Se1 exceeds Se2. No mode eigenvector is shown.

**Literature.** ARPES work associates the q modulation with Ni and Se and the 2q modulation with Ta2 [C-005].

**Alternatives.** Se or Ni motion could be comparable.

**Standard practice.** Show the eigenvector of the unstable mode or a PDOS on an expanded imaginary range.

**Strongest reading.** Among Ta sites, Ta2 carries more of the unstable weight.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d
- **Would settle it:** The eigenvectors of the imaginary modes.
- **Summary:** Ta2 exceeds Ta1 below zero, but the Se weights there cannot be read from the figure.

### B-05: dominant e-ph channels

**Claim (verbatim).** "First-principles calculations identify Ta(2)–Se octahedral vibrations and Ta–Se electronic states near Fermi level as dominant channels mediating the anisotropic e–ph interaction." (Abstract p1; Conclusion p11)

**Internal evidence.** SI Sec. I.G lists band structure, Fermi surface and harmonic phonons only. Orbital weights say which states are at E_F, and the PDOS which atoms move in unstable modes; neither couples the two or gives a direction.

**Literature.** No source supplies the missing calculation.

**Alternatives.** Other modes or bands could dominate the coupling and give the same plots.

**Standard practice.** Compute electron–phonon matrix elements, mode linewidths or α²F (P-12).

**Strongest reading.** Ta–Se states lie at E_F, and the computed instability involves Ta2 more than Ta1.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: SI Sec. I.G; Figs. 2c, 3b-d
- **Would settle it:** An electron–phonon calculation resolved by mode, band and direction.
- **Summary:** No electron-phonon calculation was performed.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
