# Group D: Electronic-structure theory

### D-01: DFT band asymmetry without SOC

**Claim (verbatim).** "First-principles calculations show that the non-coplanar antiferromagnetic order induces asymmetric band dispersions even without spin-orbit coupling" (Abstract; Fig. 4B)

**Internal evidence.** Fig. 4B (SOC off) shows E(kz) ≠ E(-kz): for example the band crossing near the Fermi level peaks at about +0.09 eV on the +kz side and is near +0.05 eV at the mirror point. The values at A and Ā coincide, as periodicity requires.

**Literature.** Expected from the spin-space-group analysis for non-coplanar order [C-009].

**Alternatives.** Numerical artefact is unlikely given its size. The result depends on the assumed AIAO structure (from [15, 16]) and U = 0; Fig. 4 labels U = 0 but Methods do not discuss it, and no moment size or code inputs are given (P-10).

**Strongest reading.** As claimed, for the assumed magnetic structure and functional.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B; C-009
- **Summary:** Fig. 4B visibly breaks kz to -kz symmetry; the endpoints agree as periodicity requires.

### D-02: SOC changes only slightly

**Claim (verbatim).** "These data indicate that the introduction of spin-orbit coupling causes only minor modifications to the electronic bands, while the overall asymmetric character of the band dispersion remains almost unchanged." (Results and discussion, p.8; Fig. 4B,C)

**Internal evidence.** Without SOC there are no bands between about 0.09 and 0.185 eV; with SOC several bands occupy 0.10 to 0.18 eV (Fig. 4B, C). Near the Fermi level single curves split by a few hundredths of an eV and new small gaps appear. (Curves in 4B may be doubly degenerate through spin-translation symmetry, my inference, which SOC lifts.) These shifts are comparable to the kz asymmetry itself.

**Alternatives.** A transport integral could still change little, or a lot; it was not computed.

**Strongest reading.** The kz asymmetry survives SOC and does not require it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B, 4C
- **Would settle it:** Overlay the two band sets and compute σzzz(EF) with and without SOC.
- **Summary:** Asymmetry persists, but SOC moves bands by up to roughly 0.1 eV and changes features near the Fermi level.

### D-03: Non-relativistic origin of the measured signal

**Claim (verbatim).** "establishing the non-relativistic origin of the observed response" (Abstract; Introduction, p.4)

**Internal evidence.** The support is band dispersion on one line in k-space (Fig. 4B, C). No nonlinear conductivity, magnitude, sign or temperature dependence is calculated. Asymmetry along Ā-Γ-A is not the transport coefficient, which integrates over the Fermi surface and depends on the scattering mechanism.

**Literature.** Symmetry theory [C-009, C-008] shows SOC-free non-reciprocity is allowed; allowed does not mean dominant. Experimentally SOC cannot be switched off, and the compound contains Ta, a heavy element, with visible SOC effects on the bands (D-02).

**Alternatives.** An SOC-assisted contribution, or extrinsic scattering (skew or side-jump type) tied to the same magnetic order, would give the same field, current and temperature behaviour. Nothing in the paper separates them.

**Standard practice.** Mechanism attribution normally compares a computed coefficient with the measured one, or uses scaling with conductivity (P-4, P-10).

**Strongest reading.** The non-coplanar order permits the observed response and can produce band asymmetry without SOC.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p.8; Methods; C-009
- **Would settle it:** Compute σzzz (or γ/ρ0), with scattering time stated, with and without SOC and compare sign, size and temperature trend with experiment.
- **Summary:** DFT shows SOC is not needed for band asymmetry; it does not show that the measured signal comes mainly from that asymmetry.

### D-04: SOC-free nature explains the enhancement

**Check.** No calculation or data relate magnitude to SOC. The statement is hedged ("likely") and stands as a hypothesis; it would be falsified if the computed σzzz without SOC were much smaller than with it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.9
- **Would settle it:** A computed coefficient versus exchange splitting and SOC strength.
- **Summary:** A hedged suggestion with no calculation or comparison behind it.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
