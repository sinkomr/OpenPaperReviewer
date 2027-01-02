# Group D: Controls and bias dependence

### D-01: most prominent near the DP

**Claim (verbatim).** "The edge-enhanced current is most prominent for biases near the Dirac point" (Abstract)

**Internal evidence.** As a ratio (Fig. 4b,c) the contrast peaks at -80 mV: 1.24, 1.37, 1.46, 1.30. The absolute edge excess is (ratio - 1) × ΔIterrace, with ΔIterrace = (ΔIterrace/I) × I from Fig. 4d and the caption setpoints: -200 mV: 4.95e-3 × 300 pA = 1.49 pA, excess 0.24 × 1.49 = 0.36 pA. -80 mV: 1.9e-3 × 149 pA = 0.28 pA (matches Supp. Fig. 4 at 0.15 mJ/cm2), excess 0.46 × 0.28 = 0.13 pA. So the edge-enhanced current is about 2.7 times larger at -200 mV than near the DP. Per setpoint current it is also larger at -200 mV (1.2e-3 against 0.87e-3). The ratio peaks near the DP because the terrace denominator is small there.

**Literature.** Not needed.

**Alternatives.** The ratio peak can come from the terrace LDOS minimum at the DP (Fig. 1f) together with the static edge peak.

**Standard practice.** Report absolute edge-minus-terrace values with uncertainties beside the ratio (P-2, P-5). One sample, one edge for the main bias series; Supp. Fig. 9c repeats the same S3 step.

**Strongest reading.** The relative edge contrast, ΔIedge/ΔIterrace, is largest near the DP; the absolute edge-enhanced current is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d and caption; Supp. Fig. 4
- **Would settle it:** Absolute ΔI edge and terrace against bias at constant tip height (the data already taken).
- **Summary:** True of the ratio only; absolute excess is largest at -200 mV.

### D-02: absent in trivial compound

**Claim (verbatim).** "is completely absent in the topologically trivial (x=0.1) compound" (Abstract)

**Internal evidence.** Fig. 3c,d: one odd step of one x = 0.1 sample, at -110 mV only, flat within about ±8% against 45% on S1. The terrace signal is 0.75 pA against about 3.8 pA on S1 at the same setpoint and fluence, and the map is visibly noisier.

**Literature.** No outside source bears on it.

**Alternatives.** A different tip or junction state; the single bias missing an enhancement (on TCI samples the ratio varies from 1.0 to 1.5 with bias); signal below an additive noise level.

**Standard practice.** Several trivial edges and a bias series, ideally with the same tip (P-3, P-8).

**Strongest reading.** No edge enhancement above about 10% at one odd step of x = 0.1 at -110 mV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Bias series on several x = 0.1 steps.
- **Summary:** Shown at one step and one bias, not completely.

### D-03: not geometric

**Claim (verbatim).** "This comparison shows that the edge enhanced ∆I is not due to a geometric effect." (p. 5)

**Internal evidence.** The comparison is between samples S1 and S2, at different bias (-75 and -110 mV) and with a fivefold difference in ΔI level. ΔI/I differs more between nominally equal x = 0.3 samples as well (S1 about 1.9%, S3 about 0.19% at -80 mV), so junction and tip state matter. No tip-height or tip-change control is shown.

**Literature.** Delay-time modulation [C-009] removes average thermal load, not static geometry effects.

**Alternatives.** The paper means laser-field enhancement at the step (p. 5), which the equal-height S2 step tests directly. That enhancement also depends on the tip apex; a step-height geometry is the same in S1 and S2, which argues against a purely topographic cause. Static LDOS at the step and feedback-set tip height are not excluded by this comparison.

**Standard practice.** Same-tip control, several bias values (P-3, P-4).

**Strongest reading.** A purely height-step geometric cause is unlikely, given no contrast on the x = 0.1 step; geometric or electronic causes not tied to topology are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 3
- **Would settle it:** Trivial and TCI steps measured with one tip over the same bias range.
- **Summary:** One cross-sample control makes geometry unlikely, not excluded.

### D-04: related to edge states

**Claim (verbatim).** "indicating that that it is related to the presence of the edge states." (Abstract)

