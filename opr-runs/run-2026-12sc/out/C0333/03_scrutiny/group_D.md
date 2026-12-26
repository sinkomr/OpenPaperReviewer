# Phase 3: Group D, Transport and the resistivity contrast

### D-01: Quasi-1D constant-energy surfaces

**Claim (verbatim).** "yielding quasi-one-dimensional constant-energy surfaces with large v2x , as shown in Fig. 6" (Sec. IV C, p. 6)

**Internal evidence.** The sentence concerns the Cmcm and Pnma Neel and Stripe states. Fig. 6(a),(b) show small closed ellipsoidal pockets, mostly blue (low v_x^2), not quasi-one-dimensional sheets. Only the Stripe panel (c) shows open surfaces with high v_x^2. The text also places the Cmcm Neel occupied orbitals perpendicular to the leg, yet explains the channel by orbitals within the ladder plane.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Match text to panels (P-13).

**Strongest reading.** Only the Stripe state shows sheet-like surfaces.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(a-c)
- **Would settle it:** Rewrite the statement for the Stripe state only, or show other energies.
- **Summary:** Fig. 6(a,b) show closed pockets, not quasi-1D surfaces.

### D-02: Stripe hole anisotropy

**Claim (verbatim).** "for which σ xx /τ exceeds the transverse components by more than one order of magnitude" (Sec. IV C, p. 6)

**Internal evidence.** 5.61/0.30 = 19, 5.61/0.25 = 22, 7.06/0.29 = 24.

**Literature.** Not applicable.

**Alternatives.** k-mesh convergence is untested.

**Standard practice.** Routine.

**Strongest reading.** As stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II
- **Summary:** Ratios of 19-24 recomputed from Table II.

### D-03: Block-B anisotropy by carrier side

**Claim (verbatim).** "Its hole-side conductivity is largest along the ladder leg, whereas its electron-side conductivity is dominated by the z component" (Sec. IV C, p. 6)

**Internal evidence.** Holes: 1.28 > 0.96 > 0.45 and 1.70 > 0.49 > 0.32. Electrons: z = 1.51 and 2.13 against x = 0.62 and 0.85.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Routine.

**Strongest reading.** As stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II
- **Summary:** Matches Table II.

### D-04: Block-B lower leg hole conductivity

**Claim (verbatim).** "the Block-B state has substantially lower hole conductivity along the ladder-leg direction than the Stripe state" (Sec. V, p. 7)

**Internal evidence.** Ratios 5.61/1.28 = 4.4 and 7.06/1.70 = 4.1 (BaFe2Se3, chemical potential 0.1 and 0.2 eV into the valence band, common unknown tau).

**Literature.** Constant-relaxation-time sigma/tau is what BoltzTraP2 gives [C-019].

**Alternatives.** Different tau in the two states could alter the ratio of conductivities.

**Standard practice.** The statement is correct for sigma/tau.

**Strongest reading.** sigma_xx/tau is about 4 times lower in Block-B than Stripe for BaFe2Se3 at those levels.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II
- **Summary:** A factor of about 4 follows from Table II for sigma/tau.

### D-05: Magnetic order influences transport anisotropy

**Claim (verbatim).** "We find that the magnetic configuration strongly influences the stable crystal structure, orbital ordering, and transport anisotropy" (Abstract (transport-anisotropy part))

**Internal evidence.** Hole anisotropy sigma_xx/sigma_zz at Ev-0.1 ranges from 1.3 (Block-B) to 19 (Stripe).

**Literature.** Method is standard [C-019].

**Alternatives.** Structural changes accompany the spin order.

**Standard practice.** Rigid-band, constant-tau, 300 K, ordered-state structures.

**Strongest reading.** Computed band anisotropy depends on the magnetic state.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Summary:** Table II shows anisotropy varying strongly between states.

### D-06: Explanation of the resistivity contrast

**Claim (verbatim).** "providing a qualitative explanation for the much higher resistivity of BaFe2 Se3" (Sec. V, p. 7)

