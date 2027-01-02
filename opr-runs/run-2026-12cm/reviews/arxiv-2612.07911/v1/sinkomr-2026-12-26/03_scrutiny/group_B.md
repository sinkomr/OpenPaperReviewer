# Phase 3: Group B, Stress and domain state of released resonators

### B-01: Average film stress

**Claim (verbatim).** "The average tensile stress of the FeGaB is 232 MPa for the NEB antennas and 279 MPa for the EB antennas." (§2.2, p. 7; S4)

**Internal evidence.** Eq. S3: δ = (h²·E_top − H²·E_bot) / [2(h·E_top + H·E_bot)]. NEB (h = 610 nm, E = 124.1 GPa, H = 500 nm, E = 330 GPa): (4.618e7 − 8.25e7)/(2 × 2.407e5) = −75.5 nm; paper: −124.4. EB (626, 136.8): −57.6 nm; paper: −95.2. With the computed δ, σ = E·κ·(z − δ) gives bottom/top/average 41/374/208 MPa (NEB) and 40/477/259 MPa (EB). The paper's stresses follow from its δ values, not from S3.
The model is also pure bending of the released bilayer, which omits any uniform (membrane) residual stress, and κ is an EB fit with no EB data plotted in Fig. 3b.

**Literature.** Not needed.

**Alternatives.** Other moduli or thicknesses than those listed could give the printed δ; none are stated.

**Standard practice.** Derived numbers should follow from inputs (P-16).

**Strongest reading.** Stresses of order 200–300 MPa; the conclusion that stress anisotropy far exceeds K_u is unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S4, Eqs. S1–S3
- **Would settle it:** The corrected inputs or formula.
- **Summary:** The stated neutral-axis positions do not follow from the stated formula and inputs; stresses come out about 10% lower.

### B-02: Direction of stress relief

**Check.** Fig. 3d is a sketch, but the NEB film annealed with its field across the anchors shows an easy loop along the anchor and a hard loop across it (Fig. 4b, c), as expected for positive λs with tension along the anchor. No strain map or FEM is given, so the size of the anisotropic part is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The NEB easy axis along the anchor is consistent with a larger tensile stress there.

### B-03: NEB domain state

**Claim (verbatim).** "In the NEB devices, the magneto-optical contrast and the alignment of the domains indicate that the magnetic anisotropy and the magnetization have rotated away from the direction induced during growth and annealing." (§2.3, p. 8)

**Internal evidence.** Fig. 4a shows two large domains magnetized along the horizontal (anchor) axis; Fig. 4b is a square loop along the anchor and 4c a hard-axis loop saturating near 40 mT, about 400 Oe. The last agrees with the stress anisotropy field 2K_me/(µ0·Ms) ≈ 380 Oe computed from the paper's numbers.

**Literature.** Not needed.

**Alternatives.** The demagnetization history along the anchor axis can itself produce two domains; the easy axis follows from the loops, not the image.

**Standard practice.** Number of devices imaged is not stated (P-19).

**Strongest reading.** As written, for the imaged device and its top layer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a–c
- **Summary:** Image and loops show two domains with an easy axis along the anchor.

### B-04: Canted single-domain state by MOKE

**Claim (verbatim).** "magneto-optic Kerr imaging shows a canted single-domain state in released resonators" (Abstract; §2.3, p. 8–9)

**Internal evidence.** Fig. 4d shows no domain contrast. A uniform image shows no domain walls within view but does not by itself give a direction; the arrow at roughly 45° is drawn, and no angle is derived from the data. Fig. 4e, along the anchor, is a square loop lying wholly at positive field (switching near 1 and 6 mT). Fig. 4f, across the anchor (the annealing direction), has no visible hysteresis, rises between about −5 and +40 mT, and resembles the NEB hard loop in 4c more than an easy axis. MOKE probes only the top layer (§4.3). The number of devices and their anchor widths are not given.

**Literature.** Not needed.

**Alternatives.** Magnetization lying almost along the anchor (see B-05); quadratic magneto-optic or illumination effects in the asymmetric 4f curve.

**Standard practice.** Vector or two-sensitivity imaging to get the angle, several devices (P-19).

**Strongest reading.** The top FeGaB layer of the imaged EB resonator is free of visible domains, unlike the NEB one, and its loops differ from NEB along the anchor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d–f; §4.3
- **Would settle it:** Vector Kerr imaging giving m(x, y) at zero field on several EB devices.
- **Summary:** A top layer without visible domains is shown for one device; canting angle and lower layers are not measured.