**Internal evidence.** Support: no contrast on one trivial step (D-02) and a ratio peak where the static edge peak is (D-01). Against a specifically topological link: the even step, which lacks the DP-confined mode, shows as much contrast or more in Supp. Fig. 9d than the odd step in 9c at all five biases (1.35, 1.47, 1.60, 1.53, 1.37 against 1.28, 1.42, 1.52, 1.32, 1.11) and peaks at the same -80 mV; on S4 the two are comparable (1.78 odd, 1.62 even). The absolute excess peaks away from the DP (D-01). The main text does not report the even-step result.

**Literature.** Sessi et al. [C-001] see no even-step spectral enhancement; Iaia et al. [C-002] see one, topologically unprotected. On either reading the even-step contrast is not explained by the protected mode.

**Alternatives.** Any step-localized LDOS, trivial or not, changes the tunnelling nonlinearity and would raise ΔI; no carrier transport is needed.

**Standard practice.** Compare ΔI contrast with static dI/dV contrast on the same edges at the same biases (P-4, P-12).

**Strongest reading.** At x = 0.3 both step types show a bias-dependent ΔI contrast that may follow step-localized states; a link to the topological edge mode in particular is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 9b-d; Fig. 4; C-001; C-002
- **Would settle it:** Static dI/dV and ΔI on the same odd and even steps, TCI and trivial, with one tip.
- **Summary:** Even steps give equal or larger contrast, so topology is not singled out.

### D-05: plotted edge maximum

**Claim (verbatim).** "The maximum of ΔI on the edge (ΔIedge) divided by the terrace level" (Fig. 4c caption)

**Internal evidence.** The caption says the plotted value is the maximum on the edge. Maxima read from Fig. 4b: 1.28, 1.42, 1.51, 1.32, 1.10. Plotted: 1.24, 1.37, 1.46, 1.30, 0.97, which match the mean of two edge features, not the maximum; at +40 mV the mean combines a bump (1.10) and a dip (0.77). Supp. Fig. 9c, same sample and odd step, plots 1.11 at +40 mV.

**Literature.** Not needed.

**Alternatives.** The two-maxima average of Supp. Fig. 4 applied here without saying so.

**Standard practice.** State the region and statistic (P-5, P-7).

**Strongest reading.** The plotted statistic peaks at -80 mV under either definition; it is not the maximum, and it does not convey the 23% suppression at +40 mV seen in Fig. 4b. The near-DP maximum is judged under D-01.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c; Supp. Fig. 9c; Supp. Fig. 4 caption
- **Would settle it:** The exact region and statistic used.
- **Summary:** Fig. 4c values are not the maxima; +40 mV differs from Supp. Fig. 9c.

### D-06: terrace current vs bias

**Check.** Fig. 4d: 1.68, 1.76, 1.9 (x10^-3) at +40, -60, -80 mV, then 2.4 and 4.95 below. Only five biases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Summary:** Trend as plotted.

### D-07: Dirac point of S3

**Claim (verbatim).** "another TCI sample S3 (x=0.3) with the DP at -80meV" (p. 5)

**Internal evidence.** No spectrum of S3 is shown; Fig. 4a is topography and ΔI maps.

**Literature.** DP values in the literature vary with sample: -75 meV [C-001], about -90 mV [C-002].

**Alternatives.** Sample-to-sample doping shifts.

**Standard practice.** dI/dV on S3 (P-12).

**Strongest reading.** Not testable from the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; Fig. 4a
- **Would settle it:** The dI/dV spectrum of S3.
- **Summary:** No S3 spectrum shown.

### D-08: bulk-gap enhancement, both steps

**Claim (verbatim).** "Both show larger enhancements within the bulk gap where edge modes reside and provide extra local density of states compared to the terrace." (Supp. Fig. 9 caption)

**Internal evidence.** Supp. Fig. 9c,d peak at -80 mV, with larger values at -100 to -60 mV than at -200 and +40 mV. The even step stays at 1.35 to 1.37 at those ends. No LDOS of the even step is shown, and the bulk gap edges are not marked.

**Literature.** Sessi et al. [C-001] find even-step spectra like the terrace.

**Alternatives.** Terrace LDOS minimum raising the ratio (D-01).

**Standard practice.** dI/dV on these steps (P-12).

**Strongest reading.** Both step types show their largest ratio at -80 mV; extra edge LDOS as the reason is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 9c,d; C-001
- **Would settle it:** dI/dV across both steps of S3.
- **Summary:** Ratio pattern shown; edge LDOS not measured.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Registry changes made in this phase: none
