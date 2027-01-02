# Group F: Specific heat of V2O3

### F-01: Coupling step shows electronic thermal conductivity

**Claim (verbatim).** "It showed a clear discontinuity exactly at the transition. This points to a significant electronic contribution to the thermal conductivity there, and to a marked first-order character." (§3.4, p. 12)

**Internal evidence.** Only two bounds (above 95%, above 85%) are given. Coupling depends on grease contact and internal sample conductance; a pressed pellet cracking or debonding at the structural transition would change it.

**Literature.** —

**Alternatives.** Volume change at the monoclinic–rhombohedral transition altering contact; lattice conductivity change.

**Standard practice.** P-8.

**Strongest reading.** Coupling changes at the transition, consistent with a first-order structural change.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.4
- **Would settle it:** A κ(T) measurement.
- **Summary:** The sample–platform coupling is not a measurement of the sample's thermal conductivity.

### F-02: cp anomaly is only about 5%

**Claim (verbatim).** "The cp anomaly at the transition is modest, about 5% of the total." (§3.4, p. 12)

**Internal evidence.** Fig. 14b has points about 5 K apart and a ramp from 385 to 463 mJ/g K between 140 and 150 K, with no peak. Against a line continued from below 140 K, the excess there is about 5–9%, so the 5% is within a reading of the plotted points; what the points do not contain is the latent heat.

**Literature.** V2O3 has a latent heat of about 1650 J/mol on heating (literature 1490–2100 J/mol) [C-002], i.e. 1650/149.9 = 11 J/g. Sensible heat over 10 K at 0.42 J/g K is 4.2 J/g, so the latent heat is about 2.6 times larger and, spread over 10 K, would add 1.1 J/g K, several times the plotted baseline. The same source states that specific heat is not defined at the abrupt transition and treats latent heat separately [C-002].

**Alternatives.** A semi-adiabatic PPMS fit across a first-order transition misses or smears latent heat; pellet of 95% purity broadens it.

**Standard practice.** Analyse the raw relaxation trace through the transition, or use DSC (P-16).

**Strongest reading.** Lattice-plus-electronic cp on either side of the transition; the enthalpy of the transition is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: Fig. 14
- **Would settle it:** DSC or single-pulse slope analysis giving the latent heat, to add to the model's cp(T).
- **Summary:** A first-order transition carries a latent heat that relaxation calorimetry read this way does not capture.

### F-03: cp follows T^3 below the transition

**Claim (verbatim).** "Below TMIT , cp follows an approximately T 3 phonon law, with a lower effective exponent below ≈10 K." (§3.4, p. 12)

**Internal evidence.** Read values: 9.7 K 1.7, 19.7 K 8, 40 K 41, 93 K 220 mJ/g K. Local exponents ln(8/1.7)/ln(2.03) = 2.2; ln(41/8)/ln(2.03) = 2.3; ln(220/41)/ln(2.33) = 2.0; near 100–140 K about 1.5. T^3 from 19.7 K would give 8×(93/19.7)^3 ≈ 840 mJ/g K at 93 K, four times the data.

**Literature.** The Debye T^3 law applies well below the Debye temperature.

**Alternatives.** Reading error: ±10% in cp changes an exponent by about ±0.3, not by 0.8.

**Standard practice.** P-4.

**Strongest reading.** cp rises smoothly with exponent near 2.2 over 10–40 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 14a
- **Would settle it:** Plot cp/T against T^2.
- **Summary:** The plotted data rise as about T^2.0–2.3 between 10 and 90 K.

### F-04: Measured cp corrects model input by about 100

**Claim (verbatim).** "the measured specific heat of V2 O3 corrects earlier model inputs by close to two orders of magnitude." (Abstract; §3.4; §4.1; §5)

**Internal evidence.** The measured 0.75 J/g K at 300 K is 112 J/mol K, close to the Dulong–Petit value 5×3R = 125 J/mol K, so the measurement is of sensible size. The literature input is nowhere plotted or tabulated, and no temperature is given for the factor. An error of about 100 in a solid's cp at tens of kelvin or above is large; the model input was also shifted to TMIT = 25 K and mixed with epoxy.

**Literature.** The input source [37] is titled 'Electronic Specific Heat of Vanadium Compounds at Low Temperatures' [C-011]; its text was not reached.

**Alternatives.** (Hypotheses) The electronic part alone was taken as total cp; or a molar value was used as a per-gram value (factor 149.9 for V2O3). Either would make this an input error rather than a correction to the literature.

**Standard practice.** Overlay the two curves (P-4, P-5).

**Strongest reading.** The measured cp should replace the input; the size of the discrepancy is unshown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 14; paper: §4.1; C-011
- **Would settle it:** Plot the input cp(T) used in COMSOL against Fig. 14.
- **Summary:** The measured cp is shown; the input it is compared with, and the factor, are not.

### F-05: No further anomaly down to 4 K

**Check.** Smooth apart from a doubled point near 6.7 K; coarse spacing would miss a weak feature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 14a
- **Summary:** The log–log curve is smooth at the plotted point spacing.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
