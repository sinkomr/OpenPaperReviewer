# Scrutiny: group C, Mechanics and model validation

### C-01: Force from strain field

**Claim (verbatim).** "the normal force can be directly related to the strain field in the gel, independently of the mechanical properties of the membrane." (p.5, Sec. 3.2)

**Internal evidence.** Integrating Eq. 6 does give Fn = k∫w dA. In the deposited Fig. 4a data the ratio Fn/(19.93 kPa × ∫ε dA) falls from 2.46 at 232 mN to 0.98 at 1361 mN [C-001]. A free line fits with slope 16.9 kPa and intercept 147 mN.

**Alternatives.** An offset in force (zeroing, pre-load), undetected small strains below the colour threshold, gel nonlinearity, or load carried around the frame would each do this. None is tested.

**Standard practice.** Show the force zero and the rest-state strain map (P-7).

**Strongest reading.** Above about 0.7 N, force and integrated strain are proportional to within roughly 20 %, after an offset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 8, Fig. 4a; C-001
- **Would settle it:** Fn against ∫ε dA from zero load, over several loadings and punch sizes.
- **Summary:** The force balance holds for a local linear foundation, but measured force and strain are not proportional at low load.

### C-02: Effective modulus

**Claim (verbatim).** "we plot Fn as a function of ∫︁ A ε dA and obtain a straight line (Fig. 4a), whose slope gives Eeff = 19.9 kPa." (p.5, Sec. 3.2)

**Internal evidence.** The figure shows the points above the fitted line at low load. The deposit states the fit is through the origin (19.93 kPa); the free fit to the same 24 points gives 16.9 kPa and 147 mN [C-001]. No uncertainty is given. This number sets every 'gel pressure' and the model curves, and forms the mechanical calibration of the abstract.

**Literature.** The excess over E ≈ 5 kPa is attributed to confinement; with ν = 0.45 and E = 5.58 kPa the constrained modulus E(1−ν)/((1+ν)(1−2ν)) is 21 kPa, so the size is plausible.

**Alternatives.** Offset, threshold loss of weak strain, or nonlinearity (see C-01).

**Standard practice.** Free-intercept fit, repeated loadings, uncertainty (P-14, P-18).

**Strongest reading.** The in-device modulus is of order 17–20 kPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a; C-001
- **Would settle it:** Repeated loading from a verified zero, with the intercept reported.
- **Summary:** The data are offset from the forced-origin line; a free fit gives 16.9 kPa with a 147 mN intercept.

### C-03: Scaling of ℓ

**Claim (verbatim).** "ℓ follows the predicted scaling, Eq. (4), with any adjustable parameter (Fig. 4b)." (p.5–6, Sec. 3.2)

**Internal evidence.** Points lie near slope 1 over 0.5–6 mm; at the top (predicted 10 mm) the fitted ℓ is about 6.5 mm (reading ± 0.3 mm). The prediction uses a constrained modulus of the FEM gel (21 kPa, inferred from the deposited values [C-001]), while the axis is labelled E. The text's 'with any' should read 'without any'.

**Alternatives.** The roll-off may come from the finite punch radius (7.5 mm) once ℓ is comparable to it.

**Strongest reading.** Eq. 4 describes the FEM decay length within about 10–20 % for ℓ below about a/2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-001
- **Would settle it:** State the modulus used and the range of validity.
- **Summary:** The FEM data follow Eq. 4 up to a few millimetres but fall well below it at the largest values.

### C-04: Scaling of ξ

**Claim (verbatim).** "Similarly, ξ follows the predicted scaling ξ = ηth /[12 (1 − νPDMS )]1/4 , with a prefactor of the order of the unit η = 0.69" (p.6, Sec. 3.2)

**Internal evidence.** At th = 3 mm the deposited FEM ξ runs from 1.10 to 2.11 mm across membrane moduli, at 1.5 mm from 0.51 to 0.71 mm [C-001]. So ξ is not independent of the moduli, as Sec. 3.1 states. η is fitted.

**Alternatives.** Three-dimensional effects, which the paper names.

**Strongest reading.** ξ ≈ 0.7 th/[12(1−ν²)]^0.25 for moderate stiffness ratios, including this device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-001
- **Would settle it:** Give the residuals against E_PDMS.
- **Summary:** The trend holds on average, but ξ also varies with membrane modulus by up to about a factor of two.

### C-05: Profile agreement

**Claim (verbatim).** "The analytical profile, obtained without any further adjustable parameters, agrees very well with both the numerical and experimental results when using the effective modulus Eeff = 19.9kPa (Fig. 5a)." (p.6, Sec. 3.2)

**Internal evidence.** The deposit headers say experiment, model and simulation were normalised between their maximum and minimum and scaled to the same maximum, 297.3 µm [C-001]. The caption does not say this. With amplitude pinned, the experiment and model differ by 12 µm rms (28 µm max), and their half-height radii are r/a = 1.29 and 1.32.

**Alternatives.** Without rescaling, agreement in depth would depend on the colour calibration and h; the figure cannot show whether w reaches α δ.

**Standard practice.** Plot the unscaled w(r) with its calibration uncertainty (P-12, P-14).

**Strongest reading.** The normalised radial shape of the measured deflection matches the model and FEM.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a; C-001
- **Would settle it:** The same figure without rescaling.
- **Summary:** The shapes agree, but all three profiles were scaled to one amplitude, so the depth was not tested.

### C-06: Simulation parameters

