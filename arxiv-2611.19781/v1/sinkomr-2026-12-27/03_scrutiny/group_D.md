# Group D: Interpretation of the transition

### D-01: Consistent interpretation through ∆′

**Claim (verbatim).** "the observed spectroscopic evolution across the first-order valence transition is consistently interpreted in terms of the variation of ∆′." (abstract)

**Internal evidence.** The XPS fits change ∆′ and Vcf together (p. 3); the XAS calculation takes both from the XPS fit (p. 4). The Vcf change is about 13%.

**Alternatives.** Vcf alone (stated by the paper, p. 5); see B-05.

**Strongest reading.** A model in which both ∆′ and Vcf change describes the XPS and XAS evolution qualitatively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 3–5
- **Would settle it:** fits with one parameter held fixed at a time, compared by residuals.
- **Summary:** The description uses a hybridization change as well as ∆′.

### D-02: δ∆ ≈ 0.1 eV

**Claim (verbatim).** "the charge-transfer energy in the HT phase is larger than that in the LT phase by approximately 0.1 eV, i.e., δ∆ = ∆′(HT) − ∆′(LT) ≈ 0.1 eV" (p. 4)

**Internal evidence.** The difference of 0.7 and 0.6 eV. Both are quoted to one decimal with no uncertainty or fit criterion, and rounding alone allows δ∆ from 0.0 to 0.2 eV at the extremes. Vcf was varied in the same fit.

**Strongest reading.** One pair of parameters that reproduces the XPS data has ∆′ higher by 0.1 eV in the HT phase.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** fitted values with uncertainties and the ∆′–Vcf correlation.
- **Summary:** A value from one parameter choice, without uncertainty or uniqueness.

### D-06: Consistent with HERFD-XAS

**Claim (verbatim).** "consistent with the HERFD-XAS analysis." (p. 4)

**Internal evidence.** The XAS calculation used ∆′ and Vcf "determined from the XPS analysis for each phase" (p. 4). No δ∆ was fitted to the XAS data, and the calculated curves do not test other δ∆ values.

**Defence check (Phase 7).** The claim says "consistent with", not confirmed by. p. 4 states that the XPS values are used, and Fig. 3(a) shows that they reproduce the transfer of weight between the two valence features, a cross-check of the parameters on a second spectroscopy. It does not show how precisely XAS would fix δ∆.

**Strongest reading.** The XPS parameters are compatible with the XAS data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3(a)
- **Would settle it:** an independent XAS fit of ∆′ and Vcf.
- **Summary:** XPS parameters are compatible with the XAS data, but this is not an independent determination of the 0.1 eV difference.

### D-03: δnd ≈ 0.04

**Claim (verbatim).** "Assuming that ∆(0) and Ufd remain constant across the transition, we estimate the change in the 5d-electron occupation to be δnd = nd(HT) − nd(LT) ≈ 0.04." (p. 4)

**Internal evidence.** 0.1 / 2.8 = 0.036. The assumption is stated. It puts the whole fitted δ∆′ into nd, while ∆(0) = εf + nUff − εL contains the ligand level, which the paper's own picture of a shifting Fermi level could move. No uncertainty is carried through.

**Strongest reading.** If ∆(0) and Ufd are constant and the fitted δ∆′ is right, δnd is of order 0.04.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** an independent determination of the change in 5d occupation, or a bound on the change in ∆(0).
- **Summary:** A conditional order-of-magnitude figure, not a measured change.

### D-04: Consistent with δnf

**Claim (verbatim).** "This value is consistent with the change in the 4f occupation, δnf = nf(LT) − nf(HT) ≈ 0.12, indicating a reasonable redistribution of charge between the 4f and 5d states across the transition." (pp. 4–5)

**Internal evidence.** The signs agree (4f falls, 5d rises from LT to HT). The sizes differ by a factor of three; where the other 0.08 electrons go is not discussed.

**Strongest reading.** The estimate has the sign expected and is smaller than the 4f change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 4–5
- **Would settle it:** a charge balance over all conduction orbitals.
- **Summary:** Sign agreement only.

### D-05: ∆′ governed by 5d occupation and pseudogap

**Claim (verbatim).** "the evolution of ∆′ is governed by changes in the initial-state 5d-electron occupation associated with the pseudogap near the Fermi level." (p. 5)

**Internal evidence.** nd is not measured. Its change is obtained by assuming that all of δ∆′ comes from it (D-03), so it cannot show that nd governs δ∆′. The calculated 5d DOS is the same in both phases (C-05), so the paper's own band calculation gives no change in nd; the paper attributes this to possible many-body effects (p. 4). The HERFD-XAS calculation is insensitive to the Fermi-level position (C-07).

**Literature.** [43] reports a change in 5d states near EF [C-002], which makes a change in nd plausible but does not size its effect on ∆′.

**Alternatives.** Changes in Vcf, or in εL including through a shift of the Fermi level against which it is referred [C-003].

**Defence check (Phase 7).** p. 5 words the mechanism as "may affect", p. 4 attributes the missing band shift to possible many-body effects, and [43] supports a change in the 5d states. These make a contribution from nd a reasonable hypothesis. The conclusion on p. 5 states it as revealed by the analyses, and none of the analyses measures or calculates a change in nd.

**Standard practice.** An independent measure of nd or a test that excludes the alternatives (P-3, P-8).

**Strongest reading.** A change in 5d occupation is a possible contributor to δ∆′.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 4–5, Fig. 3(b); C-002
- **Would settle it:** a self-consistent calculation (for example DFT+DMFT) giving nd in both phases, or an orbital-resolved measurement of it.
- **Summary:** The argument assumes what it concludes; no observation or calculation shows nd controls ∆′.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: D-06 split from D-02
