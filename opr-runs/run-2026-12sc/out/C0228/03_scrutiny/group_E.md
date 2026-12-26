# Phase 3: Group E, Universality and fabrication implications

### E-01: Any junction, whatever its quality

**Claim (verbatim).** "a single current-biased Josephson junction, regardless of its parameter quality, can serve as" (Abstract)

**Internal evidence.** All data are from one junction (R = 91.5 Ω, Ic = 0.672 mA). No reference junction, no second device.

**Literature.** A theoretical S-curve exists for any junction with an escape rate, but that is not evidence for bit quality.

**Alternatives.** Failure modes of other defective junctions (shorts, opens, noisy barriers, two-level fluctuators) are not examined.

**Standard practice.** A sample of junctions spanning the parameters, including near-nominal ones (P-9).

**Strongest reading.** The abstract also says the assumption 'does not always hold'. One example is enough for that: one strongly off-design junction produced switching bits with appreciable raw entropy. Nothing about other junctions follows.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1, Sec. II; data for one junction
- **Would settle it:** The same protocol on a set of junctions, including nominal and several kinds of defective ones.
- **Summary:** One anomalous junction shows that precise parameters are not always needed, not that quality is irrelevant.

### E-02: Selection of the most deviated devices

**Claim (verbatim).** "we deliberately selected the most extremely deviated devices from fabrication" (Abstract; Sec. II A)

**Internal evidence.** Only one device's parameters are reported.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** A table of devices and their parameters.

**Strongest reading.** The measured device deviates strongly from prediction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** Device list and wafer statistics.
- **Summary:** One strongly deviating device is shown; no fabrication statistics show it was the most extreme or that others were measured.

### E-03: Comparable performance across junctions

**Claim (verbatim).** "Junctions spanning substantial variations in critical current, parasitic capacitance, and resistance exhibit comparable entropy-generation performance" (Sec. I, p. 1-2)

**Internal evidence.** No table, figure or number for a second junction; capacitance is never measured.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Data for each junction (P-9).

**Strongest reading.** Nothing about variation between junctions is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: no data for a second junction anywhere
- **Would settle it:** Data for the junctions referred to.
- **Summary:** No data for any second junction.

### E-04: Quality is saturated

**Claim (verbatim).** "A carefully optimized junction, with tightly controlled parameters, therefore cannot produce measurably better entropy." (Sec. III, p. 5)

**Internal evidence.** The comparison is with the 1-bit ceiling using a marginal value at one condition. The same data show ρ = 0.32 (conditional entropy 0.92) and at 500 mK 1 kHz an entropy of 0.86, all resolvable at N of millions. So a source with independent, stable bits would be measurably better. The paper replies that a good junction with the same C and R would show the same correlation (Sec. III); no good junction was measured, so neither side is tested.

**Literature.** None.

**Alternatives.** A better junction, readout or bias might remove them; not tested.

**Standard practice.** A comparison junction (P-3).

**Strongest reading.** Marginal single-bit entropy near 1 can be reached by tuning this device.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table II, ρ(1) = 0.3195, P(1) = 0.7153; Sec. III
- **Would settle it:** Measure a nominal junction under identical conditions.
- **Summary:** No optimized junction was measured, and the measured source is itself measurably short of ideal.

### E-05: Screening and process control unnecessary

**Claim (verbatim).** "Screening is unnecessary: “bad” junctions perform as well as “good” ones." (Sec. III, p. 5; also abstract framing)

**Internal evidence.** No 'good' junction data, so no comparison. No yield or failure statistics.

**Literature.** None.

**Alternatives.** Open or fully shorted junctions would not switch at all.

**Standard practice.** A yield study (P-9).

**Strongest reading.** Not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III; no good junction measured
- **Would settle it:** Yield and performance statistics over a wafer.
- **Summary:** No good junction was measured and yield statistics are absent.

### E-06: Ic shifts the operating current

**Check.** The barrier scales with EJ ∝ Ic, so a P = 0.5 current exists for each underdamped junction. The statement does not cover the width of the transition, heating or readout margin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (2)
- **Summary:** Within RCSJ escape theory, bias can be retuned; widths and temperature sensitivity change with Ic.

### E-07: All junctions share the dynamics

**Claim (verbatim).** "every Josephson junction, whatever its critical current, capacitance or parasitic structure, displays the same phase-escape dynamics." (Sec. II A, p. 2)

**Internal evidence.** The paper's model is RCSJ.

**Literature.** [21], [22] introduce the RCSJ model; they were not opened.

**Alternatives.** Overdamped junctions show phase diffusion without a latched voltage state; recollection of the field.

**Standard practice.** State the damping regime.

**Strongest reading.** Underdamped junctions with a single weak link share this form of escape dynamics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II A
- **Would settle it:** State the damping condition.
- **Summary:** The statement holds for underdamped junctions; overdamped or shunted ones do not switch hysteretically.

### E-08: Quantum escape rate formula

**Claim (verbatim).** "The quantum escape rate, dominated by macroscopic quantum tunneling, is [34]:" (Sec. IV A, Eq. (3), p. 6)

**Internal evidence.** Eq. (3) has exp(−ΔU/ħωp).

**Literature.** The quantum rate has exp[−7.2 ΔU/hf (1 + 0.87/Q)] with hf = ħωp [C-003], the Caldeira-Leggett result.

**Alternatives.** None.

**Standard practice.** Correct the formula.

**Strongest reading.** It does not enter any number in the paper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; paper: Eq. (3)
- **Would settle it:** Corrected equation.
- **Summary:** The standard exponent is about 7.2 ΔU/ħωp times a damping factor, not ΔU/ħωp.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: none
