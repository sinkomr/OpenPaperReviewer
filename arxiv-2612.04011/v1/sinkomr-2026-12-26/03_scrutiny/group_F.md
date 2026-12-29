# Group F: Headline interpretation and significance

### F-01: Thickness gradient enables SHG

**Claim (verbatim).** "This symmetry can be broken by introducing a thickness gradient in centrosymmetric thin films, allowing for a nonzero second-order nonlinear response. Here, we demonstrate this experimentally in the terahertz range for a Cd3As2 thin film." (Abstract)

**Checks.** What holds: the film emits at 2f, mica does not (B-01), and part of the signal reverses as the film is rotated (B-08), which points to an in-plane direction fixed to the sample. What is missing: no control with a uniform film or a different gradient, and no spatial scan. Other in-plane asymmetries (strain, composition, growth steps, the two localized features in Fig. 1b) are not excluded. The sample-fixed dipole part (angular harmonics ±1) is 44% of the angular power in the deposit [C-009], with 24% constant. Checklist: P-5, P-6, P-10.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 2
- **Would settle it:** The same measurement on a film of uniform thickness, and a beam-position scan correlated with the local gradient.
- **Summary:** SHG tied to an in-plane asymmetry of the film is shown; that the thickness gradient is that asymmetry is not isolated.

### F-02: Seebeck origin

**Claim (verbatim).** "The observed terahertz second-harmonic signal originates from the thermoelectric Seebeck effect induced by thickness variations." (Abstract)

**Checks.** Sublinear scaling and weak ellipticity dependence agree with what [C-001] uses to identify photothermoelectric emission. But the paper's own transient model predicts that the 2ω drive scales as (1−ε²)/(1+ε²), about 0.26 at ε = 0.77 if ε is the field-axis ratio, where Fig. 2c shows no drop; the paper says this is not captured and suggests inhomogeneity without testing it. With 2-5 ps cooling and a 0.71 ps 2f period, the temperature modulation is also strongly damped, which the adiabatic Eq. 6 ignores. A thermoelectric contribution that depends on the gradient remains the leading candidate, not an established one. Checklist: P-6, P-10, P-15.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-f; p.5
- **Would settle it:** SHG against pump ellipticity up to circular, and a uniform-film control.
- **Summary:** A thermal mechanism is plausible; the model disagrees with the polarization data and no discriminating test is made.

### F-03: Nernst contribution

**Claim (verbatim).** "Measurements performed in an applied magnetic field further reveal that the transverse Nernst effect significantly contributes to the second harmonic response." (Abstract)

**Checks.** In Eqs. 8, with n = N/S, the even part is n/µ + (1−n/µ)/(1+µ²B²) and the odd part is ∝ B/(1+µ²B²). With free offsets, as published, N is absorbed: refits [C-009] give χ² = 10.6 with N free or zero. The anomalous term S^a tanh(B/B0), also a Nernst term, does help: without it χ² is 20 (offsets; 31 degrees of freedom, still acceptable) or 64 against 53 (none). Without offsets or any Nernst term it is 96. But another second field-odd function fits as well (9.4), and two Hall channels without Nernst give 16, so the identification is an assumption of the model. The paper shows no fit without these terms and reports neither N nor S^a. [C-001] makes a Nernst contribution plausible. Checklist: P-17, P-18.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Eqs. 8; C-009
- **Would settle it:** An independent µ, N and S^a for this film, or a fit without free constants that excludes non-Nernst explanations.
- **Summary:** N is undetermined with the fitted constants; an extra field-odd term helps the fit, but its identification as anomalous Nernst is not tested.

### F-04: Model explains observations

**Claim (verbatim).** "The observations can be understood in the framework of a simple model that accounts for the film thickness variations, together with its thermoelectric and thermomagnetic properties." (Abstract)

**Checks.** Sublinearity is accommodated by choosing n; the field dependence is reproduced with added constants (E-04); the ellipticity independence is not reproduced (p.5); the detected field is not computed from d(x,y) (C-01). A qualitative framework stands. Checklist: P-9, P-15, P-17.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.5; C-009
- **Would settle it:** A model that predicts the radiated field, fitted without free offsets.
- **Summary:** The model gives the trends; it misses the polarization dependence and needs constants it does not contain.

### F-05: Polarization set by the gradient

**Claim (verbatim).** "our phenomenological model implies that the generation process is nonperturbative and that the SHG polarization is determined by the direction of the film’s thickness gradient" (Conclusion, p.6)

**Checks.** In part it holds: a plane fit to the deposited thickness map [C-009] puts the gradient within about 10° of the x axis (Fig. 1b), and zero-field SHG is mainly x (Fig. 3a). The paper does not state the film's orientation in the field run or compare angles quantitatively. The field fit puts the gradient about 35° from x. In the rotation data only 44% of angular power turns as a sample-fixed vector. 'Nonperturbative' is read from the exponent (C-05). Checklist: P-9, P-16.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 3a; C-009
- **Would settle it:** Polarization angle measured at several beam positions against the local gradient vector.
- **Summary:** Zero-field polarization roughly follows the mapped gradient, but determination by the gradient is not tested.

### F-06: Symmetry-probe outlook

**Claim (verbatim).** "The findings are pivotal for the further development of thermoelectric and thermomagnetic THz harmonic generation as well as for the potential to use THz-SHG as a symmetry probe." (Introduction, p.2)

**Checks.** The statement is forward-looking; nothing in the paper tests use as a symmetry probe. Checklist: P-9.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2
- **Would settle it:** A demonstration resolving a known symmetry change.
- **Summary:** An outlook with no test offered.

## Group F summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
