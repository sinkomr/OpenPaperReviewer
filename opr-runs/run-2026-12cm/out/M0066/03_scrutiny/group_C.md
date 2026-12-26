# Phase 3, group C: XRD stress and microstructure

### C-01: Saturated differential stress of 2.7 GPa

**Claim (verbatim).** "The deviatoric stress saturates to 2.7 GPa at around 3 GPa indicating achievement of plastic region before before the PT initiation." (Sec. III.1.2; Fig. 5b)

**Internal evidence.** Fig. 5a at 3.1 GPa: M0 = 5.606 A, M1 = (5.5804-5.6057)/0.983 = -0.0257 A. With ambient Ge constants C11, C12, C44 = 128.5, 48.3, 66.8 GPa (quoted as experimental in Table II of Zhao et al. [C-013]), S11 - S12 - S44/2 = 0.00498 1/GPa, so Eq. 12 gives t = 6 x 0.0257/(5.606 x 0.00498) = 5.5 GPa. With factor 3 (alpha = 1, Reuss) t = 2.8 GPa. The same holds at 0.5 GPa (2.45 vs plotted 1.24) and 1.1 GPa (3.6 vs 1.80). A change of S by a factor of two at 3 GPa is implausible (judgement; pressure dependence not checked against a source). So either the values were computed with alpha = 1 while the text states alpha = 0.5, or they are half the stated-equation values. 'Saturation' also rests on 2.73, 2.47 and 3.27 GPa.

**Literature.** The paper's own Eq. 3 carries the stress-continuity weight alpha, and Eq. 12 corresponds to alpha = 0.5. Ref. [57] was reached only as an abstract [C-008], which does not settle the factor.

**Alternatives.** Different elastic constants would need S twice as large as for Ge at these pressures.

**Standard practice.** State alpha and constants used, with t uncertainty (P-8).

**Strongest reading.** The differential stress in Ge-I under RDAC loading is a few GPa, roughly 3 to 6 GPa depending on alpha.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, Eq. 12, Fig. 5a, Fig. 5b; C-013
- **Would settle it:** Recompute t stating alpha and the pressure-dependent constants.
- **Summary:** Eq. 12 applied to Fig. 5a gives about 5.5 GPa; the plotted 2.7 GPa matches a factor 3, not 6.

### C-02: Plasticity reached before the transition

**Claim (verbatim).** "Deviatoric stress and modified Williamson-Hall analysis for coherent domain size and dislocation density estimation using XRD measurements confirms achievement of SPD in RDAC below PT initiation pressure." (Abstract; Conclusions)

**Internal evidence.** Fig. 5b rises steeply to 1.8 GPa at 1.1 GPa and the line widths of Fig. 2b roughly double by 1.1 GPa: the powder deforms plastically. 'Severe' is not quantified; the strain measured after onset spans only 0.095 (Fig. 9), and the strain before onset (q0) is not given.

**Literature.** Nothing further.

**Alternatives.** Broadening also from microstrain, grain refinement and pressure gradient within the 30 um spot and through the thickness.

**Standard practice.** q0 and a strain value at onset (P-2).

**Strongest reading.** As written, reading 'SPD' as substantial plastic flow: the rise and levelling of stress (Fig. 5b), domain refinement (57 to 25 nm) and dislocation increase (Fig. 6b) all precede 3.1 GPa. The trends stand although the absolute values are faulted (C-01, C-04, C-05); q at onset is a missing number.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, Fig. 6, Fig. 9
- **Would settle it:** Report q at onset and instrument-corrected widths.
- **Summary:** Stress, broadening and refinement trends show plastic flow before 3 GPa; the absolute values and q at onset are not established.

### C-03: Small stress under silicone oil

**Check.** Fig. 5b reads 0.12 GPa at 10.4 GPa, 'less than 0.1' within reading and method uncertainty. The C-01 factor would at most double it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5b shows about 0.1 GPa or less up to 10.6 GPa.

### C-04: Coherent domain size

**Claim (verbatim).** "The average domain size sharply reduces from ∼ 60 nm to 30 nm in 1 GPa and sequentiality reduces to nearly 20 nm at about 7.8 GPa." (Sec. III.1.2; Fig. 6b)

**Internal evidence.** Eq. 17: D = 0.9/sqrt(intercept). Ambient intercept about 0.0019 (Fig. 6a): 2.1 nm if the axis is in A^-2 as labelled, 21 nm if it is nm^-2; Fig. 6b gives 57 nm. At 3.1 GPa the intercept of about 0.005 gives 1.3 or 13 nm against 25 nm. An instrumental correction not applied in Fig. 6a but applied for Fig. 6b could reconcile part of this; the paper says beta is the specimen contribution.

**Literature.** The contrast-factor method follows Ungar and co-workers [C-010].

**Alternatives.** A different fit (not the plotted line) used for Fig. 6b.

**Standard practice.** Instrumental function, fit parameters and matching plot (P-9).

**Strongest reading.** Domain size falls with loading; absolute values are not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Fig. 6b, Eq. 17; C-010
- **Would settle it:** Publish widths, instrumental function, C values and the fit.
- **Summary:** The intercepts of Fig. 6a do not give these sizes under either unit reading.

### C-05: Dislocation density

**Claim (verbatim).** "The dislocation density increases by a factor of 7, from 1.6x1013 per cm2 at ambient pressure to nearly 8x1013 per cm2 at ∼5.5 GPa." (Sec. III.1.2; Fig. 6b)

**Internal evidence.** 8/1.6 = 5. Fig. 6a gives dK^2 = 0.0018 for ambient (111). If in A^-2, dK = 0.042 1/A, a breadth of dK x lambda/cos(theta) = 0.042 x 0.502 = 0.021 rad = 1.2 degrees; the ambient peak of Fig. 2b is about 0.19 degrees wide, six times less even before instrumental correction. If in nm^-2 the breadth is 0.12 degrees, consistent. The x axis (K^2 C about 0.01-0.16) is consistent with A^-2. Then the true slope is 100 times smaller than plotted and rho = 2 slope/(pi M^2 b^2) is about 1.5x10^11 cm^-2, not 1.6x10^13. Independently, 8x10^13 cm^-2 means a mean spacing of 1.1 nm, under 3 Burgers vectors (0.40 nm), inside 18 nm domains.

**Literature.** The method is that of Ungar and co-workers [C-010].

**Alternatives.** Fig. 2b traces could be rescaled in 2theta; nothing indicates it.

**Standard practice.** Units, instrumental correction, M and C stated (P-9).

**Strongest reading.** Broadening, and hence defect content, increases severalfold with loading.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.1.2, Fig. 2b, Fig. 6a
- **Would settle it:** Check the dK units and recompute rho and D.
- **Summary:** 8/1.6 is 5, not 7, and Fig. 6a's widths are inconsistent with Fig. 2b unless the densities are about 100 times too high.

### C-06: Fall of dislocation density

**Claim (verbatim).** "As the PT progress, regions with high dislocation density may have transformed to the Ge-II phase." (Sec. III.1.2)

**Internal evidence.** The fall rests on the single 7.7 GPa point.

**Literature.** Nothing further.

**Alternatives.** Recovery, stress relaxation, change of the diffracting volume.

**Standard practice.** Nothing further.

**Strongest reading.** A possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Would settle it:** More states between 5 and 9 GPa.
- **Summary:** Rests on a single point and an untested hedge.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
