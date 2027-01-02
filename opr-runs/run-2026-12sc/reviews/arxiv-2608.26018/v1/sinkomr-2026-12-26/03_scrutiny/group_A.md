# Group A scrutiny

### A-01: noise-biased qubit by adding one tone

**Claim (verbatim).** "we introduce and experimentally realize a noise-biased qubit in a standard transmon-readout resonator circuit … by only adding a single microwave tone." (Abstract)

**Internal evidence.** Figs. 3-4 and Table I. From Table I, T1f/T2E = 2220/65 ≈ 34 and T1g/T2E ≈ 26, against about 1 for the g-e encoding (134/138). One Josephson junction and a 3D cavity (SI I). The gain is one added pump.

**Literature.** Prior noise-biased qubits read here use dedicated nonlinear elements [C-001, C-002, C-003]. No exhaustive novelty search was made.

**Alternatives.** The long T1 could be a readout or fit artefact; the gain-off points and the pump-frequency scan (Fig. S7) argue against this.

**Standard practice.** P-10, P-12. The pump needs its own filtered line (SI I.B), and the g-f gate uses a two-photon drive in place of the usual drive; neither adds a circuit element.

**Strongest reading.** A noise bias of about 30 (relaxation time over echo time) is shown on one device by adding a gain pump.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 3
- **Summary:** Bias of about 30 shown with one added pump on a standard transmon-cavity device.

### A-02: earlier qubits used specialized elements

**Check.** The three cited works use a SNAIL, an asymmetrically threaded SQUID and an autoparametric circuit [C-001, C-002, C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited examples use specialized circuit elements.

### A-03: four-wave mixing process

**Check.** The resonance condition 2ω = (ωa − α) + (ωb − 2χ) gives 6.069 GHz with the Table S2 values, matching the low-power resonance in Fig. 2b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated resonance condition matches the measured pump frequency.

### A-04: adiabatic-elimination gain rate

**Check.** Recomputed: the matrix element √2 ggain gives 4(√2 ggain)²/κb = 8ggain²/κb; 133 kHz gives κgain/2π = 165 kHz as stated. The reviewer's solution of Eqs. (S80)-(S81) reproduces the paper's simulated T1 values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard elimination; numbers recompute.

### A-05: frequency selectivity

**Check.** From Eq. (S69), γ(e,g)/γ(f,e) = κb²/[8(α+χ)² + 2κb²] ≈ 3×10⁻⁶. At large ggain off-resonant terms matter, which the paper says (p.6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Off-resonant gain on g-e is about a millionth of the resonant rate.

### A-06: speed limit of the two-photon gate

**Claim (verbatim).** "The conceptual speed limit of this gate is set by the detuning to the nearest unwanted transition. For the |g⟩ - |f⟩ encoding, this is 2/α = 1.85 ns" (p.4)

**Internal evidence.** 2/α with α = 2π×172 MHz is 1.85 ns, the inverse of the angular detuning α/2. No derivation or short-pulse data; the gates used are 120 ns.

**Literature.** No source is cited for this limit and none was checked.

**Alternatives.** A two-photon drive has an effective rate quadratic in the drive amplitude (Eqs. S73-S75) and stays two-photon only while the single-photon Rabi rate is well below α/2, so the usable gate time is much longer than the inverse detuning.

**Standard practice.** A speed claim would normally be backed by pulse simulations with leakage.

**Strongest reading.** α/2 sets the frequency scale that bounds the gate; it is not shown that gates near 2 ns are possible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4, Eqs. (S73)-(S75)
- **Would settle it:** A pulse simulation giving leakage against gate length for the two-photon drive.
- **Summary:** 2/α is a frequency scale, not a demonstrated or derived gate-time limit.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
