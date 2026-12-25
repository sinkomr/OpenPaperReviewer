# Phase 3: group C, Landau model

Method of the checks below: marker positions were read from the vector graphics of Figs. 2 and 3 (arXiv source figures, which match the PDF) and refitted by weighted least squares with scipy. Error bars are the plotted ones plus 0.005 a.u. (a floor for points with no readable bar).

### C-01: the model reproduces all six order parameters

**Claim (verbatim).** "A minimal Landau model with one critical exponent and two ordering temperatures reproduces all six observed order parameters." (abstract)

**Internal evidence.** Figs. 2 and 3 show curves that follow the trends above 25 K. The curves also use nine amplitudes besides beta, TN and T1-4, which the abstract does not say and the paper does not list. Refit (T > 25 K, 132 points): rms residual 0.05 to 0.10 a.u. for Gq1, Gq2, G2q1, G2q2 on values of 0.4 to 2.4, against error bars near 0.01; reduced chi-square about 30. It is about 1 only if 0.05 a.u. is added to every error bar. q1+q2 and q1+2q2 fit within their errors (chi-square per point 0.7 and 1.5). Visible in Fig. 2 itself: the G2q2 curve passes about 0.2 above the data near 25 K, and the Gq2 curve lies below the data between 31 and 37 K. Data below 25 K are excluded.

**Literature.** None needed. The paper says (p.4) that beta acts as a shape parameter because the fit extends beyond the asymptotic critical region. That explains why misfit could be expected; it does not say that the curves miss the data, and the abstract's statement carries no such limit.

**Alternatives.** Other smooth forms with as many amplitudes may fit as well; none is compared, so "minimal" is not tested.

**Standard practice.** Report amplitudes, weights and residuals (P-2, P-14).

**Strongest reading.** With three shared and nine separate parameters, the forms reproduce the qualitative temperature dependence of all six above 25 K, to within a few per cent to about 10 %, not within the measurement errors.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, p.4
- **Would settle it:** Published amplitudes, residual plots and reduced chi-square, or the data.
- **Summary:** Trends are reproduced above 25 K, but residuals are several times the error bars and nine amplitudes are unstated.

### C-02: the G2q1 form (Eq. 7)

**Claim (verbatim).** "Therefore G2q1 (T ) is given by" (p.3, Eq. 7: |A tauN^2b - B tau14^2b|)

**Internal evidence.** Eqs. 4 and 6, with Gq1 = Gq2 above T1-4, give B^2 tau14^2b = Gq1^2 - Gq2^2. If the amplitude ratios seen in Phase 4 are kept (A_q1 = A_q2 and A_2q1 = A_2q2, because the normalised curves of the two arms coincide there), Eq. 7 then requires G2q1 = |G2q2 - k (Gq1^2 - Gq2^2)| with one constant k. From the markers, k = (G2q2 - G2q1)/(Gq1^2 - Gq2^2) is 0.54 at 25.5 K, 0.75 at 31.5 K, 0.93 at 33.5 K, 1.11 at 35 K and 1.50 at 36.5 K. Shifting the Gq1 temperatures by -1 to +1 K leaves a max/min ratio of 4.8 to 1.6, so no offset in that range makes k constant. The paper's constants are formally independent, so other ratios were tried: with (A_q1/A_q2)^2 from 0.6 to 1.2, A_2q1/A_2q2 from 0.8 to 1.2 and G2q1 temperatures shifted by up to 1 K (in the combinations tried) k still varies by a factor of at least 1.5 (about 2 for the ratio 0.87 given by the refit). A free linear fit of G2q1 to G2q2, Gq1^2 and Gq2^2 at the six temperatures gives an unphysical negative coefficient and residuals up to 0.17. The refit of Eqs. 4-7 gives rms 0.068 on G2q1.

**Literature.** Not needed.

**Alternatives.** The assumption that the b component of q1 keeps the q2 temperature law below T1-4 may fail (the two arms are inequivalent); coupling constants may depend on temperature; the two channels may differ in temperature by more than 1 K (a large offset between Gq1 and Gq2 is excluded by their coincidence in Phase 4; G2q1 does lie above Gq2^2 there, by an amount equivalent to 0.2 to 1 K).

**Standard practice.** Test the relation between the measured order parameters directly (P-4).

