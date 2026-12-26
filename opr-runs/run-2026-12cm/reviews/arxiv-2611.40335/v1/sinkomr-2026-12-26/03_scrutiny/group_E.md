# Group E: interpretation and significance

### E-01: reduction by normalizing with concentration

**Check.** Recomputed from Table II for 16 samples: |C| -84 to +10% about 3.62e-7; |C|/c_V -7 to +19% about 1.25e-5 Pa^-1 M^-1. |C|/Phi_m for 17 samples gives -8 to +18%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputation reproduces the spreads.

### E-02: proportionality to volume fraction

**Claim (verbatim).** "the magnitude of the stress-optical coefficient was approximately proportional to the geometrical micellar volume fraction" (Abstract; Sec. V B, Fig. 13)

**Internal evidence.** Recomputed: Phi_m = 0.26 to 1.54%, slope 2.44e-7 Pa^-1 %^-1, R^2 = 0.965, power-law exponent 0.98. Phi_m is c_V times a constant, so this restates the c_V dependence in [40]. Only six concentrations exist and 12 of 17 points share one, so the fit's leverage comes from I–V. At a common stress of 200 Pa (Fig. 6a) delta n/sigma of I to VI is still about proportional to c_V (exponent 1.05), so the proportionality is not produced by unequal windows. The slope value depends on the stress chosen (B-02), and Solution I is below the camera limit [C-001].

**Literature.** Differs from the reported concentration independence in shear [C-002].

**Alternatives.** Same as C-01.

**Standard practice.** Replicate concentrations and matched stresses.

**Strongest reading.** delta n/sigma of these runs, window-averaged or at 200 Pa, is about proportional to c_V over 0.005 to 0.030 M.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 13; C-001; C-002
- **Would settle it:** State the stress at which the slope holds, and repeat in shear.
- **Summary:** Proportionality holds at matched stress; the slope is not a stress-independent constant.

### E-03: segment number density as the control

**Claim (verbatim).** "These results suggest that the stress-optical response is more closely associated with the number density of micellar segments than with changes in their local optical properties or overall micellar length." (Abstract; title; Sec. V A)

**Internal evidence.** Birefringence per unit concentration is roughly steady and length matters little at 0.030 M. But segment density is c_V/18 by assumption, never varied independently, and the paper itself says Phi_m proportionality does not establish a mechanism. For a Gaussian network under the rule, number density cancels between birefringence and stress; its appearance in delta n/sigma, also at matched stress (C-01), together with the drift with stress (B-02), points to behaviour outside that framework, which the paper does not address.

**Literature.** See C-002, C-004, C-006.

**Alternatives.** Birefringence set mainly by concentration times a sublinear function of stress (for example approach to saturation) gives delta n/sigma proportional to c_V at any one stress without a stress-optical coefficient existing. Not excluded.

**Standard practice.** Vary stress window and concentration independently (P-5).

**Strongest reading.** At these stresses, birefringence scales with surfactant concentration and depends little on molar ratio.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 6, Sec. VI; C-002
- **Would settle it:** Show delta n/sigma independent of stress, or reconcile with shear data on the same solutions.
- **Summary:** Birefringence tracks concentration; the stress-optical interpretation is not established.

### E-04: composition-based estimate of C

**Claim (verbatim).** "This relationship offers a potential approach to estimate the stress-optical coefficient from the composition of a given solution to facilitate non-contact measurements of extensional stress using flow-induced birefringence." (Abstract; Sec. VI)

**Internal evidence.** The claim is hedged ('potential') and the conclusions ask for further validation. But inverting delta n = C sigma needs C independent of sigma, which Fig. 6 does not show: for V and VI the ratio falls by 24 to 31% from its highest value within a run, as much as or more than the whole quoted -8 to +18% spread.

**Literature.** See C-004.

**Alternatives.** Not applicable. The paper asks for further validation of accuracy, especially in shear, but does not mention the dependence on stress.

**Standard practice.** A blind prediction of stress on a held-out solution.

**Strongest reading.** For these solutions and stress windows, composition predicts the window-mean delta n/sigma within about 20%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, Fig. 13
- **Would settle it:** Predict stress for new compositions and windows and compare.
- **Summary:** Holds only for window means; within-run drift is as large as the quoted spread.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
