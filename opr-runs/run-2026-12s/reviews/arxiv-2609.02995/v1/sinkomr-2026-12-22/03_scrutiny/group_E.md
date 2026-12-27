# Phase 3: Group E, Distance and flux guide

### E-01: Dipole decay

**Claim (verbatim).** "Increasing the sensor-to-sample distance from approximately 6 mm to 21 mm reduced the measured magnetic field from about 630 pT to 90 pT, in good agreement with the expected 1/R3 dependence of a magnetic dipole." (p. 13-14, Fig. 6)

**Internal evidence.** Fig. 6a and Fig. 2d give 6.25 + 4 = 10.25 mm from the cell centre; Fig. 6b gives 21.25 mm; the caption says ~10 mm. 630 × (10.25/21.25)^3 = 71 pT. With 6 and 21 mm it would be 15 pT. Two distances give an apparent exponent ln 7 / ln 2.07 = 2.7.

**Literature.** [28] was read in abstract only [C-010]; the dipole law itself is standard.

**Alternatives.** Finite sensor cell, off-axis placement, run-to-run spread (about 555-695 pT in Fig. 6d).

**Standard practice.** An uncertainty on the comparison (P-4).

**Strongest reading.** The signal falls with distance roughly as a dipole field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a-e and caption
- **Would settle it:** Correct the near distance and show several distances with uncertainties.
- **Summary:** The near distance is about 10 mm, not 6 mm, and the dipole prediction (about 71 pT) differs from 90 pT by about 27%.

### E-02: Ferrite restores signal

**Check.** Steps of about 600-640 pT in Fig. 6f against 555-695 pT in Fig. 6d, one crystal, one rod. The rod's own remanence is not reported (P-28), but the step appears only with the sample warming. Ferrite guides with OPMs have been used at micrometre stand-off [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d-f; C-009
- **Summary:** About 620 pT with the rod against 630 pT at short range, three traces each.

### E-03: Centimetre-scale detection

**Check.** Fig. 6f against 6e: 620/90 = 6.9. Shown for the roughly 280 µm crystal of Fig. 3 at 5 mT cooling, not for smaller samples (see F-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6c,f
- **Summary:** Detected at 21 mm from the cell centre (15 mm from the housing) with about 7 times the unguided signal.

### E-04: Longer rods

**Claim (verbatim).** "remote detection can be extended to even greater distances by employing longer ferrite rods or optimized flux-guiding geometries" (p. 14)

**Internal evidence.** One 15 mm rod.

**Literature.** None cited.

**Alternatives.** Guide efficiency depends on length, diameter and permeability.

**Standard practice.** A length series.

**Strongest reading.** One 15 mm rod works.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Measure signal against rod length.
- **Summary:** Only one rod of one length was used.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
