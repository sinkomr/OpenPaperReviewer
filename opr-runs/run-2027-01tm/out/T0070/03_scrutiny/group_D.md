# Phase 3: Group D, Van Hove singularity

### D-01: Sharp DOS peak

**Claim (verbatim).** "The pronounced peak at −52 meV can be attributed to a VHS" (p. 8, Fig. 3b)

**Internal evidence.** Fig. 3b rises from about 1 to 8.8 (u.c. eV)⁻¹ between −62 and −52 meV and drops to 1.3 by −50 meV. The tallest bin is −54 to −52 meV. Flat bands at these energies are seen in unprocessed cuts (Fig. S1a,b).

**Literature.** Ekahana et al. place the valence-band singularity near −0.05 eV from DFT [C-005].

**Alternatives.** A histogram of a fitted surface can gather peaks from the fitting and interpolation. The flatness in the raw cuts argues that the enhancement is real.

**Standard practice.** The construction of E(k) and the bins are not described (P-8, P-23).

**Strongest reading.** A strong DOS enhancement near −53 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The histogram has a sharp peak about 12 meV wide near −53 meV, from a flat region of the fitted band.

### D-02: Saddle-point singularity

**Claim (verbatim).** "Our data further reveal a saddle point singularity in the density of states." (Abstract; p. 8, Fig. 3c)

**Internal evidence.** A saddle needs a stationary point with curvatures of opposite sign. In Fig. 3c (dot positions read at 500 dpi, ±2 meV): along k2 there is a clear maximum at the marked point (−50 meV). Along k1 the marked point (−56 meV) is on a slope, the minimum (−58.5 meV) lies about 0.02 Å⁻¹ to one side, and beyond it the band rises by only about 4 meV, against 6 meV resolution and about 5 meV device variation. The two cuts cross at one momentum and should give one energy there; they differ by about 6 meV. The paper itself says (p. 8) that "a minute deformation of the bands could transform the saddle into a ridge".

**Literature.** DFT for this compound has valence-band saddle points [C-001, C-005], so a saddle is expected.

**Alternatives.** A flat, monotonic shoulder or a ridge would give a sharp histogram peak without a divergence. The paper's Λ maxima (about −50 meV) and this point differ by no more than the uncertainty.

**Standard practice.** Curvatures with errors from the 2D fit; a second device (P-3, P-10).

**Defence.** The band has a maximum at Γ (the hole pocket, Fig. 2a) and maxima in kx near Λ1,2 (Fig. 2c, 3a), and dips below the latter between them (Fig. 3c). A smooth band of that shape must have a saddle in between, or at Λ itself. The paper states the fragility of its exact position (p. 8). The claim that the data reveal a saddle singularity therefore stands; the weakness is in where it sits and at what energy, which is carried in D-03.

**Strongest reading.** As written, with the saddle's position and energy fixed only to the level of several meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2c, 3a, 3c; p. 8
- **Would settle it:** Fit the measured E(kx,ky) around the point to a quadratic form and report both curvatures and the stationary point with uncertainties, for each device.
- **Summary:** Maxima at Γ and near Λ with lower states between imply a saddle; its position and energy are poorly fixed (4 meV rise, cuts 6 meV apart).

### D-03: Filling at the VHS

**Claim (verbatim).** "can be attributed to a VHS at a filling of 6.2 · 1012 cm−2" (p. 8)

**Internal evidence.** I integrated the Fig. 3b bars (bar heights measured on a 500 dpi render) from the stated energy to EF, with 1 per cell = 1/(46.8 Å²) = 2.14·10¹⁴ cm⁻². Down to −50 meV: 4.7·10¹²; −51: 5.7; −52: 6.8; −53 (centre of the tallest bin): 8.7·10¹²; −56: 1.3·10¹³ cm⁻². The hole pocket adds 0.7·10¹² if filling is counted from neutrality. The quoted 6.2·10¹² falls between stopping at −51 and at −52 meV. The paper's own energies for the singularity are −52 meV (p. 8) and −50 and −56 meV at the marked point of Fig. 3c. The peak holds about 1.4·10¹³ cm⁻² in 12 meV, so each meV matters. The supplement's 5 meV device-to-device figure (p. 15) is an energy shift, which would move the histogram too, so it is not used to move the limit.

**Literature.** Transport densities of the many-body state are near 6.5·10¹² cm⁻² [C-001].

**Alternatives.** The match to 6.5·10¹² may be coincidence within this range.

**Standard practice.** Propagate the energy uncertainty into the density (P-4).

**Strongest reading.** A van Hove filling of order 10¹³ cm⁻², between about 5·10¹² and 1.3·10¹³.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; p. 8
- **Would settle it:** Give the filling with an uncertainty from the energy and area errors, and check it against the measured constant-energy area at the VHS energy.
- **Summary:** No uncertainty is given; the paper's own histogram and singularity energies allow about 5·10¹² to 1.3·10¹³ cm⁻².

### D-04: Saddle is fragile

**Check.** Follows from the curvature of a few meV along k1 (D-02) and the U dependence in Fig. S2c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, S2c
- **Summary:** A fair statement of how shallow the measured feature is.

### D-05: Conduction-band splitting size

**Claim (verbatim).** "for U = 2.5 eV, we find a splitting of more than 20 meV in the conduction band singularity" (p. 9, Fig. S3)

**Internal evidence.** In Fig. S3 (read at 400 dpi, ±1 meV) the U = 2.5 eV conduction peaks are at 99 and 116 meV: 17 meV.

**Literature.** None needed.

**Alternatives.** A different pair of features may be meant, but no other pair in the conduction band forms a split singularity.

**Standard practice.** —

**Strongest reading.** A splitting of about 17 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Would settle it:** State the two peak energies.
- **Summary:** The two peaks in the paper's Fig. S3 are about 17 meV apart.

### D-06: Valence singularity stays intact

**Check.** One dominant singularity in each band at U = 0 in Fig. S3. Tang et al. (preprint) note that the hole-side singularity needs a higher density, so the symmetry is approximate [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; C-001
- **Summary:** Fig. S3 shows one dominant peak on each side at U = 0.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
