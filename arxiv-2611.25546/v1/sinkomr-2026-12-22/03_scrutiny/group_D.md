# Group D: AMD model

### D-01: Rotation induces ferroic AMD

**Claim (verbatim).** "We show that the staggered rotation of the FeO6 octahedra gives rise to ferroic AMD components despite the antiparallel spin alignment." (Abstract; Sec. V, App. D)

**Internal evidence.** Fig. 7 shows t_z ∝ sin(3 Omega) per state, same sign on Fe1 and Fe2; Eq. (S3) gives the mechanism. **Literature.** The same operator-level mechanism is described for trigonal antiferromagnets [C-008]. **Alternatives and limits.** t_z has opposite signs for psi_a and psi_b (App. D), so the net value depends on their unequal occupation or on the multiplet intermediate state; the arrows of Fig. 7 (spin-orbit 1e-6) do not give the net size. **Strongest reading.** As written, as a model and symmetry result, without a magnitude.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 7, S2; C-008
- **Summary:** A symmetry-consistent model result: opposite rotations and antiparallel spins give the same sign of t_z.

### D-02: AMD modulated along the cycloid

**Claim (verbatim).** "As the local magnetic symmetry varies with the cycloidal phase, these AMDs are spatially modulated" (Abstract)

t_z is odd in the in-plane component of N, which reverses over the 62 nm period (Figs. 8a, b: f_z changes sign between pi/2 and 3pi/2). The waveform is a separate point (D-06). This is a property of the model; the measurement does not image it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8; Sec. V
- **Summary:** t_z must reverse with the in-plane Néel component, so it is periodic with the cycloid.

### D-03: Amplification in the intermediate state

**Claim (verbatim).** "In the intermediate states, the additional 3d electron and the core hole enhance the orbital anisotropy, so that the symmetry-allowed AMD contribution is amplified in the resonant response." (Sec. V, p.7)

**Internal evidence.** No number compares the two. The plausible argument (d6 with a core hole is less isotropic than d5) is not quantified; the computed f_z is 0.028 of f_y at maximum. **Strongest reading.** Amplification is possible. The sources [58], [59] were not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Fig. 8(b)
- **Would settle it:** Quote the ground-state T_z expectation value beside the intermediate-state-resolved contribution.
- **Summary:** No ground-state against intermediate-state comparison is shown.

### D-04: Angle factor and parity

**Check.** Re-derived: F_pi'sigma = cos2theta f_z + sin2theta f_x, F_pi'pi = -sin2theta f_y; with ferroic f_x = 0 the result matches (A3). At 709 eV (wavelength 1.75 nm) and a 62 nm period, 2theta = 1.6° and sin2theta = 0.028, which the paper does not state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (A1)-(A5)
- **Summary:** Re-derived; the factors and the parity follow.

### D-05: Oscillatory z-axis spectrum from the AMD

**Claim (verbatim).** "The XMCD along the z axis originating from the AMD exhibits an oscillatory spectral shape" (Sec. V, p.7; Fig. 3(c))

**Internal evidence.** Fig. 3(c) shows an oscillatory z spectrum that grows with Omega and vanishes at Omega = 0, which ties it to the rotation. **Gap.** The z-axis dipole also contains any spin and orbital z components induced by the same rotation; they are not separated (P-11). **Strongest reading.** A rotation-induced z-axis dipole response with oscillatory shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), App. C
- **Would settle it:** Decompose with sum rules or by operator expectation values per intermediate state.
- **Summary:** The computed z spectrum is oscillatory, but it is not decomposed into spin, orbital and T_z parts.

### D-06: Single sinusoid for s_F and t_z

**Claim (verbatim).** "Both the canted spin and AMD components are modulated with QF" (S1 caption/text; App. A)

**Derivation.** Under the threefold axis through each Fe site, t_z is invariant and the in-plane Néel vector rotates, so t_z has no linear term; the lowest is Lx(Lx² - 3Ly²), consistent with the 120° periodicity of Fig. 7. Along the cycloid Lx = L sin(phi), so t_z ∝ sin³(phi) = (3 sin phi - sin 3phi)/4: a QF component plus a 3QF component one third as large in amplitude. Sampling at phi = 0, pi/2, pi, 3pi/2 (App. C) cannot distinguish sin³ from sin. **Effect.** The QF component survives, so the mechanism stands; a weak 3QF satellite is predicted and not discussed (it lies outside the field of Fig. 2b).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (A3), App. C; C-006
- **Would settle it:** Compute f_z at many phases and search for ±3QF.
- **Summary:** Threefold symmetry makes t_z cubic in the Néel vector, implying a third harmonic that four-phase sampling cannot show.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
