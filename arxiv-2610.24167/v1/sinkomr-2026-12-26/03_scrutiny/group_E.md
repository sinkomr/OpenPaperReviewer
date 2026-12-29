# Group E: Solidification

### E-01: Thinning on freezing

**Check.** Fig. 3b shows about half a dozen of well over 100 points on or above the line; the shift also falls by far more than the 25 % higher solid permittivity could offset (Fig. 3a). [C-001] sees the same.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All but a few trials lie below the equal-thickness line.

### E-02: Thinning factor

**Check.** Read from Fig. 3b: typical solid values about 0.06, 0.3 and 1 µm at liquid 1, 10 and 50 µm. The points at 1 nm and at large liquid thickness are limited by resolution (B-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The bulk of Fig. 3b lies a factor of roughly 10 to 50 below equality and mostly above 20 nm.

### E-03: Weak correlation

**Check.** Fig. 3b shows it; no coefficient is quoted. [C-001] reports the same with r = 0.6 over 364 events.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A rising trend with wide scatter is evident, and [11] finds r = 0.6.

### E-04: Most precise range

**Claim (verbatim).** "for liquid films in the 1-10 µm range, where the thickness estimate is most precise" (IV, p. 4)

**Internal evidence.** The sentence contrasts 1-10 µm with t > 10 µm, and no liquid point in Fig. 3b lies below 0.8 µm: among the freezing data this decade is the better resolved one, up to a few µm. Change of Δf/Δfmax: 0.1 to 1 µm, 55 points; 1 to 10 µm, 35 points, of which 34 lie below 5 µm; 5 to 10 µm, 1.5 points (about 1 MHz). Relative precision δt/t is best near 0.7 µm and poor at 10 µm.

**Literature.** Not a literature question.

**Alternatives.** A larger frequency noise for thin films would be needed to reverse this, and none is reported.

**Standard practice.** P-13. (P-3, P-13)

**Strongest reading.** Among the liquid films frozen, those from 1 to a few µm are better determined than thicker ones; over the whole calibration, 0.1 to 3 µm is best.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Propagate the frequency noise and drift through the inversion and plot δt/t.
- **Summary:** True against thicker films, but Fig. 2b shows 5 to 10 µm poorly resolved and 0.1 to 1 µm better still.

### E-05: Order-of-magnitude solid spread

**Claim (verbatim).** "variations of the solid film thickness by approximately an order of magnitude" (Abstract; IV, VI)

**Internal evidence.** Fig. 3b: at liquid about 1 µm solid values run from 0.001 to 1.3 µm; at about 10 µm from 0.02 to 100 µm. Those extremes are isolated points: near 1 µm the cluster lies at about 0.02 to 0.1 µm, and over 1 to 10 µm most points lie within 1 to 1.5 decades. Section IV gives 'roughly an order of magnitude' for 1 to 10 µm and says thicker films span nearly the full range; the abstract and VI drop that restriction. No spread measure, trial count or exclusion rule is given. No point has liquid thickness below 0.8 µm, so regimes I and most of II, named as the central question, are not sampled.

**Literature.** [C-001] reports spreads of two orders for thin and nearly three for thick liquid films.

**Alternatives.** Resolution limits at both ends (B-03) inflate or clip some points.

**Standard practice.** P-10 and P-13. (P-9, P-10, P-13)

**Strongest reading.** Freezing gives solid thicknesses that vary by at least an order of magnitude at a given liquid thickness.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-001
- **Would settle it:** Quote a stated spread measure, such as central 68 % and 95 % of log thickness in liquid-thickness bins, with the number of trials.
- **Summary:** One order fits the bulk of 1 to 10 µm films, as section IV says; the abstract omits that thicker films scatter far more.

### E-06: Thick liquid films

**Claim (verbatim).** "thicker liquid films (t > 10 µm, for which sensitivity is also reduced) produce solid thicknesses spanning nearly the full observable range" (IV, p. 4)

**Internal evidence.** Fig. 2b changes by well under 1 % of Δfmax from 10 to 100 µm. Fig. 3b nevertheless places points across that decade, with long error bars on some.

**Literature.** Not a literature question.

**Alternatives.** Saturation noise.

**Standard practice.** 'Reduced' sensitivity is effectively none. (P-13)

**Strongest reading.** Nearly full liquid cells freeze to a very wide range of solid loading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3b
- **Would settle it:** Plot points beyond resolution as lower bounds.
- **Summary:** The solid spread is visible, but liquid values from 10 to 100 µm cannot be told apart.

### E-07: Cooling rate

**Claim (verbatim).** "Within our statistics, the two cooling rates yield similar distributions." (Fig. 3 caption; IV, VI)

**Internal evidence.** By eye the two colours overlap broadly; near 10 µm several 1 K/hr trials lie near equality with few 5 K/hr counterparts. Only a factor of five in rate.

**Literature.** [C-001] covers 1.8 to 42 K/hr.

**Alternatives.** A modest rate effect hidden in the scatter.

**Standard practice.** P-10. (P-10)

**Strongest reading.** No large rate effect is apparent between 1 and 5 K/hr.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Compare binned distributions of the two rates with counts and a two-sample test.
- **Summary:** The clouds overlap, but no counts or test are given and the two rates sample liquid thickness differently.

### E-08: Agreement with earlier work

**Claim (verbatim).** "The general spread of the distribution and lack of a strong influence of the different cooling rates is consistent with previous work [11]." (IV, p. 4)

**Internal evidence.** No quantitative comparison. The full scatter of Fig. 3b, two or more decades, is comparable with that of [11]; the difference is with this paper's 'order of magnitude' summary (E-05).

**Literature.** [C-001], read as arXiv:2511.20765v1 (published version not opened): 364 events, rates 0.03 to 0.7 K/min, two to nearly three orders of spread, r = 0.6; at high microwave power films come out consistently below 100 nm. No explicit test of rate dependence was found in the preprint.

**Alternatives.** Different drive power or geometry.

**Standard practice.** P-12: this paper does not give its drive power. (P-12)

**Strongest reading.** Both studies find freezing from the liquid stochastic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: IV
- **Would settle it:** State the drive power and compare spreads with one measure.
- **Summary:** The spread in Fig. 3b agrees with [11]; no rate-independence test was found there, and [11] finds drive power matters.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
