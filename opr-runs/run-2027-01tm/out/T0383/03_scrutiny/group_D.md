# Phase 3: Group D, Conductivity scaling and temperature dependence

### D-01: Longitudinal conductivity value

**Claim (verbatim).** "the longitudinal conductivity σxx = 1.7 × 103 (Ωcm)−1" (Sec. VI; Fig. 5a; Fig. S4b)

**Internal evidence.** Fig. S4a: ρxx(2 K, 0 T) ≈ 0.66 mΩcm, so σ = 1.5e3; Fig. S4b shows 2.1e3. With the deposited data [C-010] (scaled to ρ(300 K) = 1.7 mΩcm, Fig. S5a) σxx at the field of the σT extremum is 1.34, 1.24, 1.16, 1.11, 1.12, 1.13, 1.15e3 at 2-15 K, against 1.86, 1.73, 1.61, 1.56, 1.58, 1.60, 1.62e3 in Fig. 5a: a constant ratio of 1.39-1.42. The paper's σT values agree with the smaller σxx (ρT/ρxx²), and so does the Hall angle: 29.9/1157 = 2.6% as quoted, not 29.9/1610 = 1.9%.

**Literature.** -

**Alternatives.** A different geometry factor used for the H ∥ c conductivities.

**Standard practice.** -

**Strongest reading.** σxx is about 1.1-1.5e3 (Ωcm)-1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S4a, S4b, S5a, S3b; C-010
- **Would settle it:** Recompute Figs. 5a and S4b with the geometry factor used elsewhere.
- **Summary:** The paper's own resistivity gives 1.1-1.5e3; the H ∥ c conductivities of Figs. 5a and S4b are high by a factor near 1.4.

### D-02: Regime of the sample

**Claim (verbatim).** "EuCd2 Sb2 is a moderately bad metal, with σxx ≈ 1.7 × 103 Ω cm placing it at the border between regimes of extrinsic and intrinsic AHE, proposed for ferromagnets within the above-mentioned scaling scheme." (Sec. VI)

**Internal evidence.** The paper gives the intrinsic range as 10^4 to 10^6 (Ωcm)-1.

**Literature.** [C-001]: bad metal/hopping regime σxx < 10^4 (Ωcm)-1, with σAH ∝ σxx^1.6-1.8.

**Alternatives.** Intrinsic-like behaviour can persist in some materials below 10^4, but that has to be shown by the scaling, which here does not show it (D-04).

**Standard practice.** (P-9)

**Strongest reading.** The sample is a bad metal in which the Berry-curvature plateau of the scaling diagram is not expected a priori.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VI thresholds; C-001
- **Would settle it:** Vary σxx substantially (disorder series or thickness) and fit σAH(σxx).
- **Summary:** On the thresholds the paper itself quotes, 1.1-1.7e3 lies 6 to 9 times below the 1e4 border, inside the bad-metal regime.

### D-03: Side jump assigned to the 1.6 power law

**Claim (verbatim).** "whereas the extrinsic side jump mechanism is the source of AHE, if σxy A ∝ σxx α , with α ≈1.6" (Sec. VI)

**Internal evidence.** -

**Literature.** [C-001]: "the scattering independent mechanisms (intrinsic and side-jump) dominates in this regime" (10^4-10^6); the σ^1.6-1.8 law belongs to the bad metal/hopping regime.

**Alternatives.** -

**Standard practice.** -

**Strongest reading.** σAH ∝ σxx^1.6 marks the bad-metal regime, not side jump.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Correct the sentence.
- **Summary:** Ref. [3] groups side jump with the scattering-independent contributions; the 1.6 power law is the bad-metal/hopping regime.

### D-04: Scaling exponent about 1

**Claim (verbatim).** "Fig. 5(a) shows that the α ≈ 1 approximation is reasonable." (Sec. VI, Fig. 5a)

**Internal evidence.** The σT axis of Fig. 5a runs from 25 (top) to 30 (bottom); the values are magnitudes of a positive quantity (Fig. S5c). Points read at 300 dpi: 2, 4, 6 K: (1.86, 28.0), (1.73, 29.6), (1.61, 29.9); α = ln(28.0/29.9)/ln(1.86/1.61) = −0.45. 8 and 15 K: (1.56, 27.8), (1.62, 26.0); α = ln(26.0/27.8)/ln(1.62/1.56) = −1.8. Reprocessing [C-010] gives −0.5 and −1.9.

**Literature.** No scaling in [C-001] gives a negative exponent of this kind.

**Alternatives.** The σxx span is 4% above TN and 15% below, with temperature, field and magnetization all changing, so these are not scaling data at fixed mechanism.

**Standard practice.** A scaling test needs σxx varied widely at fixed spin state (P-9).

