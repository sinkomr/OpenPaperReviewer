# Group B: Longitudinal transport and Seebeck effect

### B-01: Metallic resistivity

**Check.** Fig. 1c shows ≈110 µΩcm at 300 K falling nearly linearly to about 10 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from the figure.

### B-02: Holes dominate longitudinal conduction

**Check.** From Fig. 2e,f, (ne µe)/(nh µh) lies between 0.008 and 0.042 at the ten temperatures. The fitted parameters do not reproduce the absolute ρxx (see C-02), but a high-mobility electron population of the size needed to give the low-field Hall step carries only a few per cent of the current (checklist P-9, P-12).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ratio of conductivities is small whichever way the fit is normalised.

### B-03: Values of nµ

**Claim (verbatim).** "the Hall derived parameters give nhµh ∼ 10^22 and neµe ∼ 10^20 cm−1V−1s−1" (p. 2)

**Internal evidence.** From Fig. 2e,f, nh µh = 3.4e22 to 9.5e22 and ne µe = 6e20 to 3.5e21 cm^-1 V^-1 s^-1. The quoted "∼1e22" and "∼1e20" are low by factors of about 3-10 and 6-35. e(nh µh + ne µe) gives ρ = 73 µΩcm at 11.1 K and 181 µΩcm at 302.6 K, against ≈40 and ≈112 µΩcm measured (Fig. 1c).

**Literature.** No outside source needed.

**Alternatives.** Not applicable.

**Standard practice.** Fitted parameters are normally checked against ρxx (P-12).

**Strongest reading.** The hole product exceeds the electron product by one to two orders of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c, Fig. 2e,f
- **Would settle it:** A simultaneous fit of σxx(B) and σxy(B), with values quoted.
- **Summary:** Ratio right in order of magnitude; absolute values understated.

### B-04: Shape of the Seebeck coefficient

**Check.** Fig. 1e shows the minimum near 10 K, the sign change near 30 K and positive values above. No uncertainty or setup is given (see methods).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Read directly from the figure.

### B-05: Which pocket sets the Seebeck coefficient

**Claim (verbatim).** "the Seebeck coefficient is dominated by the electron pocket at low temperature and by both pockets at high temperature" (Abstract; p. 2; summary)

**Internal evidence.** No decomposition of Sxx is shown. A negative Sxx at low T needs a negative contribution. The Nernst fit amplitude, which in the model is α_e/σh, is -0.45 and -0.70 µV/K at 6 and 11.1 K, close to Sxx there: this is some support at the lowest temperatures. It does not carry further: -Se = 5.5 and 9.7 µV/K at 51.9 and 102.6 K while Sxx is about +0.5 and +1.4, so holes would have to supply +6 and +11 µV/K. A degenerate estimate (π²kB/3e)T/EF with EF = 0.6 eV gives 2.1 and 4.2 µV/K, so holes would need nearly three times that. With EF,e = 25 meV and σe/σh = 0.0085 the electron term at 11.1 K is only about -0.09 µV/K.

**Literature.** No source was cited or opened for this claim.

**Alternatives.** Phonon drag, magnon drag and magnetic scattering from Eu moments can each produce a low-temperature extremum near TN; none is considered.

**Standard practice.** A two-band decomposition with independently known pocket energies (P-4). The thermoelectric setup is not described (P-13).

**Strongest reading.** A sign change of Sxx is consistent with competing negative and positive contributions, and at 6-11 K the Nernst-fit amplitude matches Sxx.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, Fig. 3d, Note 2
- **Would settle it:** Sxx(B): saturating away the high-mobility pocket below 1 T should change Sxx by the electron term.
- **Summary:** The assignment is plausible at the lowest T but is asserted, not shown, and is strained above 30 K.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
