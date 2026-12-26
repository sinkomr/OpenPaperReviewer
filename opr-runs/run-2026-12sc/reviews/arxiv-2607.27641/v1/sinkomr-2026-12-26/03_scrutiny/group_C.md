# Phase 3: Group C, Current and temperature dependence

### C-01: Cubic dependence below a threshold

**Claim (verbatim).** "The third-harmonic longitudinal voltage (V∥3ω) exhibits a clear cubic dependence on excitation current below a threshold" (abstract, p.1)

**Internal evidence.** Vector data of Fig. 2(a) at 0.25 K: the local exponent d ln V/d ln I is 4.5 (1.5–2 µA), 3.1, 2.8, 2.4 and 1.7 (3.5–4 µA). V/I³ is 1.9 at 1.5 µA, then 3.0, 3.05, 2.9, 2.7, 2.25 ×10¹⁸ µV/A³ at 2–4 µA; it is near constant only about its maximum, 2–3 µA. At 2 K V/I³ falls from 0.33 to 0.19 between 2 and 4 µA. Fig. 2(b) spans only I = 1.6–3.0 µA, and linear V against I³ there does not test the exponent. Fig. 2(c) starts near 2 µA. Figs. 1(d) and 3(c) give V/I³ ≈ 12–14, 8.3, 3.6, 1.4 at 1, 2, 3.5, 5 µA: a monotonic fall with no plateau (figures/harmonic_consistency.png).

**Literature.** The harmonic relations V3ω ∝ I³ hold in the weak-nonlinearity limit [C-002].

**Alternatives.** A smooth S-shaped crossover from a small to a large resistance gives V/I³ a broad maximum, which looks cubic over a narrow window.

**Standard practice.** A power law is normally shown on log axes over a decade, with V3ω much smaller than V1ω (P-13). Here V3ω/V1ω is about 0.2.

**Strongest reading.** In one set of sweeps, V/I³ varies little between about 2 and 3 µA for T ≤ 1.4 K. That is the top of a broad maximum, not a cubic law below a threshold; no narrower form of the claim survives.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1(c),(d), 2(a)–(c), 3(c),(d)
- **Would settle it:** Log–log V3ω(I) over at least a decade in current, for every data set, showing a slope of 3 below the threshold.
- **Summary:** The local exponent sweeps through 3 rather than holding it, and other figures show no cubic range at all.

### C-02: Temperature dependence of the signal

**Check.** Vector data at 3 µA: 79, 51, 25, 6.7 and 1.0 µV at 0.25, 1, 1.4, 2 and 3 K. 'Vanishes entirely' is to be read as below about 1 µV at low current; at 15 µA the 3 K trace still reads 12.7 µV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a),(c)
- **Summary:** The ordering 0.25 > 1 > 1.4 > 2 > 3 K holds; at 3 K the low-current signal is about 1 µV or less.

### C-03: Alpha is roughly constant at low current

**Claim (verbatim).** "α remains comparably large in the low-current regime, fluctuating around a characteristic value, α∗, before decreasing rapidly as the excitation current increases further" (results, p.2–3; Fig. 2(c))

**Internal evidence.** Fig. 2(c) at 0.25 K: 2.98–3.05 from 2 to 3 µA, but 1.9 at 1.5 µA from Fig. 2(a) (outside the plotted range). Figs. 1(d), 3(c): 8.3 at 2 µA and 3.6 at 3.5 µA. At 1 K, α varies from 1.55 to 1.9 inside the shaded box.

**Literature.** Not applicable.

**Alternatives.** Different sweeps may have had different conditions; none are stated.

**Standard practice.** Show the full current range and reconcile data sets.

**Strongest reading.** Within the Fig. 2 sweeps α has a broad maximum near 2–3 µA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Figs. 1(d), 2(a),(c), 3(c)
- **Would settle it:** α(I) from the lowest current with signal above noise, for all data sets, on one plot.
- **Summary:** From 2 to 3.5 µA, Fig. 1(d) and 3(c) data give an α that falls from 8.5 to 3.6, where Fig. 2(c) changes by about 10%.

### C-04: Temperature dependence of alpha star

**Claim (verbatim).** "The third-order nonlinear coefficient α∗ decreases approximately linearly with increasing temperature and extrapolates to zero at a characteristic temperature T∗ ≈ 2.1 K" (results, p.3; Fig. 2(d))

**Internal evidence.** Fig. 2(d) points (3.0, 2.25, 1.76, 0.92, 0.27 at 0.25–2 K) lie near a line reaching zero near 2.1 K. At 2 K there is no plateau (0.33→0.19), and at 3 K α at 2 µA is still 0.09, so zero at 2.1 K is an extrapolation only. The 0.5 K point has no curve in Figs. 2(a)–(c). Error bars (±0.05–0.15) are far smaller than the change of α across a window.

**Literature.** Not applicable.

**Alternatives.** A signal following the temperature dependence of the I–V curvature gives the same trend.

**Standard practice.** Fit residuals and window-dependence (P-6).

**Strongest reading.** The size of the third harmonic at fixed low current falls smoothly with temperature and is small above about 2 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 2(c),(d)
- **Would settle it:** α* from a fit window shown at each temperature, or a fit-independent measure such as V3ω at fixed current.
- **Summary:** The plotted points fall roughly linearly, but α* is not a well-defined coefficient.

### C-05: Match to onset temperature

**Claim (verbatim).** "T∗ ≈ 2.1 K, which closely matches the onset temperature of the percolative SC transition determined independently from the linear transport measurements" (results, p.3)

**Internal evidence.** Fig. 1(b): R/R0 = 0.91 at 2 K, 0.93 at 2.1 K, 0.99 at 3 K. The text also says the transition appears below 3 K. A 'match' to 2.1 K therefore depends on an unstated criterion.

**Literature.** Not applicable.

**Alternatives.** Any nonlinearity tied to the resistance drop would vanish in the same range.

**Standard practice.** State the criterion.

**Strongest reading.** The third harmonic becomes small in the same temperature range where the resistance has recovered most of its normal value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Would settle it:** A stated onset criterion with its value and uncertainty.
- **Summary:** No onset value or criterion is given for Fig. 1(b).

### C-06: I star decreases with temperature

**Check.** I* ≈ 3.28, 3.12, 3.02, 2.76 µA at 0.25, 1, 1.4, 2 K with error bars near ±0.15 µA. The end points differ by more than the errors. The paper itself says I* is only a descriptor of the fit range; given C-01, its physical meaning is weak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Summary:** I* falls from about 3.3 to 2.8 µA, more than its end-point error bars.

### C-07: I star close to the dV/dI peak

**Claim (verbatim).** "the extracted I∗ is also close to the current scale at which a peak appears in the differential resistance (dV /dI) measured at base temperature" (results, p.3)

**Internal evidence.** Not shown. The paper states I* is not used as an independent measure of superconductivity.

**Literature.** Not applicable.

**Alternatives.** A dV/dI peak marks the steepest part of the I–V, which alone would set the current scale of V3ω.

**Standard practice.** Show the data.

**Strongest reading.** No conclusion depends on it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3; ref. [42]
- **Would settle it:** Fig. S11.
- **Summary:** The dV/dI data are only in the supplement.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
