# Group B: Qubit coherence

### B-01: negligible impact on T1

**Claim (verbatim).** "negligible impact on the qubit T1" (Abstract)

**Internal evidence.** Table S3: T1 of six qubits with dissipators is 32, 73, 68, 35, 45, 18 µs (mean 45 µs, standard deviation 21 µs); two without are 48 and 48 µs. Calculation: the standard error of the six-qubit mean is 21/√6 = 8.5 µs, so a 95 % interval (t = 2.57, 5 degrees of freedom) is about ±22 µs, or ±45 % of 48 µs. A loss of a third of T1 would not be detected. On the reset qubit T1 falls from 68 ± 2 to 49 ± 3 µs (28 %) at 177 MHz from mode 2, which the paper states; Fig. S1 gives a Purcell limit above 10³ µs there, so that drop cannot be assigned to the dissipator. The outlook (p.5) lists "mitigating its impact on transmon decoherence" as open. The simulated Purcell limit is only "> 300 µs": at T1 = 68 µs that still permits up to 68/300 ≈ 20 % of the decay rate.

**Literature.** Purcell-limit formula as in [C-002].

**Alternatives.** Qubit-to-qubit T1 spread (two-level defects) explains the scatter and can hide an effect of either sign.

**Standard practice.** A matched comparison needs more reference qubits, or the same qubit's measured T1(f) against a simulation without the dissipator (P-11, P-16).

**Strongest reading.** No large degradation is visible across the chip; by the paper's own simulation the dissipator limits T1 to no less than about 300 µs at the sweet point, which is negligible only for qubits with T1 well below that. The paper asks for an appropriate frequency arrangement relative to mode 2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S3; Fig. S1; Fig. S3(a); p.5; p.10
- **Would settle it:** T1 versus frequency with and without a dissipator, or many more reference qubits.
- **Summary:** Six against two qubits cannot exclude a sizeable loss, and the simulation alone still allows about a fifth of the decay rate.

### B-02: no statistically significant difference

**Check.** Recomputed: difference of means −3 µs against a standard error of 8.5 µs, so not significant. The statement is true but carries little weight (see B-01). No test is named. Table S3 gives Q0105 as 45 ± 1 µs and Fig. S2 as 44 ± 1 µs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True as a statement about these eight values, though the test has little power.

### B-03: simulated Purcell limit above 300 µs

**Check.** Estimate (this review): (g/Δ)²·Γ for both modes with Table S2 values gives total rates of about 3–4 ×10³ s⁻¹ at the sweet point, T1 ≈ 240–350 µs, the same order as the finite-element result. The estimate is cruder than the simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An order-of-magnitude estimate agrees with the simulation.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