**Internal evidence.** Table II contains only BaFe2Se3; no BaFe2S3 transport was computed, so the S-Se contrast is inferred from two spin states of the selenide. The Stripe proxy is P21/c with claimed antiferroic orbitals (C-07), not the Cmcm stripe state that the argument assigns to BaFe2S3 (D-07). sigma/tau with the chemical potential inside a band is a doped, metallic quantity: it omits thermal activation across the gap, which controls an insulator's resistivity. The factor obtained (about 4 along the leg, 2-3 averaged) is far below the measured ratio (about 55 at 300 K, Fig. 2). At the default U = 3 eV the observed-order gaps do not differ (1.26 eV S Stripe, 1.23 eV Se Block-B). At U = 0, however, Table I(a) gives 0.13 eV for Stripe BaFe2S3 and 0.47 eV for Block-B BaFe2Se3, a contrast of the right sign that the paper does not use in this argument.

**Literature.** Measured activation energies are 0.13-0.2 eV for the selenide [C-003, C-004] and gap 0.06-0.07 eV for the sulfide [C-002], a difference that by itself gives a large resistivity ratio.

**Alternatives.** Activation energy (gap) difference; disorder and hopping conduction [C-004]; tau difference. None is excluded.

**Standard practice.** Compare the same compounds and quantity as measured (P-20).

**Strongest reading.** The calculations are qualitatively consistent with a more resistive selenide (larger U = 0 gap in its observed state, Table I(a); lower leg sigma/tau in Block-B than in Stripe, Table II). They do not show that the orbital and cluster mechanism, or the computed conductivity, accounts for the measured difference.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables I(a), II, Fig. 2, Sec. IV C; C-004; C-002
- **Would settle it:** Compute BaFe2S3 in its observed structure and both compounds' carrier densities and sigma(T) with gaps that match experiment.
- **Summary:** Calculations are consistent in sign with a more resistive selenide, but the offered transport explanation omits carrier activation and computes no BaFe2S3 transport.

### D-07: Orbital character assumed for BaFe2S3

**Claim (verbatim).** "In the Cmcm Stripe state realized experimentally in BaFe2 S3 , the occupied states are expected to retain predominantly y2 − z2 character" (Sec. IV B, p. 5)

**Internal evidence.** No Cmcm Stripe calculation is shown (Fig. 5 has BaFe2Se3 only; Table I relaxes the S stripe state to Pnma or P21/c).

**Literature.** XAS analysis of BaFe2S3 discusses d3z2-r2 occupation with orbital order along the leg [C-013], in its own coordinates.

**Alternatives.** Other orbital character in the stripe state, as in the computed P21/c one.

**Standard practice.** Compute it.

**Strongest reading.** This is an expectation, not a result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5, Table I
- **Would settle it:** Partial density or occupation matrix for Cmcm Stripe BaFe2S3.
- **Summary:** No calculation of this state is presented.

### D-08: Two-orders resistivity difference

**Claim (verbatim).** "the approximately two-orders-of-magnitude higher resistivity of BaFe2 Se3" (Sec. IV C, p. 7)

**Internal evidence.** From Fig. 2, the ratio is about 5 at 400 K, 55 at 300 K and 1000 at 200 K.

**Literature.** Not applicable.

**Alternatives.** Sample dependence.

**Standard practice.** State the temperature.

**Strongest reading.** The ratio is about two orders only near 250-300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Quote the temperature.
- **Summary:** The ratio varies from about 5 to 1000 with temperature.

### D-09: Confinement by block order

**Claim (verbatim).** "This suppression is consistent with the confinement of electronic states within magnetic Fe4 units by the Block-type antiferromagnetic order" (Sec. IV C, p. 6)

**Internal evidence.** Fig. 4(d) bands are nearly flat along all paths, consistent with localized states.

**Literature.** Block-phase localization is discussed in the literature [C-001].

**Alternatives.** Folding in the larger cell flattens bands in any case; wording is only "consistent with".

**Standard practice.** Bandwidth comparison per Fe would help.

**Strongest reading.** Flat Block-B bands are consistent with confinement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d)
- **Summary:** Nearly flat bands support the hedged statement.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
