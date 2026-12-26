# Group C: Thermal noise and coherence

### C-01: Attenuation as for a standard drive line

**Claim (verbatim).** "attenuate the shared line through the cryostat by 41 dB at DC and 66 dB at a typical qubit frequency of 5 GHz, as for a standard drive line" (Sec. I)

**Internal evidence.** Fig. 1a: XY 74 dB at 5 GHz, XYZ 66 dB; DC 60 against 41 dB. App. D states the effective noise temperature is higher than for the drive line.

**Literature.** C-003 is the source of the configuration.

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** The total is 60 dB of nominal attenuation-class, below the standard drive line by 8 dB at 5 GHz and 19 dB at DC.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a; Fig. 1d; App. D
- **Would settle it:** Wording: "comparable to, 8 dB less than".
- **Summary:** The paper's Fig. 1a gives 74 dB for the standard drive line, 8 dB more than 66 dB.

### C-02: Residual excited-state population

**Claim (verbatim).** "We measure a residual excited-state population of 3.86(19) % at 4.30 GHz, an effective temperature of 64 mK, comparable to that of qubits with similar frequencies in devices with two control lines per qubit" (Sec. IV)

**Internal evidence.** p/(1-p) = 0.0402 = exp(-hf/kT) with hf/k = 0.206 K gives T = 64 mK. The measurement method is not described.

**Literature.** Refs. 34, 36, 57 were not opened for their values; App. D cites a 1 to 13 % range [85-88], not opened.

**Alternatives.** Readout error could bias the value.

**Standard practice.** Method description would be expected (P-4).

**Strongest reading.** A measured 3.86 % at one bias point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. IV; App. D
- **Summary:** The temperature follows from the population; the comparison values were not checked and the measurement method is not described.

### C-03: Line share of the excited population

**Claim (verbatim).** "we estimate that the line accounts for at most a fifth of this population" (Sec. IV; App. D)

**Internal evidence.** App. D: n x T1/T1,line = at most 8e-3 against 3.86e-2, using photon numbers without cable loss. T1/T1,line = 47.4/268 = 0.18.

**Literature.** Ref. 84 not opened.

**Alternatives.** A real line rate twice the simulated one (within the stated accuracy) gives up to about 0.4.

**Standard practice.** P-9.

**Strongest reading.** About a fifth on the simulated rate; less than about half within its stated uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. D; App. F
- **Would settle it:** State the bound with the factor-of-two uncertainty, or measure population against added attenuation.
- **Summary:** The "at most" rests on a simulated decay rate the paper rates as accurate only to a factor of two.

### C-04: Median coherence times

**Check.** Fig. 8b,c distributions (119 and 57 repetitions) agree with the values. They describe one qubit over 13.2 h and 5.4 h; see C-05 for the sweep at the same bias points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8b,c; App. F
- **Summary:** The cumulative distributions and repetition counts support the medians for those runs.

### C-05: T1 across the tuning range

**Claim (verbatim).** "Across the tuning range, T1 lies between 24 µs and 36 µs, with a mean quality factor of Q = ωT1 = 1.0(1) × 10⁶" (App. F, Fig. 8a)

**Internal evidence.** Fig. 8a matches 24 to 36 us. At 4.30 GHz it reads T1 ~35 us and T2e ~22 us, whereas the repeated runs there give medians 47.4 and 78.1 us (Fig. 8c). At 5.76 GHz T2e agrees (~50 against 50.9 us). Text extraction and figure reading uncertainty about 10 %.

**Literature.** None.

**Alternatives.** Temporal fluctuation (TLS), a different cooldown or date, or sweep points slightly off the flux-insensitive point (affects T2e, hardly T1).

**Standard practice.** The relation between the two data sets should be stated (P-6).

**Strongest reading.** Holds for the sweep; the lower-point medians are not representative of it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a; Fig. 8c; App. F
- **Would settle it:** Dates of both data sets and repeated sweep points at 4.30 GHz.
- **Summary:** The sweep at 4.30 GHz gives T1 near 35 us against a 47.4 us median there, and the difference is not discussed.

### C-06: Coherence comparable to conventionally wired qubits

**Claim (verbatim).** "coherence and flux noise comparable to conventionally wired qubits" (Abstract; Sec. IV; Sec. V)

**Internal evidence.** No qubit with separate lines was measured on the same chip or cooldown (P-3). The claim's coherence part is judged here and its flux-noise part under E-02.

**Literature.** C-001 (arXiv v1 of Ref. 45) reports time-averaged medians T1 = 83 and 50 us, T2* = 63 and 50 us, T2echo = 109 and 77 us for its two tunable qubits at 4.42 and 5.66 GHz, and single measurements T1 = 37 and 53 us for two others on that device and 57 and 41 us on a second device. Time-averaged T2* ratios are 0.84 and 0.72. This paper: 47.4/33.5, 53.0/36.1, 78.1/50.9 us. Ratios at matching points: T1 0.57 and 0.67, T2e 0.72 and 0.66; Q = 2 pi f T1 1.28e6 and 1.21e6 against 2.31e6 and 1.78e6.

**Authors' best reply.** QB2 lies within the wider published range (Sec. IV), and at 4.30 GHz inside the spread of the Ref. 45 single measurements (at 5.76 GHz, 33.5 us is below all six). This supports "same order", not the absence of a cost from the line.

**Alternatives.** Device-to-device and time variation in TLS loss can produce a factor 1.5; so can the decay channel into the line: the excess rate over Ref. 45 is about 1/47.4 - 1/83 = 9.0 ms^-1 (111 us) and 1/33.5 - 1/50 = 9.9 ms^-1 (101 us), against simulated line limits of 268 and 145 us accurate to a factor of two (reviewer calculation; not proof the line is the cause).

**Standard practice.** A same-chip reference qubit with separate lines, or several devices, would be needed (P-10).

**Strongest reading.** QB2 coherence lies within the range reported for flux-tunable transmons, at the lower side of the same-process reference.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; Fig. 8; C-001
- **Would settle it:** Same-chip, same-cooldown comparison of XYZ and two-line qubits, or swapping the line type across several devices.
- **Summary:** Against the named same-process reference, QB2 medians are 0.57 to 0.72 of its T1 and T2e; "within the range of other devices" is what is shown. (Coherence part; flux noise is E-02.)

### C-07: Line decay not dominant

**Claim (verbatim).** "so decay into the strongly coupled line is not the dominant loss" (Sec. IV)

**Internal evidence.** The argument given is that median T1 is comparable to Ref. 45. The separate simulation (B-02) gives a limit at least four times the measured T1.

**Literature.** C-001 shows higher medians (83, 50 us) on Ref. 45 device A, so the comparison itself is weak.

**Alternatives.** See C-06.

**Standard practice.** No measurement isolates line loss (P-9).

**Strongest reading.** On the simulation, the line supplies about 18 to 23 % of the decay rate, and under half at a factor of two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. F; C-001
- **Would settle it:** T1 versus qubit frequency compared with the simulated line rate on devices with two filter strengths.
- **Summary:** The T1 comparison offered does not show it; the simulation does, if accurate to the stated factor of two.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
