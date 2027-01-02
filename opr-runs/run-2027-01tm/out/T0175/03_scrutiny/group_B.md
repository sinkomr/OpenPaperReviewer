# Phase 3: Group B, Patterning conditions

### B-01: Pulses write and erase patterns

**Claim (verbatim).** "current pulses applied via scanning tunneling microscopy can both write and erase persistent nanometer-scale patterns on the surface of WTe2" (Abstract)

**Internal evidence.** Fig. 1b shows many copies of one four-lobed motif; Fig. 1f records sweeps that did and did not produce patterns; Fig. 4 shows one pattern present and, after modulation, absent, with the same two contaminants as position markers. The pattern survives later imaging and, in Fig. 2, spectroscopy mapping.

**Literature.** No conflicting work was found. Tip-pulse modification of WTe2 surfaces is not new in itself; this claim is about a reversible one.

**Alternatives.** Deposition from the tip or creation of defects could also leave patterns. The clean lattice after erasure in Fig. 4c argues against missing atoms or a deposit, for that one site.

**Standard practice.** An image of the area before writing is not shown (Fig. 4 has only a text box, 'No pattern'), and the number of attempts, sites and tips is not stated (P-4, P-9). These are notes. 'Persistent' is supported over the time of the measurements at 4.2 K; no retention time or temperature dependence is given.

**Strongest reading.** Patterns can be written, and at least one base pattern can be erased, at 4.2 K, and they last through subsequent measurement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1f, 4
- **Summary:** Patterns with a reproducible motif follow high-bias sweeps and one was removed; retention time is not given.

### B-02: Base patterns and patches

**Check.** The four-lobed motif of Fig. 1d recurs with one orientation in Fig. 1b and overlaps into patches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** The repeated motif and its merging are visible.

### B-03: Current plus field

**Claim (verbatim).** "the patterns arise from the combined effect of high currents and elevated electric fields" (Sec. III.A, p. 2)

**Internal evidence.** Fig. 1f: 0.3 V at 32 nA and 1 V at 2.5 nA both fail; 1 V at 9 to 40 nA succeeds. So neither current nor bias alone is enough in the tested ranges.

**Literature.** None needed beyond the paper.

**Alternatives.** (Calculation) P = Imax·|Vs| from Fig. 5. Successes: 3.8 V × 2.2 nA = 8.4 nW; 1 V × 9 nA = 9 nW; 1.1 V × 16 nA = 18 nW; 1 V × 40 nA = 40 nW. Failures: at most 3.8 V × 2.35 nA = 8.9 nW and 0.3 V × 32 nA = 9.6 nW. A single power threshold near 9 nW sorts the trials to within the overlap that the paper calls stochastic (reading uncertainty about 10 %). Electron energy (eVs), which the field E = V/z tracks here, is another candidate. Neither is discussed.

**Standard practice.** A mechanism claim needs the variables varied independently (P-13). Here z changes only through the setpoint, which is not listed.

**Strongest reading.** Pattern creation needs a sufficiently large bias and current together; which physical quantity sets the threshold is open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1f, 5; App. B
- **Would settle it:** Sweeps at fixed bias with the tip height varied over a wide range, and at fixed height with bias varied.
- **Summary:** The map shows that both bias and current matter; it does not single out electric field as the second variable.

### B-04: Field threshold

**Claim (verbatim).** "An electric-field threshold of |E| ∼ 1 V nm−1 must be exceeded for pattern creation." (Sec. III.A, p. 2)

**Internal evidence.** The lowest successful points sit at 1 V, about 1 V/nm. Below that the only trials are at 0.3 V (10 and 32 nA) and 0.5 V (0.77 nA). (Calculation) z = V/E for the plotted points is 0.74 to 1.19 nm, against z0 = 0.50 nm. With κ = 11 nm⁻¹ and the correct sign, z = 1.0 nm needs a setpoint current e^(−11) = 2×10⁻⁵ of I0, about 10 fA at 500 mV. Eq. B3 is written at fixed V0 and does not say how setpoints at other biases enter, and no setpoints are listed, so the axis cannot be reproduced. As printed, Eq. B3 also moves the tip away when current rises (B-10).

