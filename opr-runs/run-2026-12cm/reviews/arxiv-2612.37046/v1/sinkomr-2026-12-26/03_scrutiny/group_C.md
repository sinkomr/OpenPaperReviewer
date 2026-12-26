# Group C: model, mechanism and significance

Calculation used below (reviewer's re-implementation of Eqs. 5–6 with the paper's parameters). Equilibrium angle for Ψ = 0: tan 2φ = sin 2φ0 / (cos 2φ0 − b), b = 2B/(K·B0) = B/(0.1515 T). Curvature U''/K = cos 2(φ−φ0) − b cos 2φ. It reproduces Fig. 4A's equilibrium angles (27, 66, 75, 79° at 0, 0.2, 0.3, 0.4 T) and Fig. 4B's Δφ (4.65, 5.03, 4.08, 1.06, −0.05, −0.34°). K is not given in the paper; K = (2π×7.4 GHz)² was chosen here to match zero field, and equation (6) was integrated with RK4.

### C-01: the model explains the findings

**Claim (verbatim).** "The findings are explained using the interplay of MA and Zeeman interaction." (Abstract)

**Internal evidence.** The toy model gives a frequency ratio (0.4 T : 0) of about 1.6 (data 1.6), and a sign change of the early shift between 0.2 and 0.3 T, because dφeq/dφ0 = K cos 2(φ−φ0)/U'' turns negative once φ−φ0 > 45°. These two trends are reproduced. It does not reproduce the sizes: see C-03. Its ingredients are not those established for the material (A-07, C-06), its field is 27° from the easy axis (A-08), and five parameters were chosen to match (p. 9).

**Literature.** Ref. 24's free energy has four-fold anisotropy and a field term in B² [C-001]. Ref. 14 found the anisotropy constant itself changes with fluence [C-005], here held fixed.

**Alternatives.** Domain redistribution (A-02) and a four-fold, B²-Zeeman model are not tested.

**Standard practice.** P-11.

**Strongest reading.** A tuned two-parameter-potential toy model reproduces the direction of the frequency and sign trends; this makes a competition of anisotropy and field a plausible mechanism, without demonstrating it quantitatively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 2–6, Fig. 4, p. 9; C-001; C-005
- **Would settle it:** Fit static φ(B) and ω(B) together with the established four-fold anisotropy and B² Zeeman term, at the measured field angle.
- **Summary:** A tuned toy model gives the trends but not the magnitudes, and its energy terms are not those established for the compound.

### C-02: K·B0 sets field and frequency scales

**Check.** In Eqs. 5–6 the product K·B0 fixes only the field scale; the frequency scales with √K, which is not reported. Frequency consistency therefore cannot follow from this setting, and the model cannot be rerun from the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9, Eqs. 5–6
- **Would settle it:** Report K (and units of the Fig. 4B curvature).
- **Summary:** K, which sets the model frequency, is not reported.

### C-03: good agreement

**Claim (verbatim).** "The good agreement of the modeled 𝜑(𝑡) dynamics with our observations demonstrates our ability to tailor the ultrafast spin dynamics using the magnetic free energy" (p. 11)

**Internal evidence.** Model against Fig. 3A: equilibrium angle at 0.1 T 47.5° against 62.5°; at 0.4 T 79° against 72°. Oscillation about the moving minimum starts near 2.6° at 0 T and 0.16° at 0.4 T (reviewer's integration), against Ω0 = 6.0 and 1.3: about 2 and 8 times smaller. Signs, frequency trend and the order of the drift agree.

**Alternatives.** The paper calls the model minimal (p. 9), but still states good agreement. Agreement in trend after tuning is weak discrimination.

**Standard practice.** Overlay model and data and state residuals; none is shown.

**Strongest reading.** Qualitative agreement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3A, Fig. 4A, p. 9 parameters
- **Would settle it:** Model and data on common axes with fitted parameters.
- **Summary:** Agreement is qualitative: amplitudes differ about 2- to 8-fold and the 0.1 T angle by 15 degrees.

### C-04: model curvature grows with field

**Check.** Recomputed U''/K at φ0 = 37°: 1.00, 0.96, 1.04, 1.42, 1.96, 2.55 for 0–0.4 T, matching the shape of Fig. 4B (flat, then rising). "Progressively" includes a nearly flat low-field part, as in the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced by independent calculation.

### C-05: origin of the reversal in the model

**Check.** Analytically, dφeq/dφ0 changes sign when φeq−φ0 exceeds 45°, which in this model occurs between 0.2 and 0.3 T. This explains the model result; whether it explains the data depends on C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct statement about the model, confirmed analytically.

### C-06: Zeeman term linear in B

**Claim (verbatim).** "Equation (2c) represents the effective Zeeman energy (𝑈A ), which depends on the angle between the spins and the magnetic field" (p. 5)

**Internal evidence.** U_Z = (B/2B0) cos 2(φ+Ψ) is linear in B. No derivation is given; B0 is said to contain the order parameter and exchange. The symbol "(𝑈A )" should be U_Z.

**Literature.** For a collinear antiferromagnet the orientation-dependent field energy comes from (χ⊥−χ∥) and goes as B²: ref. 24's Eq. 5 has −B²(χ⊥−χ∥)u/4 [C-001].

**Alternatives.** With B² instead of B and the same anisotropy, anchored to the 0.05 T angle, the reviewer finds 61.8° at 0.1 T (data 62.5°) but 84° at 0.2 T (data 70°); neither form fits the whole series, which points to the other ingredients (four-fold term, domains) as well.

**Standard practice.** P-11.

**Strongest reading.** An empirical orientation term with the right angular periodicity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 2c; C-001
- **Would settle it:** Derive the linear form, or replace it by the B² form and refit.
- **Summary:** A Zeeman term linear in B is not derived and differs from the quadratic form in the cited work.

### C-07: thorough characterization of the landscape

**Check.** The landscape is assumed, not measured: K is not reported, and only angle against time at six fields is used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 9–11
- **Would settle it:** Report fitted potential parameters with uncertainties.
- **Summary:** The free-energy landscape is modelled with chosen parameters, not characterized.

### C-08: a novel control route

**Check.** The data show that a static field changes the sign, size and frequency of the light-driven response (B-10, B-11). Field-assisted ultrafast control across a spin-flop was reported for a ferrimagnet [C-006, abstract]; a limited search found no earlier report for this antiferromagnet.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Field tuning of the light-driven response is shown; no earlier report for this system was found in a limited search.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
