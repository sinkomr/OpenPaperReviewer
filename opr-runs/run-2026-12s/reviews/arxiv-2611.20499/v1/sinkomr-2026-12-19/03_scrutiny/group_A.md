# Group A: Samples, measurement conditions and structure

### A-01: Synthesis route

**Check.** The synthesis is stated by reference to [16] (record matches; opened as metadata only, C-009, so what [16] says was not read). The pellets are characterised only by powder XRD (SM Fig. S4, 5.7-300 K), which shows no extra peaks by eye; Rietveld agreement factors, composition and impurity or defect content are not given. This is a routine statement of practice and is not contradicted. How far the pellet's emission is intrinsic is taken up in B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The synthesis route is stated and cited; its content was not read.

### A-02: Weak-excitation regime

**Claim (verbatim).** "The excitation density used in these measurements lies within the weak excitation regime, where the PL intensity scales approximately linearly with excitation density and the spectral shape remains unchanged" (Sec. III A, p. 3)

**Internal evidence.** SM Fig. S2 shows, at 15 K only, spectra at five densities (0.004-40 W/cm^2) and the peak intensity against density. The peak position is "nearly independent" of density; the line in S2(b) is fitted to the five lowest points and "serves as a guide to the eye", and the highest points fall below it. 2.4 W/cm^2 lies in the near-linear range. Spectral shape (tail slope, width), the quantity the analysis uses, is shown only on a log scale and not quantified. The laser power is not given: for a 400 µm spot, π(0.02 cm)^2 × 2.4 W/cm^2 ≈ 3.0 mW into a pressed pellet of unknown thermal contact.

**Literature.** C-001 uses excitation and temperature dependences together to separate localization from intrinsic effects.

**Alternatives.** Heating at the spot raises the sample above the sensor temperature, most at the lowest temperatures where the dip lies. A density test at 15 K constrains state filling, not heating; nothing in the paper rules heating out.

**Standard practice.** Excitation dependence at several temperatures including the extremes, and a check of sample temperature (P-5, P-26).

**Strongest reading.** At 15 K, 2.4 W/cm^2 is in the regime where the peak intensity scales about linearly and the peak position does not move. Unchanged spectral shape, and the same at other temperatures, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S2(a), (b), p. S2
- **Would settle it:** PL at 50 K and 300 K at two or three excitation densities, with the fitted Eg for each.
- **Summary:** Linear regime shown at 15 K only; spectral shape and heating are not tested.

### A-03: No structural transition

**Check.** SM Fig. S4 shows no new reflections between 5.7 and 300 K, and the lattice parameters in Table S1 vary smoothly: the largest step is c, 7.7548 Å (39.9 K) to 7.7610(80) Å (50 K) to 7.7620(18) Å (100 K), which is inside the 0.0080 Å uncertainty at 50 K. Powder XRD at this resolution excludes a transition that splits peaks or adds reflections, but not a subtle one (a small internal distortion).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No extra peaks or jumps in 11 patterns; lattice parameters evolve smoothly within error.

### A-04: Anisotropy of the lattice expansion

**Check.** Recomputed from Table S1 (5.7 K to 300 K): Δc/c = (7.8038 − 7.7543)/7.7543 = 0.0495/7.7543 = 0.64 %; Δa/a = 0.0032/3.9364 = 0.081 %; Δb/b = 0.0038/3.2550 = 0.117 %; ΔV/V = (100.19 − 99.36)/99.36 = 0.84 %. The Fig. 4(b) values agree. The c-axis change is many times its uncertainty (0.0495 Å against σ ≈ 0.002 Å); a and b are at 2σ and 2.7σ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table S1 gives c ≈ +0.64 %, a ≈ +0.08 %, b ≈ +0.12 % between 5.7 and 300 K.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (C-03, C-04)
- Registry changes made in this phase: none
