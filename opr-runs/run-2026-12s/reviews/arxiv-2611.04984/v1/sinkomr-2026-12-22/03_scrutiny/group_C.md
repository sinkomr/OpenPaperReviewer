# Group C: Transport

### C-01: Metallic resistivity

**Check.** Fig. 3a: rho rises from about 2.25 to 6.5 mOhm cm between 2 and 300 K apart from the low-T structure. The absolute value is large for a metal and the ratio is about 2.9, which in an arc-melted polycrystal may reflect grain boundaries and cracks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Directly shown.

### C-02: Kondo-like features

**Claim (verbatim).** See registry: "Low-temperature electrical resistivity data reveal Kondo-like features"

**Internal evidence.** Fig. 3a inset shows a zero-field minimum near 17 K, a maximum of about 2.31 mOhm cm near 5.5 K and a fall to 2.25 at 2 K. The excursion is about 4 % of rho.

**Literature.** Not needed: the claim is a description of shape.

**Alternatives.** Weak localization or electron-electron interaction in a disordered polycrystal, grain-boundary effects, the impurity phase, or Kondo scattering would all give low-T structure. The paper names none as established.

**Standard practice.** A -ln T fit, field and sample dependence (P-4) would be needed to claim a Kondo effect; the paper does not claim one.

**Strongest reading.** A non-monotonic rho(T) that resembles what is seen in Kondo systems; no mechanism is identified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset
- **Summary:** The minimum and maximum are shown; the label names a shape, not a mechanism.

### C-03: Field suppresses the features

**Check.** The 7 T curve in the inset is nearly flat below about 7 K and has no maximum-minimum pair at the same temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a inset
- **Summary:** Directly shown.

### C-04: Shift of the minimum and magnetic origin

**Claim (verbatim).** See registry: "the resistivity minimum located near T ∼ 17 K in zero field broadens and shifts to T ∼ 44 K under µ0H = 7 T suggesting a magnetic origin"

**Internal evidence.** The 44 K minimum is visible. But rho(7 T,T) = rho(0,T)[1+MR(T)]. At 2 K rho rises from 2.25 to 3.63 (MR about 61 %); near 50 K MR is about a third (27.5 % at 6 T in Fig. 3b). A positive MR that falls on warming, multiplied by a zero-field resistivity that rises on warming, produces a minimum at higher temperature.

**Literature.** Nothing is cited.

**Alternatives.** The temperature dependence of orbital MR alone, with no change in the mechanism of the zero-field minimum. A Kondo upturn would normally be reduced by field, whereas here the upturn grows.

**Standard practice.** Separating MR(T) from the low-T term, for example by a Kohler analysis (P-10).

**Strongest reading.** Field changes the low-T shape; the 7 T minimum does not show a magnetic origin of the 17 K one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: Fig. 3b
- **Would settle it:** Subtract the MR contribution (Kohler scaling) and see whether any field shift of the 17 K minimum remains.
- **Summary:** The shift follows from the temperature dependence of the positive MR.

### C-05: Large positive MR

**Claim (verbatim).** See registry: "A large and positive magnetoresistance (MR) of approximately 50% is observed at low temperatures"

**Internal evidence.** Fig. 3b gives 51.9 % at 2 K and 6 T, about 50 % at 10 and 20 K; Fig. 3a gives about 61 % at 7 T. The two are consistent. The abstract does not state the field.

**Literature.** LaMn2Ge2 has a larger positive MR (nearly 100 % at 4.2 K, 70 kOe) [C-001].

**Alternatives.** Contacts, Hall admixture (no +/-H symmetrization stated), or inhomogeneity (see C-07) affect the size or origin, not the existence of a positive MR.

**Standard practice.** Number of pieces measured and the symmetrization are not stated (P-8). Both are caveats.

**Strongest reading.** The measured polycrystal shows about 50 % positive MR at 6 T below 20 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: Fig. 3a
- **Summary:** Two panels agree; the field (6 T) should be quoted with the number.

### C-06: Power-law exponent

**Claim (verbatim).** See registry: "which follows a power-law field dependence with exponent n = 1.50(8)"

**Internal evidence.** Marker positions taken from the vector drawing of Fig. 3b. At 2 K MR is 3.1, 5.5, 10.3, 19.2, 29.7, 40.2, 51.9 % at 1, 1.4, 2, 3, 4, 5, 6 T. A log-log fit of the 14 points from 1 to 6 T gives n = 1.57 at 2 K, 1.52 at 10 K, 1.48 at 20 K and 1.56 at 50 K, so the quoted 1.50(8) is reproduced as an all-window value. Fits over 1-2, 2-4 and 4-6 T give 1.71, 1.53 and 1.38 at 2 K, and fall in the same way at the other three temperatures (50 K: 1.72, 1.55, 1.40).

**Literature.** None cited.

**Alternatives.** A crossover from quadratic at low field toward linear or saturating behaviour, as in ordinary multiband or disorder-affected MR, gives exactly this drift; a single exponent is then a window average.

**Standard practice.** A local-exponent plot, d ln MR / d ln H, or fit residuals over varied ranges (P-5). The quoted uncertainty (±0.08) does not describe the drift (P-2).

**Authors' reply considered.** Sec. 3.3 states the window (fields ≥1 T) and the value is reproduced over it. The reply does not cover the systematic drift inside the window, and the abstract and Sec. 5 give the law without the window.

**Strongest reading.** MR is positive and sub-quadratic between 1 and 6 T, with an effective exponent falling from about 1.7 to about 1.4; 1.5 is a window average.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Tabulated MR(H) with a local-exponent analysis for each isotherm, ideally to higher field.
- **Summary:** The local exponent drifts from about 1.7 to 1.4 between 1 and 6 T, so there is no single power law.

### C-07: Multiband and magnetic scattering

**Claim (verbatim).** See registry: "does not follow a quadratic field dependence, which indicates the presence of correlated multiband electrical transport and/or complex magnetic scatterings"

**Internal evidence.** The only evidence is the field exponent. No Hall data, angle dependence or single crystal. The conclusion states that a multiband mechanism dominates.

**Literature.** Strongly inhomogeneous semiconductors show large, non-saturating, quasi-linear MR with no magnetic mechanism [C-006]. The source is about semiconductors; whether such an effect operates in this metallic sample is untested.

**Alternatives.** Ordinary uncorrelated multiband orbital MR approaching its crossover; angular averaging in a polycrystal; disorder, cracks or grain boundaries (rho about 2.3 mOhm cm); inclusions of 5 wt.% metallic ferromagnet. None is tested.

**Standard practice.** Hall effect, Kohler scaling and a second sample with another impurity fraction (P-4, P-10).

**Strongest reading.** The MR is non-quadratic. Its mechanism is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: Sec. 5; C-006
- **Would settle it:** Hall resistivity and MR on samples with different Mn5Ge3 content or a single crystal.
- **Summary:** A non-quadratic exponent does not select multiband, correlated or magnetic mechanisms.

### C-08: Assumed negligible impurity effect

**Check.** This is stated as an assumption. No sample with a different impurity fraction or other test is shown (P-3). Mn5Ge3 inclusions are metallic and ferromagnetic over the whole MR range, so the assumption matters for C-05 to C-07. The paper discloses it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4
- **Would settle it:** MR of a sample with a different impurity fraction.
- **Summary:** Assumption disclosed; the data cannot test it.

### C-09: LaMn2Ge2 MR

**Check.** The abstract of ref. 22 reports nearly 100 % at 4.2 K and 70 kOe [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Matches the source abstract.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
