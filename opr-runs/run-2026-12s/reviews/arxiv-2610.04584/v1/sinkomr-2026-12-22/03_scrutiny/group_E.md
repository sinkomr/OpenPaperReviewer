# Group E: Scalability and significance

### E-01: broader frequency range than hyperfine alone

**Claim (verbatim).** "the micromagnets enable a broader addressable frequency range compared to the addressing scheme based solely on variations in hyperfine (HF) interactions" (abstract)

**Internal evidence.** At 0.45 mT/nm over 222 nm the longitudinal field changes by at least 100 mT (about 145 mT in the calculation), about 2.8 to 4 GHz for electron spins, against the 300 MHz window of Eq. (3). This holds for an ideal magnet in simulation; it is not measured (D-05). For nuclei the added range is under about 3 MHz.

**Literature.** Micromagnet gradients for addressing are established in quantum-dot devices [C-014].

**Alternatives.** Not an observation.

**Standard practice.** Both spin species budgeted (P-14).

**Strongest reading.** A magnet with the simulated magnetization would widen the ESR band substantially.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, p.6
- **Summary:** An ideal micromagnet would add gigahertz of ESR spread; this is a design result, not a measurement.

### E-02: over 120 independently addressable qubits

**Claim (verbatim).** "facilitating the integration of over 120 atomic spin qubits" (abstract; p.8 "independent addressability of over 120 phosphorus atoms")

**Internal evidence.** 222 nm / 52 nm = 4.3 units; 4 units × 10 clusters × 3 P = 120. This counts atoms that fit in the region. No frequency list shows that they are distinct. Same-column clusters see nearly the same field (B-07); adjacent units are shifted by the design floor of one midrange AΣ = 654 MHz (about 950 MHz averaged over the calculated profile) while a unit's ESR lines spread over up to AΣ (up to 1050 MHz), so lines of neighbouring units can overlap; NMR lines of data qubits move by only about 2.5 MHz across the array, usable only at kHz-scale drive rates [C-007] that the paper does not budget; 27 % of clusters would not be 3P (A-06).

**Literature.** [13] quotes about 120 donors by citing this paper, so it is not independent support [C-018].

**Alternatives.** Collisions; idling colliding qubits, as the paper proposes, lowers the usable number by an amount not estimated.

**Standard practice.** Sample hyperfine values, list all driven lines, report the fraction of addressable qubits (P-14).

**Strongest reading.** The simulated gradient region is wide enough to hold about 120 donors in the proposed layout; how many are independently addressable is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6–8; C-018
- **Would settle it:** A collision-probability simulation over ESR and NMR lines for the 4-unit array.
- **Summary:** About 120 atoms fit geometrically in the simulated region; no frequency analysis shows they can be addressed independently.

### E-03: one antenna for all

**Claim (verbatim).** "enabling frequency multiplexing with a single microwave antenna, which greatly reduces the overhead of fan-out addressing lines" (abstract)

**Internal evidence.** Asserted. The ESR band implied by the design is several GHz (E-01), and no antenna bandwidth, drive power or Rabi uniformity is estimated.

**Literature.** A single antenna already drives ESR and NMR in the 11-qubit device of [11], without micromagnets [C-007].

**Alternatives.** Bandwidth or off-resonant drive limits could restrict the number per antenna.

**Standard practice.** Antenna response over the band and crosstalk estimate (P-14).

**Strongest reading.** Frequency multiplexing on one antenna is plausible in principle and needs no per-qubit drive line; that it serves this array is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: p.8; C-007
- **Would settle it:** An estimate of the antenna's drive field across the required band.
- **Summary:** Single-antenna driving is established at small scale; its use across this multi-GHz array is not analysed.

### E-04: design further validated by measurement

**Claim (verbatim).** "This design is further validated via magnetic measurements, which generally align with our micromagnetic simulations." (abstract)

**Internal evidence.** The only measurement disagrees in amplitude by a factor of about 30 and in the sign of the plotted Bz (D-05), and does not probe the qubit plane (D-06). No spin qubit or frequency is measured.

**Literature.** Not applicable.

**Alternatives.** As D-05.

**Standard practice.** Validation means quantitative agreement within stated uncertainties.

**Strongest reading.** Cobalt magnet pairs of about the design dimensions were fabricated and give a measurable stray field.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 4
- **Would settle it:** A magnetometry result that matches the model quantitatively.
- **Summary:** The paper's own data do not validate the design; they fall short of it by more than an order of magnitude.

### E-05: critical foundation

**Claim (verbatim).** "These results establish a critical foundation for the development of scalable silicon quantum computing with atomic qubits." (abstract)

**Internal evidence.** The statement has no testable criterion.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Name what the results make possible that was not before.

**Strongest reading.** The paper offers a design proposal with idealized field estimates.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.10
- **Would settle it:** A specific, testable statement of what is established.
- **Summary:** Too vague to test, and the validation it leans on fails.

### E-06: millions of qubits

**Claim (verbatim).** "it would be feasible to realize a scalable, fault-tolerant quantum computer integrating millions of qubits" (p.8)

**Internal evidence.** No analysis of module coupling, wiring, yield or error correction.

**Literature.** [33]–[35] report cavity coupling [C-020] and shuttling [C-021, C-022] in quantum-dot devices, not donor arrays (abstracts read).

**Alternatives.** Not applicable.

**Standard practice.** Present as outlook.

**Strongest reading.** An aspiration.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.8
- **Would settle it:** An inter-module coupling and error budget.
- **Summary:** An outlook statement with no analysis behind it.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
