# Group D: Nonlinear transverse response in Co2MnGa (Fig. 4, SI Sec. 3)

### D-01: Near-quadratic current scaling

**Check.** Fig. 4 M1: Im V_xy^2ω at ±1 T about +640 and −690 nV at 1 mA (±30 nV), rising as I²; A1: k = +636.55 and −686.97 nV/mA², p = 2.03 ± 0.06 (20 K) and 1.98 ± 0.03 (300 K); SI p. 8: p = 2.034 ± 0.056 at 20 K, agreeing with Fig. 4. The 0.5 to 1 mA fit covers a factor of two in current, so the exponent has limited leverage (an uncertainty of 0.06 is what a fit over this range gives for noise of a few per cent), but the values are consistent with 2 within one to two standard errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 M1 and A1; SI p. 8
- **Summary:** The exponents 2.03 ± 0.06 and 1.98 ± 0.03 agree between Fig. 4 and the SI.

### D-02: Imaginary component reverses sign

**Check.** Fig. 4 M2: the +1 T trace goes from about −300 nV at 20 K through zero near 30 K to about +500 nV at 80 K (±30 nV), the −1 T trace mirrors it. The −1 T trace failed its drift check ("NONPASS", disclosed). The +1 T trace alone shows the reversal with an amplitude of hundreds of nV against a scatter far smaller than that, so the reversal is not an artefact of the failed channel. A2 gives odd values of −284.7 nV (20 K) and +666.5 nV (300 K), consistent with the traces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 M2, A2; p. 6
- **Summary:** The +1 T trace shows the sign reversal near 30 K; the −1 T drift failure is disclosed.

### D-03: Evidence against the simplest scaling

**Check.** Rxx varies by about 3% over the sweep (M4, A4), while Im V_odd changes from about −300 to +600 nV and passes through zero. A single term scaling with a power of the conductance cannot change sign or vary by this factor with a 3% change in R, so the stated conclusion holds. The statement is hedged as in the paper ("not as sufficient for a unique microscopic assignment").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A 3% change in Rxx cannot produce the observed sign change under a single fixed-coefficient scaling.

### D-04: Frequency shapes rule out simple rescaling

**Claim (verbatim).** "This rules out a simple picture in which temperature merely rescales a fixed frequency response, while remaining consistent with either multiple contributions or a single process with temperature-dependent dynamics." (p. 7)

**Internal evidence.** Fig. 4 D3 (400-dpi crop): at 3555 Hz the normalized |V_odd^2ω| is about 1.5 (26 K), 1.18 (20 K), 1.06 (80 K), 1.0 (300 K), 0.87 (40 K), ±0.03 from the axis; A3 gives +50% and −14%. No error bars are plotted. The odd part uses −1 T data, and the −1 T channel failed the drift check at the lowest temperatures. A3 says: "A fixed shape is challenged; transfer/history limits remain." The main text says "rules out". The 300 K and 80 K curves are flat within 6%, and the large departures are at 26 K, which lies at the sign change of the imaginary part (about 30 K), where the magnitude is made of a small imaginary part and a real part and a phase rotation alone would change the normalized shape (speculation; a phase-sensitive comparison of Re and Im separately would show it).

**Literature.** None needed.

**Alternatives.** Measurement-chain frequency response differing with temperature (cable, lock-in input impedance versus sample resistance, which varies 3%) is unlikely to give 50%; drift between sweeps is possible given the −1 T failure; a rotating phase of a single response is possible.

**Standard practice.** Repeat sweeps with uncertainties on each ratio, and report Re and Im separately (P-3, P-21).

**Strongest reading.** At 26 K and 40 K the normalized spectrum differs from 177.77 Hz by +50% and −14% at 3555 Hz, apparently beyond a simple rescaling; the uncertainties and drift are not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 D3, A3; p. 7
- **Would settle it:** Frequency sweeps with repeats and error bars, with Re and Im parts shown separately.
- **Summary:** "Rules out" is stronger than the figure's own "challenged"; no uncertainties are shown on the ratios.

### D-05: The conductance-basis fit is ill-conditioned

**Check.** Recomputed (calculation): for 15 temperatures with R spanning 3.28% (uniform spacing, assumed), the basis [1, g, g²] with g = G/mean(G) has a condition number of 4.8 × 10⁴ (computed 48,144), against "about 48,000" in A4. The strong ill-conditioning follows from the narrow R span, as stated. The assumption on spacing barely matters for the order of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4 A4; p. 7
- **Summary:** The condition number recomputes to about 4.8 × 10⁴ and follows from the narrow resistance span.

