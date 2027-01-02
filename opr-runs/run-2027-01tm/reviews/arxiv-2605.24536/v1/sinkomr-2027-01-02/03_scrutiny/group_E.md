# Phase 3: Group E, Pairing symmetry

### E-01: Symmetry classification

**Check.** For a single transition into one irreducible representation of D4h this is standard. Combinations of two one-dimensional representations can also break TRS but generally need two transitions or fine tuning; the paper does not mention this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct for a single transition into one irreducible representation.

### E-02: Loop supercurrent excluded

**Claim (verbatim).** "loop-supercurrent mechanism for TRS breaking in fully gapped superconductors is also forbidden in SrPd2 As2 , since its primitive unit cell contains only one formula unit with a single symmetrically distinct site" (Sec. IV, p. 7)

[73] requires a sufficient number of sites that are related by symmetry within the unit cell, and notes that two sites with on-site intra-orbital singlet pairing do not suffice [C-003]. SrPd2As2 has two Pd and two As per primitive cell, so the conclusion is plausible for the on-site, intra-orbital case. The paper's wording, that the mechanism needs 'multiple symmetry inequivalent sites', omits that the distinct sites must be related by symmetry, which is the point of the criterion, and multi-orbital cases are not discussed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Apply the criterion of [73] to the Pd and As Wyckoff orbits.
- **Summary:** Plausible conclusion, but the paper omits that the criterion of [73] concerns symmetry-related sites.

### E-03: GL minima

**Check.** Eq. 6 gives β1+β2+β3 for (1,0), β1+β2+β3/2 for (1,1)/√2 and β1+β3/2 for (1,i)/√2. The boundaries β3 = −2β2, β2 = 0 and the stability lines reproduce Fig. 5(a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed boundaries match Fig. 5(a).

### E-04: Expression for d × d*

**Claim (verbatim).** "d(k) × d∗ (k) = 2iAkz (Bkx x̂ − Bky ŷ − Akz ẑ)" (Sec. IV, p. 8)

With d = (Ak_z, iAk_z, B(k_x + ik_y)), direct evaluation gives d × d* = 2iAk_z (Bk_x, Bk_y, −Ak_z). The printed y component has the wrong sign. The nonvanishing of the product is unaffected (E-05).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Correct the sign.
- **Summary:** Direct evaluation gives +B k_y for the y component.

### E-05: State is nonunitary

**Check.** For A ≠ 0 the product is nonzero, so this basis combination is nonunitary. A and B are free constants, and the degree of nonunitarity vanishes as A → 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** d × d* is nonzero for A and B nonzero.

### E-06: Only two point nodes

**Check.** The printed gap equals sqrt(A²k_z² + B²k_⊥²) − |Ak_z|, zero only at k_⊥ = 0. Near a pole it goes as B²k_⊥²/(2|A|k_F): these are quadratic nodes, whose density of states is linear in energy, the same power law as a line node. The paper does not say so; this matters for E-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The lower gap sqrt(A²kz² + B²k⊥²) − |A kz| vanishes only at k⊥ = 0.

### E-07: Singlet state excluded

**Check.** Bands cross E_F on in-plane segments of Fig. 1(e), so sheets reach k_z = 0, where Δ ∝ k_z(k_x + ik_y) vanishes. With the flat superfluid density (C-04) this disfavours the chiral singlet form.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The sheets cross k_z = 0, where the chiral E_g gap vanishes.

### E-08: Nodes avoid the Fermi surface

**Claim (verbatim).** "stabilizes a nonunitary triplet superconducting state whose symmetry-imposed nodes lie in momentum-space regions devoid of electronic states" (Abstract; Sec. IV; Sec. V)

**Internal evidence.** No band crosses E_F on the Γ–M segment of Fig. 1(e), so the poles of the continuum d-vector are not on a calculated sheet. **Limits.** The d-vector is a small-k expansion, not periodic in the body-centred zone; its lattice counterpart has further symmetry zeros that are not examined, including on zone-boundary lines. Small pockets surround the axis near M (A-05), where the quadratic node makes the gap very small even without touching: for A = B, on the zone face with k_⊥ ≈ 0.07 Å⁻¹ and k_z = 0.62 Å⁻¹ the gap is about 0.004 in units of A times Å⁻¹, under 1 % of the equatorial value. **Strongest reading.** For this continuum form, no calculated sheet passes through k_⊥ = 0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d), 1(e), 4, Sec. IV
- **Would settle it:** Evaluate a lattice-periodic E_u d-vector on the DFT sheets with SOC and report the minimum gap.
- **Summary:** True of the k_z axis for the continuum form; the lattice gap on the real sheets is never computed.

