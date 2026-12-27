# Group D: Model and interpretation

### D-01: Antisymmetry of the pair amplitude

**Check.** With Cu d_x²-y² Wannier functions and a d-wave gap, reflection x↔y leaves the junction weights unchanged and reverses the gap, so J(y,x) = -J(x,y). This reproduces the symmetry result of ref. [38] [C-002]; the review's toy calculation returns zeros at Cu and plaquette centres.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1, p. 5; C-002
- **Summary:** Exact symmetry result.

### D-02: Calculated I_c maximal near O

**Check.** Fig. 4b shows it, and it matches the published prediction of ref. [38] for the same system and method [C-002]. The paper cites [38] for Eq. 1 and for interference in general but does not say that this pattern was already predicted there (note; attribution).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-002
- **Summary:** Agrees with the earlier Wannier-based prediction.

### D-03: Calculated LDOS largest above Cu

**Check.** Fig. 4a shows it, and ref. [38] reports the same [C-002]. The figure is at zero energy, where a d-wave LDOS depends on the broadening, which is not stated; in the review's toy model the Cu/O ratio at zero energy ranges from about 0.7 to 1.7 over Wannier widths 0.45-0.8 and broadenings of 3-30 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-002
- **Summary:** Consistent with published work; broadening unstated.

### D-04: Calculation reproduces the observed pattern

**Claim (verbatim).** "Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern" (abstract)

**Internal evidence.** Fig. 4b and Fig. 2b agree in placing maxima on O and minima on Cu and plaquette centres. Fig. 4b also requires all four O sites around a Cu to be equal (C4 symmetry). The data are not: 8.2 ± 2.4 nS on one bond direction, 4.45 ± 1.4 nS on the other (12 sites each; ratio 1.75-2.1 across sampling radius, registration and two independent digitizations). The paper's own profiles show it more weakly (ratio 1.5): maxima on path A average 7.6 nS, on path B 5.1 nS, and Figs. 3d and 3g differ the same way. The paper notes that "the detailed peak amplitudes vary between the two paths" (p. 4) but does not treat this as a sublattice difference or compare it with the model. The calculated quantity is |I_c|, the measured one g0 (∝ I_c² plus background); no quantitative comparison is made.

**Literature.** The model predicts the C4-symmetric magnitude [C-002]. Inequivalence of the two O sites has been reported in single-electron tunneling on underdoped Bi2212 [C-009]; a nematic pair-density-wave state of longer period has been reported in pair tunneling [C-005].

**Alternatives.** For the asymmetry: an anisotropic tip apex, scan distortion or drift, a local nematic or pair-density-wave state [C-005] [C-009]. Bi2212's crystal a-axis lies along the Cu-Cu diagonal [C-006], so the average structure does not obviously distinguish the two bonds. Nothing in the paper decides.

**Standard practice.** Report the sublattices separately and overlay calculated and measured profiles (P-13, P-14).

**Strongest reading.** The calculation reproduces the O-versus-Cu/diagonal contrast, not the relative O-site intensities.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b,c, 3d,g, 4b; C-002
- **Would settle it:** maps of the same area with a rotated scan direction and a second tip, with Ox and Oy averages over a larger field.
- **Summary:** Model is C4-symmetric; the measured O sublattices differ by a factor of about 1.5-2.

### D-05: Pattern reveals the d-wave sign change

**Claim (verbatim).** "Our results reveal how the sign-changing d-wave superconducting order parameter manifests itself in atomic-scale Josephson tunneling" (abstract)

**Internal evidence.** The calculation uses only a d-wave gap. The symmetry argument (p. 5) shows that d-wave forces zeros on the diagonals; it does not show that other gaps give large values there, and the measured diagonal signal is not zero. No other gap is computed. The observed C4 asymmetry is outside the model (D-04). Background and junction resistance are not handled (C-01, C-03).

**Literature.** The sign-change interpretation of this pattern follows ref. [38] [C-002]; later and concurrent preprints report similar patterns and read them the same way [C-003] [C-007].

**Alternatives.** The review ran a toy calculation (Methods topic 4). With d-wave, I_c vanishes on Cu. With isotropic s or |d| gaps, |I_c(Cu)/I_c(O)| was 0.85-1.77 over three Wannier widths and either choice of bilayer coupling. A sign-changing extended s gap gave 0.17-1.60, low enough in some cases to mimic the data. The measured (g0 ratio)^0.5 is 0.64 without background subtraction. This favours the paper's reading, but depends on the assumed Wannier shape.

**Standard practice.** Show the same calculation for competing gaps, and remove set-point and background effects (P-12, P-15).

**Strongest reading.** The data are compatible with, and in the review's toy model favour, the d-wave prediction over the simplest sign-preserving gaps; the paper itself establishes compatibility.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** the same Wannier calculation for s and extended-s gaps, against background-corrected, R_N-normalized data.
- **Summary:** Compatibility is shown; discrimination from other gaps is not.

### D-06: Complementary evidence for unconventional pairing

**Claim (verbatim).** "providing complementary evidence for unconventional pairing symmetry in cuprates." (abstract)

**Internal evidence.** A strong site contrast with minima on Cu and diagonals, as predicted for d-wave.

**Literature.** d-wave symmetry is established by phase-sensitive work cited by the paper; the prediction tested is from ref. [38] [C-002], and independent preprints find similar contrast [C-007].

**Alternatives.** See D-05. The wording is modest ("complementary evidence"), and the toy calculation suggests sign-preserving gaps do not give a strong Cu suppression.

**Standard practice.** As D-05.

**Strongest reading.** The claim as written, as supporting and not decisive evidence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4; C-002
- **Summary:** Modestly worded and compatible with prediction.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