**Strongest reading.** A difference of two terms reproduces the shape of G2q1 approximately; the specific relation among the measured amplitudes implied by Eqs. 4-7 does not hold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Eqs. 4-7
- **Would settle it:** Gq1, Gq2, G2q1 and G2q2 measured in the same temperature steps, and the relation tested.
- **Summary:** The implied constant is not constant between 25 and 36.5 K: a factor of about three with Phase 4 amplitude ratios, at least 1.5 otherwise.

### C-03: q1+q2 onset at T1-4

**Check.** Fig. 3(a) is zero from 39 K up and non-zero from 38.5 K down (the first point, 0.22 ± 0.10, is marginal). The data also follow Eq. 8 directly: Gq1+q2 / (Gq2 sqrt(Gq1^2 - Gq2^2)) stays near 0.28 to 0.37 from 10 to 35 K (0.44 at 36.5 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Onset and product form both agree with the data.

### C-04: the irreps behind q1+q2

**Claim (verbatim).** "This would suggest that mixed irreps (mΣ3 and mΣ4 ) between Gq1 and Gq2 couple together in Phase 1 to a C2 irrep on Gq1 +q2" (p.4)

**Internal evidence.** Table SI permits mΣ3 mΣ4 C2, and the onset at T1-4 fits a term that needs the second helix component. Table SI also permits (mΣ3)^2 C1, which would couple the b component on q1 to the q2 SDW and would not vanish above T1-4 in a double-Q Phase 4.

**Literature.** The ground-state moments are b and c on q1 and a on q2 [C-002].

**Alternatives.** A C1 coupling with a small coefficient; the paper does not discuss it.

**Standard practice.** State why the other permitted invariant is negligible (P-8).

**Strongest reading.** The C2 channel is a consistent candidate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4, Table SI
- **Would settle it:** Symmetry mode analysis of both channels, with a bound on q1+q2 above T1-4.
- **Summary:** A permitted second channel (C1) is not addressed.

### C-05: q1+2q2 persists above T1-4

**Claim (verbatim).** "Unlike the q1 + q2 distortion, the q1 + 2q2 distortion remains non-zero above T1↔4" (p.4)

**Internal evidence.** Gq1+2q2 = 0.102 ± 0.007 at 39.5 K, 1.4 K above the fitted T1-4. It is the only point above T1-4; there is no point between it and TN. The trilinear form is supported directly: Gq1+2q2 / (Gq1 G2q2) lies between 0.097 and 0.12 from 26.5 to 39.5 K.

**Literature.** Not needed.

**Alternatives.** Coexistence of a little low-temperature phase at 39.5 K; the continuous character of the transition [C-004] makes this less likely.

**Standard practice.** Several temperatures above T1-4.

**Strongest reading.** Non-zero at 39.5 K. The curve from there to TN is model, not measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); C-004
- **Summary:** One precise point supports it.

### C-06: fitted parameters

**Claim (verbatim).** "with the three global parameters converging on β = 0.319(8), TN = 44.41(7) K and T1↔4 = 38.14(9) K" (p.4)

**Internal evidence.** Refit above 25 K: beta 0.31, TN 44.14 K, T1-4 38.07 K, close to the quoted values. Changing the cut-off or weights gives beta 0.27 (all data) to 0.35 (above 30 K), TN 43.9 to 44.3 K, T1-4 37.6 to 38.3 K.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Quote the sensitivity to the fit window (P-12).

**Strongest reading.** beta about 0.3 as an effective shape parameter; T1-4 about 38 K, TN about 44 K on the sample thermometer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** Fit-window study.
- **Summary:** Values are recovered, but the quoted errors are several times smaller than the window dependence.

### C-07: beam heating

**Claim (verbatim).** "the two ordering temperatures are systematically lower (∼ 1.5 K) than determinations by thermodynamic measurements [33]; this is explained by beam heating effects expected at the surface of the sample" (p.4)

**Internal evidence.** No attenuation or flux test is reported (P-16).

**Literature.** The cited work gives TN = 45.7(5) K, an intermediate transition at 44.6(5) K and 39.0(5) K [C-004]. The offsets are 1.3 and 0.9 K; the fitted TN is close to the intermediate transition.

**Alternatives.** The fitted upper temperature may track the 44.6 K transition, since the narrow upper phase is not resolved; sample or thermometer differences.

**Standard practice.** Measure a transition temperature at several beam attenuations.

**Strongest reading.** Beam heating is a plausible contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4; C-004
- **Would settle it:** Attenuation series.
- **Summary:** Stated as the explanation without a test.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
