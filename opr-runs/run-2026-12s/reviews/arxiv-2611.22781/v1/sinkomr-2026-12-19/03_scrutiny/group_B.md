# Group B: dc magnetization and Curie-Weiss analysis

### B-01: ZFC and FC maximum and bifurcation

**Check.** Fig. 2 (read at 400 dpi): both curves peak at 45.5 K at 0.555 ± 0.008 emu/g and coincide within about 0.01 emu/g above about 35 K. Below, FC(20 K) = 0.40 and ZFC(20 K) = 0.24 emu/g. So the maximum and the bifurcation are as stated; the splitting begins somewhat below the maximum (about 35 K, i.e. 0.77 Tf), and the FC curve falls below its peak and is flat from about 15 K. Field direction and demagnetization are not stated (P-30), which matters for the absolute size but not for the observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2 shows a common maximum at 45.5 K and ZFC/FC splitting below it.

### B-02: M(H) at 5 K

**Check.** Fig. 2 upper inset, read: M rises to about 10 emu/g at 1 T and to 13.7 ± 0.3 emu/g at 5 T, still rising; the loop is open with a small width. In per-formula-unit terms this is 13.7 emu/g × 496.3 g/mol / 5585 emu/(mol µB) = 1.22 µB per formula unit at 5 T. The statement is correct. It also shows a sizeable ferromagnet-like magnetization at 5 K, which is relevant to F-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** M(H) at 5 K is a small open loop with no saturation to 5 T.

### B-03: Spin-glass-like phase and Tf = 45.5 K

**Claim (verbatim).** "indicates the possible existence of a spin-glass-like phase in Ni0.45 FGT with a spin-freezing temperature Tf ≃45.5 K" (Sec. III.B, p. 3; Abstract)

**Internal evidence.** The ZFC/FC maximum is at 45.5 K (Fig. 2) and the ac peak at 1 Hz is at 46.4 K; the dc value is consistent with the ac one, since the lower effective frequency of the dc measurement (about 10−2 Hz) shifts the peak down by roughly δTf × Tf × 2 decades = 0.0072 × 46 × 2 ≈ 0.7 K, giving about 45.7 K. The statement is hedged ("possible", "spin-glass-like").

**Literature.** [38] is cited for the reading of irreversibility; not opened, not needed for a hedged statement.

**Alternatives.** Irreversibility between ZFC and FC also occurs in ferromagnets with domain-wall pinning and in blocked superparamagnets. The paper then tests this in later sections.

**Standard practice.** Low-field ZFC/FC plus frequency dependence is the usual first step (P-6, P-8). Present.

**Strongest reading.** The data show a freezing-like maximum near 45.5 K compatible with a spin-glass-like state, as hedged.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. 3a
- **Summary:** A hedged "possible spin-glass-like phase" at Tf = 45.5 K follows from Fig. 2 and agrees with the ac peak.

### B-04: Curie-Weiss parameters

**Check.** Fig. 2 lower inset: linear above about 120 K and curved below about 100 K; the fit range is not stated. Recomputed from the quoted parameters of the modified law χ = χ0 + C/(T − θCW), with χ0 = −4.068×10−4: 1/χ(350 K) = 1/(3.402/271.4 − 0.000407) = 82.5 mol Oe/emu (79.8 if χ0 is left out), against about 82 read from the inset; agrees within the reading (± 3). The quoted uncertainties (3 in the last digit of C, 8 in that of θCW) are formal fit values with correlated parameters (C, θCW, χ0) and depend on the unstated range. Effective moment from C: sqrt(8 × 3.402) = 5.2 µB per formula unit, about 3.0 µB per transition-metal atom. The 1/χ axis unit is printed as emu mol−1 Oe−1 (a cosmetic error; it should be the inverse).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Parameters reproduce the plotted fit; fit range and realistic uncertainty are not given.

### B-05: Ferromagnetic interaction

**Claim (verbatim).** "The underlying magnetic interaction in this compound is found to be ferromagnetic." (Conclusion, p. 9; Sec. III.B, p. 4)

**Internal evidence.** θCW = +78.6 K ≫ Tf = 45.5 K, with the 5 K magnetization reaching about 10 emu/g in 1 T. In the main text the wording is "suggests"; in the conclusion "found". A positive θCW shows that ferromagnetic correlations dominate on average; it does not rule out antiferromagnetic bonds in the competition that makes a spin glass, and for an itinerant magnet (ratio of effective moment to ordered moment: 3.0 µB per atom against about 0.4 µB per atom at 5 T, a factor of about 7) the Curie-Weiss temperature is not a direct exchange sum. This is speculation labelled as such; it is not needed for the verdict.

**Literature.** [39] is a tutorial; not needed.

**Alternatives.** The sign of θCW as a net mean-field measure only.

**Standard practice.** State that θCW gives the net sign (P-14).

**Strongest reading.** The net exchange is ferromagnetic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** B-04
- **Basis:** paper: Fig. 2 lower inset; p. 4
- **Would settle it:** A statement that θCW gives only the net sign, or a measurement of the exchange distribution.
- **Summary:** Positive θCW supports net ferromagnetic correlations; "found to be ferromagnetic" overstates the main-text "suggests".

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
