# Group B: phase stiffness and critical temperature

Checks marked "reanalysis" used the cooling-sweep time traces from the released data [C-010], with the released background-subtraction procedure re-implemented. Peak ρs0 values reproduce (18.6, 18.6, 17.1, 10.5, 12.0, 9.9 K).

### B-01: shape of ρs(T)

**Check.** Figs. 2, 4a and S9–S14 show the plateau and quasi-linear fall for all arrays. The end of the fall has a rounded tail.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly shown.

### B-02: no clear BKT jump

**Check.** ρs(T) crosses (2/π)T smoothly in Figs. 3a and 4a. The paper's Fig. S5 shows that finite size and the two-loop method broaden but keep a visible jump for uniform coupling; the paper makes no claim that the transition is absent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No jump is visible.

### B-03: definition of Tc,φ

**Claim (verbatim).** "Tc,φ (×): onset of diamagnetic response, defined as the highest temperature for which ρs > 0.1 K." (Fig. 4 caption)

**Internal evidence.** True for b = 200 nm. The released code for b = 400 nm sets the threshold to 0.2 K, and that array enters Figs. 3c, 9 and S16 [C-010]; the paper does not say so.

**Literature.** Not needed.

**Alternatives.** A fixed absolute threshold is 0.5% of ρs0 at the top of the range and about 100% at the bottom. The points near ρs0 ≈ 0.1 K with Tc,φ ≈ 0.1–0.2 K, which the text attributes to thermal fluctuations and inhomogeneity, are set partly by this threshold.

**Standard practice.** P-9: show the result for other thresholds.

**Strongest reading.** The definition holds for five arrays. Reanalysis: using 0.1 K for b = 400 nm too changes the pooled α from 0.305 to 0.300.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption; C-010
- **Would settle it:** State the per-array thresholds and show the fit for a relative threshold.
- **Summary:** One array uses 0.2 K; the effect on the exponent is negligible.

### B-04: T* falls with ρs0

**Claim (verbatim).** "The crossover temperature is negatively correlated with the zero-temperature phase stiffness and normal state conductivity (not shown)." (Fig. S15)

**Internal evidence.** Fig. S15 shows the trend. T* is where ρs departs by 0.2 K from a low-temperature linear fit: 1% of ρs0 at 18 K and 20% at 1 K, which by itself raises T* at small ρs0.

**Literature.** Not needed.

**Alternatives.** Reanalysis with departure by 5% of ρs0, ρs0 > 3 K: correlation coefficients are −0.48, −0.71, −0.86, +0.17, +0.55, −0.14 for b = 150 to 500 nm.

**Standard practice.** P-9: a scale-free definition.

**Strongest reading.** T* falls with ρs0 in the 150, 200 and 250 nm arrays; no consistent trend for 300, 400 and 500 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S15, p. S13; C-010
- **Would settle it:** T* from a relative criterion with uncertainties.
- **Summary:** The trend holds in three arrays once the threshold scales with ρs0.

### B-05: sublinear scaling Tc,φ ∝ ρs0^0.3

**Claim (verbatim).** "…scaling approximately as Tc,φ ∝ ρ0.3 s0 ." (Abstract)

**Internal evidence.** Figs. 3c, 9, S16; pooled α = 0.294(6); per-array 0.24–0.31. The paper says the data deviate at the lowest ρs0 and calls the law approximate.

**Literature.** No external benchmark needed for an empirical fit.

**Alternatives.** Threshold artefact: reanalysis with absolute thresholds 0.02–0.3 K and relative thresholds 1–10% gives pooled α between 0.24 and 0.33. A common multiplicative calibration error changes T0, not α; per-array errors add scatter.

**Standard practice.** P-4, P-9: the quoted ±0.006 is a fit error only; the definition dependence is several times larger.

**Strongest reading.** The claim as written: a strongly sublinear law with exponent about 0.25–0.33 from about 0.5 to 19 K (1.6 decades), with data spanning more than two decades.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 9; C-010
- **Summary:** Reproduced from the released data and robust to the onset definition.

### B-06: per-array fit summary

**Check.** From the Fig. 9 labels: mean α = 0.279 (s.d. 0.026), mean T0 = 0.588 K (s.d. 0.087 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed.

### B-07: Tc,φ follows ρs0, not σN

**Claim (verbatim).** "Tc,φ is primarily related to ρs0 rather than to σN" (p. 8)

**Internal evidence.** The paper shows the collapse against ρs0 but no plot of Tc,φ against σN.

**Literature.** Not needed.

**Alternatives.** Both could track density equally. The two branches of Fig. 3b separate them. Reanalysis at equal σN for b = 200 nm (σN = 3.3 per kΩ): above the peak ρs0 = 11.5 K, Tc,φ = 1.36 K; below it ρs0 = 15.6 K, Tc,φ = 1.46 K. Ratio 1.07 against (15.6/11.5)^0.3 = 1.10. b = 300 nm behaves the same way.

**Standard practice.** P-7.

**Strongest reading.** The claim as written, for the two arrays with complete transport characterization.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-010
- **Summary:** The released data confirm it; a panel showing this would strengthen the paper.

### B-08: σN changes something besides EJ

**Check.** Fig. 3b shows two branches well outside the common calibration error. The "other parameter" could be classical, for example gate- and subband-dependent interface coupling γB, which Eq. 2 holds fixed; the sentence as written does not exclude that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The non-single-valued relation implies a second parameter, not necessarily fluctuations.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