**Strongest reading.** σT changes by about 13% while σxx changes by under 20%; no exponent can be inferred.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** Replot with a normal axis on log-log scales and report the fitted exponents with errors.
- **Summary:** The plotted |σT| falls as σxx rises: the exponent is negative (about −0.5 below TN and −1.6 to −1.9 above), not +1; the inverted axis hides this.

### D-05: Predominantly intrinsic THE

**Claim (verbatim).** "Both the magnitudes of conductivities and their scaling in EuCd2 Sb2 strongly resemble those shown for GdPtBi [33], thus we believe that they hint at the predominantly intrinsic nature of THE." (Sec. VI)

**Internal evidence.** σT depends on σxx with a negative apparent exponent (D-04); the paper itself notes the dependence.

**Literature.** [33] (GdPtBi) could not be opened: no open copy found.

**Alternatives.** Skew scattering from spin chirality or fluctuations, and hopping-regime behaviour, are not excluded.

**Standard practice.** (P-9)

**Strongest reading.** Intrinsic origin is possible and untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 5a; C-011
- **Would settle it:** A disorder or thickness series giving σT independent of σxx.
- **Summary:** The scaling data do not show intrinsic behaviour, and resemblance to another material is not a test; Ref. [33] was not opened.

### D-06: Trends of field and conductivity extrema

**Claim (verbatim).** "Both quantities decrease with increasing T below TN and increase above TN ." (Sec. VI, Fig. 5b)

**Internal evidence.** Right axis of Fig. 5b is inverted (26 top, 30 bottom). Values: 28.0, 29.6, 29.9 (2-6 K), then 27.8, 26.9, 26.3, 26.0. Reprocessing [C-010] gives 27.5, 29.0, 29.5, 27.3, 26.6, 25.8, 25.5.

**Literature.** -

**Alternatives.** Reading the curve by eye without the axis direction gives the stated trend.

**Standard practice.** -

**Strongest reading.** σT,max changes trend near TN, in the direction opposite to that stated; Hmin is as stated (nearly flat at 2-4 K).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b, Fig. S5c; C-010
- **Would settle it:** Correct the sentence and the axis.
- **Summary:** Hmin does that, but |σT,max| does the reverse: it rises from 28 to 30 below TN and falls to 26 above.

### D-07: Distinct mechanisms below and above TN

**Claim (verbatim).** "This indicates that distinct mechanisms are responsible for THE-related dips in these two temperature regions." (Sec. VI)

**Internal evidence.** The dip evolves continuously from 6 to 8 K (Fig. 4c), and its size is nearly equal there (−22.6, −22.3 µΩcm).

**Literature.** Ref. [15] draws a two-stage conclusion for EuCd2As2, where the sign of one component also changes [C-007]; that does not transfer by itself.

**Alternatives.** One mechanism tied to M(H) and spin disorder: disorder and canting scale peak near TN, and the field needed to polarise the moments grows above TN.

**Standard practice.** A test would need a quantity that differs between mechanisms.

**Strongest reading.** The temperature dependence changes character near TN.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, Fig. 4c; C-010
- **Would settle it:** A model for one mechanism fitted across TN and shown to fail.
- **Summary:** An extremum in amplitude and field scale near TN follows the magnetic order itself and does not require two mechanisms.

### D-08: Maximum Hall angle

**Check.** 29.5 (Ωcm)-1 / 1157 (Ωcm)-1 = 2.55% at 6 K from the deposited data [C-010], matching 2.6%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3b, Fig. S5c; C-010
- **Summary:** Reproduced from the raw data: about 2.5-2.6% at 6 K.

### D-09: Hall angle close to other compounds

**Claim (verbatim).** "the maximum Hall angle associated with the THE is about 1% in both EuCd2 As2 and EuZn2 Sb2 [15, 18], close to that we obtained for EuCd2 Sb2 ." (Sec. VI)

**Internal evidence.** 2.6% against about 1%.

**Literature.** Ref. [18] gives an unconventional Hall angle of 0.009 for EuZn2Sb2 [C-004]. A stated value for EuCd2As2 was not located in the text of Ref. [15] read.

**Alternatives.** -

**Standard practice.** -

**Strongest reading.** All three are of order a percent, well below the 20% of GdPtBi quoted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; C-004; C-007
- **Would settle it:** Say "same order of magnitude".
- **Summary:** 2.6% is about 2.6 times the quoted 1%: the same order, and far below 20%, but not close.

### D-10: Broadening and field shift of anomalies

**Check.** Fig. 4c shows dips broadening and moving from 1.1 T (8 K) to 2.3 T (15 K); below TN the minimum moves from 1.3 to 1.1 T. Ref. [15] [C-007] reports width increasing with T in the paramagnetic phase.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Fig. 5b; C-007
- **Summary:** Strong above TN and weaker but present below (1.3 to 1.1 T); Ref. [15] reports the broadening above TN for EuCd2As2.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-07
- Registry changes made in this phase: none
