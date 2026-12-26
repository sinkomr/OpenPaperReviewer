# Group C: Coherence, noise link and design principle

### C-01: Lower dielectric loss reduces low-frequency noise

**Claim (verbatim).** "mitigating dielectric loss in state-of-the-art tantalum qubits also leads to a dramatic reduction in low-frequency noise" (Abstract)

**Assessment.** No noise or Ramsey data on untreated devices appear, so no reduction is shown. The authors could point to long Ramsey times and echo times above earlier ones; neither is a before-and-after measurement. Echo proxies cannot fill the gap: an echo filters out slow noise, and the comparison with Ref. [14] is mixed [C-001]. Pure echo dephasing 1/T2E − 1/2T1 has a median of 7×10^2 s^-1 over the twelve qubits here and 2.6×10^3 s^-1 for the five 175 MHz ones; in Ref. [14]'s UHV-junction qubits it is 5×10^2 s^-1 without drive lines (11 qubits) and 3.9×10^3 s^-1 with them (11 qubits). Within this paper, Table 7 devices have similar Q (1.4×10^7) but 3× shorter echo T2, so junction conditions move coherence independently of dielectric loss.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Abstract, p. 2, Table 1, Table 7; C-001
- **Would settle it:** Ramsey/noise spectra on treated and untreated devices from one junction run.
- **Summary:** No noise baseline is measured before and after treatment, and cross-run echo comparisons are mixed.

### C-02: Low-frequency, charge-sensitive design

**Check.** Table 1 lists 1.33–1.97 GHz qubits at 90 MHz; measured charge dispersions of 52 and 6.8 kHz (p. 3) show the sensitivity. That the noise is 'reduced' is judged in C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1, Table 5
- **Summary:** Devices with E_J/E_C 31–44 and E_C/h = 90 MHz were built and measured.

### C-03: T1 extended with no T2 penalty

**Claim (verbatim).** "in order to extend lifetime (T1 ) without any penalty to the coherence time (T2 )" (Abstract)

**Assessment.** Across the set, low-frequency qubits are not worse: mean echo time 1.20 ms below 2 GHz against 0.47 ms above, and mean Ramsey time 0.43 against 0.26 ms (Table 1). The paper's own noise analysis does find a cost: differential jumps 2.5× and common-mode jumps 2× stronger on the more charge-sensitive Q5 (Table 2), with T2R 0.38 vs 0.69 ms on Q2. The paper states this, in the abstract (the added noise 'is slow enough to be efficiently refocused') and on p. 3. Narrower claim: no net penalty across the set; the added charge noise shortens Ramsey decay and is recovered by an echo.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract, Table 1, Table 2, p. 3
- **Would settle it:** Ramsey times for matched devices differing only in E_J/E_C.
- **Summary:** No net penalty is seen across devices, but added charge noise, which the paper states, costs Ramsey time.

### C-04: T2 independent of frequency and EJ/EC

**Claim (verbatim).** "𝑇2R and 𝑇2E are also independent of qubit frequency and the ratio 𝐸 𝐽 /𝐸𝐶" (p. 2; Fig. 2b)

**Assessment.** T2E averages span 0.14–2.66 ms and T2R 0.10–0.69 ms. Reviewer log-log fits over 12 qubits: T2E ∝ f^(-1.6±0.7), T2R ∝ f^(-0.6±0.4). Device-to-device scatter is large and two qubits had more traces rejected (caption). Strongest reading: low frequency does no harm to T2E.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 2b
- **Would settle it:** A stated test, with device scatter, on more devices.
- **Summary:** No degradation toward low frequency is seen; independence is not shown, and T2E trends upward at low frequency.

### C-05: Long T2R implies reduced low-frequency noise

**Claim (verbatim).** "These long Ramsey coherence times imply that the low-frequency noise is reduced." (p. 2)

**Assessment.** Ref. [14] tabulates echo times, not Ramsey times, for its qubits [C-001], and this paper measures no untreated reference. Ramsey averages here (mean 0.36 ms) vary 7× between devices and 2× with junction pressure (Table 7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Table 7; C-001
- **Would settle it:** Ramsey statistics on untreated devices from the same line.
- **Summary:** No earlier Ramsey baseline is given to compare with.

### C-06: Mean Ramsey and echo times

**Check.** The 12 averages give 0.358 ms Ramsey and 0.897 ms echo. The fit-rejection rule is not stated although Q6 and Q12 lost more echo traces (Fig. 2 caption).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Recomputed from Table 1: 0.358 ms (echo 0.897 ms).

### C-07: Higher junction pressure shortens coherence

**Check.** The eight Table 7 entries average 0.17 ms and 0.30 ms. Chips and runs are confounded with pressure, which is a note for a causal reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 7
- **Summary:** Table 7 averages are 0.17 and 0.30 ms.

### C-08: Stable-condition qubits mostly reach T2E = T1

**Claim (verbatim).** "qubits fabricated under stable conditions mostly reach this limit" (p. 26)

**Assessment.** T2E/T1 from Table 1: 0.98, 1.08, 0.73, 1.37, 0.62, 0.13, 1.00, 0.98, 0.33, 1.00, 0.22, 0.29. Half, not most.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** The criterion used for 'reach'.
- **Summary:** Six of the twelve main-text qubits have T2E/T1 near or above 1; six are at 0.73 or below.

### C-09: Ion milling is needed

**Check.** 87±4 µs against ∼1 ms typical, with SEM of the residue. One device; the size of the effect is far outside the device spread.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 17
- **Summary:** One device at 87 µs with resist residue imaged.

### C-10: Loss budget of the reduced-oxide qubits

**Claim (verbatim).** "the relative contributions of the capacitor pads, junction leads, and junction barrier are: (49.2 ± 3.3)%, (37.4 ± 2.5)%, and (13.4 ± 4.6)%" (p. 29)

**Assessment.** The text says the same analysis as Refs. [14, 48] was repeated, but gives no loss tangents for the lead and junction terms, no fit and no uncertainty model. Table 6 gives participation only for metal-substrate.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 29
- **Would settle it:** The fitted loss tangents, participations and data used.
- **Summary:** Inputs and method of the budget are not given.

### C-11: Thinner Al oxide gives temporal stability

**Claim (verbatim).** "We fabricate qubits with reduced aluminum surface oxide on the junction electrodes, and find that they are much more temporally stable." (p. 29; Extended Data Fig. 18)

**Assessment.** A single device shows one TLS excursion in 33 h. Strongly coupled TLS counts vary widely between junctions and in time; no matched control set is compared.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 29
- **Would settle it:** TLS excursion rates on several devices of each type.
- **Summary:** One qubit over 33 h cannot establish a difference in TLS density.

### C-12: Excursion-causing TLSs sit near the junction

**Claim (verbatim).** "strongly coupled TLSs which are resolved in TLS spectroscopy and cause excursion events reside near the Josephson junction" (p. 25)

**Assessment.** Corr = 0.797 shows that the resolved features account for Γ1 excursions on Q11; the fitted TLS term is part of the model being correlated. No field-dependence, junction-variation or participation argument locates them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 25, Extended Data Fig. 13
- **Would settle it:** Electric-field or strain tuning, or junction-area dependence.
- **Summary:** A time correlation between TLS features and Γ1 does not locate the TLSs.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
