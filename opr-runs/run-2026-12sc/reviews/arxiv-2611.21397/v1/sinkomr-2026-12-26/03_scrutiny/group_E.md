# Group E: Comparison and interpretation

### E-01: LP has the smaller uncertainty

**Check.** LP qubits scatter by 0.4 dB, HP qubits by 14 dB. The LP absolute uncertainty is larger than quoted (B-06) but still below the HP spread.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Holds by a wide margin.

### E-02: HP less reliable

**Check.** For this chip and analysis the HP values disagree by up to 14 dB and the LP values by 0.4 dB. The statement is about this implementation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown for this device and analysis.

### E-03: Cause: resonator transfer function

**Claim (verbatim).** "most likely, due to the additional coupling resonator, whose transfer function is difficult to estimate accurately." (Abstract; p. 11)

**Internal evidence.** The two H_r estimates differ by up to 11 dB, so H_r can produce errors of the observed size. Using the LTspice values instead gives 82, 84 and 78 dB at 6 GHz, which does not remove the disagreement. H_r is not measured, and other terms (Eq. 8 capacitances, STS power chain) are not tested.

**Literature.** None.

**Alternatives.** STS source or cable differences; drive-line power reference; model of the loaded resonator.

**Standard practice.** Measure the resonator response or vary the STS frequency to test H_r.

**Strongest reading.** H_r is a plausible and probably large contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. C3, SM C.3
- **Would settle it:** Measure A_L with HP qubits at several STS frequencies far from all resonators.
- **Summary:** Plausible; alternatives not tested.

### E-04: Mean overlap supports modelling

**Claim (verbatim).** "At 6.0 GHz, we obtain an overlap of error bars between the mean values of the LP and HP qubit measurements, supporting our modeling and analysis." (p. 11)

**Internal evidence.** A ±6.8 dB bar overlaps any LP value from 68.5 to 82.3 dB, a factor of 24 in power. Of the individual HP values, HP1 differs from the LP mean by 6.7 standard uncertainties, HP3 by 2.1 and HP2 by 0.5. Such an overlap cannot discriminate a right model from a wrong one.

**Literature.** Not applicable.

**Alternatives.** Chance agreement of a broad average.

**Standard practice.** A test that could fail, with tight uncertainties.

**Strongest reading.** The HP results do not exclude the LP value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, p. 11
- **Would settle it:** Bring HP uncertainties to about 1 dB, then compare.
- **Summary:** The overlap has little power to test the model.

### E-05: Agreement as first validation

**Claim (verbatim).** "Most importantly, our experimental results for both sensing schemes agree within their uncertainties at 6.0 GHz and we take this as a first step towards validation of quantum-based microwave power sensing" (p. 12; abstract)

**Internal evidence.** The set means (74.7 ± 0.2 and 75.4 ± 6.8 dB) do agree as stated. The agreement is at the several-dB level and two of three HP qubits disagree with the LP mean by 2 or more standard uncertainties. No independent reference is used.

**Literature.** Not applicable.

**Alternatives.** Agreement by breadth of the HP bar.

**Standard practice.** Comparison with a classical power or noise standard, which the paper lists as future work.

**Strongest reading.** The two schemes give the same order of attenuation, within about ±7 dB. This does not validate either at metrological level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 5, p. 12
- **Would settle it:** Compare with a calibrated cryogenic noise source at the same reference plane.
- **Summary:** Consistent only at the several-dB level.

### E-06: 8 GHz value unrealistic

**Claim (verbatim).** "the reduced line attenuation obtained from the HP qubit at 8.0 GHz seems to be unrealistic, most likely, due to an inaccurate determination of the qubit-feedline transfer function Hr." (p. 11)

**Internal evidence.** 63.4 dB leaves 3.4 dB beyond the 60 dB of attenuators, against 14.7 dB at 6 GHz; sqrt(f) scaling predicts about 77 dB. The value is unrealistic. LTspice H_r would give 63-72 dB, still low, so the cause is not isolated. The STS is also at the 8 GHz low-pass cutoff (Fig. 1 caption), which should add loss.

**Literature.** Not applicable.

**Alternatives.** Power chain of the HP source at 8 GHz; filter edge; Eq. 8 inputs.

**Standard practice.** Measure the chain at 8 GHz or use LP-type reference.

**Strongest reading.** The 8 GHz HP attenuation is wrong by more than 10 dB, far beyond its ±2.4 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 1(b), Fig. C3(d)
- **Would settle it:** Measure the HP source chain to REF and through the filter at 8 GHz.
- **Summary:** Unrealistic, yes; cause not isolated.

### E-07: Capacitive coupling would help

**Claim (verbatim).** "using a purely capacitive resonator-to-feedline coupling, in contrast to the combined inductive and capacitive coupling employed in our implementation, may allow for a more accurate determination" (p. 12)

**Internal evidence.** No capacitively coupled device or simulation of one is shown.

**Literature.** None.

**Alternatives.** The error may sit elsewhere (E-03).

**Standard practice.** A comparative simulation.

**Strongest reading.** A reasonable hypothesis.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12
- **Would settle it:** Fabricate or simulate both coupling types and compare H_r with measurement.
- **Summary:** Proposal without evidence in the paper.

### E-08: Capacitance uncertainty bound

**Claim (verbatim).** "we provide an upper bound on capacitance uncertainty through measurement of transmon anharmonicity." (p. 8; SM C.2)

**Internal evidence.** One comparison of the total shunt capacitance of HP1 (68.0 vs 69.2 fF, 1.7 %) is not an upper bound, and it says little about the 1.4-1.6 fF coupling capacitances that enter (1 + C/Cg). SM writes α ≈ e^2/(2CΣ^2); the dimensionally correct form is e^2/(2CΣ). A 2 % change in Cg moves A_L by about 0.17 dB, small against the HP spread.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Extract g or Cg from the measured dispersive shift.

**Strongest reading.** CΣ of HP1 matches design to 1.7 %.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM C.2
- **Would settle it:** Determine Cg from measured χ for each HP qubit.
- **Summary:** One CΣ comparison is not a bound on Cg.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
