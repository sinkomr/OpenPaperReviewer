# Group C: Comparison with calculations

### C-01: TB reproduces the principal features

**Check.** Fig. 4b and Fig. 2 are on different axes with no overlay. Read values agree at the level claimed: M̄ branch tops near −2.45 and −3.0 eV against −2.57 and −2.94 eV measured, and two branches toward Γ̄ from K̄. The reviewer TB reproduces the Fig. 2a splitting (0.38 to 0.65 eV against 0.38 to 0.63 eV). "Remarkably well" is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Qualitative agreement holds, though no overlay is shown.

### C-02: TB has no flat band

**Claim (verbatim).** "despite reproducing the main dispersive bands, the TB calculation does not predict the additional flat band observed experimentally around the 𝑀 point." (p. 6)

**Internal evidence.** Fig. 4b plots Γ–M–K–Γ, which does not include the momenta beyond M̄ along Γ̄–M̄ where the ridge lies. The reviewer TB, extended to 2.15 Å⁻¹ along that line, gives branches that disperse to −3.0 eV and below by 1.75 Å⁻¹ and nothing flat at −2.6 eV. This fills the gap in the paper's figure.

**Alternatives.** The model has no matrix elements beyond unfolding, no substrate, no relaxation.

**Strongest reading.** As written, for a rigid π-orbital model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** An independent rebuild of the model also gives no flat branch beyond M̄.

### C-03: DFT at 2.31° has no flat band

**Claim (verbatim).** "The DFT calculations, carried out for a bilayer with twist angle of 2.31°, likewise fail to reproduce the experimentally observed flat band" (p. 6)

**Internal evidence.** The cell has 390 atoms with 3.81% strain (p. 3). The moiré cell at 2.31° has λ = 2.46 Å / (2 sin 1.155°) = 61 Å, (61/2.46)² ≈ 615 graphene cells per layer, about 2460 atoms in the bilayer. The cell used holds about one sixth of that, and 99 against 96 cells in the two layers; a strain of 3.8% is as large as the twist angle in radians (0.040). Such a structure is not a 2.31° twisted bilayer. Fig. S3 has no flat band.

**Alternatives.** Not applicable.

**Standard practice.** P-22: the cell should contain the moiré period with small strain. The paper states that the cell has "considerably fewer" atoms than required and cannot capture long-range structure.

**Strongest reading.** A strained 390-atom relaxed bilayer model shows no flat band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, p. 6–7, Fig. S3
- **Would settle it:** A relaxed cell containing a full moiré period (classical relaxation plus TB is enough).
- **Summary:** The DFT cell is too small to represent 2.31°; the paper states part of this limitation.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: headline flags of C-01 to C-03 set to no (title and abstract do not depend on them)
