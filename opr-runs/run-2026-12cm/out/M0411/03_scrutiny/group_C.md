# Group C: USANS modelling of the gels

### C-01: Fractal model describes the low-q scattering

**Claim (verbatim).** "the fractal scaling at low-q (scattering vectors), due to aggregation of CM, extracted from the USANS at the longest timescales is described by a power-law density-density correlation function" (Abstract; Fig. 4)

**Check.** Digitized from Fig. 4: both fits follow the data closely at low q. For q ≤ 4e-3 Å^-1 data and fit agree to within about 12 %, over more than two decades of intensity. The enzyme fit is somewhat steeper than the data between 1e-4 and 1e-3 Å^-1 (-1.35 against -1.22) and falls below them at high q, by a factor of about 2.4 at 0.011 Å^-1; that is outside the low-q range the sentence speaks of. The sentence concerns the longest timescales measured, so it does not itself require equilibrium (see B-04). No residuals or goodness of fit are given, and the parameter values are judged under A-04 and C-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Sec. 3.1
- **Summary:** The Teixeira form follows the low-q power law and roll-off of the latest curves; fit statistics are not given.

### C-02: Fitted fractal dimensions near 2.5

**Claim (verbatim).** "Please note that the 𝐷𝐷𝐹𝐹 values are ~ 2.5" (Sec. 3.1; second Table 3)

**Check.** The sentence goes on to say the log I slope is the I_slit slope plus 1. The fitted slope depends on the window: -1.32 (acid) and -1.22 (enzyme) over 1e-4 to 1e-3 Å^-1, -1.51 and -1.38 over 2e-4 to 2e-3, so the rule gives 2.2 to 2.5 and does not settle the value. I refitted the digitized points with R = 495 Å median, free scale and the width fixed. Over q < 2e-3 Å^-1, σ = 0.38, 0.45, 0.53 give acid D_F = 2.53, 2.50, 2.40 and enzyme 2.40, 2.36, 2.24; over the whole range 2.54, 2.39, 2.11 and 2.29, 2.10, 1.76, with worse residuals. So 2.5 is reachable, but the defensible statement is D_F ≈ 2.2-2.5 for these curves. The refit is my reconstruction, unweighted, without background, from digitized points.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: second Table 3; paper: Fig. 4
- **Would settle it:** Joint fit with width and R constrained by the sol data, covariance reported, and a sensitivity scan over width and q range.
- **Summary:** The value depends on the unreported size width; the quoted ±0.01 is not a realistic uncertainty.

### C-03: RLCA-like kinetics from D_F > 2

**Claim (verbatim).** "indicating that both the coagulation processes follow RLCA-like kinetics, which is consistent with the work of others." (Sec. 3.1)

**Check.** Reaction-limited aggregates of model colloids have D_F near 2.05-2.1 [C-007], so a value of 2.5 is evidence against a plain RLCA cluster, or for later restructuring, interpenetration or a model effect. No aggregation kinetics are analysed. Reference 5's abstract supports an RLCA-like simulation for acid milk gels at early times [C-005]; reference 6's abstract describes swollen randomly-branched-polymer behaviour and does not mention RLCA [C-006].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: second Table 3; C-007; C-006
- **Would settle it:** Cluster-growth kinetics (size against time) and a D_F measured before gelation.
- **Summary:** D_F above 2 does not identify RLCA; 2.5 is well above the usual RLCA value near 2.1.

### C-04: D_F constant from early to late times

**Claim (verbatim).** "the fractal dimension here does not vary, within the error bar, between 1 or 2 hours of skim milk coagulation and a much longer time" (Sec. 3.1)

**Check.** Table 3 gives one value per gel, from the final curve. Figs. 3 and 4 show no fits to the 1-2 h or 2-4 h curves. The statement is used to conclude that there is no further rearrangement at network scale.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: second Table 3; paper: Fig. 3
- **Would settle it:** A table of D_F and ξ with uncertainties against time for both series.
- **Summary:** No D_F is reported for any curve earlier than the final one.

### C-05: ξ about 1 µm, acid slightly larger

**Claim (verbatim).** "Within the error bars 𝜉𝜉 for the acid gel is slightly larger than that of the enzyme gel." (Sec. 3.1; second Table 3)

**Check.** 9622 ± 270 minus 8102 ± 207 Å is 1520 Å with combined error 341 Å, 4.5σ. But ξ is at the edge of the q range (1/ξ ≈ 1e-4 Å^-1, lowest q 4e-5) and depends on the width assumption (about 8100-10300 Å for acid in my refits with σ 0.38-0.45), and there is one gel of each type.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: second Table 3
- **Would settle it:** Replicate gels and an uncertainty that includes the model assumptions.
- **Summary:** The quoted errors make the difference about 4 standard errors, not within them; the errors omit model uncertainty.

### C-06: Acid gel has bigger clusters and pores

**Claim (verbatim).** "this indicates that acid coagulation builds a gel with bigger clusters, larger pores and a more extended network." (Sec. 3.1)

**Check.** No pore-size measurement or imaging is presented, and the acid and enzyme curves analysed differ in age (> 22 h against > 7 h).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: second Table 3
- **Would settle it:** Imaging (confocal or cryo-EM) at matched gel age, or replicate (U)SANS.
- **Summary:** A 19 % difference in one fitted cutoff length, from one gel each, does not measure pore size.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05
- Registry changes made in this phase: none