### B-05: Exchange bias holds the canting

**Claim (verbatim).** "the exchange-bias term holds the EB magnetization in a canted state instead of a full 90◦ rotation" (§2.3, p. 9)

**Internal evidence.** K_me = 2.9e4 J/m³ exceeds K_eff = 2.48e3 J/m³ by 12×. For stress easy axis along the anchor and unidirectional field H_EB across it, E = K·sin²θ − µ0·Ms·H_EB·sinθ, so sinθ = H_EB/H_K with H_K = 2K/(µ0·Ms). H_σ = 2 × 2.9e4 / (4πe-7 × 1.086e6) = 4.25e4 A/m = 534 Oe. With the uniaxial term (33 Oe) opposing, θ ≈ asin(28/(534 − 33)) ≈ 3° from the anchor, not a large canting. A 45° angle needs H_σ ≈ 73 Oe, an anisotropic stress about seven times smaller than used here. §2.3 says the stress relaxes differently along and across the anchor, so the net anisotropic part may well be far below the average stress; the paper does not give it, so the canting is not shown rather than excluded.

**Literature.** Standard single-domain energy minimization.

**Alternatives.** Pinning direction altered by the second anneal or release; a small net anisotropic stress; strong interlayer coupling.

**Standard practice.** A quantitative macrospin or micromagnetic calculation (P-7).

**Strongest reading.** Exchange bias adds a torque toward the annealing direction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.3, S4 table
- **Would settle it:** A measured canting angle and a calculation with the anisotropic stress component.
- **Summary:** The paper's own anisotropy numbers predict only a few degrees of canting.

### B-06: Remanence in both directions

**Claim (verbatim).** "with significant remanence for fields applied both parallel and perpendicular to the antenna axis" (§2.3, p. 9; Fig. 4e, f)

**Internal evidence.** In Fig. 4e the zero-field signal equals the lower saturation level, so remanence along the anchor is shown. In Fig. 4f the two branches coincide and the zero-field signal (about 46220) is at the negative-field level (46225), with the transition centred near +15 to +20 mT, far from the 3 mT exchange field. That is not the signature of a canted easy axis, where remanences of opposite sign, reduced from saturation, are expected for an unbiased component.

**Literature.** Not needed.

**Alternatives.** A large bias along this direction, or an even-in-field optical signal.

**Standard practice.** Normalized loops with saturation reached and quantified remanence (P-3).

**Strongest reading.** Remanence along the anchor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e, f
- **Would settle it:** Normalized M/Ms loops with the remanence values.
- **Summary:** The perpendicular loop has no hysteresis and its zero-field level sits at one saturation level.

### B-07: Layer-by-layer configuration

**Claim (verbatim).** "In the NEB stack, magnetostatic coupling is expected to favor alternating magnetization between adjacent FeGaB layers, whereas the additional exchange-bias interaction in the EB stack aligns all layers along canted directions." (§2.3, p. 9; Fig. 4g, h)

**Internal evidence.** Fig. 4g, h are schematics. MOKE sees the top layer only (§4.3). The NEB statement is worded as an expectation. Fig. 1a concerns unstressed films, and even there one layer behaves differently (A-01).

**Literature.** Flux closure in non-magnetic/magnetic multilayers is established (ref. 19 [C-005] uses it), but its presence in these released discs is not shown.

**Alternatives.** Domains in buried EB layers; parallel NEB layers.

**Standard practice.** Micromagnetic simulation or depth-sensitive probing (P-12).

**Strongest reading.** A plausible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g, h; §4.3
- **Would settle it:** Micromagnetics with the measured stress, or depth-sensitive magnetometry on released devices.
- **Summary:** No measurement or calculation probes the buried layers in the released device.

### B-08: Larger initial torque

**Claim (verbatim).** "the canted configuration of the EB devices generates a larger torque under the same strain" (§2.3, p. 9)

**Internal evidence.** Asserted. Magnetoelastic drive torque scales as sin 2θ between magnetization and strain axis, so the claim follows if θ is large; θ is not measured (B-04) and the paper's numbers give a few degrees (B-05). The dynamic strain in a thickness-mode disc is also not stated.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A torque or susceptibility estimate (P-7).

**Strongest reading.** Would hold for a large canting angle.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: §2.3
- **Would settle it:** Measured θ and released-film susceptibility.
- **Summary:** Depends on a canting angle that is not measured.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-07
- Registry changes made in this phase: none
