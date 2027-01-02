# Phase 3: Group F, Doped insulator, abs(v) < 1

### F-01: Distinct field responses below v = -1

**Check.** ED Fig. 7a shows large changes just on the abs(v) < 1 side of -1 and near -0.5, small ones near -2/3 and in the ferromagnetic region. "Below -1" refers to abs(v).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 7a
- **Summary:** The difference map shows the pattern.

### F-02: Shape of the field sweeps

**Check.** The v = -0.88 and -0.86 curves rise, flatten and rise again; they do not decrease, so "non-monotonic" is the wrong word. The following sentence describes the data correctly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Replace "non-monotonic" with "two-step".
- **Summary:** The plateau and second rise are shown, but the dependence is monotonic.

### F-03: Plateau ratio against the spin-3/2 formula

**Claim (verbatim).** "The expected ratio is (1 − 3|𝛿|)/(1 − |𝛿|), which agrees well with the experimental data (Fig. 4c)." (p. 5, Fig. 4c)

**Internal evidence.** Formula against plotted points: v = -0.95, 0.895 vs 0.933 ± 0.013; -0.93, 0.849 vs 0.898 ± 0.015; -0.88, 0.727 vs 0.65 ± 0.014; -0.87, 0.701 vs 0.657 ± 0.005; -0.86, 0.674 vs 0.703 ± 0.006. Deviations are 2 to 9 error bars, up to 0.08.

**Literature.** The same formula and test are used in ref 37 [C-002] and follow from a spin-3/2 polaron [C-004].

**Alternatives.** Any process removing about 2δ of the magnetization at intermediate field gives the same ratio.

**Standard practice.** How the plateau value and error bar are obtained is not stated (P-3). Data stop at δ = 0.14.

**Strongest reading.** Agreement within about 0.08 over 0.03 ≤ δ ≤ 0.14.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-002
- **Would settle it:** State the extraction method and error budget; extend to larger δ.
- **Summary:** The trend matches with no free parameter, but several points miss by several error bars.

### F-04: Temperature dependence of the plateau

**Check.** ED Fig. 7b (cited as 6b) shows the plateau at 2 K fading by 4-6 K. Ref 37 reports the same behaviour [C-002]; ref 36, cited, studies a different system by compressibility [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 7b; C-002
- **Summary:** The plateau fades by about 6 K; the figure is 7b, not 6b.

### F-05: Signatures of spin polarons

**Claim (verbatim).** "signatures of spin polarons and antiferromagnetism for |𝜈| < 1" (abstract (spin-polaron part); p. 5)

**Internal evidence.** F-02 to F-04. The claim is worded as signatures. This block judges the spin-polaron part; antiferromagnetism is F-07.

**Literature.** Ref 37 identified spin polarons in MoTe2/WSe2 from these three features [C-002]; theory is in ref 35 [C-004].

**Alternatives.** Two magnetic subsystems with different saturation fields, or layer redistribution with field changing the optical response, could give a step. The doping dependence of the ratio argues against a fixed two-component origin.

**Standard practice.** d(MCD)/dE as a magnetization proxy assumes the resonance does not shift with field (note).

**Strongest reading.** Signatures consistent with spin polarons.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c; ED Fig. 7b; C-002; C-004
- **Summary:** Two-step magnetization, approximate spin-3/2 ratio and loss of the step on heating match the known signature.

### F-06: Curie-Weiss temperature at -2/3

**Claim (verbatim).** "A Curie–Weiss fit yields a Curie–Weiss temperature of approximately −2.5 K" (p. 6, Fig. 4d)

**Internal evidence.** 18 points were recovered from the embedded Fig. 4d image. Ordinary least squares of 1/χ against T gives θ = -4.7 ± 1.1 K (standard error); fitting χ = C/(T - θ) gives -4.4 K (about -5.0 to -3.8). The drawn line has slope 0.150 per K against 0.121 fitted and meets zero at -2.3 K; 14 of 18 points lie above it. The caption says near -2 K.

**Literature.** None.

**Alternatives.** A weighted fit, or points not plotted, could give the drawn line; neither is stated.

**Standard practice.** Fit range, weights and uncertainty are missing (P-16).

**Strongest reading.** A negative θ of a few kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** State the fit procedure and quote θ with its uncertainty.
- **Summary:** The sign holds, but the plotted points refit to about -4.7 ± 1.1 K, not -2.5 K.

### F-07: Antiferromagnetic interactions at -2/3

**Claim (verbatim).** "indicating antiferromagnetic interactions at the base temperature of 1.6 K. The absence of hysteresis and zero-field RMCD further supports this interpretation." (p. 6; abstract)

**Internal evidence.** All refits give θ < 0 (F-06); no remanent signal at zero field in Fig. 4a (D = 0). No hysteresis loop at this filling and D = 0 is plotted.

**Literature.** Antiferromagnetic exchange on the hole-doped side is reported in MoTe2/WSe2 [C-002].

**Alternatives.** A temperature-dependent optical response could tilt the 1/χ line; the data scatter by about 10 percent.

**Standard practice.** Single method (P-8).

**Strongest reading.** Antiferromagnetic interactions; no order is established.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; Fig. 4a
- **Summary:** The susceptibility extrapolates to a negative temperature on any of the fits tried.

### F-08: Collinear antiferromagnet on a honeycomb

**Claim (verbatim).** "the charge configuration forms a honeycomb structure. A collinear antiferromagnetic ground state is naturally expected" (p. 6; Fig. 4 title, Fig. 4e)

**Internal evidence.** The argument needs charge order at v = -2/3 at D = 0 and zero field. Fig. 2d and the text on p. 4 report no incompressible state there at zero field; a weak one appears only in a field (C-06). Susceptibility above 1.7 K shows no transition and cannot fix the spin arrangement. Fig. 4 is titled "Signatures of ... co-linear antiferromagnetism".

**Literature.** The cited ref 37 studies spin polarons on a triangular lattice and does not report collinear order; it reports suppressed kinetic antiferromagnetism at commensurate fractional fillings, where Wigner crystals form [C-002].

**Alternatives.** A correlated paramagnetic metal with antiferromagnetic exchange explains the data.

**Reply considered.** "Naturally expected" is hedged, and a field-induced feature at -2/3 (C-06) hints at charge order. The introduction and Fig. 4 title nevertheless present collinear antiferromagnetism as found, and it is not observed at zero field.

**Standard practice.** A magnetic-order claim needs an order-sensitive probe and evidence of the charge order (P-6, P-8).

**Strongest reading.** Antiferromagnetic interactions near -2/3 (F-07). Not marked headline: the abstract says only antiferromagnetism, which F-07 carries; the collinear order is a substantial conclusion of the introduction, Fig. 4 title and schematic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Fig. 4d; C-002
- **Would settle it:** Show a zero-field charge gap at -2/3 (compressibility) and a spin-order probe at lower temperature, or restate as expectation.
- **Summary:** Neither the honeycomb charge order nor collinear spin order is observed at zero field.

## Group F summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