### E-09: Isotropic-like response

**Claim (verbatim).** "the odd-parity chiral nonunitary triplet state would behave effectively as a fully gapped superconductor, with low-temperature Fermi-surface-averaged thermodynamic properties (such as the superfluid density measured by TF-µSR) indistinguishable from those of a conventional isotropic gap system" (Sec. IV, p. 8; abstract; Sec. V)

**Internal evidence.** Asserted; no gap map, density of states or λ⁻²(T) for this state is shown. On a sphere the gap sqrt(A²k_z² + B²k_⊥²) − |Ak_z| is anisotropic for any A/B: Δ0(1 − |cos θ|) on one branch at A = B, Δ0 sin θ as A → 0. **Reviewer's calculation.** On a sphere (both branches, powder average, Δ0 and normalisation free, points read from Fig. 3(c)) reduced χ² is about 0.26 for A/B ≤ 0.1, 0.28 for 0.3, 1.6 for 1 and 8 for 3, against 0.09 for an isotropic gap. So the state can match the data when A is small compared with B, where its nonunitarity is also weak, but not for any A and B. This is a model surface, not SrPd2As2. **Defence.** The paper argues that nodes missing the sheets leave a full gap (Sec. IV, p. 8; Fig. 1(d)); that supports the first half of the claim for the continuum form (E-08). **Strongest reading.** The state can be gapped and compatible with λ⁻²(T) for some parameters; indistinguishability for this material is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. 1(d), Fig. 3(c); C-014
- **Would settle it:** Compute λ⁻²(T) for the proposed d-vector on the DFT sheets and fit it to Fig. 3(c) with A/B free.
- **Summary:** A gapped state compatible with the data is possible for some A/B; no superfluid density or gap on the real Fermi surface is calculated.

### E-10: Triplet state stabilized

**Claim (verbatim).** "We resolve this apparent contradiction by showing that the interplay of SOC, tetragonal symmetry, and an open Fermi surface topology stabilizes a nonunitary triplet superconducting state" (Abstract; Secs. I, V)

**Internal evidence.** The GL coefficients β1–β3 are not computed, and A and B are free; no pairing interaction or free-energy comparison between E_u, E_g and the one-dimensional channels is calculated. The choice follows from excluding alternatives by phenomenology. **Literature.** Reference [30] reports SrPd2As2 crystals in the dirty limit (mean free path 11.6 nm, ξ0 ≈ 509 nm) [C-001]. Nodal or unconventional pairing is usually fragile against nonmagnetic disorder, whereas many TRS-breaking superconductors keep T_c despite disorder [C-010]; this powder has the same T_c as the crystals. The powder's own mean free path is not measured. Strong SOC can protect some odd-parity states, which the paper would need to show. **Alternatives.** A multi-orbital or disorder-tolerant TRS-breaking state, or an extrinsic origin of the ZF signal. **Strongest reading.** An E_u chiral nonunitary state is one symmetry-allowed candidate.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. IV, Fig. 5; C-001; C-010
- **Would settle it:** A microscopic pairing calculation with disorder, or a phase-sensitive or nodal test on clean crystals.
- **Summary:** GL symmetry analysis allows the state but does not select it; no pairing calculation is made, and disorder is not addressed.

### E-11: Consistency with triplet pairing

**Claim (verbatim).** "we establish that the superconducting state of the Z2 topological metal SrPd2 As2 is consistent with nonunitary triplet pairing" (Sec. V, p. 8)

Symmetry allows an E_u state that breaks TRS at T_c (E-01, E-03), and its continuum nodes miss the calculated sheets (E-08). Consistency with the measured superfluid density is shown only by the reviewer's sphere model for small A/B (E-09), and consistency with the disorder level (E-10) is not shown. The narrower statement that holds: nonunitary triplet pairing is not excluded by the data as analysed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. III, IV, V
- **Would settle it:** As for E-09 and E-10.
- **Summary:** TRS breaking and no nodes on the axis are compatible with it; quantitative consistency with λ⁻²(T) and disorder is not shown.

## Group E summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-10
- Registry changes made in this phase: none
