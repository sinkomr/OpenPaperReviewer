# Group B: field calibration and pull-force removal

### B-01: applied field versus spacing

**Claim (verbatim).** "This relationship was subsequently used to estimate the applied magnetic field corresponding to any given platen separation distance during mechanical testing with MRE specimens." (Sec. 4.2, p. 6)

**Internal evidence.** No B–separation data, no interpolating function and no value of H or B for any test appear. Fig. 2 shows a field map with a 0–0.8 T colour scale but no readable specimen value. Table 1 therefore cannot be evaluated: the stress from Eq. 1 scales with H².

**Standard practice.** Field versus gap, value at δ0 = 30 mm, and the variation over the specimen volume (P-3, P-18).

**Strongest reading.** A Hall-probe calibration was carried out.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 4.2, Fig. 2, Table 1
- **Would settle it:** publish B(z, δ) and the H used in each fit.
- **Summary:** No field value is reported, so the field-dependent results cannot be reproduced or used.

### B-02: FEMM validation

**Claim (verbatim).** "First, they served to validate a magnetostatic model developed using Finite Element Method Magnetics (FEMM) simulation software, ensuring consistency between experimental measurements and numerical predictions of the magnetic field distribution." (Sec. 4.2, p. 6)

**Internal evidence.** No measured-against-computed comparison is shown.

**Strongest reading.** A model was built.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.2, Fig. 2
- **Would settle it:** measured and FEMM axial field on one plot.
- **Summary:** The claimed agreement is not shown.

### B-03: baseline pull-force

**Claim (verbatim).** "Baseline pull-forces were estimated by two independent procedures." (Sec. 4.3, p. 7)

**Internal evidence.** Neither procedure's force–separation curve is shown, nor their agreement, nor which one was subtracted. The size matters. For two coaxial cylinder magnets (diameter 38.1 mm, height 12.7 mm, assumed Br = 1.31 T, attracting, δ0 read as the face gap), a surface-charge calculation gives about 21 N at 30 mm and 44 N at 19.8 mm (calculation in 05_methods.md, Topic 2). The subtracted term is then comparable to the whole specimen load (8–51 N, Figs. 3–4), and its slope is about 2 N per mm of gap.

**Alternatives.** Residual baseline error of a few percent shifts curves by about 1–2 N; this enters any comparison between different magnet gaps.

**Standard practice.** Show the empty-gap curve, repeatability, and agreement of the two methods (P-4, P-19).

**Strongest reading.** A baseline was measured and subtracted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3; no data in Figs. 1–5
- **Would settle it:** both baseline curves and their difference, against magnet separation.
- **Summary:** A large correction is applied without its values, agreement or uncertainty being shown.

### B-04: separation of system and material effects

**Claim (verbatim).** "Ancillary measurements are used to characterize the externally applied magnetic field and to quantify magnet-to-magnet pull-forces, enabling separation of system-induced magnetic effects from the material response." (Abstract, p. 1)

**Internal evidence.** Sec. 4.3 itself says the total pull-force has a specimen-dependent part that is only given a "minimum" estimate, never reported. Sec. 6 states the contributions "are not linearly separable". The load cell under the lower platen reads the top-face contact force minus the pull of the upper magnet on the specimen (statics, 05_methods.md Topic 2), so even after the empty-gap subtraction a magnetic body-force term remains. Curves at zero strain still carry 2.5–8 N (Figs. 3–4).

**Strongest reading.** The empty-gap magnet–magnet attraction can be measured and removed; the specimen-dependent magnetic forces are not separated from the material response.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 4.3, Sec. 6 p. 13, Figs. 3–4
- **Would settle it:** a coupled magneto-mechanical model of the specimen and magnets, or force measured on both platens.
- **Summary:** Only the empty-gap attraction is separable; the paper itself says the rest is not.

## Group B summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
