# Group D: Uncertainty budget and set means

### D-01: Uncertainty from repeated measurements

**Claim (verbatim).** "we describe the modeling behind each power-sensing method, including an uncertainty estimation based upon repeated measurements." (Abstract)

**Internal evidence.** LP uncertainties are formal errors of one fit to one sweep per qubit (p. 5). HP uncertainties use assumed 2 % values and a simulation difference (p. 8); repeated measurements are mentioned only for the qubit frequency, with no number or spread. No repeated determination of A_L by the same qubit is reported. The set uncertainty comes from three different qubits.

**Literature.** Not applicable.

**Alternatives.** Unreported repeats may exist.

**Standard practice.** Number of repeats and their scatter.

**Severity.** pp. 10-11 combine three qubit measurements of one line, with their scatter and a coverage factor, which is an estimate from repeated measurements in that sense. The sentence describes the method, not a result, and rewording it leaves every conclusion as it stands.

**Strongest reading.** The set uncertainty includes the spread between three qubits and fit or assumed contributions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 5, 8, 10-11
- **Would settle it:** Report repeated sweeps (including re-tuning and another cooldown) per qubit.
- **Summary:** Only the three-qubit scatter is a repeat; no per-qubit repeats of A_L are reported.

### D-02: Type A only

**Claim (verbatim).** "We emphasize that for our uncertainty estimations we have considered only the variability in repeated measurements, being referred to as Type A uncertainties." (p. 11)

**Internal evidence.** Page 8 assigns 2 % standard uncertainties to Z0 and capacitances and takes a simulation difference as u(H_r). Both are Type B evaluations and they enter the HP values.

**Literature.** Not applicable.

**Alternatives.** The sentence may refer to the LP set only.

**Standard practice.** Label each budget term.

**Strongest reading.** The LP values contain only statistical terms.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, p. 11
- **Would settle it:** Give a budget table with the type of each term.
- **Summary:** The HP budget contains Type B terms.

### D-03: LP set means

**Check.** The recipe gives 74.67 ± 0.18 and 75.74 ± 0.22 dB. This is about the arithmetic; the absolute accuracy is judged in B-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from Table 1.

### D-04: HP set means

**Claim (verbatim).** "For the HP qubits, the mean line attenuation is (75.4 ± 6.8) dB at 6.0 GHz and (63.4 ± 2.4) dB at 8.0 GHz." (Abstract; p. 11)

**Internal evidence.** The means are reproduced exactly by converting the linear mean to dB with a second-order Taylor correction: 79.93 dB (10 log10 of the linear mean) - 4.55 dB = 75.38 dB at 6 GHz, and 64.10 - 0.71 = 63.39 dB at 8 GHz. At 6 GHz the relative standard deviation is 1.45, where a Taylor expansion about the mean is not valid. The mean of the dB values is 76.0 dB and the inverse-variance mean 78.9 dB. I obtain ±6.1 and ±2.2 dB for the uncertainties (quoted 6.8, 2.4); coverage-factor details are not given.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Average in dB (geometric mean), or report the range, when values span a factor of 24.

**Strongest reading.** At 6 GHz the three HP values lie between 70 and 84 dB; any central value near 75-80 dB carries an uncertainty of several dB.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, pp. 10-11
- **Would settle it:** Report the three values and their range, or a geometric mean, and state the coverage factor.
- **Summary:** Value depends on an invalid expansion; the HP result is a 70-84 dB range.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
