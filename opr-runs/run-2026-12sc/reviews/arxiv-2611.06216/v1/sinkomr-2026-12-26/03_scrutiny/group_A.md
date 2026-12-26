# Group A: Device and design

### A-01: compact dissipator and unconditional reset

**Claim (verbatim).** "This work proposes a compact on-chip dissipator consisting of two transmon dissipation modes and a thin-film resistor, and experimentally demonstrates an unconditional reset protocol." (Abstract)

**Internal evidence.** Figs. 1–2 show the device, two avoided crossings and damped swaps with mode 2; Fig. 3 shows that a flux pulse and wait, with no measurement or feedback, lowers P(1|0). Fig. 4 shows n-round behaviour.

**Literature.** Resistor-loaded dissipation is established circuit theory [C-001]; other unconditional resets exist [C-007, C-008, C-009].

**Alternatives.** A change in readout from the flux pulse could mimic a lower P(1|0); the unchanged |1⟩ histograms in Fig. 3(c) argue against it. No off-resonant pulse control is shown (P-4), which is a note only.

**Standard practice.** Meets the basics for a device demonstration. "Compact" is not quantified against alternatives (scale bar only).

**Strongest reading.** A two-mode resistive dissipator on a flux-tunable transmon performs a measurement-free reset. That is the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1–4
- **Summary:** Spectroscopy, swap dynamics and reset data show the device works as a measurement-free reset.

### A-02: no additional control lines

**Check.** Figs. 1(a) and 3(a) show the reset driven only by the qubit's flux bias, with the dissipator fixed-frequency. The device does need a flux-tunable qubit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1, 3(a)
- **Summary:** The dissipator has no drive or flux line of its own.

### A-03: coupling strengths and √2 scaling

**Check.** The Fig. 2(a) inset splitting (about 16 ± 2 MHz) matches 2g for g/2π = 8.46 MHz. Peak spacings read from Fig. 2(c) and (e) are about 54 and 41 ns (±3 ns), a ratio 1.3 ± 0.1, compatible with √2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Splitting and oscillation periods agree with the quoted coupling and its √2 scaling.

### A-04: passive decay is faster than continuous exchange

**Check.** Under resonant exchange an excitation spends about half its time in the lossy mode, so the envelope decays more slowly than the mode itself: 0.64 against 0.92 MHz (Fig. 2(c), (e), (g)).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Measured rates and the expected hybridization agree.

### A-05: design and measurement agree

**Check.** Table S2: ω1, ω2, g1q, g2q and Γ2 agree within about 1–11 %. Γ1 has no measured value, so agreement is not tested for it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All measured entries of Table S2 are close to the simulated ones.

### A-06: design parameters listed

**Claim (verbatim).** "Table S1 lists the design parameters of the device." (SM p.10)

**Internal evidence.** Eq. (S3) contains a capacitance Cr between the resistor node and node 1; Table S1 gives Ccr, R and the others but no Cr. Calculation (this review): a linear network solve with Table S1, resistor from node 4 to ground and Cr = 0, gives mode frequencies of 3.46 and 4.03 GHz (linear), which after subtracting a charging energy of about 0.35 GHz agree with 3.125 and 3.676 GHz, and Γ2/2π = 0.905 MHz (table: 0.91), but Γ1/2π ≈ 0.003 MHz (table: 1.71). No single Cr from 0 to 30 fF gives both rates, and placing R between nodes 4 and 1 (as the potential in Eq. (S2) suggests) gives 1.40 and 1.52 MHz. The topology is therefore ambiguous from the text.

**Literature.** Not needed.

**Alternatives.** This review's model may not be the authors' model; that is itself the point, since the text does not fix it.

**Standard practice.** A design table should let a reader recompute the simulated column (P-10).

**Strongest reading.** Most parameters are listed and reproduce the frequencies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (S3), Tables S1–S2
- **Would settle it:** Cr, the resistor's two terminals, and the method used for the simulated Γ values.
- **Summary:** Cr is missing and the simulated Γ1 and Γ2 could not both be reproduced.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: A-06 quote narrowed to its first sentence
