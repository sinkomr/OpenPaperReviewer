# Phase 3: Group C, Sensitivity benchmark

### C-01: Jump at I_C

**Claim (verbatim).** "we observe a sudden jump in reflected voltage once ID = IC , i.e. the condition for the phase transition" (Sec. IV, Fig. 3(b))

**Internal evidence.** Step at V_GS ≈ 0.3825 V (±0.5 mV), where Fig. 3(a) reads about 32 nA. The falling edge near 0.387 V also sits at about 32 nA, not at the 22 nA retrapping current of Appendix B (see E-03); the sweep direction is not given.

**Literature.** None needed.

**Alternatives.** SET resistance varies smoothly with V_GS (Fig. 3(a)), so it cannot make the step alone.

**Standard practice.** Forward and backward sweeps would be normal for a hysteretic element (P-13).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b
- **Summary:** The -7.5 mV trace steps from about 5 to 33 mV where I_D reaches 32 nA.

### C-02: Sub-threshold tracking

**Check.** The blue magnitude peaks near 0.386 V with the current peak; the noise is visibly larger than structure finer than a few mV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b
- **Summary:** The -4.5 mV reflected signal has a smooth peak where the current does.

### C-03: Large-signal step

**Claim (verbatim).** "the previously mentioned abrupt decrease, corresponding to nearly an order-of-magnitude improvement in the sensitivity of the sensor" (Sec. IV, Fig. 3(c))

**Internal evidence.** Read ±15%: 2.6 µs at -5.5 mV, 0.38 µs at -6 mV (ratio 6.8); best below 2.6 µs, best above 0.20 µs (13); the named pair -4.5 / -7.5 mV gives 9.0 / 0.28 = 32. A log-linear fit to -4 to -5.5 mV (-0.48 decade/mV) predicts 1.5 µs at -6 mV, so the step exceeds the smooth trend about 4-fold.

**Literature.** None needed.

**Alternatives.** Part of the gain between widely separated biases is the ordinary bias dependence; the step at -6 mV is not.

**Standard practice.** No error bars or repeats (P-1, P-8). t_min itself is an extrapolation (C-11).

**Strongest reading.** A step of roughly 4- to 7-fold at threshold, about 10-fold best to best.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** t_min falls about 7-fold between -5.5 and -6 mV, and about 13-fold between the best points on either side.

### C-04: Attribution to the transition

**Claim (verbatim).** "is attributed to the phase transition, i.e. the sensor being operated in PTSET mode" (Sec. IV, p. 4)

**Internal evidence.** The onset bias matches the onset of I_D = I_C, and Fig. 3(b) shows the step directly.

**Literature.** None needed.

**Alternatives.** A change of rf settings between the two bias ranges could also step the data: the off-state IQ point differs between the -4.5 mV inset (2.34, 2.48 V) and the -7.5 mV inset (3.35, 1.11 V), about 1.7 V apart, against a signal of about 0.1 V, although the SET is off (≈3.5 nA) in both. The magnitudes are similar (3.41 and 3.53 V), so a demodulation phase change is one ordinary reading, which would leave SNR unchanged. The paper does not explain it. The jump within the single -7.5 mV sweep does not depend on this.

**Standard practice.** The same bias with the transition suppressed would isolate it (P-3).

**Strongest reading.** The transition produces the step; its exact factor relative to an ordinary SET at the same bias is not measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c
- **Would settle it:** t_min at the same V_DS, drive and settings with the film held in one state.
- **Summary:** The step in t_min coincides with the current first reaching I_C and with the jump in Fig. 3(b).

### C-05: Small-signal gain

**Claim (verbatim).** "For VDS ≲ −6 mV, tmin decreases abruptly, displaying a sensitivity enhancement of nearly two orders of magnitude." (Sec. IV, Fig. 3(d))

**Internal evidence.** Read ±15%: best below threshold 59 µs, typical above 0.6 µs (ratio ≈ 100); -4.5 / -7.5 mV gives ≈ 180. In Fig. 3(b) the two small-signal points at -7.5 mV are one below and one above the step (≈5 and ≈33 mV), so the "small" gate shift produces almost the full large signal: t_min is within about a factor 2 of the large-signal value.

**Literature.** None needed.

**Alternatives.** Any threshold detector gives a large response to a small input placed across its threshold; away from it the response reverts to the smooth slope or saturates.

**Standard practice.** The response against operating-point offset and signal size, with threshold noise and drift, is what a user needs; none is shown. How the two points were picked at each V_DS is not stated.

