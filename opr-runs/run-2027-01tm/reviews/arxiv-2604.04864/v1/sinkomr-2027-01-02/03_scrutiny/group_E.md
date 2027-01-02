# Phase 3: Group E, Topological Hall signal

### E-01: Size of the topological Hall peak

**Claim (verbatim).** "The maximum of ρTHExy at 2 K is 0.611 μΩ-cm which 25.4 % of total anomalous Hall resistivity corresponding magnetic field 0.39 T." (p. 15, Fig. 6b)

**Internal evidence.** Fig. 6b peak reads 0.61. Fig. 5c gives 2.93 μΩ cm at 2 K: 0.611/2.93 = 20.9 %. The text elsewhere gives 2.8, which gives 21.8 %.

**Literature.** None.

**Alternatives.** A different denominator not stated.

**Standard practice.** None.

**Strongest reading.** A residual peak of about 0.6 μΩ cm at 2 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15, Fig. 5c, 6b
- **Would settle it:** Correct the percentage.
- **Summary:** 0.611 is 21 % of the 2.93 μΩ cm anomalous Hall resistivity at 2 K, not 25.4 %.

### E-02: Residual peak evolution up to 150 K

**Check.** Fig. 6b shows this for the residual as computed. Whether the residual is a topological Hall effect is E-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Summary:** The plotted residual peak falls from about 0.6 to 0.2 μΩ cm and moves to lower field between 2 and 150 K.

### E-03: Similar signal in Fe1/3CrTe2

**Claim (verbatim).** "Similar topological Hall signal evolution has been observed in CrxTey systems and Fe-intercalated CrTe2 compounds like Fe1/3CrTe2 [24]" (p. 15)

**Internal evidence.** The paper reports a signal up to 150 K, with the peak moving to lower field on warming.

**Literature.** [C-001] sees the peak emerge below T = 25 K (TC 120 K), with position moving from 0.3 T to 1.0 T, which is the same direction of shift as here, says the peaks recur in a second crystal, and calls for imaging to confirm textures.

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** Both compounds show a low-field residual at low temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Describe the difference in temperature range.
- **Summary:** The cited work reports a residual peak, but only below 25 K and moving to higher field on cooling.

### E-04: Finite topological Hall signal and non-coplanar textures

**Claim (verbatim).** "the detection of a finite topological Hall signal suggests that non-coplanar spin textures may arise in this system" (conclusion, p. 16)

**Internal evidence.** In Fig. 6a (20 K) the calculated curve R0μ0H + SHρxx²M saturates at a higher field than ρxy. Reading both (±0.05 μΩ cm) at 0.2, 0.3, 0.4 T: observed 1.52, 2.43, 2.87; calculated 1.20, 1.92, 2.53. Evaluating the calculated curve at 1.25 H instead leaves at most about 0.1 μΩ cm, against a peak of 0.52. μ0MS = 0.37 T is close to the saturation field of about 0.35-0.5 T, so this region is demagnetisation controlled and depends on sample shape. The paper does not say that M and ρxy were measured on the same crystal or corrected for demagnetisation. ρxx is also field dependent only at the 0.25 % level, so it does not explain the gap.

The paper's own 20 K magnetisation also disagrees with the black curve: in Fig. 2b inset (i) and Fig. 4 M(H) reaches its knee near 0.3-0.4 T (about 0.3 T in the inset), while the calculated curve is only at about 70 % of saturation at 0.3 T and reaches it near 0.5 T. A curve built from the inset loop would be close to the observed ρxy at 0.3 T, leaving little residual.

**Literature.** [C-011] finds that subtracting a magnetisation loop from a Hall loop is not a reliable way to identify a topological Hall effect and says differences between magnetic and Hall loops can arise from inhomogeneity in the material or from experimental issues.

**Alternatives.** A different M data set or field calibration in the subtraction, different demagnetising factors of the two samples, inhomogeneity with different AHE coefficients, and a Hall response not proportional to M. None is excluded. The paper notes that microscopy or neutrons are needed to establish textures, but does not question the residual itself.

**Standard practice.** M and Hall on one crystal of known geometry, internal-field correction, and a field-direction or shape control (P-20).

**Strongest reading.** A difference between the scaled M(H) and ρxy(H) exists below saturation; it is not evidence of chiral textures.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a, p. 14; C-011
- **Would settle it:** Measure M on the Hall crystal, correct both to internal field and repeat the subtraction.
- **Summary:** The residual is almost removed by rescaling the field of the magnetisation-based curve by 1.25, and that curve saturates later than the paper's own M(H), so it may be a subtraction artefact.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
