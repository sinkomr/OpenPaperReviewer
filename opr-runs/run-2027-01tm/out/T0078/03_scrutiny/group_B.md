# Group B: Harmonic Hall analysis

### B-01: harmonic fit equations

**Claim (verbatim).** "where the coefficients a and b represent the DLC and FLC, respectively, written as" (Results, p. 10; Eq. 2-3)

**Internal evidence.** Eq. 2 is a = R_AHE B_DL/(B_ext - B_K) + C1 B_ext + C2 and Eq. 3 is b = 2 R_PHE B_FL+Oe/B_ext.

**Literature.** Roschewsky et al. Eq. 1 [C-002] has (V_AHE/2) B_DL/(B_ext + mu0 M_eff) and V_PHE B_FL/B_ext, with V_PHE the amplitude of sin 2phi. Hayashi and Kim Eq. 16 [C-001] carries the same factor 1/2. The calculation: R_xy = R_AHE cos(theta) + R_PHE sin^2(theta) sin(2phi), with current I0 sin(wt) modulating the angles, gives second-harmonic amplitude over current amplitude (1/2) dR/d(angle) x delta(angle), so a = (R_AHE/2) B_DL/(B - B_K) and b = R_PHE B_FL/B.

**Alternatives.** The paper may define R_2w, R_AHE or R_PHE so that the factor 2 is absorbed (for example R_AHE as the full up-to-down step, or a doubled lock-in reading). The main text gives no definition; Fig. 2f is labelled 2R_PHE, which fits Eq. 3 only for one convention. A rough refit of the plotted Fig. 3b curves cannot decide: the prefactor that reproduces B_DL of Fig. 4a runs from about 0.4 to 1.7 ohm for B_K of 0.8 to 0.5 T, spanning both R_AHE (1.18 ohm) and R_AHE/2.

**Standard practice.** State lock-in and resistance conventions (P-5, P-15).

**Strongest reading.** The field and angle dependences have the right form; the absolute scale is not verifiable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Eq. 2, Eq. 3; C-001; C-002
- **Would settle it:** The definitions of R_2w, R_AHE and R_PHE with lock-in conventions, or one raw data set with its fit.
- **Summary:** As printed, both prefactors are twice those of the standard expressions; if used as written, B_DL and B_FL are half their true values.

### B-02: anisotropy field assumption

**Claim (verbatim).** "BK is the anisotropy field, which we assume to be equal to the in-plane saturation field." (Results, p. 10)

**Check.** Fits start at 1.0 T, where a 1/(B - B_K) term is sensitive to B_K; ref 22 gives about 0.65 T at room temperature for a 2 nm Ta buffer. Neither B_K(T) nor its effect on B_DL is given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** B_K(T) per sample and B_DL refitted with B_K varied by its uncertainty.
- **Summary:** No B_K value and no saturation data are shown.

### B-03: linearity of B_DL in J

**Claim (verbatim).** "It is clearly visible in Fig. 4(a–c) that the damping-like fields exhibit an approximately linear dependence on the applied current density, consistent with their origin in spin–orbit torque" (Results, p. 11)

**Internal evidence.** In Fig. 4a the fitted lines extrapolate to zero at J of about 0.8 to 1.5 x 1e10 A/m^2 (1.4 at 25 K, 0.8 at 200 K, 1.1 at 290 K), not at J = 0. Slopes reproduce Fig. 4d (8.6, 9.0, 7.6 mT per 1e12 A/m^2). But B_DL/J at J = 3e10 read from the same lines is 4.6, 6.6 and 4.8: up to a factor 1.9 smaller. Fig. 4b at 100-290 K has three points. Fig. 4c at 290 K scatters by far more than its line.

**Alternatives.** An offset in a field that should be linear response points to a current-independent or nonlinear bias in the extraction (thermal terms C1 and C2 traded against B_DL, an error in B_K, Joule heating raising the sample temperature with I). Nothing shown excludes these.

