# Scrutiny, group D: Magnetic field and gap size

### D-01: Low-field suppression is superconducting

**Check.** Fig. 7a,b show a low-field feature on a 0.1-0.2 T scale, absent in the Au device of Fig. 7c, which fits a contact-related superconductor. The Fig. 7a caption says the gap closes at 100 mT while the map reads about 0.2 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a-c
- **Summary:** The feature has a sub-tesla scale in Ti/Pd devices and is absent in the Au device.

### D-02: Gap grows with field

**Check.** Fig. 7c threshold grows from about 0.09 to 0.14 V and Fig. 7b from about 4 to 8 mV between 0 and 8 T (one sweep each, no repeat shown).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7b, 7c, 8
- **Summary:** Visible directly in two maps and in Fig. 8.

### D-03: Field opening agrees with earlier work

**Claim (verbatim).** "The opening of a band gap with increased magnetic field is in line with earlier measurements and theory on similar Bi-based compounds [39]" (§VI, p.5)

**Internal evidence.** Asserted by citation.

**Literature.** Fatemi et al. report dual-gated Bi1.5Sb0.5Te1.7Se1.3 flakes where increased field penetration at high B is "strongly suggestive" of a surface gap from broken time-reversal symmetry [C-006].

**Alternatives.** A growing threshold voltage also follows from magnetic-field-enhanced localization or wavefunction shrinkage in hopping insulators.

**Standard practice.** Naming the quantity compared (P-12).

**Strongest reading.** A field-induced surface gap has been suggested before in a related compound; that is not a measurement of the threshold growth seen here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Activation or compressibility measurement of the gap versus B on these films.
- **Summary:** [39] infers a field-induced surface gap in a different compound from capacitive coupling, with a different field dependence.

### D-04: Data suggest nonlinear B dependence

**Claim (verbatim).** "the measured gap is predicted to scale linearly with B by a factor of gµB , whereas the data in Fig. 7(b) and (c) suggest a nonlinear dependence" (§VI, p.5)

**Internal evidence.** No extracted values, fit or uncertainty are shown. The paper says the threshold does not correspond to the gap. §VI says "scale linearly", the end of §II says "vary linearly", and note [24] says "close linearly".

**Literature.** None needed.

**Alternatives.** Perpendicular field also changes localization length and hopping, which alters thresholds without any Zeeman term.

**Standard practice.** Extract the threshold with a stated criterion and fit it (P-6, P-14).

**Strongest reading.** The threshold voltage changes with field, by eye not in proportion to B.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b, 7c; §VI; Fig. S4
- **Would settle it:** Activation energy versus B, or extracted thresholds with a fit.
- **Summary:** The plotted threshold voltage is not an energy, so its field dependence cannot test a gµB B law.

### D-05: Gap energy from closing temperature

**Claim (verbatim).** "By performing temperature-dependent measurements we find that the gap closes at T ≈ 3 K [42], which would imply Egap ≈ 0.26 meV" (§VI, p.5; Fig. S4b)

**Internal evidence.** In Fig. S4b the normalized threshold is still about 0.15 at 3 K; it reaches about 0.02 near 5 K for one device and stays near 0.15 at 6 K for the other. k_B × 3 K = 0.26 meV, against about 85 meV predicted at 6 nm (Fig. 1): a ratio of about 330. The conversion takes k_B T as the gap with no prefactor.

**Literature.** In a disordered narrow-gap 2D insulator the activation energy tracks the band gap only in the highest-temperature regime [C-004].

**Reach.** §VI states that the IV gap is not expected to equal the hybridization gap and makes the estimate conditional. It feeds only the Zeeman comparison in that paragraph, whose closing call for further research stands without it; neither the abstract nor §VII uses 0.26 meV. The sentence that a Zeeman gap "does not directly add" does depend on it and should be withdrawn.

**Alternatives.** 3 K can equally be a charging, hopping or puddle-barrier energy scale.

**Standard practice.** Arrhenius analysis of zero-bias conductance versus T, with the regime identified (P-6, P-14).

**Strongest reading.** The threshold behaviour weakens strongly between 1 and 3 K; the energy scale of the barriers is of order kelvin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4b; Fig. 1; SM §3; C-004
- **Would settle it:** Zero-bias conductance versus T over 0.1-20 K with an activation and variable-range-hopping analysis.
- **Summary:** A disappearance temperature of a threshold voltage does not measure a band gap, and the value is about 300 times below the predicted gap.

### D-06: Conflicting predictions

**Check.** No conducting plateau appears in Figs. 7-8. [40] reviews magnetic topological insulators where an exchange field competes with the hybridization gap [C-009]; using it for an orbital and Zeeman field on non-magnetic films is an extrapolation the paper does not state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, 8; C-009
- **Summary:** No quantized state is seen up to 8 T; the cited model is for magnetically doped films.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