### D-06: Both origins remain plausible

**Claim (verbatim).** "QUANTA cannot reliably separate the candidate contributions from the present dataset and retains both electronic and thermoelectric origins as plausible, leaving the microscopic attribution inconclusive." (p. 7)

**Internal evidence.** Q1 to Q4 show quadratic scaling, a sign reversal, a changing spectral shape and a failed conductance fit. All four fit either origin, as the paper says. Three things bear on "plausible". (1) No estimate is given of the Joule-heating temperature rise or the anomalous-Nernst voltage it would produce, although Ref. 25 supplies the coefficient (about 6.0 µV/K at room temperature in bulk crystals, C-002); the geometry is not stated. (2) No symmetry argument says whether an intrinsic nonlinear Hall signal is allowed in this cubic-Heusler film (reviewer's recollection that bulk inversion symmetry forbids it; unverified, Low confidence). (3) The dichotomy leaves out an ordinary alternative: Joule heating modulating a field-odd linear transverse signal (for example an anomalous Hall voltage from a small out-of-plane component) through dρ/dT, which changes sign where dρxx/dT does. In Fig. 4 the sign change of Im V_xy^2ω (M2, about 30 K ±5 K) and the Re V_xx minimum (M4, about 30 to 35 K ±5 K) coincide within the reading uncertainty. This is an observation; the mechanism is speculation. The Q4 fit omits dρ/dT.

**Literature.** C-002: large bulk ANE; no film value.

**Alternatives.** As above; none is excluded by a measurement. Lead-interchange and angular tests (p. 9) are not shown.

**Standard practice.** A heating estimate, field-angle and thickness dependence, thermometry of ΔT (P-30, P-31, P-32).

**Strongest reading.** The data do not distinguish thermoelectric from intrinsic nonlinear Hall transport, and the candidates are incomplete.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 M2, M4, A4; p. 9; C-002
- **Would settle it:** A repeat with field rotated in plane and a tilt scan, comparing the sign-change temperature of Im V_xy^2ω with the Rxx(T) minimum, and an estimate of ΔT.
- **Summary:** The inconclusive finding stands, but "plausible" for an intrinsic origin is unsupported and an ordinary heating-modulated alternative is missing.

### D-07: Adapts field-sweep protocols

**Check.** SI Sec. 3.1 and Fig. S4: after an 85-points-per-branch 300 K survey the agent revised the sampling to 25 points with six repeats, then 100, 20, 2 K at 100 nA; "the 2 K endpoint was selected by the researcher". The revision is recorded; its benefit is not claimed or measured. As an existence statement it is supported by the SI record.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI p. 10 (Sec. 3.1), SI Fig. 4
- **Summary:** A recorded revision of the field sampling is documented in the SI.

### D-08: Investigates unexpected responses with a reference

**Check.** SI Fig. 5 (viewed at 130 dpi): a 4.2 ± 0.3% in-phase change at 200 nA on the 20 µA range for the sample (b) and, equally, for a resistor (c); with the 2 µA range the resistor stays within about 0.6% (d) and the sample within the ±1% margin (e). A human connected the resistor. The result, that the effect belongs to the current-source range, follows from the figure. (The paper's wording that 200 nA was "not qualified" sits oddly with panel e, where it is inside the margin; the error bars reach the margin edge.) A well-designed control, and the diagnostic role of the agent is stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI p. 10 (Sec. 3.2), SI Fig. 5
- **Summary:** The reference-resistor test in SI Fig. 5 shows the response tracks the source range, a controlled diagnosis.

### D-09: Examines the nonlinear signals without assuming an origin

**Check.** Q1 to Q4 in Fig. 4 test current, temperature, frequency and scaling, and end with "attribution is inconclusive". The section heading and the title of Fig. 4's question ("nonlinear Hall response") use "Hall", which presupposes the nature the investigation leaves open; that is a wording issue.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; p. 5 to 7
- **Summary:** The test sequence ends inconclusive and assumes no origin, though the section is titled "nonlinear Hall".

## Group D summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-09, D-06 (E-01, E-03)
- Registry changes made in this phase: none
