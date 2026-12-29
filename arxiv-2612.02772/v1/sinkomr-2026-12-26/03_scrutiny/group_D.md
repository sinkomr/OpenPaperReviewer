# Phase 3: Group D, Intensity decay and intra-zone modulation

### D-01: The −k0 valley is weaker than +k0

**Claim (verbatim).** "Within each Brillouin zone, the −k0 2DEG valley exhibits systematically weaker photoemission intensity than the +k0 valley" (Sec. IV, p. 6)

**Internal evidence.** Read from Fig. 2a: zone 12, 0.28/0.78 = 0.36; zone 16, 0.09/0.27 = 0.33 (each ±0.05 from reading). The grey band is not defined and is as large as ±50% on the tall peaks, so the evidence is two pairs.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Attenuation works in the observed direction: with λ of 1.2-2.0 nm at 380-820 eV [C-010], exp(−2 nm/λ) makes the 620 eV peak roughly 20% weaker relative to the 820 eV one, far less than the factor of about three. A flux that falls with hν would act the other way.

**Standard practice.** Checklist P-2: define the band.

**Strongest reading.** As written, for two zones.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-010
- **Summary:** Both complete zones show −k0/+k0 near one third, more than attenuation in the cap would give.

### D-02: Intensity decays with k⊥

**Claim (verbatim).** "Our measurements further reveal a systematic decay of the intensity with increasing k⊥ over many Brillouin zones" (Abstract)

**Internal evidence.** The +k0 peaks read 1.05, 0.78, 0.27 and the −k0 peaks 0.28, 0.09: each family falls. The methods say intensities were 'background subtracted, without further normalization' (p. 3).

**Literature.** The ADRESS theoretical flux at fixed resolving power falls between 380 and 1400 eV by about 1.6 (800 l/mm grating), 2.4 (2000 l/mm) or 4 (4200 l/mm) (Fig. 7 of [23], arXiv version, read from the plot [C-012]). The grating used is not stated.

**Alternatives.** Attenuation in the 2 nm cap acts the other way (p. 9; λ of 1.2-2.0 nm at 380-820 eV [C-010]), so it cannot cause the fall. Photon flux can account for part and, with the highest-line grating, about all of the factor of four. Analyzer transmission and footprint are not measured.

**Standard practice.** Flux normalization is the usual step before comparing intensities at different hν (P-11).

**Strongest reading.** The recorded signal at the 2DEG falls by about a factor of four from 380 to 1400 eV; how much of that is intrinsic to the matrix element is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2a; C-012; C-010
- **Would settle it:** Divide each spectrum by the measured photon flux (or a core level or second-order reference) and re-plot Fig. 2a.
- **Summary:** Raw signal falls, but it is not normalized to photon flux or other instrument response.

### D-03: Model reproduces the asymmetry and a steeper decay

**Claim (verbatim).** "Our theoretical model reproduces the intra-zone asymmetry and a gradual decay, although the calculated decay is steeper than the measured one." (Sec. IV, p. 6)

**Internal evidence.** The reviewer's NumPy version of the stated model gives 0.47 and 0.12 for the zone-12 peaks and 0.16 and 0.11 for zone 16, relative to zone 8 (+k0). The paper's curves read 0.45, 0.12, 0.14, 0.09. The calculation omits the envelope normalisation and uses no k⊥ rescaling.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** No competing explanation applies to this statement.

**Standard practice.** No further step is required for the claim as judged.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; reviewer calculation
- **Summary:** An independent reimplementation gives the same simulated peak pattern.

### D-04: The IMFP trend cannot cause the decay

**Check.** For depth d the escaping fraction is exp(−d/(λ cos θ)), which increases with λ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Transmission exp(−d/λ) rises with λ.

### D-05: Decay discrepancy consistent with omitted IMFP

**Claim (verbatim).** "The sign of this difference is consistent with the omitted IMFP: the attenuation of the buried 2DEG signal by the overlying silicon decreases with photon energy, which flattens the measured decay." (Sec. V, p. 9)

**Internal evidence.** exp(−d/λ) rises with hν (D-04), so omitted attenuation flattens the measured decay relative to the model. The claim is about the sign only, and the next sentence of the paper says the omitted cross-section decrease acts in the opposite direction.

**Literature.** Constantinou et al. give λ of 1.2-2.0 nm for 380-820 eV [C-010].

**Alternatives.** Other effects also change the rate (flux, transmission, orbital shape); the claim does not exclude them.

**Standard practice.** Checklist P-5.

**Strongest reading.** As written: a statement about the sign of one omitted effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 9; C-010
- **Summary:** Attenuation does act in the stated direction; its size and the net rate are not claimed.

### D-06: Decay is linked to the atomic form factor

**Claim (verbatim).** "the decay of photoemission intensity across Brillouin zones is linked, at least in part, to the atomic form factor" (Sec. VI, p. 10)

**Internal evidence.** In the model the fall comes from the hydrogenic orbital transforms (times |ε·q|²), and the reviewer reproduces it. The paper says the hydrogenic orbitals are more diffuse than real ones and that core terms are omitted, so the model rate is not quantitative. In the data, flux (D-02) is not removed.

