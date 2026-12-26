# Group B: Lifetimes and quality factors

### B-01: Average and peak quality factor

**Claim (verbatim).** "we demonstrate planar transmons with an average quality factor of Qavg = 1.6 × 107 and a peak quality factor of Qmax = 3.9 × 107" (Abstract)

**Assessment.** The mean of the 14 Q_avg entries is 1.59×10^7. Q = 2πf T1max for Q5 (1.45 GHz, 4.30 ms) is 3.92×10^7. Each qubit was monitored for at least 23 h. Eight further qubits with higher-pressure junctions, reported separately, average 1.4×10^7 (Table 7), so including them would change little. The peak is a single-trace maximum, as labelled.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Table 1 reproduces both numbers.

### B-02: 1.7-fold improvement over earlier Ta-on-Si

**Claim (verbatim).** "representing a factor of 1.7 improvement over Ta-on-Si qubits without the advanced surface processing techniques described here" (p. 2)

**Assessment.** 1.59/0.974 = 1.63 [C-001]. The two sets differ in frequency (mostly 3–4 GHz there, 1.3–3.6 GHz here), geometry and number of qubits, which is a note. Resonator loss fell 2.7×, qubit Q only 1.7×, which fits the paper's budget in which junction leads now matter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Table 1
- **Summary:** Ref. [14] reports a 45-qubit mean Q_avg of 9.7×10^6.

### B-03: Q independent of frequency

**Claim (verbatim).** "the quality factor is frequency-independent (Fig. 2a)" (p. 2)

**Assessment.** Reviewer log-log fit of Table 1: Q ∝ f^(0.11 ± 0.32), consistent with zero. Over 1.33–3.59 GHz that still allows a factor of about 1.4 (1 s.d.). Chips and two E_C designs are mixed with frequency. Strongest reading: no systematic trend resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Table 1
- **Would settle it:** Many devices at several frequencies on the same chips.
- **Summary:** No trend is seen, but 14 devices constrain the exponent only to about ±0.3.

### B-04: Best T1 and T2E at 1.3 GHz

**Claim (verbatim).** "At low frequencies (1.3 GHz), we achieve lifetimes (T1 ) up to 4.58 ms and Hahn echo coherence times (T2𝐸 ) up to 4.60 ms" (Abstract)

**Assessment.** Fig. 1e shows both traces with fit uncertainties (±0.22, ±0.44 ms). The values are maxima over a long series; Q1's averages are 2.72±0.60 and 2.66±0.76 ms (Table 1). The wording 'up to' matches that.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e, Table 1
- **Summary:** Shown as fitted traces on Q1, with averages also tabulated.

### B-05: The 1.3 GHz coherence enables the gate error

**Claim (verbatim).** "enabling single-qubit gate error rates down to 1.24 × 10−5" (Abstract)

**Assessment.** The abstract sentence places the error rate after the 1.3 GHz lifetimes. Page 4 and Fig. 4a place it on Q5 (1.45 GHz, T1 1.96 ms, T2E 1.22 ms); no gate data are shown for Q1. The narrower statement, that a long-lived low-frequency qubit reaches this error, holds as far as E-01 allows. At Q1's E_J/E_C = 31 the reviewer estimates a charge dispersion near 160 kHz, which would itself cost up to about 8×10^-5 at 48 ns (Topic 4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract, p. 4, Fig. 4a
- **Would settle it:** Rewording, or gate data on Q1.
- **Summary:** The gate was measured on a 1.45 GHz qubit with average T1 1.96 ms, not on the 1.3 GHz qubit.

### B-06: Longest Ramsey time

**Check.** Fig. 1f shows the trace; Table 1 gives Q2's average T2R as 0.69±0.19 ms, so this is a best case, as labelled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f, Table 1
- **Summary:** Fitted trace shown on Q2.

### B-07: Several-millisecond coherence for the first time

**Claim (verbatim).** "enabling low-frequency qubits with coherence times in the several millisecond regime for the first time" (p. 4)

**Assessment.** Averages for those two qubits are 2.66 and 2.18 ms. A fluxonium with T2* = 1.48 ms [C-006] is the earlier mark the reviewer opened; a web search found nothing higher, which does not prove priority. Ramsey times stay near 1 ms at best.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Table 1; C-006
- **Would settle it:** A comparison table of earlier echo times, and the claim worded as echo maxima.
- **Summary:** Echo maxima reach 3.4–4.6 ms on two qubits; priority cannot be established exhaustively.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
