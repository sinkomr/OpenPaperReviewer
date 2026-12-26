# Phase 3: Group E: Coherence and non-invasiveness

### E-01: T1 and T2 affected

**Claim (verbatim).** "From Fig. 3, it can be seen that both T1 and T2 Ramsey are affected by increased temperatures." (III, p. 4)

**Internal evidence.** T1 medians (µs, ±1) from 15 to 150 mK: 27, 24, 24, 29, 24, 20, 12, 22, 25, 21, 19, 26, 15, with boxes overlapping throughout.

**Literature.** Not needed.

**Alternatives.** Qubit-to-qubit spread and time fluctuation of T1.

**Standard practice.** Per-qubit normalisation would show any trend (P-27).

**Strongest reading.** T2 Ramsey is strongly temperature dependent; a T1 reduction is at most seen at 150 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** T1 per qubit against temperature, normalised to base value
- **Summary:** T2 Ramsey falls clearly; T1 medians scatter between about 12 and 29 µs with no clear trend.

### E-02: T2 medians

**Claim (verbatim).** "T2 Ramsey, with a decrease from a median of 11.5 µs at 15 mK to a median of 1.8 µs at 150 mK." (III, p. 4)

**Internal evidence.** The median lines in Fig. 3 sit at about 11.0 µs at 15 mK and 1.8 µs at 150 mK on the right axis; only the first differs from the text.

**Literature.** Not needed.

**Alternatives.** Rounding or a different data version.

**Standard practice.** Make text and figure agree (P-15).

**Strongest reading.** T2 median falls from about 11 to 1.8 µs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3 (vector coordinates)
- **Would settle it:** The tabulated medians
- **Summary:** Fig. 3 plots about 11.0 µs at 15 mK, not 11.5; the 150 mK value agrees.

### E-03: Diagnosing decoherence mechanisms

**Claim (verbatim).** "we correlate the independently measured chip temperature with qubit energy relaxation and dephasing times, demonstrating the utility of this approach for diagnosing temperature-dependent decoherence mechanisms." (Abstract, p. 1)

**Internal evidence.** Fig. 3 overlays two quantities against the same swept MXC temperature. No correlation coefficient or model is given. T2 already falls from about 11 to 8 µs between 15 and 45 mK, where the bridges are flat.

**Literature.** Not needed.

**Alternatives.** Common cause: any monotonic thermometer, including the MXC sensor, would show the same correlation.

**Standard practice.** Show information beyond the MXC reading (P-7).

**Strongest reading.** Above about 60 mK, bridge readings rise as T2 Ramsey falls in the same sweep.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** A case where bridge temperature and MXC differ and the bridge predicts the coherence change, or a mechanism identified
- **Summary:** Bridge reading and T2 both follow the MXC sweep; no mechanism is identified and no T1 correlation is shown.

### E-04: Proxy for coherence

**Claim (verbatim).** "the temperature increase tracks the T2 Ramsey decrease, showing that the DB thermometers can indeed be used as a proxy for temperature dependent qubit coherence when tested inside the same package." (III, p. 4)

**Internal evidence.** One chip, one package, one sweep. Below 50 mK the bridges cannot follow the T2 change.

**Literature.** Not needed.

**Alternatives.** Both follow the stage temperature.

**Standard practice.** Vary thermalisation, not only the stage (P-18).

**Strongest reading.** Within one package and above about 60 mK the two co-vary.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Repeat on two packages of different thermalisation
- **Summary:** The co-variation holds above about 60 mK in one package with MXC swept; packaging screening is not tested.

### E-05: Non-invasive

**Claim (verbatim).** "These results establish integrated Dayem bridges as a simple, non-invasive, and scalable tool for cryogenic hardware development" (Abstract, p. 1)

**Internal evidence.** n = 15 and 8. Calculation: with an assumed SD of 1.1 µs (from the plotted quartiles) the standard error of the difference is about 0.48 µs, so the 95 % interval is about ±1 µs (±25 % of 4 µs) and the change detectable with 80 % power about 1.35 µs (34 %). At 80 mK T2 is already less than half its base value, which reduces sensitivity to added heating. The bridges dissipate after switching (p. 6). Simplicity is supported by the single bias pair and fabrication description.

**Literature.** Not needed.

**Alternatives.** A real smaller effect, or one on T1 or qubit population, would pass this test.

**Standard practice.** An equivalence test with a stated margin (P-13) at base temperature (P-6).

**Strongest reading.** The bridges are simple to make and read, and their sweeps do not cause a large (above about 30 %) T2 Ramsey change on one qubit at 80 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** T1, T2 and T_eff interleaved with and without bridge sweeps at base temperature, on several qubits, with intervals
- **Summary:** One qubit's T2 at 80 mK bounds only a change of about 30 %; T1, excited population and base temperature are untested.

### E-06: No significant T2 change

**Check.** Fig. 5 medians differ by about 0.1 µs with overlapping ranges, consistent with the stated non-significance. p-values are not printed. Non-significance is not evidence of no effect; see E-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Medians are about 4.0 and 3.9 µs; the statement is limited to statistical non-significance and called preliminary.

### E-07: No dissipative elements

**Claim (verbatim).** "they do not introduce any dissipative elements onto the chip" (IV, p. 5)

**Internal evidence.** p. 6: "Dissipation introduced during the current sweep when the current surpasses Ic and the DB is in its normal state." The sweeps go to 22.5 µA, above Ic at every temperature shown.

**Literature.** Not needed.

**Alternatives.** Idle bridges may add little loss; during readout they do dissipate.

**Standard practice.** Quote the power and duty cycle (P-23).

**Strongest reading.** An unbiased bridge well below its transition has no dc dissipation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, item 2; Fig. 2a
- **Would settle it:** Rewording, or a measured dissipated power per sweep
- **Summary:** The paper itself says the bridge dissipates once the current exceeds Ic.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