**Literature.** None needed.

**Alternatives.** A threshold in bias energy or in power (B-03) fits the same trials.

**Standard practice.** The paper says absolute fields are estimates with considerable uncertainty (App. B). The claim 'must be exceeded' and the Discussion still rest on the value.

**Strongest reading.** No pattern was seen in the three trials with |Vs| ≤ 0.5 V; success was seen from 1 V up.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; Eqs. B1-B3
- **Would settle it:** The setpoint and z of every sweep, a measured z (for example from contact conductance), and trials at one bias with different fields.
- **Summary:** Field is not separated from bias, and the plotted field values do not follow from the stated equations and constants.

### B-05: Current against field

**Claim (verbatim).** "Above this value, stronger fields lower the required current." (Sec. III.A, p. 2)

**Internal evidence.** About 9 nA is needed at 1 V and about 2.3 nA at 3.8 V. At 3.8 V, successes and a failure overlap, and no trial there exceeds 2.5 nA. There are no points between 1.15 and 2.6 V/nm.

**Literature.** None needed.

**Alternatives.** The same two clusters express a current that falls as bias rises (roughly constant power, B-03).

**Standard practice.** Success fractions at several biases would be normal (P-9).

**Strongest reading.** At 3.8 V patterns appeared at a lower current than at 1 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** Repeated trials at three or more biases with success fractions.
- **Summary:** The trend rests on two clusters, one of which mixes successes and failures at identical settings.

### B-06: Stochasticity

**Check.** Circles and triangles overlap at (1 V/nm, 9 nA) and (3.2 V/nm, 2.3 nA).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f
- **Summary:** Success and failure occur at the same settings.

### B-07: Size against current

**Check.** The paper marks the data as not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.A
- **Would settle it:** Pattern area against Imax.
- **Summary:** No data are shown.

### B-08: Polarity independence

**Check.** Fig. 5 shows bias magnitudes only and no count per polarity is stated (P-4). The point matters for F-01.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.A; Fig. 5
- **Would settle it:** The parameter map with the two polarities marked.
- **Summary:** Fig. 5 shows bias magnitudes only, so the polarity of each trial is not shown.

### B-09: Unexplored regime

**Check.** The green region summarises setpoints of four cited studies; bias sweeps to higher current in other work were not surveyed, by the paper or by this review.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 5
- **Would settle it:** A survey of bias-sweep ranges in published WTe2 STS.
- **Summary:** A statement about all earlier studies cannot be checked from four of them.

### B-10: Relative field positions

**Claim (verbatim).** "However, because ∆z together with V sets the horizontal coordinate of each point in Fig. 1(f), the relative positions of the points with respect to each other remain reliable." (App. B, p. 6)

**Internal evidence.** (Calculation) E1/E2 = (V1/V2)·(z0+Δz2)/(z0+Δz1), which depends on z0 unless Δz1 = Δz2. Take the extreme plotted points, 0.5 V (z = 0.735 nm, Δz = 0.235 nm) and 3.8 V (z = 1.19 nm, Δz = 0.69 nm). The ratio E(3.8)/E(0.5) is 3.7 for z0 = 0.2 nm, 4.7 for 0.5 nm and 5.6 for 1.0 nm. Ordering by field can change for closely spaced points. Separately, Eq. B3 has z increasing with current, the reverse of exponential tunnelling, where z = z0 − ln(I/I0)/2κ; and 'log' must be the natural logarithm.

**Literature.** None needed.

**Alternatives.** None: this is algebra.

**Standard practice.** The sensitivity to z0 should be shown (P-3).

**Strongest reading.** The order of the bias groups by field survives any z0, and Fig. 5 shows the same separation of successes and failures against raw bias, with no z model; ratios and spacings depend on z0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. B1-B3
- **Would settle it:** A measured z0, or a plot of the map for several z0 values.
- **Summary:** Ratios between points with different Δz change with z0; the order of the bias groups does not, and Fig. 5 gives the raw-bias map.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-04, B-08
- Registry changes made in this phase: none