**Literature.** The effective field is defined per unit current in the harmonic method [C-001].

**Standard practice.** Fit through the origin or explain the offset; show both (P-17, P-8).

**Strongest reading.** B_DL grows with J; the slope is a differential value over 2-4 x 1e10 A/m^2, not an established torque per current.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 4b, Fig. 4c
- **Would settle it:** B_DL at several lower currents down to where it vanishes linearly, with device temperature monitored, and fits with and without an intercept.
- **Summary:** Straight-line trends, but not through the origin, and one 290 K data set does not follow a line.

### B-04: threshold current

**Claim (verbatim).** "a finite intercept, corresponding to a threshold or critical current density required to generate a measurable SOT response, is frequently observed." (Results, p. 11)

**Internal evidence.** Only the assertion; the examples are said to be in the supplement, which was not available.

**Literature.** Heinen et al. [C-006] studied depinning of domain walls in Co/Pt nanowires; Fukami et al. [C-007] the depinning probability in Co/Ni nanowires (Heinen: abstract read; Fukami: full text). A wall must overcome pinning, so a threshold is expected there. Here the magnetization is saturated in plane and rotates coherently; the spin-orbit effective field has no pinning barrier to exceed.

**Alternatives.** As in B-03.

**Standard practice.** P-17.

**Strongest reading.** Depinning has a threshold current; this does not explain an offset in B_DL.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-006; C-007
- **Would settle it:** A mechanism and a measurement that give a threshold for a coherent-rotation signal, or a corrected extraction without offset.
- **Summary:** Both cited works concern domain-wall depinning thresholds, not the effective field measured in a saturated film.

### B-05: field-like torque as Oersted field

**Claim (verbatim).** "the measured values closely match the expected Oersted field magnitude." (Discussion, p. 15; also p. 11)

**Internal evidence.** No B_FL value appears. From Fig. 3a, b is about 0.005 mohm; with 2R_PHE = 0.160 ohm (Fig. 2f) and B = 1.5 T, Eq. 3 gives B_FL+Oe = b B/(2 R_PHE) = 0.047 mT (0.09 mT with the standard prefactor, B-01). Eq. 4 at 8 mA with W about 16 um (measured on Fig. 1c, +/- 3) gives 0.31 mT (0.50 mT for W = 10 um). The ratio is about 3 to 11. The J axes themselves imply W near 10 um (8 mA is 2.35e10 A/m^2, over 33.9 nm total thickness), which favours the upper end (about 5 to 11).

**Alternatives.** Only current below the magnetic layers should count in Eq. 4 (about 41 % here), giving 0.13 mT at 16 um and narrowing the gap to 1.4-3; a Rashba or spin-transfer field opposing the Oersted field would also do it. The width used by the authors is not stated.

**Standard practice.** Tabulate B_FL per sample with B_Oe computed from the shunted current (P-3).

**Strongest reading.** The field-like term is of order 0.1 mT, not larger than the Oersted estimate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, Fig. 3a, Eq. 3, Eq. 4
- **Would settle it:** A table of B_FL and B_Oe per sample and temperature with W and the current split used.
- **Summary:** No values are shown, and an estimate from the plotted data falls below the Oersted estimate.

### B-06: field-like much smaller

**Claim (verbatim).** "As can be seen from Fig. 3(a), the FLC is much smaller than the DLC in our measurements" (Results, p. 11)

**Check.** Signal: 0.30 against 0.005 mohm. Fields: B_FL+Oe about 0.047 mT (B-05) against B_DL about 0.083 mT at 8 mA (Fig. 4a, 25 K). The signal ratio reflects R_PHE being much smaller than R_AHE. One angle scan, one sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 4a
- **Would settle it:** B_FL and B_DL side by side for all samples.
- **Summary:** The field-like signal is about 60 times smaller, but the corresponding effective fields differ by less than a factor of about 2.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
