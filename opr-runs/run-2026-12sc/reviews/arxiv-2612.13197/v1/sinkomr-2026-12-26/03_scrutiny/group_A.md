# Scrutiny, group A: Circuit design and premises

### A-01: PCTJ coverage is narrow

**Check.** Read from Fig. 7, the seven-mixer PCTJ average crosses the ×5 line near 223 and 253 GHz, a span of 30 GHz or about 13 % (±3 %). That matches "approximately 10%" in order. C-002 reports below 50 K only over 213–234 GHz for its own PCTJ mixers (4–8 GHz IF).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The PCTJ average in Fig. 7 is below 5hν/k from about 223 to 253 GHz, about 13 %.

### A-02: PCTJ counted as two series junctions

**Claim (verbatim).** "In addition, the number of series-connected SIS junctions (N ) in the PCTJ structure is only two." (Sec. 1, p. 2)

**Internal evidence.** No schematic of the PCTJ device is shown. The N = 2 value sets the PCTJ curves of Fig. 9 and the expected factor of four.

**Literature.** The 2007 paper cited for this mixer says its design uses "a parallel-connected twin-junction (PCTJ)" [C-002]. The 100 GHz paper says of a PCTJ that "The junctions are connected in parallel through the stripline inductor", and elsewhere gives that PCTJ design N = 2 [C-001]. The 2020 paper calls its PCTJ mixer a "parallel-connected twin-junction (PCTJ)" and also writes "PCTJ type (N = 2)" [C-003].

**Alternatives.** The 200 GHz chip could contain two junctions in series (or a series pair of twin junctions); then the statement holds. Nothing in the paper or in the sources opened shows this. If the two junctions are only in parallel, each sees the full IF voltage, the series number in the N² law is one, and the ideal ratio to the four-junction array at equal gain and load would be about 16, not 4.

**Standard practice.** A comparison resting on N would state how the junctions of both devices are connected (P-2).

**Strongest reading.** The authors count the PCTJ as N = 2 (as in their earlier papers); the series connection is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 1; C-002; C-001
- **Would settle it:** A circuit diagram or micrograph of the 200 GHz PCTJ chip showing how its two junctions are connected at DC and IF.
- **Summary:** No topology is given, and the cited earlier work calls this mixer a parallel-connected twin junction.

### A-03: Saturation scales as N squared

**Check.** C-001 gives Psat ∝ (Nħω/e)²(L/2R_L), attributed to Tucker and Feldman 1985 [C-005, not opened]. N is the series number, which matters for A-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard result, restated with its formula in the earlier 100 GHz paper; the 1985 original was not opened.

### A-04: Feed-point return loss

**Check.** Fig. 1(b) shows a small locus at the 90 Ω centre over 160–270 GHz. 25 dB means |Γ| < 0.056, consistent with the plot. This is an HFSS result, not a measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Smith-chart locus stays very close to the centre, as a return loss above 25 dB requires.

### A-05: Line-length correction

**Claim (verbatim).** "To account for this, the physical lengths of the TR1 and TR3 CPW lines were reduced by approximately 4–5 µm at each end." (Sec. 2.2, p. 3; Sec. 6)

**Internal evidence.** TR1: 33.75 − 24.98 = 8.77 µm, 4.4 µm per end. TR3: 53.16 − 41.46 = 11.70 µm, 5.85 µm per end. In angle, TR1 loses 1.95° per end and TR3 2.60° per end, while the text gives 1.7–2.3° for the extension over 190–260 GHz.

**Literature.** Not a literature claim.

**Alternatives.** TR3 might carry an extra intentional trim; the text does not say so.

**Standard practice.** Stated corrections should reproduce the table (P-3).

**Strongest reading.** Both CPW lines were shortened, by 4.4 and 5.9 µm per end.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** The correction applied to each boundary, or a corrected Table 1.
- **Summary:** Table 1 gives 4.4 µm per end for TR1 but 5.9 µm per end for TR3.

### A-06: Interconnect correction

**Claim (verbatim).** "Based on equivalent circuit calculations, we determined that the frequency shift caused by the interconnecting lines could be corrected by subtracting the total length of the three TR0 lines (7.5 × 3 = 22.5 µm) from the length of TR1 in this circuit." (Sec. 2.3, p. 3)

**Internal evidence.** No calculated response with and without TR0 is shown. 24.98 − 22.5 = 2.48 µm agrees with the quoted final TR1. Table 1 does not list that final value.

**Literature.** Tong et al. 2013 is cited for the importance of the effect; it was not opened.

**Alternatives.** The TR0 lines sit between junctions, so their effect need not equal a simple shortening of TR1. Fig. 7 shows the circuit works over a wide band, which does not isolate this rule.

**Standard practice.** A plot comparing the distributed array model with the compensated lumped one would show it.

**Strongest reading.** TR1 was shortened by 22.5 µm, and the resulting devices are wideband.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3
- **Would settle it:** The simulated coupling of the distributed four-junction array against the compensated equivalent circuit.
- **Summary:** The calculation is not shown; only the arithmetic 24.98 − 22.5 = 2.48 µm can be checked.

### A-07: Junction design values

**Check.** Area of a 1.6 µm circle is 2.01 µm²; with 3.9 kA/cm², Ic = 78 µA and IcRn = 1.6 mV; Cj/area = 66 fF/µm². Both are ordinary. ωRnCj with these values at 237.5 GHz is 4.1; the quoted 3.1 uses R_opt, whose value is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values are mutually plausible for Nb junctions at 3.9 kA/cm² if 1.6 µm is a diameter.

### A-08: Wider match than the PCTJ

**Claim (verbatim).** "As a result, the new 4-junction multi-stage circuit matches a wider frequency range than the existing PCTJ circuit." (Sec. 2.3, p. 3; Fig. 3)

**Internal evidence.** Fig. 3(c): the 4J coupling is above 80 % from about 180 to 270 GHz; the PCTJ is above 80 % only near 215–245 GHz. Fig. 7: the measured 4J devices stay below about 125 K over 160–270 GHz, while the PCTJ average exceeds 150 K below about 207 GHz.

**Literature.** C-001 reports the same circuit approach widening the band at 100 GHz.

**Alternatives.** The PCTJ data may come from a different measurement campaign or IF band; the size of the difference far exceeds what that could cause.

**Standard practice.** Simulation and measurement are both shown.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); paper: Fig. 7
- **Summary:** Simulated coupling is much broader, and measured noise agrees with that ordering.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
