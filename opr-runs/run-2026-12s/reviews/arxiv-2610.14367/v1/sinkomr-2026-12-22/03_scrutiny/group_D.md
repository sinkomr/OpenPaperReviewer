# Group D: First-principles calculation

### D-01: Hedgehog texture

**Claim (verbatim).** "a topologically non-trivial hedgehog-type BC distribution appears." (Results p. 8; Fig. 3b)

**Internal evidence.** The text says the curvature points toward H in the kx-ky plane and away from H along kz. Fig. 3b shows arrows shrinking to zero at H, and Fig. 3c has gradients (-,-,+). A monopole (hedgehog) is radial with one sign and grows toward its centre. The plotted pattern is the divergence-free form (-q_x, -q_y, +2q_z). No band index or topological charge is given.

**Literature.** Tsirkin et al. find Weyl points at H near the bottom of the conduction band, and a non-degenerate valence-band edge where the curvature vanishes at q_z = 0 [C-002].

**Alternatives.** Fig. 3b may show the valence band, relevant to p-type samples; then no monopole sits at the plotted point.

**Standard practice.** State the band and compute the charge.

**Strongest reading.** The calculated curvature near H has gradients of opposite sign in-plane and along kz, which give a traceless dipole.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, p. 8; C-002
- **Would settle it:** The band index of Fig. 3b and a Chern number on a surface around H.
- **Summary:** Fig. 3b shows a field that vanishes at H, points inward in-plane and outward along kz; that is a linear saddle texture, not a monopole hedgehog.

### D-02: Texture reversal between enantiomers

**Check.** Fig. 3c shows reversed gradient vectors; Tsirkin et al. state that D flips sign for the other enantiomorph [C-002]. The word 'hedgehog' is treated under D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-002
- **Summary:** Inversion maps one enantiomer on the other and reverses the curvature gradients, as Fig. 3c shows.

### D-03: Calculated sign reversal

**Claim (verbatim).** "The BCD also reverses its sign for opposite handedness, consistent with the experimentally observed chirality-dependent cross-axial NHE." (Results p. 9; Abstract; Fig. 3d)

**Internal evidence.** The curves for the two enantiomers are mirror images. Just below the valence-band edge the LH Dxx is slightly positive, the sign of the Table 1 value. This agreement depends on the lead polarity and axis convention, which are not stated, and holds only near the edge: deeper in the band the LH value is negative. Magnitude is treated in E-04.

**Literature.** Tsirkin et al.: D flips sign for the left-handed structure [C-002].

**Alternatives.** Not applicable.

**Standard practice.** State the sign convention linking wiring to crystal axes.

**Strongest reading.** The calculated dipole is odd in chirality.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; C-002
- **Summary:** Fig. 3d shows exact sign reversal of Dxx, Dyy and Dzz, as symmetry and an independent calculation require.

### D-04: Calculation as explanation of the data

**Claim (verbatim).** "First-principles calculations attribute this behavior to a topologically nontrivial hedgehog-like BC texture near the H points" (Abstract)

**Internal evidence.** Fig. 3d gives |Dxx| of about 0.005 or less from the gap edge to about 0.16 eV below it, against 0.062 and 0.068 extracted. No calculation is made at the devices' carrier density, and no map connects the texture at H to the dipole at the Fermi level.

**Literature.** Tsirkin et al. obtain D∥ below 0.005 within 0.06 eV of the valence-band edge, i.e. |Dxx| below 0.0025 [C-002].

**Alternatives.** Extrinsic scattering, or errors in the extraction (E-03, C-07), could produce the large measured value.

**Standard practice.** Evaluate the calculation at the measured Fermi level (P-18).

**Strongest reading.** Narrower statement established: first-principles calculations give a traceless Berry curvature dipole in Te, from curvature whose gradients change sign between enantiomers, so it reverses with handedness (D-02, D-03; Fig. 3b-d). They do not account for the size of the measured signal (E-04), and the texture is not shown to be a hedgehog (D-01).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b-d; C-002
- **Would settle it:** BCD computed at the measured carrier density and temperature, compared with an intrinsic part isolated from the data.
- **Summary:** Calculation supports a chirality-odd dipole, not the measured size: near the valence-band edge it is over ten times smaller, and the texture is not shown to be a hedgehog.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
