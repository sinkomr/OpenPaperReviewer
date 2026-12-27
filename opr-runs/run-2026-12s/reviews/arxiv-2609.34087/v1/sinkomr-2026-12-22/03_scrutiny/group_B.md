# Phase 3: Group B: 4D-STEM signal and reference subtraction

### B-01: CoM shift is along the junction normal

**Check.** Fig. 3b: |CoMy| ≲ 3 µrad against a CoMx excursion of about 30 µrad at -2 V, at all biases near the interface.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** CoMy stays within a few µrad while CoMx reaches about 30 µrad.

### B-02: Reference subtraction leaves only the field

**Claim (verbatim).** "a single bias-dependent peak is observed at the Schottky interface while the non-interfacial regions in CoMx are reduced almost to zero, indicating that contributions unrelated to the internal field have been removed." (Sec. 2.4a, p.10; Fig. 5a)

**Internal evidence.** The subtraction removes the large static step (Fig. 5a). But Fig. 6a and the -1.6 and -2.0 V panels of Fig. 6d show a residual of roughly -30 to -60 kV/cm in the LSMO from -15 nm to -60 nm, growing with reverse bias, where the fitted model is zero. Subtraction can remove only bias-independent terms.

**Literature.** A metal with about 5×10²¹ cm⁻³ carriers screens over about 0.3 nm, as estimated for La0.7Sr0.3MnO3 [C-003], so a field at 30 nm is not a junction field in the film.

**Alternatives.** Stray fields above and below the lamella, charging of FIB-damaged surfaces or of the insulating cap, bias-dependent tilt or bending, and diffraction contrast would all vary with bias. None is tested.

**Standard practice.** A far-field region should read zero at every bias (P-6).

**Strongest reading.** Subtraction removes mean-inner-potential and other static terms; it does not show that all non-junction contributions are gone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a; Fig. 6d; C-003
- **Would settle it:** CoM versus bias in regions far into LSMO and NSTO, and in vacuum beside the lamella at each bias.
- **Summary:** Static terms cancel, but a bias-dependent field of about 30-60 kV/cm remains deep in the LSMO.

### B-03: EBIC gives a near-zero-field reference

**Claim (verbatim).** "STEM-EBIC measurements can be used to determine near-zero-field conditions and overcome this problem" (Sec. 2.2, p.7; Sec. 2.4a; Abstract)

**Internal evidence.** EBIC has fallen to about 10% or less of its zero-bias peak at +1 V and is essentially zero above (Fig. 4d-e). CoMx profiles at +1.2, +1.6 and +2.0 V nearly coincide (Figs. 3b, 5a). The paper states the step as an assumption (Sec. 2.4a).

**Literature.** No cited work calibrates vanishing forward-bias EBIC against field.

**Alternatives.** Current division between the junction differential resistance r_j and the series path could weaken EBIC at constant field. Calculation from Fig. 2c: dV/dI ≈ 2.9 MΩ at +1 V = r_j + Rs, and Rs ≤ about 1.4 MΩ (A-05), so at least about half of the signal still reaches the amplifier. This cannot by itself explain the drop. With Rs ≤ 1.4 MΩ the junction also carries at least about 0.9 V at +1.2 V, above Vbi ≈ 0.65 V.

**Standard practice.** A bound on the residual field at the reference biases would be useful (P-25).

**Strongest reading.** EBIC, together with CoMx saturation, places the reference near flat band; the residual field is not quantified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4a; Fig. 4e; Fig. 2c; Figs. 3b, 5a
- **Summary:** EBIC nearly vanishes where CoMx saturates; current shunting can explain at most about a factor of two.

### B-04: Stage precession used against diffraction contrast

**Check.** Sec. 4.5 describes four-point precession of ±1°, vacuum references and registration. Precession is among the measures ref. 27 reports as improving such measurements [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 4.5; C-012
- **Summary:** Four-point precession and vacuum references are described and are standard.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
