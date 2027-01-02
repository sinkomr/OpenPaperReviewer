# Group E: Optical analysis

### E-01: Edge energy constant, slope varies by batch

**Claim (verbatim).** "while the absolute absorption edge energy remains essentially constant between different synthesis batches, the slope of the edge varies considerably" (p9)

**Internal evidence.** One spectrum per compound is shown.

**Literature.** None.

**Alternatives.** Particle size and packing change diffuse-reflectance slopes.

**Standard practice.** Overlay the batches and give the spread.

**Strongest reading.** One spectrum per compound is documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p9
- **Would settle it:** Overlay of batch spectra with fitted E0 and dE.
- **Summary:** No batch comparison, number of batches or spread is shown.

### E-02: Indirect analysis fails for formal reasons

**Claim (verbatim).** "both methods fail to produce meaningful band gap values under the assumption of an indirect transition, not due to the optical data itself but because of intrinsic limitations in the derivation of the corresponding formalisms." (p9)

**Internal evidence.** The paper's fits give E0 and dE for Rb (0.4589, 0.03596) and Cs (0.4542, 0.0859).

**Literature.** Zanatta defines Eg = E0 - n·dE with n = 4.3 for indirect gaps and presents it for crystalline indirect and direct semiconductors [C-003]; the constants were calibrated on Si, Ge and GaAs, which is a real limit on transferring them but is not a failure of the derivation. It also warns that α1/2 and α2 plots cannot by themselves decide the edge type, and that further research on the relation is needed.

**Alternatives.** Applying the source formula gives indirect gaps of 0.30 eV (Rb) and 0.085 eV (Cs). The Tauc indirect values are called 'unrealistically small' without being shown.

**Standard practice.** Report both, with the reason for preferring one from independent evidence; the paper's own DFT predicts indirect gaps.

**Strongest reading.** The direct assignment is an assumption; the data do not select it. The authors could answer that 0.085 eV (Cs) is implausible because n = 4.3 magnifies a sample-dependent width (p9); that does not make the Rb value (0.30 eV) meaningless or the fault one of derivation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; paper: Figs S12-S13 parameters
- **Would settle it:** Temperature-dependent or thickness-dependent optical absorption on crystals to fix the edge character.
- **Summary:** The cited method defines an indirect gap, and the paper’s own fits give one (0.30 eV for Rb).

### E-03: Optical gaps of 0.43-0.45 eV

**Claim (verbatim).** "an analysis of Kubelka–Munk–transformed spectra with Zanata’s method yields Egdirect = 0.431 eV" (p9-10, Figs 18, S12, S13)

**Internal evidence.** Fits have R2 0.995-0.997 and midpoints 0.454-0.459 eV (Rb, Cs); the K midpoint and width are not printed. No uncertainty is given for any gap. The Rb value follows from its parameters (0.448).

**Literature.** Zanatta's direct and indirect constants are empirical, set on Si, Ge, GaAs [C-003].

**Alternatives.** Under the indirect assignment, which DFT favours (Fig. 14), the same fits give 0.30 eV (Rb) and 0.085 eV (Cs). A broad sigmoid can also arise from free carriers, defect tails or scattering; no pristine WTe2 spectrum is shown as a reference.

**Standard practice.** A pristine WTe2 reference spectrum, an uncertainty including the model choice, and the fit window.

**Stated caveat.** p10 says any rigid direct or indirect assignment is challenging; p9 nevertheless presents the direct values as the gaps and cross-checks them, so the caveat does not lower the severity.

**Strongest reading.** Each compound's Kubelka-Munk function has a broad rise centred near 0.45 eV; if the transition is direct and Zanatta's constant applies, Eg ≈ 0.43-0.45 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p9, Figs S12-S13; C-003
- **Would settle it:** Reference spectrum of pristine WTe2 and an independent determination of the edge character.
- **Summary:** An absorption edge near 0.45 eV is shown; the gap value depends on assuming a direct transition.

### E-04: Cs gap value

**Claim (verbatim).** "(Rb0.5WTe2 = 0.448 and Cs0.5WTe2 = 0.440)." (p9)

**Internal evidence.** 0.4542 - 0.3×0.0859 = 0.428 eV. The same formula reproduces the Rb value (0.448). Either dE or the gap is misprinted; Fig. S13's width is consistent with dE ≈ 0.085.

**Literature.** Formula as given in [C-003].

**Alternatives.** Typo in dE.

**Standard practice.** Recompute.

**Strongest reading.** With the printed parameters Eg(direct, Cs) = 0.428 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S13 caption
- **Would settle it:** Correct the value or the parameter.
- **Summary:** E0 - 0.3·dE = 0.428 eV, not 0.440 eV.

### E-05: Gaps agree with transport and DFT

**Claim (verbatim).** "These values correspond closely to the band gap of 0.476 eV determined from temperature-dependent conductivity measurements and closely to the values of the DFT-calculated band gaps (0.35–0.4 eV)." (p9)

**Internal evidence.** Rb: 0.448 eV optical vs 0.476 eV (2Ea) transport. No transport value exists for K or Cs. DFT indirect gaps are 0.35-0.4 eV and the DFT direct gap about 0.5 eV.

**Literature.** PBE gaps usually underestimate experiment (p8).

**Alternatives.** Agreement could be coincidental given the model choices in D-04 and E-02.

**Standard practice.** Compare like with like with uncertainties.

**Strongest reading.** For Rb, two model-dependent estimates lie near 0.45-0.48 eV, which is the same order as the PBE gaps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p8-9
- **Would settle it:** Uncertainties on all three, comparing direct with direct.
- **Summary:** Rb optical and transport values are close, but the comparison mixes direct and indirect gaps and has no uncertainties.

### E-06: Broad edge is strain-susceptible band structure

**Claim (verbatim).** "the diffuse absorption edge seen experimentally does not represent a sharp bandgap in the conventional sense but rather the response of a system whose band structure is highly susceptible to strain" (p10)

**Internal evidence.** DFT shows gap closure at ±2 % interlayer strain; no strain is measured.

**Literature.** Twisted-bilayer and pressure results cited as analogies concern other geometries.

**Alternatives.** Particle size, disorder, degradation or free-carrier absorption also broaden diffuse-reflectance edges.

**Standard practice.** Peak-width analysis of PXRD for strain, or spectra versus preparation.

**Strongest reading.** The band structure is calculated to be strain sensitive.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p9-10
- **Would settle it:** Correlate edge width with PXRD strain broadening across batches.
- **Summary:** Strain calculations show sensitivity; nothing shows strain in the samples causes the width.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, E-03, F-01
- Registry changes made in this phase: none
