# Group A: Hyperfine addressability

### A-01: ESR frequency conditioned on the nuclear state

**Check.** Eq. (1) follows from the stated Hamiltonian in the high-field secular limit (B0 term plus ±Ai/2). With n = 3 it gives 2^3 = 8 nuclear-state-dependent ESR frequencies, which matters for A-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard secular spin Hamiltonian; Eq. (1) follows.

### A-02: 1P hyperfine values

**Check.** The opened source [9] states 96.9 to 116.6 MHz for implanted devices and about 117.5 MHz for bulk [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited work states the same values.

### A-03: 10 MHz detuning for 1 % error

**Check.** With fRabi = 1 MHz and Δfd = 10 MHz, Eq. (2) gives 1/101 = 0.99 %. The arithmetic holds for the formula as used; it is a rectangular-pulse estimate, which the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 0.99 %.

### A-04: ΔA = 300 MHz from tight binding

**Claim (verbatim).** "Based on the range of A3P derived from the tight-binding method, [17] we adopt a HF coupling difference of ∆A = 300 MHz" (p.4)

**Internal evidence.** No range is quoted in the paper. Table 1 gives 3P experimental values of 6 to 200 MHz per nucleus and 175 to 318 MHz in total.

**Literature.** The main text of [17] analyses 1P and 2P clusters; no 3P range of this kind was found there. Its supplementary figures could not be reached [C-003].

**Alternatives.** Not applicable to a cited input.

**Standard practice.** The range and the figure it is read from would be stated.

**Strongest reading.** 300 MHz is an assumed value of plausible order.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.4; C-003
- **Would settle it:** The specific figure or table of [17] that gives the 3P range.
- **Summary:** The source's supplement, where a 3P range would be, was not reachable; its main text treats 1P and 2P.

### A-05: 30 qubits as the upper bound from hyperfine randomness

**Claim (verbatim).** "The estimated maximum of 30 qubits represents an upper bound for addressability solely provided via the randomness of HF." (p.4)

**Internal evidence.** Eq. (3) gives N = 300/(3 × 10) = 10 clusters. It allots n = 3 frequency slots per cluster. Eq. (1) gives each 3P cluster 2^3 = 8 ESR frequencies (calculation). Counting all of them gives 300/(8 × 10) = 3.75 clusters; counting one NMR or conditional line per nucleus needs a different window and formula. The paper does not say which lines must be distinct. The next sentence says the number is "readily achievable" because Gaussian pulses allow a detuning below 10 MHz; by Eq. (3) a smaller detuning would also give more than 30, so it is not an upper bound.

**Literature.** No cited work was found to give Eq. (3).

**Alternatives.** The 30 may be right as a count of nuclear-conditional lines under an unstated gate scheme.

**Standard practice.** A frequency-allocation count lists every driven line and the collision condition, usually by sampling hyperfine values (P-14).

**Strongest reading.** Under one slot per nucleus and ΔA = 300 MHz, about 30 qubits fit; this is a rough estimate, not a bound.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Eq. (3), p.4
- **Would settle it:** A Monte Carlo count of collisions over all ESR and NMR lines the gate set drives, using sampled 3P hyperfine values.
- **Summary:** Eq. (3) gives each cluster three frequency slots though Eq. (1) gives eight ESR lines, and it is not a bound.

### A-06: probability of a 3P cluster

**Claim (verbatim).** "the probability of forming a 3P cluster can be tuned to above 70% by optimizing the STM lithographic window, while clusters with fewer than two or more than three phosphorus atoms occur extremely rarely" (p.4)

**Internal evidence.** Citation only.

**Literature.** Fig. 2(b) of [22] shows a kinetic Monte Carlo probability of 0.73 for three donors in a 3 × 3 dimer window dosed at 150 °C; other windows and doses give lower values [C-002].

**Alternatives.** Not applicable.

**Standard practice.** The result is a simulation; the paper says so.

**Strongest reading.** As written, for that window and dose. About a quarter of clusters would still not be 3P.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The source's simulated 3 × 3 window at 150 °C gives 0.73.

### A-07: the 30-qubit figure is readily achievable

**Claim (verbatim).** "this number is readily achievable in practice for two reasons. … employing a Gaussian pulse allows crosstalk to be suppressed … the HF Stark coefficient can be varied from 1.0 MHz/(MV m−1) to 11.2 MHz/(MV m−1)" (p.4)

**Internal evidence.** No calculation of pulse spectra or of field crosstalk between clusters 13 nm apart is given.

**Literature.** The 1 to 11.2 MHz/(MV/m) range in [21] is for 2P molecules deliberately placed along chosen crystal axes [C-008]; the paper applies it to randomly formed 3P clusters. The 4.5 MV/m field is one device's value in [9] [C-001].

**Alternatives.** A gate field also shifts neighbouring clusters, which can create collisions as well as remove them.

**Standard practice.** A count with the achievable per-cluster differential shift (P-14).

**Strongest reading.** Pulse shaping and Stark tuning are available tools that can help; their size for this array is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4; C-001; C-008
- **Would settle it:** A collision count that includes the differential Stark shift between neighbouring 3P clusters.
- **Summary:** The tools exist, but the Stark range is for engineered 2P molecules and no array-level estimate is given.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
