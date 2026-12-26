# Group C: Line-crossing extraction at one tuning

### C-01: uncertainty from the crossing cloud

**Claim (verbatim).** "The use of many LO-drive points also makes the crossing problem overdetermined, which allows us to estimate the uncertainty of the extracted input noise temperature from the distribution of pairwise intersections." (Sec. I)

**Internal evidence.** Fig. 3b shows 36 crossings spread over roughly -38 to -21 K about -30 K. Nine lines carry 18 power readings, so the 36 crossings are strongly correlated. Calculation: T*ij = -(bj - bi)/(mj - mi), so median T* is minus the median pairwise slope of b against m, which is the Theil-Sen line estimator. The cloud therefore measures how well nine (m, b) points lie on a line. It cannot see errors common to all lines: load temperatures, compression, gain-proportional mixer noise (C-02), or a change between sessions (E-03).

**Literature.** [C-003] offers an error estimate from the fit in an alternative formulation; its abstract was read.

**Alternatives.** The spread can be narrow while the value is biased.

**Standard practice.** An uncertainty budget with statistical and systematic terms (P-3, P-4), and repeats (P-17).

**Strongest reading.** The distribution is a diagnostic of concurrency and a measure of internal scatter at one tuning.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 4, Fig. 3b
- **Would settle it:** Repeated full sweeps (including reconnecting the loads) compared with the cloud spread, plus a systematic budget.
- **Summary:** The cloud measures internal scatter, not the uncertainty of TRF.

### C-02: what Fig. 4a shows

**Claim (verbatim).** "The linear dependence indicates that the pump-dependent change in intercept is mainly explained by the change in conversion gain, and not by a strong pump dependence of the additive output-noise term." (Sec. II-C)

**Internal evidence.** Fig. 4a is linear (refit of points read from the figure: slope 30.1 K, offset 7.9 K, residual sd 0.44 K). Linearity in m excludes a part of T0 + TIF that varies with pump other than in proportion to the gain. Any part proportional to Gmix is absorbed into the slope; Eq. 8 names one such term, T1/GRF. The test is at one LO and IF bin.

**Literature.** [C-005] states that the output noise of the mixer is not constant with LO power and that the extrapolation then becomes problematic. [11] is cited by the paper, which does not say its result bears on this.

**Alternatives.** Output noise that changes roughly in proportion to gain gives the same straight line and a larger slope.

**Standard practice.** Vary the RF attenuation independently of the LO, or model the mixer (P-19). [C-005] proposes an attenuator ahead of the mixer.

**Strongest reading.** No non-linear pump dependence is seen at this bin at the 0.5 K level. The paper states the remaining gain-proportional term itself (Eq. 8 and the sentence after it, Sec. II-C), so for this sentence the gap is a stated caveat; what the paper then draws from it is judged under C-03, E-01 and E-05.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 6-8, Fig. 4a; C-005
- **Would settle it:** The two-step attenuator measurement, or an independent calculation of Gmix and mixer output noise at each pump level.
- **Summary:** A gain-proportional output-noise term would leave the line straight.

### C-03: the "complementary checks"

**Claim (verbatim).** "The linearity of the calibrated intercept and the limited spread of TappRF,j support the robustness of the extracted TRF over the selected operating range." (Sec. II-C)

**Internal evidence.** Calculation: lines P = mi T + bi meet at (T*, P*) exactly when bi = P* - mi T*. So (a) b linear in m with slope -T* is the same statement as concurrency; dividing b and m by the constant kB KIF leaves the slope in kelvin unchanged, and subtracting TIF moves only the offset. (b) TappRF,i = (bi - P*)/mi is the residual of the same fit, using the P* from those lines. Refit of the Fig. 4a points: median of the 36 pairwise slopes 30.12 K, equal to the crossing value 30.1 K. The IF calibration cancels from the value.

**Literature.** Not needed.

**Alternatives.** Any bias in TRF passes unchanged through both checks.

**Standard practice.** A check must be able to fail for a reason the primary analysis cannot detect (P-12).

**Strongest reading.** The nine lines at this bin are concurrent to about ±1 K. That is a consistency result, seen three ways.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** C-02
- **Basis:** paper: Eqs. 4, 6-9, Fig. 4
- **Would settle it:** An independent measure of input noise or loss of the same front end.
- **Summary:** Both checks are algebraic restatements of the crossing, not independent tests.

### C-04: pump independence at this bin

**Check.** Fig. 4b shows 29.2-30.8 K over 43-85 µA about 30.1 K. It holds for the bin shown; see C-03 for what it cannot test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ±0.8 K over the nine pump settings at one bin.

### C-05: diagnosing invalid regions

**Claim (verbatim).** "These provide a diagnostic of the validity of the straight-line assumptions and help us to identify frequency regions or LO-drive ranges affected by mixer-output-noise variation, bias-point changes, or optical reflections." (Sec. I)

**Internal evidence.** No frequency region or pump range is identified as affected, and no rejection result is reported. The full set, including near-optimum and over-pumped points, is used, although Sec. I says the method "can be applied only in the low-LO range". The 325 GHz closure outlier is found by the closure, and its cause is not identified.

**Literature.** [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Show the crossing result against the pump subset used (P-19).

**Strongest reading.** The cloud could flag departures from concurrency; this is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Secs. I, II-A, II-D
- **Would settle it:** TRF recomputed on low-pump subsets across the band, with flagged regions.
- **Summary:** No affected region or pump range is ever identified.

### C-06: values at 305 GHz

**Claim (verbatim).** "At νLO = 305 GHz and for the 4–16 GHz IF range, the extracted TRF is between 30 and 35 K, with an overlap spread of approximately ±8 K." (Sec. II-D)

**Internal evidence.** The plotted line in Fig. 5a runs from about 26 to 37 K, mostly 28-34 K. The shading is typically about 20-43 K, somewhat wider than ±8 K.

**Literature.** Not needed.

**Alternatives.** The text may mean a smoothed or typical value.

**Standard practice.** Quote a median and spread with their definition (P-14).

**Strongest reading.** TRF is typically about 31 K with a spread of roughly ±10 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** The median, percentiles and definition of the spread.
- **Summary:** The plotted values run somewhat beyond the quoted range and spread.

### C-07: P* and the IF standing wave

**Claim (verbatim).** "P∗ is in the nW level and shows a standing-wave pattern versus IF frequency which is consistent with the measured IF noise temperature using the shot noise method." (Sec. II-D)

**Internal evidence.** Fig. 5b peaks near 5.3, 6.7, 8.1, 9.5, 11.0, 12.6, 14.2 GHz; the Fig. 2 TIF peaks are near 5.0, 6.3, 7.8, 9.2, 10.7, 12.3, 14.9 GHz. The period (about 1.5 GHz) agrees; most peaks are offset by about 0.3 GHz. P* = kB KIF (T0 + TIF) also carries the gain ripple. No overlay or quantitative comparison is given.

**Literature.** Not needed.

**Alternatives.** A common reflection length would give the same period in gain and noise.

**Standard practice.** Overlay P*/(kB KIF) on TIF (P-15).

**Strongest reading.** Same ripple period.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2 and 5b
- **Would settle it:** An overlay of P*/(kB KIF) - TIF against frequency.
- **Summary:** The periods match; a quantitative agreement is not shown.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
