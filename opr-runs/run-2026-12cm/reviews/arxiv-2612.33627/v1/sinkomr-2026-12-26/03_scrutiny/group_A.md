# Scrutiny: group A, Device and materials

### A-01: Device geometry

**Check.** Stated in Secs. 2.1, 2.2 and 2.3 and consistent with the photograph. The model uses a different gel thickness, treated under C-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.1
- **Summary:** Stated dimensions, consistent with Secs. 2.2 and 2.3; the separate problem of h in the model is C-06.

### A-02: Gel modulus before integration

**Claim (verbatim).** "These measurements yielded a Young’s modulus of approximately 5 kPa for the hydrolyzed gel prior to its integration into the device" (p.3, Sec. 2.2)

**Internal evidence.** No force–depth curve, fit, number of gels or spread is given, only 'some sample-to-sample variation'. The deposited FEM headers give gel E = 5.58 kPa [C-001].

**Literature.** The Hertz indentation form of Eq. 1 is the ordinary one for a rigid sphere (F = (4/3) E R^0.5 δ^1.5/(1 − ν²)). McKee et al. give the exponent 1.5 for spheres [C-006].

**Alternatives.** With R = 1 mm and δ ≤ 0.05 mm the contact radius is (Rδ)^0.5 = 0.22 mm, small against R and the 1.3 mm sheet, so substrate effects are not a likely bias. Adhesion and poroelastic flow are not discussed.

**Standard practice.** Show the curves and state n and the spread (P-18, P-24).

**Strongest reading.** The gel modulus is of order 5 kPa.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; C-001
- **Would settle it:** The indentation curves with n and standard deviation.
- **Summary:** No indentation data, sample count or spread is shown, and the FEM runs use 5.58 kPa.

### A-03: Membrane modulus

**Claim (verbatim).** "This protocol yields a PDMS membrane with Young modulus of 1.3 ± 0.1 MPa 44 and thickness 1.5 mm." (p.3, Sec. 2.3)

**Internal evidence.** No measurement of the pigmented membrane is reported. The value enters Eqs. 4 and 9.

**Literature.** Schneider et al. could not be opened (publisher redirect only; no open copy listed by OpenAlex) [C-008], so neither the value nor its applicability to 1 wt% carbon-black PDMS cured at 60 °C was checked.

**Alternatives.** PDMS stiffness depends on product, ratio and cure; the paper does not say the cited conditions match.

**Standard practice.** Measure the modulus of the membrane actually used (P-19). Model force depends on it only weakly, through ℓ ∝ E^0.25.

**Strongest reading.** A literature value near 1.3 MPa was assumed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 2.3; C-008
- **Would settle it:** A tensile or indentation test of the pigmented membrane.
- **Summary:** The value is taken from a paper that could not be opened, and this pigmented membrane was not measured.

### A-04: Gel mechanism

**Check.** Ducloué et al. describe the same hydrolysis route: swelling splits the bilayers into domains that reflect light 'but play no role in the gel deformation' [C-002]. The same group of authors is involved, so this is not fully independent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The cited earlier work describes the same mechanism for the same gel family.

### A-05: Data availability

**Check.** The record was opened: 61 files, one per curve set, with headers giving scalings and shifts [C-001]. It holds plotted values, not images or raw hue fields, and no code.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The deposit exists, is open and holds the plotted curves with a README.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
