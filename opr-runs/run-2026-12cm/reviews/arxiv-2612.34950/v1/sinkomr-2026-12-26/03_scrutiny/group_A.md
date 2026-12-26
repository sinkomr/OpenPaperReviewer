# Phase 3: Group A, Optics and instrument

### A-01: SIL raises the effective NA

**Check.** A hemisphere focused at its centre multiplies the NA by the index (Note 3; a solid lens of n = 2 acting like an immersion liquid gave a twofold edge-response gain [C-002]). The refit edge width falls from about 350-410 to about 170-190 nm (Fig. 2c) and from 314-339 to 177 nm (Fig. S4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-002
- **Summary:** Standard SIL optics, and the measured edge narrows by about the index.

### A-02: Gaussian-pupil spot size

**Check.** Numerical evaluation of Eq. S17 gives u(1/2) = 1.777 and 0.566 λ/NA, matching the printed 1.78 and 0.57. This is the scalar, paraxial result for an edge-filling Gaussian; multiplying by M² and using it at NA 1.66 are approximations (Topic 4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Note 2
- **Summary:** The half-maximum of the stated pupil integral recomputes to u = 1.777, coefficient 0.566.

### A-03: Balanced signal is linear in Kerr rotation

**Check.** Recomputed: the half-wave plate at (θ+π/4)/2 gives (r∓γ)/√2, and the difference over the sum tends to 2 Re(γ/r).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Note 1
- **Summary:** The Jones-matrix algebra reproduces Eqs. S5, S8 and S11.

### A-04: SIL compatible with polarized light

**Claim (verbatim).** "Importantly, the hemispherical SIL was shown to be compatible with polarized light microscopy." (Sect. II A, p. 2)

**Internal evidence.** Asserted by citation.

**Literature.** The abstract of ref 20 describes a SIL microscope with hemispherical and truncated-sphere lenses and reports time-resolved magneto-optic imaging with it [C-003]. The abstract of ref 25 is an analysis of focal fields under linear and radial polarization [C-006]; it finds the field depends on polarization and shape.

**Alternatives.** None needed; the point is what the sources report.

**Standard practice.** Cite the experimental source for "shown". (P-13)

**Strongest reading.** A SIL has been used for polar magneto-optic imaging (ref 20); ref 25 adds theory.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-006
- **Would settle it:** State that ref 25 is theoretical.
- **Summary:** Ref 20 shows magneto-optic imaging with a SIL; ref 25 is a focal-field calculation, not a microscopy demonstration.

### A-05: NA increases by n

**Claim (verbatim).** "the hemispherical SIL increases the numerical aperture by a factor of nSIL" (Sect. II A, p. 2)

**Internal evidence.** NA = 0.8 × 2.07 = 1.66 (0.5 × 2.07 = 1.04 for the 50×). Note 10 computes that components above NA 1 are evanescent in an air gap: |r_sp| at NA 1.6 falls to about 20% at 50 nm and 3% at 100 nm (Fig. S8).

**Literature.** Coupling above the critical angle is by the evanescent near field, with the SIL within a wavelength of the sample [C-004].

**Alternatives.** A non-zero gap lowers the delivered NA and changes contrast. Fig. S4b shows a faint ring near the field centre, which could be interference from a gap (speculation).

**Standard practice.** The gap is measured or servo-controlled (P-25). Note 10 says it may vary and was not controlled. (P-25)

**Strongest reading.** The geometric NA is raised by n; the NA delivered to the film depends on an unmeasured gap. The measured widths near 180 nm indicate that the gap was small where the test target was measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Note 10; C-004
- **Would settle it:** A gap measurement (interference colour, or reflectance against NA in the back focal plane) at the measured spot.
- **Summary:** True for contact; above NA 1 it needs a gap far below the wavelength, which is not measured.

### A-06: Finer sampling and magnification

**Check.** 61.2/30.5 = 2.01, close to n = 2.07; Fig. S1 features double in size. The absolute spacings quoted from these numbers are a separate matter (C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Notes 3 and 5
- **Summary:** Calibrations 61.2 and 30.5 µm per degree give a ratio of 2.01, and Fig. S1 shows the doubling.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