**Claim (verbatim).** "The simulations are performed with the parameters of our device EPDMS = 1.3 MPa, th = 1.5 mm, E = 5 kPa and hgel = 1.3 mm" (p.6, Sec. 3.2; Fig. 6 caption)

**Internal evidence.** Headers for Figs. 4b, 4c and 6 state FEM gel E = 5.58 kPa, ν = 0.45, h = 1.2 mm; the Fig. 6 model curves use h = 1.2 mm [C-001]. The Fig. 5b simulation header does not list its inputs, but the plotted model line has slope 5.17 N/mm, which Eq. 9 gives with h = 1.2 mm (5.15) and not 1.3 mm (4.75–4.82). The Fig. 6a star is ℓeff = 1.722 mm, the h = 1.2 mm value.

**Alternatives.** The Fig. 5 simulation alone might have used 1.3 mm; the Fig. 6 caption still states E = 5 kPa and 1.3 mm for diamonds computed with 5.58 kPa and 1.2 mm.

**Standard practice.** One stated parameter set, matched to the device (P-3).

**Strongest reading.** FEM was run with E = 5.58 kPa and h = 1.2 mm, both within the paper's stated spread (Sec. 2.2: E 'approximately' 5 kPa with sample variation; h = 1.3 ± 0.1 mm). Model and FEM use matched values, so their agreement holds; the stated inputs and 4.8 N/mm need correcting.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 6 caption
- **Would settle it:** The FEM input files; rerun or restate with one h.
- **Summary:** Deposit headers give FEM gel E = 5.58 kPa and h = 1.2 mm, not the stated 5 kPa and 1.3 mm; both lie within the stated spread.

### C-07: Force validation

**Claim (verbatim).** "the indentation stiffness predicted by Eq. (9), Fn /δ ≃ 4.8 N/mm, agrees with the simulations and the force reconstructed from the experimentally measured strain field (Fig. 5b), confirming the validity of the model." (p.6, Sec. 3.2)

**Internal evidence.** Plotted model slope 5.17 N/mm, FEM 5.17–5.39 N/mm; Eq. 9 gives 4.8 only with h = 1.3 mm. The optical points are 19.93 kPa × ∫ε dA, the same 24 integrals against which 19.93 kPa was fitted to the rheometer in Fig. 4a (deposit ratio F_opt/∫ε dA = 19.925 for all points) [C-001]. The measured rheometer force is not plotted in Fig. 5b. Optical F/δ runs from 2.9 to 4.8 N/mm.

**Alternatives.** Agreement at large δ can follow from fitting Eeff to these data. The paper does not say how δ of the optical points was obtained.

**Standard practice.** Compare the model with the rheometer force, using a modulus measured independently of that data set (P-9, P-21).

**Strongest reading.** Model and FEM agree with each other within a few per cent. The optical points do test the measured strain integral against the model, since Eeff cancels between them, and at the largest depth they agree within about 7 %; the measured force is not compared.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b, Fig. 4a; C-001
- **Would settle it:** Rheometer force against imposed δ on Fig. 5b, with Eeff taken from a separate punch size or run.
- **Summary:** The plotted model is 5.17 N/mm, not 4.8, and the 'optical' force uses a modulus fitted to the measured force.

### C-08: Effective length

**Claim (verbatim).** "For our device, the measured effective length is ℓeff = 1.77 mm (orange symbol in Fig. 6a)." (p.6, Sec. 4.1)

**Internal evidence.** Section 3.2 obtains ℓeff from the model with η fitted to FEM. No experimental fit of ℓ or ξ is described. The deposited symbol is 1.722 mm, labelled 'model value' [C-001]; 1.77 mm follows with h = 1.3 mm.

**Alternatives.** The measured radial profile of Fig. 5a follows the model shape (half-height r/a 1.28 against 1.31), and rescaling its amplitude does not change radial lengths, so it supports the computed length.

**Standard practice.** Fit the measured w(r) and quote ℓeff with its uncertainty (P-18, P-22).

**Strongest reading.** The model length of 1.7–1.8 mm is consistent with the shape of the measured profile; 'measured' should read 'modelled'.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2; C-001
- **Would settle it:** A fit of ℓ and ξ to measured profiles.
- **Summary:** ℓeff is computed from Eq. 4 and an FEM-fitted η, not measured (plotted symbol 1.72 mm); the measured profile shape is consistent with it.

### C-09: Force law

**Claim (verbatim).** "The resulting normal force is equivalent to that obtained by compressing the gel uniformly over a circular area of effective radius aeff = a + √ 2 ℓeff ." (p.5, Sec. 3.1)

**Internal evidence.** Eq. 7 assumes a ≫ ℓ and uses a straight edge; here a/ℓ ≈ 3. The deposited FEM/model ratio for PM is 0.99–1.03 at 1.3 MPa but reaches 1.53 at 60 MPa, 3 mm [C-001].

**Alternatives.** Exact axisymmetric solutions differ by curvature terms of order ℓ/a.

**Strongest reading.** Eq. 9 holds within a few per cent near this device and within about 10 % for soft membranes with th < ℓ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 7–9, Fig. 6b; C-001
- **Would settle it:** State the validity range from the FEM comparison.
- **Summary:** An edge (one-dimensional) approximation that FEM supports near this device's parameters but not for stiff, thick membranes.

## Group C summary

- Verdicts: 0 Supported, 7 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-07, C-08
- Registry changes made in this phase: none
