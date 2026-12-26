# Group D: Spin chirality and Hall response

### D-01: Local scalar chirality

**Claim (verbatim).** "The low-temperature phase hosts local scalar spin chirality in the fully occupied Cr2 /Cr3 layers" (Abstract; pp. 16–17)

**Internal evidence.** With Table 2, nearest-neighbour triads of the Cr2/Cr3 net have nonzero S·(S×S) (computed here: 32 triads per layer and cell, all nonzero).

**Literature.** Definition as in [C-008].

**Alternatives.** Domains of single-q order plus the FM component, with the same diffraction intensities. Built from Table 2's q1 Fourier components (amplitude × √3), this review finds all 32 triads still chiral, so multiplicity of q alone does not remove local chirality. A model with all M-point moments collinear would be coplanar; no fit shows whether the data allow it.

**Standard practice.** P-9.

**Strongest reading.** If the refined Fourier components are right, the Cr2/Cr3 layers carry local scalar chirality.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Table 2, pp. 16–17
- **Would settle it:** Fit statistics for noncoplanar and collinear M-point models with free magnitudes.
- **Summary:** True of the fitted model, but the refinement behind it has no agreement factors and unstated constraints, and collinear alternatives are not reported.

### D-02: Chirality cancels by inversion

**Claim (verbatim).** "the unprimed spatial inversion symmetry present in the magnetic space group P 3̄m′1 (No. 164.89) constrains local scalar spin chirality to appear in pairs of opposite signs. Consequently, the macroscopic total scalar spin chirality integrated over the magnetic unit cell strictly vanishes." (p. 17)

**Internal evidence.** Spins are axial vectors, unchanged by inversion, and a point inversion in the plane is a 180° rotation that keeps the circulation of a triangle. So a triad and its inversion image have the same S1·(S2×S3). Summing unit-spin triple products over nearest-neighbour triangles of Table 2, taken counter-clockwise about +c, gives −2.62 for the layer at z = 0.25 and −2.62 at z = 0.75: they add. The m′ mirrors and the threefold axis also preserve it.

**Literature.** The AHE is symmetry-allowed where the order transforms like a magnetic dipole [C-007]; P-3m′1 is the group of the paper's own c-axis ferromagnet, whose σxy the paper accepts.

**Alternatives.** A chirality defined as summed solid angle is zero over each layer of this model, but the paper uses the triple product (p. 16) and argues from inversion, which does not give either result.

**Standard practice.** P-19.

**Strongest reading.** Chirality varies in sign between triads within a layer; its total is nonzero and symmetry-allowed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2, p. 17; C-007
- **Would settle it:** Compute the chirality sum from Table 2 and apply the magnetic point-group selection rules.
- **Summary:** Inversion preserves scalar spin chirality; both layers of the paper's own model have the same nonzero sum.

### D-03: AHE in the FM phase

**Claim (verbatim).** "The magnetic structures established here further imply anomalous Hall behavior in the ferromagnetic phase" (Abstract; p. 20)

**Internal evidence.** Metallic resistivity and c-axis ferromagnetism are shown.

**Literature.** Symmetry allows σxy [C-007]; AHE is reported in Cr5Te8 [C-005].

**Alternatives.** Proportionality to M is a modelling assumption, not needed for the claim.

**Standard practice.** No Hall data here; the claim is an expectation.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 20
- **Summary:** A c-axis ferromagnetic metal allows an anomalous Hall effect.

### D-04: Field-configuration-dependent THE

**Claim (verbatim).** "and field-configuration-dependent topological Hall behavior in the noncoplanar phase" (Abstract; pp. 20–21, Fig. 9)

**Internal evidence.** The contrast drawn is: H//c keeps the chirality at zero; H//ab lifts it. The first half is wrong (D-02, D-05). Anisotropy between geometries is still expected for a trigonal metal. No Hall data are presented.

**Literature.** Wang et al. report a topological Hall effect with current along c during a spin-flop process [C-004, abstract].

**Alternatives.** Multi-domain anomalous Hall signals and two-component AHE mimic a THE.

**Standard practice.** P-19.

**Strongest reading.** If the noncoplanar model holds, a chirality-related Hall term is allowed, with a size that can differ between field geometries.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: pp. 20–21; C-007
- **Would settle it:** Hall measurements on these crystals in both geometries, with magnetization on the same axis.
- **Summary:** A Hall response of chiral origin is possible, but the stated selection rule between field directions rests on a cancellation that does not exist.

### D-05: No THE for H//c

**Claim (verbatim).** "Consequently, the symmetry-enforced pairing between local regions of opposite spin triple products remains intact, and the macroscopic total scalar spin chirality is therefore expected to remain zero under moderate field strengths. Thus, no topological Hall effect is expected in this configuration" (p. 21)

**Internal evidence.** A field along c keeps P-3m′1, which already allows a net chirality (D-02; computed sum −2.62 per layer) and σxy. No selection rule forbids a topological Hall term. Whether it is measurable or separable from the AHE is a separate question.

**Literature.** [C-007].

**Alternatives.** The topological term could be small or indistinguishable from the AHE. The summed solid angle (lattice topological charge) is zero per layer, so a smooth-texture, strong-coupling estimate gives no net emergent flux; the paper does not argue this, and it is not a symmetry ban for an atomic-scale texture.

**Standard practice.** P-19.

**Strongest reading.** A topological Hall term for H//c may be hard to separate from the anomalous term.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2, p. 21; C-007
- **Would settle it:** Measure ρxy below Tt and compare with M(H//c).
- **Summary:** The zero-field structure already has nonzero net chirality, so no symmetry keeps it zero for H//c.

### D-06: Consistency with Cr5Te8 transport

**Claim (verbatim).** "consistent with prior transport observations in closely related trigonal Cr5Te8." (Abstract; pp. 21–22)

**Internal evidence.** No transport beyond ρ(T) is measured here.

**Literature.** Wang et al. report canted c-axis ferromagnetism with in-plane antiferromagnetism, a conventional AHE and a THE with current along c [C-004, abstract]. Liu and Petrovic report AHE attributed to skew scattering [C-005]; a correction to that article exists and was not read. Cr5Te8 orders near 230–237 K [C-003, C-005], not 165 K.

**Alternatives.** The THE there was attributed to a spin-flop process, which any canted state may undergo.

**Standard practice.** P-9.

**Strongest reading.** Cr5Te8 shows AHE and a THE-like signal, which is not in conflict with a canted state in a related compound.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** C-004; C-005; C-003
- **Would settle it:** Magnetic structure of the Cr5Te8 crystals used for transport, or transport on these crystals.
- **Summary:** The reported Cr5Te8 observations exist, but they do not test the scenario for this crystal.

### D-07: Cr5Te8 ordering temperature

**Claim (verbatim).** "Cr5 Te8 exhibits magnetic behavior closely resembling that observed here, including a ferromagnetic transition below a similar temperature of 220 K" (p. 22)

**Internal evidence.** This crystal orders at 165 K.

**Literature.** Trigonal Cr5Te8: about 230 K [C-003], 237 K [C-005].

**Alternatives.** None.

**Standard practice.** P-3.

**Strongest reading.** Cr5Te8 is also a c-axis ferromagnet with a lower-temperature anomaly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-005
- **Would settle it:** Quote the source value and do not call it similar.
- **Summary:** Literature values are 230–237 K, about 40% above this crystal, so not similar.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
