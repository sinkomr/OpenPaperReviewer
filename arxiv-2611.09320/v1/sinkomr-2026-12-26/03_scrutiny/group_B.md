# Phase 3: Group B, Magnetometry and shielding

### B-01: All four crystals show a diamagnetic transition

**Claim (verbatim).** "single crystals with xc(rf)=0.22, 0.24, 0.42, and 0.63, all of which exhibit a diamagnetic superconducting transition." (Abstract; Fig. 3)

**Internal evidence.** Fig. 3a-d show ZFC and FC diamagnetism below 5.6-6.5 K, and Fig. 4 shows linear low-field M(H). The panels have distinct data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** All four panels of Fig. 3 show clear diamagnetic onsets with M(H) Meissner response.

### B-02: Tc rises with Br

**Claim (verbatim).** "As the Br concentration increases, Tc(diamagnetism) also increasing" (Sec. 3.2)

**Internal evidence.** The onsets in Fig. 3 are 5.6(2), 5.6(4), 6.2(2) and 6.5(5) K: non-decreasing, with a 0.9 K rise from 0.22 to 0.63. One crystal per composition, so this is a trend across four crystals. Ref. [15] reports x-dependence of Tc (abstract only) [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Onsets are 5.6(2), 5.6(4), 6.2(2), 6.5(5) K.

### B-03: Onset agrees with zero-resistance temperature

**Claim (verbatim).** "The onset temperature of this response agrees well with the zero-resistance temperature reported previously [18]." (Sec. 3.2)

**Internal evidence.** Ref. [18] Table 1 gives Tc(zero) = 4.74 K (x=0.2), 5.86 and 6.49 K (two x=0.4 crystals) and 2.2 K (x=0.65) [C-001]. The magnetic onsets are 5.6 (0.22), 6.2 (0.42) and 6.5 K (0.63). The 0.63 crystal differs by 4.3 K. Fig. 8 here gives 0.1% temperatures of 4.82 and 6.39 K.

**Alternatives.** A filamentary or inhomogeneous transition would separate the two temperatures.

**Strongest reading.** For the 0.42 crystal they agree within 0.3 K; for 0.63 they do not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 3, Fig. 8
- **Would settle it:** Overlay ρ(T) and χ(T) for the same four crystals.
- **Summary:** Ref. [18] gives zero-resistance Tc of 4.74, 5.86/6.49 and 2.2 K against magnetic onsets of 5.6, 6.2 and 6.5 K.

### B-04: Demagnetizing factors

**Claim (verbatim).** "The resulting Nb values are 0.486(12); 0.491(7); 0.48(2); and 0.486(11) for xc(rf)=0.22, 0.24; 0.42; and 0.63, respectively." (Sec. 2.2, Eq. 4)

**Internal evidence.** The formula assumes b = c, giving N = (1−Na)/2. The printed b × c are 0.18×0.05, 0.11×0.05, 0.16×0.09 and 0.14×0.05 mm, so b/c is 1.8-3.6, not a "slight difference". For a rectangular prism of the printed size (Aharoni 1998 [C-011]) N along b is 0.24, 0.32, 0.34, 0.28, and along c 0.74, 0.65, 0.57, 0.69. An elliptic cylinder gives c/(b+c) = 0.22, 0.31, 0.36, 0.26 along b. The quoted uncertainties of 0.007-0.02 are an order of magnitude below the error. For 0.42 the printed prolate formula gives 0.46, within the quoted 0.48(2). Sec. 3.2 itself names the demagnetization correction as uncertain. The Fig. 6 caption says the correction used Nc, which contradicts the text. Effect (recomputed from the reported fractions, assuming the same M and volume): with N along b the 2 K fractions become 0.90, 0.85, 1.12, 0.33 instead of 0.73, 0.74, 0.96, 0.31; Hc1 changes by factors 0.82-0.94. The uncorrected response of the 0.42 crystal (1.78 times −1/4π) needs N ≥ 0.44 for a fraction ≤ 1, which the width direction does not give.

**Alternatives.** The field may in fact have been along c (a flat needle lying on the horizontal Kapton sheet of Fig. 1a would have its thin axis vertical). Then N = 0.57-0.74 and the fractions would be 0.62, 0.66, 0.89, 0.29. This is a hypothesis; the paper states b.

**Standard practice.** The demagnetizing factor is computed for the actual aspect ratios and the field direction is verified (P-16).

**Strongest reading.** The crystals shield strongly; the corrected fractions are uncertain by tens of percent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.2 (dimensions); C-011
- **Would settle it:** Photographs showing which face was normal to the field, and N recomputed for a prism.
- **Summary:** For the printed flat cross-sections and H along the width, N is 0.24-0.34, not 0.49.

### B-05: Explanation of shielding above 100%

**Claim (verbatim).** "the exceedingly more than 100% of superconducting shield fraction likely not simply due to the error in the applied magnetic field caused by the residual magnetic field during the measurement but also attributed to uncertainty in the demagnetization correction" (Sec. 3.2)

**Internal evidence.** Fig. 3c shows 4πχ ≈ −1.55 in one run and −1.05 in the other at 2 K, for the same crystal at Heff of 4.5 and 6.1 Oe. A demagnetization error is common to both runs, so it cannot explain the 50% difference between them; a field error at 1 Oe applied can. The volume or mass used for M is not stated.

**Alternatives.** Remanent field at 1 Oe applied; wrong sample volume; tilt of the flat crystal.

**Strongest reading.** The excess is an artefact of field, geometry or volume.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Repeat at a known field of 3-5 Oe with a measured sample volume.
- **Summary:** Geometry uncertainty is a fair suspect, but the paper does not quantify it and volume and alignment are not considered.

### B-06: Volume fractions from M(H)

**Claim (verbatim).** "The diamagnetic volume fraction obtained from the 𝑀-𝐻 measurements are approximately 73.32(6)%, 74.3(1)%, 96.1(9)%, and 30.5(1)% for xc(rf)=0.22, 0.24, 0.42, and 0.63, respectively." (Sec. 3.2; Fig. 4)

**Internal evidence.** Fig. 4 labels read 73(6)%, 74(1)%, 96(8)% and 31(2)%. The text gives ±0.06, ±0.1, ±0.9 and ±0.1. The central values agree with the labels after rounding. The systematic error from N (B-04) is 10-20% and from volume is unstated.

**Strongest reading.** Large shielding in 0.22-0.42 and roughly a third of that in 0.63, in relative terms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 labels; paper: Sec. 2.2
- **Would settle it:** Corrected N, stated volume, one consistent uncertainty.
- **Summary:** Uncertainties differ from the Fig. 4 labels by up to 100 times and omit the demagnetization and volume errors.

### B-07: Bulk superconductivity for 0.22-0.42

**Claim (verbatim).** "The relatively large shielding fractions observed for xc(rf)=0.22, 0.24, and 0.42 indicate that these samples exhibit bulk superconductivity." (Sec. 3.2)

**Internal evidence.** ZFC shielding of 0.6-1 and FC signals of 0.15-0.45 at 2 K (Fig. 3a-c) support bulk superconductivity even allowing for B-04. ZFC shielding alone would not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Summary:** Shielding stays large under any of the demagnetizing factors considered, with sizeable field-cooled signals.

### B-08: Suppressed fraction at 0.63

**Claim (verbatim).** "the suppression of diamagnetic volume fraction for xc(rf)=0.63 is consistent with the pronounced resistivity upturn anomaly below 10 K as the system approaches the Mott transition [18], suggesting an increase in the non-superconducting volume fraction." (Sec. 3.2)

**Internal evidence.** Fig. 4d shows about 31%, well below the others. Ref. [18] reports a sharp upturn for this crystal and notes microcracks on cooling [C-001].

**Alternatives.** Cracks, inhomogeneity or a different orientation of this crystal; not excluded.

**Strongest reading.** This crystal has a smaller shielding fraction, as expected near the insulating side.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; C-001
- **Would settle it:** Several crystals at 0.63 with the same protocol.
- **Summary:** The lower fraction is seen in one crystal; disorder, cracks or geometry are not excluded.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
