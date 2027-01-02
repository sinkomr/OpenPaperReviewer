# Group B: Comparison with band calculations

### B-01: DFT reproduces LaAlSi

**Claim (verbatim).** "These three features observed at 10 K are also roughly reproduced by the DFT calculations" (p.3)

**Internal evidence.** Main peak: 0.45 eV measured, 0.38 eV calculated. At 0.15 eV σ1 is ≈4.5 against ≈1.5 (10³ Ω⁻¹cm⁻¹, ±0.2). The calculated shoulders are weak. The main-panel calculation lacks a Drude term, which does not account for a deficit at 0.15 eV once Drude is subtracted in the inset.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** P-16.

**Strongest reading.** DFT captures the overall interband hump of LaAlSi. The contrast with CeAlSi, where DFT puts strong weight where none is seen, survives.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Same plot with the Drude-subtracted experiment and a stated tolerance.
- **Summary:** DFT gives the main hump and broad shape, but is low by about a factor of three at 0.15 eV.

### B-02: DFT fails for CeAlSi

**Check.** Fig. 2(a): calculated ≈5.2×10³ near 0.1–0.15 eV against a measured minimum ≈1.2×10³.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** The DFT curve has a strong 0.1 eV peak where the data have a minimum.

### B-03: Origin of the DFT peaks

**Claim (verbatim).** "The origin of these peaks at 0.5 eV lies in optical transitions from the valence band to itinerant unoccupied 4f levels assumed in DFT." (p.3)

**Internal evidence.** No decomposition is given. The LaAlSi DFT curve, without occupied or nearby 4f states, also differs from CeAlSi DFT, which is consistent with a 4f origin but does not assign the 0.5 eV peak.

**Literature.** None opened that settles it.

**Alternatives.** Transitions among spd bands.

**Standard practice.** P-16.

**Strongest reading.** 4f states near E_F are a likely cause of the DFT mismatch.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3
- **Would settle it:** Orbital-resolved σ1, or DFT with the 4f states moved out of the window.
- **Summary:** No orbital projection or joint density of states is shown.

### B-04: Three experimental features

**Claim (verbatim).** "the experimental σ1 (ω) spectrum revealed a shoulder structure at 0.25 eV and peak structures at 0.5 and 0.8 eV" (p.3)

**Internal evidence.** Fig. 2(a) squares (10³ Ω⁻¹cm⁻¹): ≈5.0 at 0.45, 5.3 at 0.5, 5.5 at 0.6, 5.9 at 0.8 eV. There is no local maximum at 0.5 eV.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** Features: a shoulder near 0.3 eV, a shoulder near 0.5 eV and a broad maximum near 0.8 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** Second derivative or Lorentzian fit of the measured spectrum.
- **Summary:** The 0.8 eV maximum is clear; at 0.5 eV the 10 K curve rises monotonically with only a change of slope.

### B-05: DFT+DMFT reproduces the shape

**Claim (verbatim).** "These structures correspond well to the three characteristic features observed experimentally, and the shape and peak positions in the σ1 (ω) spectrum were well reproduced." (p.3; abstract sentence 3)

**Internal evidence.** Fig. 2(a), 10³ Ω⁻¹cm⁻¹: at 0.2 eV measured ≈2.5, CTQMC ≈1.3; at 0.47 eV calculation has a maximum ≈5.35 where data are ≈5.1 and rising; at 0.8 eV measured 5.9, calculated ≈5.1. Maxima and shoulders fall within about 0.05 eV.

**Literature.** None needed.

**Alternatives.** Agreement could be partly tuned: U, J_H and ε_f were chosen from elemental Ce, not from this spectrum, which favours the calculation.

**Standard practice.** P-16: temperature and broadening of the calculation are unstated.

**Authors' reply.** A calculation not fitted to these spectra gets feature energies within about 0.05 eV, and p.4 gives an E_F cause for an onset offset. The p.4 passage concerns the slope near 0.2 eV and is not tested; it does not remove the 0.47 eV maximum.

**Strongest reading.** Localized-4f DFT+DMFT reproduces the overall magnitude and feature energies semi-quantitatively and removes the spurious DFT peak.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** Overlay with a stated broadening and E_F, with residuals; a fit of the E_F offset.
- **Summary:** DFT+DMFT is far closer than DFT, but has a distinct 0.47 eV peak the data lack and deviates by up to about a factor of two near 0.2 eV.

### B-06: CTQMC agrees with Hubbard-I

**Claim (verbatim).** "the σ1 (ω) spectrum from DFT+DMFT with CTQMC is very similar to that with HIA, suggesting that the Ce 4f electronic structure of CeAlSi is almost localized" (p.3)

**Internal evidence.** The two curves coincide within numerical noise (Fig. 2a). SM Fig. S2 shows CTQMC broadening the 4f peaks without bringing them to E_F.

**Literature.** Morita et al. describe the soft-X-ray bands with DFT calculations that treat 4f as localized (a related co-authored study) [C-008].

**Alternatives.** Density-density CTQMC omits some exchange terms.

**Standard practice.** P-9: supported with DFT failure (B-02).

**Strongest reading.** A model-internal indication of localized 4f states, worded as a suggestion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Summary:** Within the model, hybridization changes σ1 little, so localized-limit and full solutions coincide.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