**Literature.** No opened outside source is needed: the paper gives the argument. Its cross-section reference [31] was not opened.

**Alternatives.** Photon flux, transmission, attenuation.

**Standard practice.** No further step is required for the claim as judged.

**Strongest reading.** As written. The claim is hedged ("at least in part"): the matrix element contains the orbital form factor and the model reproduces a decay from it. The paper says this accounts for the existence of the decay, not its rate (p. 9). The share of the measured fall is not determined (D-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9, p. 10, Fig. 2a; reviewer calculation
- **Summary:** The hedged link holds through the model; how much of the measured fall is due to the form factor is open.

### D-07: Intra-zone modulations come from momentum-dependent orbital phases

**Claim (verbatim).** "intra-zone modulations arise from momentum-dependent orbital phases" (Abstract)

**Internal evidence.** The model reproduces the sign and rough size. The reviewer finds that the phase between s and pz coefficients, which flips between ±k0, causes it (05_methods.md). The abstract's wording covers this; the paper's detailed explanation does not (D-08).

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Final-state effects and attenuation could add asymmetry; they are not tested.

**Standard practice.** No further step is required for the claim as judged.

**Strongest reading.** As worded in the abstract, within the model's level of approximation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** reviewer calculation
- **Summary:** In the model the ±k0 asymmetry is an s–pz interference set by momentum-dependent coefficient phases.

### D-08: Asymmetry from the relative phase between the two atoms

**Claim (verbatim).** "These phases, for the +k0 and −k0 valleys, will be opposite, but in general not 0 or π. As the final-state wave has definite momentum the total relative phase between the orbital contributions will not be the same (within a sign) for the +k0 and −k0 valleys, thus the photoemission intensity for these will differ." (Sec. V, p. 9)

**Internal evidence.** In the convention of Eqs. (3) and (6), diagonalizing the stated Hamiltonian at (0,0,±0.74) gives B/A coefficient ratios of exactly 1 for s, pz and s*. If the Bloch phase k·τ is counted in the atomic amplitudes instead, the two atoms do differ by ±67°, opposite for the two valleys; but the final-state phase then makes the total −(q−k)·τ = −G·τ, the same for +k0 and −k0 in a given zone. With one orbital type |a1+a2| = |a1*+a2*|, so no asymmetry is possible; numerically the ratio is 1.00 for s only, pz only and s* only, and 0.25 (zone 12) with all of them. The source is the relative phase between s-like and pz coefficients, common to both atoms, combined with the −i in the p-orbital transform.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Away from the Δ line (finite k∥) the sublattice coefficients can differ, but Fig. 2a is at k∥ ≈ 0. The conclusion repeats the inter-atom wording (p. 10).

**Standard practice.** Checklist P-15.

**Strongest reading.** The asymmetry arises from momentum-dependent relative phases between orbital types (s and p), common to both atoms.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (3), (6), p. 10; Vogl model as stated; reviewer calculation
- **Would settle it:** Print the sublattice and orbital coefficients at (0,0,±k0) and the ±k0 ratio with one orbital type at a time.
- **Summary:** The total inter-atom phase is the same for ±k0; the asymmetry is s-pz interference common to both atoms.

### D-09: Extinction is perfect at only one momentum per zone

**Claim (verbatim).** "The zone-extinction structure factor is perfect at only one momentum within the zone (i.e. typically zone center)." (Sec. V, p. 9)

**Internal evidence.** For the lowest conduction state the reimplementation gives zero to machine precision at l = 10 and 14 for k∥ = 0 to 0.2·2π/a along x at kz = 0.74 (the Fig. 3 plane), and the lowest valence band is extinct at l = 10 along the whole Δ line. With both kx and ky nonzero a small residual appears. For heavy and light holes the cancellation is exact only at Γ, as the claim says.

**Literature.** The class of rule is the subject of Pescia et al. (record only, C-021).

**Alternatives.** No competing explanation applies to this statement.

**Standard practice.** Checklist P-13.

**Strongest reading.** Exactness depends on the band: symmetry-protected for some states on symmetry lines and planes, only at Γ for the heavy and light holes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (3), (6); reviewer calculation
- **Would settle it:** Evaluate Eq. (3) for the CB state at several k on the Δ line.
- **Summary:** True for heavy and light holes; the Δ-valley state cancels exactly along the whole Δ line.

### D-10: Experimental residual is due to disorder

**Claim (verbatim).** "In the experiment, we attribute this residual intensity to inevitable disorder in the silicon substrate, which relaxes strict momentum conservation" (Sec. V, p. 9)

**Internal evidence.** No measurement or estimate is offered.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** k⊥ broadening from finite escape depth, momentum resolution, imperfect background subtraction, higher-order light.

**Standard practice.** No further step is required for the claim as judged.

**Strongest reading.** A weak residual exists; its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** Compare residual-to-peak ratios between samples of different disorder, or model resolution and IMFP broadening.
- **Summary:** No test separates disorder from finite resolution, k⊥ broadening or background.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06, D-08
- Registry changes made in this phase: none
