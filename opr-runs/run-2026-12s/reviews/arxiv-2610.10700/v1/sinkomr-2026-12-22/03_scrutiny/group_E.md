# Phase 3: group E, Comparisons and significance

### E-01: k2eff range

**Claim (verbatim).** "k2eff = 5.2 × 10−4 to 3.5 × 10−3 inferred from measurements and simulations" (Sec. IV, pp. 4–5)

**Internal evidence.** Calculation: κe/(ωm² C0 Z0) = 157/((2.26×10^10)² × 1.18×10^-17 × 50) = 5.2×10^-4. Fig. 7 pole and zero give 1 − (3.588/3.5943)² = 3.5×10^-3. Table II: simulated κe/2π = 110 Hz against measured 25 Hz. The paper attributes the low measured value to parasitics, without a test.

**Literature.** None.

**Alternatives.** The simulation may not represent the fabricated geometry.

**Standard practice.** Uncertainty on C0 is not given.

**Strongest reading.** k2eff of the 4760 nm device is about 5×10^-4 from measurement; larger simulated values are design figures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. E; paper: Table II
- **Would settle it:** k2eff from the measured device, or an explanation of the κe discrepancy.
- **Summary:** The upper end comes from a simulation that overpredicts the measured κe 4.4 times.

### E-02: figure of merit beats all

**Claim (verbatim).** "Our devices achieve a figure of merit between 1.3 × 105 and 8.6 × 105, exceeding all previous platforms by more than an order of magnitude" (Sec. IV, p. 5)

**Internal evidence.** Calculation: 5.2×10^-4 × 2.43×10^8 = 1.26×10^5; 3.5×10^-3 × 2.43×10^8 = 8.5×10^5; next best 3.69×10^3 (ref. 5), ratio 35. It rests on the single-phonon Qi of B-10, whose decay is not shown.

**Literature.** Literature entries are the paper's estimates and were not all checked.

**Alternatives.** Entries missing from the table.

**Standard practice.** Recomputed (P-17).

**Strongest reading.** As written, within the set compiled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table III
- **Summary:** The lower value is 35 times the next best entry in the table.

### E-03: more than 50x in M

**Claim (verbatim).** "a more than 50x improvement over all previous platforms" (Fig. 6 caption, p. 11 (App. D: "over two orders of magnitude"))

**Internal evidence.** Conservative ratio 35; optimistic 8.6×10^5/3.69×10^3 = 233. The paper says it reports both estimates "to be conservative".

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-17.

**Strongest reading.** At least 35 times the next best compiled value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table III
- **Would settle it:** Correcting both factors.
- **Summary:** 1.3×10^5 / 3.69×10^3 = 35, not over 50 or 100.

### E-04: f·Q above piezoelectric devices

**Claim (verbatim).** "exceeds all previous piezoelectric nanomechanical devices by more than three orders of magnitude" (Sec. II, p. 4)

**Internal evidence.** Calculation: largest nanomechanical piezoelectric f·Q in Table III is 2.5×10^5 × 3.87 GHz = 9.7×10^14 (ref. 28). Against the paper's bound of 10^18 the ratio is 1000; against the single-phonon 8.7×10^17 it is 900.

**Literature.** Ref. 12 (not in the table) reports Qi ~10^6 near 2 GHz at high power [C-004], f·Q ≈ 2×10^15, ratio about 400–500.

**Alternatives.** None.

**Standard practice.** Like power should be compared with like.

**Strongest reading.** f·Q exceeds earlier piezoelectric nanoresonators by nearly three orders of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table III; C-004
- **Would settle it:** State the f·Q values being compared.
- **Summary:** The factor is about 400–1000, depending on which value and which earlier device is used.

### E-05: nearly 100x in lifetime

**Claim (verbatim).** "exceeding the lifetimes of previous piezoelectric devices by nearly 100x" (Fig. 6 caption, p. 11)

**Internal evidence.** 11 ms / 1.02 ms = 11. Against the 132 µs HBAR entry the ratio is 83.

**Literature.** Ref. 24 reports millisecond-lifetime quartz phononic crystals near 100 MHz at 8 K [C-006].

