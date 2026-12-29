# Phase 3: Group D, Strain from PL and Raman

### D-01: Pit PL SG below 0.25 %/µm

**Claim (verbatim).** "The SG map shows a rather uniform gradient (< 0.25 %/µ𝑚), which explains low funneling efficiency." (p. 5, Fig. 4c)

**Internal evidence.** Fig. 4c colour scale runs −0.1 to 0.25 %/µm.

**Literature.** Not applicable.

**Alternatives.** Smoothing lowers gradients.

**Standard practice.** Adequate for a control.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** The map scale matches the stated bound.

### D-02: PL SG of 0.62 ± 0.02 %/µm

**Claim (verbatim).** "increases when we move away from the center and reaches 0.62 ± 0.02 %/𝜇𝑚 just before the trench." (p. 6, Fig. 4e)

**Internal evidence.** 0.62 is the end of the colour scale of Fig. 4e. The ±0.02 is not derived and cannot include smoothing, gauge-factor, zero-reference or fit uncertainty.

**Literature.** Gauge factor see D-06.

**Alternatives.** Hot pixels set a colour-scale maximum.

**Standard practice.** Uncertainty budget (P-2).

**Strongest reading.** A PL-derived SG of order 0.6 %/µm near the rim.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Azimuthal average with its spread.
- **Summary:** The value is reasonable as an order of magnitude; the ±0.02 is unexplained.

### D-03: Raman strain 1.81 % and SG 1.9 %/µm

**Claim (verbatim).** "The maximum strain extracted from the 2LA(M) mode is 1.81 ± 0.03 % and the maximum SG is 1.9 ± 0.2 %/𝜇𝑚" (p. 6, Fig. 4g,h; p. 10)

**Internal evidence.** The strain uses 0.95 cm⁻¹/% and ω0 = 262 cm⁻¹. 1.81 % then means a shift of 1.72 cm⁻¹, while the Fig. 4f scale spans 3 cm⁻¹. SI p. 23 gives a 1.9 cm⁻¹ shift as 1.6 % strain; 1.9/0.95 = 2.0 %. ±0.03 % (0.03 cm⁻¹) omits the gauge-factor uncertainty.

**Literature.** In the arXiv version of ref. 36 [C-003], Fig. 2b gives the WSe2 2LA slope as −0.5 cm⁻¹/% uniaxial strain (532 nm excitation). With that slope the same shift means about 3.4 % and the SG about 3.6 %/µm. The published version was not opened and may differ.

**Alternatives.** Excitation-wavelength dependence of the second-order band (633 nm here).

**Standard practice.** Calibrate the slope or quote it from a source that gives it (P-12).

**Strongest reading.** The 2LA(M) peak softens by about 2 cm⁻¹ near the trench, indicating tensile strain there; its magnitude is uncertain by about a factor of two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, p. 10, p. 23; C-003
- **Would settle it:** The gauge factor of the published ref. 36, or a uniaxial-strain calibration at 633 nm.
- **Summary:** The shift is shown, but the gauge factor differs from the open copy of its source and the SI arithmetic fails.

### D-04: Why PL reads half the Raman strain

**Claim (verbatim).** "Raman is a more sensitive method for the determination of the strain value due to the localization of phonons under strain and (ii) as PL averages over the inhomogeneous strain due to the processes of funneling and diffusion while Raman is not affected by these physical processes" (p. 6)

**Internal evidence.** PL gives 0.81 %, Raman 1.81 %. No calculation tests either proposed reason. Both use the same spot and step; both average over it. The gauge factors alone could produce a factor of two.

**Literature.** Ref. 9 [C-001] discusses funnelling and trions, not phonon localization under strain.

**Alternatives.** Gauge-factor or zero-reference error; different excitation volumes are excluded since the instrument is the same.

**Standard practice.** Simulate PL with the model and compare.

**Strongest reading.** PL and Raman strain differ by about a factor of two; the reason is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Forward-model the PL peak from the Raman strain profile.
- **Summary:** The explanation is not tested and gauge error is not considered.

### D-05: Raman agrees better with AFM

**Claim (verbatim).** "the strain and SG estimations from the Raman data are closer to the values obtained from AFM data" (p. 6)

**Internal evidence.** Strain: AFM 1.3 %, Raman 1.81 %, PL 0.81 %; the AFM value is about midway (1.6 % from S6b is closer to Raman). SG: AFM about 3 %/µm, Raman 1.9, PL 0.62; Raman is closer. The agreement depends on the gauge factor (D-03).

**Literature.** Not applicable.

**Alternatives.** Not interpretive.

**Standard practice.** Resolution-matched comparison (Fig. S11 does this for PL only).

**Strongest reading.** For SG, and for strain if the S6b value is used, Raman is closer to AFM than PL is.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 4, S6b
- **Would settle it:** Resolution-matched AFM, PL and Raman profiles.
- **Summary:** Holds for SG, not clearly for peak strain.

### D-06: PL gauge factor

**Claim (verbatim).** "computed by employing a gauge factor of 𝐺 = 49 𝑚𝑒𝑉/% shift for uniaxial strain in WSe2" (p. 10)

**Internal evidence.** 49 meV/% is used with Eq. 5.

**Literature.** Aslan et al. [C-005] measure 47 meV/% for uniaxially strained monolayer WSe2. Ref. 38 was not opened.

**Alternatives.** Not interpretive.

**Standard practice.** Adequate, given that strain is taken as uniaxial (B-06).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** An independent measurement gives a closely similar value.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-06
- Registry changes made in this phase: none