**Reply for the authors.** Sec. IV defines the small-signal points and Fig. 3(b) draws them across the step; a threshold detector is meant to be operated there (Sec. I), and the sub-threshold comparator is likewise read at its steepest point. The claim as written is that measurement. Response against offset and signal size is a further characterisation, noted here without lowering the verdict; the choice of comparator is judged in C-06.

**Strongest reading.** About 100-fold lower t_min than the best sub-threshold bias, for a 467 µV shift placed across the threshold.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3d; Sec. IV
- **Summary:** About 100-fold lower t_min is measured, for a static 467 µV step placed across the threshold.

### C-06: Headline improvement

**Claim (verbatim).** "We demonstrate improvements in sensitivity of one and two orders of magnitude over conventional rfSETs in the large- and small-signal regimes, respectively." (Abstract)

**Internal evidence.** The "conventional rfSET" is the same circuit at |V_DS| < 6 mV in 0.6 T, where Sec. III says the resonator is substantially undercoupled. The ratios hold for that comparison (C-03, C-05). Sec. V itself says an rfSET is best near β = 1, which this comparator is not.

**Literature.** The authors' earlier zero-field rfSET with the same C_C and C reports t_min of about 2 ns at -100 dBm input (about 3 ns at -102 dBm) and lower at higher power (its Fig. 4(c)) [C-001]; the best PTSET point here is about 200 ns. Different cooldown and film state, so this is a scale, not a controlled comparison.

**Alternatives.** The gain may partly reflect how poor the in-field rfSET is.

**Standard practice.** Benchmark against the rfSET at its own best field, bias, frequency and power (P-12).

**Strongest reading.** One and two orders of magnitude over the same device operated below threshold at 0.6 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV, Fig. 3c-d, Sec. III; C-001
- **Would settle it:** t_min of this device as an optimised zero-field rfSET next to the PTSET optimum.
- **Summary:** The comparator is the same detuned device below threshold at 0.6 T, not a tuned conventional rfSET.

### C-07: Gradual decrease

**Check.** A larger conductance swing at larger bias gives a larger reflected signal; this is ordinary. Ref. [27] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b
- **Summary:** Signal grows with bias current as expected; the cited work was not opened.

### C-08: Saturation above threshold

**Check.** Values scatter by about a factor 2-3 with no trend from -6 to -11 mV; no error bars show whether the scatter is noise or drift (P-1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, 3d
- **Summary:** The points above -6 mV scatter without trend.

### C-09: IQ separation

**Check.** Separations read from the insets: large signal ≈0.093 vs ≈0.024 V (3.9×), small ≈0.071 vs ≈0.010 V (6.9×), readings ±0.003 V. The claim holds as a statement about ratios; its use is limited by C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c-d insets
- **Summary:** The separation ratio between PTSET and rfSET is larger for the small signal.

### C-10: Normal-regime rate

**Check.** No transconductance or peak width against V_DS is shown, and the large-signal measurement does not use the slope. "Smaller rate" has no stated comparator.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Peak width and height against V_DS.
- **Summary:** No peak width or transconductance analysis is given.

### C-11: Sensitivity metric

**Claim (verbatim).** "we use the metric of the minimum integration time (tmin ), i.e. the integration time (tint ) needed to resolve, with a power signal-to-noise ratio (SNR) of 1, a charge sensing event" (Sec. IV, Eqs. 2-3)

**Internal evidence.** SNR at 637 µs for t_min = 0.28 µs is about 2300. Writing t_min = t_int/SNR assumes SNR ∝ t_int down to t_min; no SNR-versus-t_int data are shown. The blob statistics and number of repeats are not given.

**Literature.** The definition is standard [C-002]. The authors' earlier study measured SNR against integration time from 4 ns upwards and extrapolated from there [C-001].

**Alternatives.** Drift or low-frequency noise breaks the scaling; a finite resonator ring-up, switching or recovery time sets a floor the extrapolation cannot see.

**Standard practice.** P-10, P-13.

**Reply for the authors.** Both modes are measured at the same 637 µs, so the quoted ratios are ratios of measured SNR and do not depend on the extrapolation; the abstract quotes no absolute time, and Sec. VI says switching and recovery times were not resolved.

**Strongest reading.** An equivalent t_min computed at 637 µs; useful for ratios under white noise, not a demonstrated resolving time of 0.2-0.6 µs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. 3c; C-001; C-002
- **Would settle it:** SNR against t_int down to sub-µs, with pulsed gate steps.
- **Summary:** Absolute t_min is extrapolated from one 637 µs integration, about 1000-3000 times longer; the ratios do not depend on this.

## Group C summary

- Verdicts: 8 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-05, C-06
- Registry changes made in this phase: none
