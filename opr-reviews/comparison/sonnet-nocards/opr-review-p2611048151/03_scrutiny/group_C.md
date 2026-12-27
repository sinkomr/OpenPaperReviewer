# Group C: Calculation and d-wave interpretation

### C-01: Model inputs are not given and [44]'s parameter table was no

**Check.** The parameters, doping, chemical potential, Wannier truncation, interlayer pairing and any effect of Pb substitution are not given, and no code or table is supplied, so the calculation cannot be reproduced from the paper (P-2). [44] (C-007, abstract only) is an ARPES study of the Bi2212 phase diagram; whether it tabulates a bilayer tight-binding fit was not confirmed. [45] (C-006, abstract) supplies the Cu d_x2-y2 surface Wannier function. The claim is a statement of what was done; its content cannot be judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4 Theory, no parameters; C-007
- **Would settle it:** A table of hopping parameters, chemical potential, gap and tip height used, and the code.

### C-02: Qualitative features agree and follow from symmetry, as [38]

**Claim (verbatim).** "Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern through interference between pairing contributions of opposite signs." (Abstract; p.5 ('The calculated pattern reproduces the principal spatial features of the measurements'); Fig. 4)

**Internal evidence.** Fig. 4(b) shows |Ic| (normalised) with maxima near O positions and zeros at Cu sites and along the diagonals. Fig. 2(b) shows maxima near O and low signal at Cu and on diagonals. The agreement is qualitative: there is no overlay, no line-profile comparison and no metric. Differences that the text does not discuss: the experiment has about 2-3 nS (about 20-25 percent of the maximum) where the calculation gives zero; the measured O-site maxima vary by about 40 percent along A and look weaker on vertical bonds; the calculation shows |Ic| whereas phase-diffusive g0 scales as Ic^2, which would make the experimental pattern sharper; and the calculation is at fixed 5 Å tip height whereas the maps are at a fixed setpoint of 85 nA, so tip height varies. The symmetry argument that the paper itself gives (C-03) fixes the main features (zero on diagonals and at Cu) independent of the details of the Wannier function, so the agreement does not test the bilayer structure or the matrix elements.

**Literature.** [38] (C-001, full text) computed the same pattern for the same material with the same method and states that the vanishing on the diagonals and the sign change under pi/2 rotation 'are independent of the particulars of the s-wave tip and details of the sample's Wannier function'. Fig. 4(b) is therefore a reproduction of the earlier prediction with Δ0 = 19 meV (against 33 meV in [38]); the paper cites [38] for Eq. (1) but does not say that Fig. 4 reproduces its result.

**Alternatives.** Any d-wave-like or sign-changing pairing with the same point-group symmetry gives the same zero lines. An s-wave sample would be expected to give a non-vanishing Ic above Cu sites; no s-wave or extended-s control calculation is shown. A tip-geometry or setpoint effect on the measured pattern is not examined.

**Standard practice.** Overlay or profile comparison of the experimental g0 (background-subtracted) with the calculated Ic^2, a contrast calculation for another pairing symmetry, and a statement of which model ingredients matter (P-25).

**Strongest reading.** The principal qualitative features (maxima near O, zeros at Cu sites and on diagonals) of the measured map are those the d-wave symmetry argument predicts, and the calculation shows them; a quantitative or model-discriminating reproduction is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) vs Fig. 2(b), no overlay or metric; C-001
- **Would settle it:** Calculated Ic^2 (with tip-height set by the measured setpoint) overlaid on the background-subtracted map, with an s-wave contrast calculation.

### C-03: The symmetry argument for J = 0 on the diagonals and Cu site

**Check.** For a mirror-symmetric tip and Wannier set, exchanging x and y maps w_i w_j to symmetry-related products while the d-wave anomalous amplitudes change sign, so J(y,x) = -J(x,y) and J = 0 on x = y; a rotation by 90 degrees gives the same for Cu sites. This is the argument in [38] (C-001, full text) and follows from the symmetry stated; the paper marks the condition 'ideal reflection-symmetric junction'. A real tip breaks it, which is what [38] says gives a finite signal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Fig. 4 shows LDOS largest above Cu and |Ic| largest near O, 

**Check.** Fig. 4(a) shows the LDOS maxima above Cu and Fig. 4(b) the |Ic| maxima near O, as stated; [38] (C-001) Fig. 1(c,d) shows the same. The paper does not show the measured LDOS or normal-conductance map for the same area, so the contrast is a model statement only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: Qualitative consistency with the d-wave symmetry pattern in 

**Claim (verbatim).** "Our results reveal how the sign-changing d-wave superconducting order parameter manifests itself in atomic-scale Josephson tunneling" (Abstract; p.5 Summary)

**Internal evidence.** The data are one map (about 3-4 cells), a few line scans and eight spectra from one tip and area. The inference is: zeros at Cu and on diagonals and maxima at O are what a sign-changing d-wave state gives with an s-wave tip, so the data reveal the sign change. The symmetry argument (C-03) shows the zeros follow from the d-wave symmetry; the experimental zeros are not zeros (finite floor, B-04). The d-wave nature of Bi2212 is taken as known (Intro). The data are therefore a consistency check of the symmetry-dictated pattern; they do not measure the phase between pairing components. No contrast with another pairing symmetry is made.

**Literature.** [38] (C-001) lists this pattern as a prediction and a direct consequence of d-wave symmetry. [46] (C-003) reports the same Bi2212 pattern independently. [32] (C-004) uses the same idea for FeSe.

**Alternatives.** Registry error (B-01); tip asymmetry; non-d-wave but sign-changing or nodal pairing with the same mirror symmetry (the same zero lines on the diagonals) cannot be told apart from d_x2-y2 by this test; an s-wave sample would not give zeros at Cu, so the test discriminates s-wave only if the registry is right and the calculation is checked.

**Standard practice.** A demonstration of a symmetry fingerprint normally includes a contrast with a sample or calculation of the other symmetry (an s-wave control or the pristine-tip comparison in [46], where Pb films show uniform signal) and a quantitative comparison. Not done here.

**Strongest reading.** The measured map is qualitatively consistent with the pattern the sign-changing d-wave symmetry predicts for an s-wave tip, at one area; it 'reveals how' the order parameter manifests only in that qualitative sense.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4; C-001; C-003
- **Would settle it:** The registry-checked map reproduced in other areas and with other tips, shown against the same calculation for an s-wave and an extended-s state.

### C-06: As worded ('complementary', 'consistent with') the claim mat

**Claim (verbatim).** "providing complementary evidence for unconventional pairing symmetry in cuprates" (Abstract; p.5 Summary)

**Internal evidence.** The paper words this carefully: 'complementary evidence' and 'microscopic evidence consistent with'. It does not claim to establish the pairing symmetry. The d-wave symmetry is described as well established, so the contribution is a further, consistent line of evidence.

**Literature.** Independent reports [46] (C-003) give the same pattern, which adds weight.

**Alternatives.** As C-05.

**Standard practice.** Hedged wording matches the evidence level.

**Strongest reading.** The data add one qualitative consistency check with a sign-changing d-wave state.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4; C-003

### C-07: Prior cuprate JSTM did not map the intra-cell Josephson patt

**Check.** The cited experiments ([33]-[35]) are Pb-tip or flake-tip JSTM on Bi2212 without atomic-scale mapping of this type (titles and abstracts of [33], [34] consulted, C-009 and C-010), and [38] is theory. The concurrent study [46] (C-003, full text) reports a Bi2212 map of the same kind and the paper says so in its Note added. 'Relatively unexplored' is hedged and holds on the evidence read.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03 (used by C-05)
- Registry changes made in this phase: none