**Alternatives.** A restriction to GHz devices would rescue it; the caption states none.

**Standard practice.** P-17.

**Strongest reading.** Nearly 100 times above earlier gigahertz piezoelectric devices in the table.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table III; C-006
- **Would settle it:** Restrict the comparison to gigahertz nanoresonators, or correct the factor.
- **Summary:** The paper's own table has a 1.02 ms quartz resonator, only 11 times below 11 ms.

### E-06: earlier devices follow a trade-off

**Claim (verbatim).** "All previous devices fall along an approximate tradeoff" (Sec. IV, p. 4)

**Internal evidence.** Fig. 3 shows broad scatter (e.g. quartz and GaAs points).

**Literature.** Bulk LN resonators (ref. 9 [C-003]) and ref. 1 [C-001] are not plotted; ref. 1 has no electromechanical coupling to plot.

**Alternatives.** Selection of entries.

**Standard practice.** State inclusion rules (P-22).

**Strongest reading.** Among the compiled devices, high coupling and very high Q have not been combined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001; C-003
- **Would settle it:** A stated selection rule for the compilation.
- **Summary:** A loose trend in a selected set that omits high-Q points.

### E-07: new region of parameter space

**Claim (verbatim).** "Our new devices break this pattern by occupying a previously inaccessible region of parameter space; one that simultaneously has Qi > 108" (Sec. IV, p. 4)

**Internal evidence.** Qi = 2.4×10^8 (single phonon) to 5×10^8 with k2eff ≥ 5×10^-4; no compiled device is near that pair.

**Literature.** Compilation only.

**Alternatives.** κe bias would lower Qi; at single phonons the total T1 of 4 ms alone already gives Qtot = 9×10^7.

**Standard practice.** One device carries the point.

**Strongest reading.** As written, for one device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Table III
- **Summary:** Both the high-power and the quoted single-phonon Qi exceed 10^8 at k2eff near 10^-3.

### E-08: practical platform

**Claim (verbatim).** "These factors position LN nanomechanical resonators as a practical platform for quantum memory, multimode acoustic processing, and precision sensing at the quantum limit." (Sec. IV, p. 5)

**Internal evidence.** Calculation: κtot/2π = 34 kHz at 4760 nm gives T2 ≈ 2/κtot ≈ 9 µs for a Lorentzian line at the VNA drive level, against T1 = 4.9 ms (ratio about 1/500). The paper says linewidths are dominated by dephasing but does not carry this into the conclusion.

**Literature.** Ref. 1 reports coherence time separately from a much longer T1 [C-001].

**Alternatives.** Echo sequences may recover part of slow noise; not shown.

**Standard practice.** P-28.

**Strongest reading.** The devices are promising for energy storage; their use as memory or sensor is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II; C-001
- **Would settle it:** Ramsey or echo T2 at single phonons on the long-T1 devices.
- **Summary:** Memory and sensing depend on coherence, which was not measured; linewidths imply strong dephasing.

### E-09: noise now manageable

**Claim (verbatim).** "The dramatically reduced defect density in our devices may make this noise manageable for the first time." (Sec. V, p. 5)

**Internal evidence.** Γϕ/2π of 17–58 kHz is reported; no comparison with earlier devices is made.

**Literature.** Ref. 10 characterises TLS noise in earlier devices [C-005].

**Alternatives.** Lower loss need not mean lower frequency noise.

**Standard practice.** P-28.

**Strongest reading.** A hedged hope.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Would settle it:** Frequency-noise spectra compared with earlier devices under matched conditions.
- **Summary:** No defect density or frequency-noise spectrum is measured here.

### E-10: transfer to other materials

**Claim (verbatim).** "because the shadow-mask metallization process is material-agnostic, the same fabrication paradigm can be applied to other piezoelectric platforms" (Sec. IV, p. 5)

**Internal evidence.** Only LN on two substrates.

**Literature.** None.

**Alternatives.** Other materials may not tolerate the release and clean chemistry.

**Standard practice.** A demonstration.

**Strongest reading.** The deposition step is not specific to LN.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** One device on a second piezoelectric.
- **Summary:** Only LN was made; transfer is plausible but untested.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
