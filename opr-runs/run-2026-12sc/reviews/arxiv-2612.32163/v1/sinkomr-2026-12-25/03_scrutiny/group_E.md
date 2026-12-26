# Phase 3: Group E: Conclusions and implications

### E-01: Reversible gates avoid large nonadiabatic dissipation

**Claim (verbatim).** "In this design, reversible logic gates are used as building blocks to avoid large energy dissipation due to nonadiabatic switching, whereas garbage data are deliberately erased to reduce hardware complexity." (Abstract)

**Internal evidence.** The quasi-reversible curve keeps falling to 0.1 GHz while the irreversible one saturates (C-03). The hardware half is definitional relative to restoring garbage (A-02).

**Literature.** Ref 27 [C-001].

**Alternatives.** Small residual events (C-04) do not amount to 'large' dissipation.

**Standard practice.** Simulation only; no energy measured (P-14).

**Strongest reading.** As written, in simulation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-001
- **Summary:** The simulated adder shows no nonadiabatic plateau.

### E-02: Scalable approach to large-scale circuits

**Claim (verbatim).** "We reported quasi-reversible circuit design as a scalable approach towards large-scale AQFP-based reversible computing." (Conclusions, p. 8)

**Internal evidence.** Largest circuit: 1722 junctions, 100 kHz, with its sequencing emulated (D-01). No analysis of how margins, latency, errors or wiring change with size.

**Literature.** Spread-induced error and dissipation at scale have been estimated for AQFP logic of this type in a 2025 preprint [C-002].

**Alternatives.** Small-circuit success may not carry to large ones (parameter spread, clock distribution, latency).

**Standard practice.** Scalability claims normally come with a scaling analysis.

**Strongest reading.** The design style composes into combinational and sequential circuits of up to about two thousand junctions at low speed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4; C-002
- **Would settle it:** Margins, errors and energy versus circuit size and clock frequency, including fabrication spread.
- **Summary:** Shown up to a 1722-junction circuit at 100 kHz; scaling behaviour is not studied.

### E-03: Feasibility of ultralow-power computing systems

**Claim (verbatim).** "These results indicate the feasibility of ultralow-power quasi-reversible computing systems." (Abstract)

**Internal evidence.** All measurements are at 100 kHz, four orders of magnitude below the 1 GHz of the energy claim. No energy is measured; the only circuit-level energy simulation is of the adder, at 0 K with nominal parameters. The abstract says the energy figure comes from simulation; it does not say the demonstrations are at 100 kHz.

**Literature.** AQFP energy has been measured at 1 GHz on a >1000-junction adder (abstract) [C-007], and AQFP processor units tested to 2.5 GHz (abstract) [C-010], so such tests are within established practice.

**Alternatives.** At speed, spread, clocking or the omitted-buffer interactions could reduce margins or raise dissipation.

**Standard practice.** High-speed test and power measurement (P-13, P-14).

**Defence (Phase 7).** The claim is hedged ('indicate the feasibility') and the abstract says the energy figure is simulated. Neither the abstract nor the Conclusions says operation was tested only at 100 kHz, four orders below the frequency of the energy figure, so the finding stands; experts might weigh the hedge more heavily.

**Strongest reading.** Low-speed logic function of quasi-reversible AQFP circuits, plus simulated energy that indicates a low-power prospect.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5-8; C-007; C-010
- **Would settle it:** Operation and measured excitation-power loss of a quasi-reversible circuit near 1 GHz.
- **Summary:** Function is shown at 100 kHz; the energy advantage is only simulated, for the adder, at GHz.

### E-04: Erasure as an effective strategy

**Claim (verbatim).** "deliberately allowing information erasure, rather than pursuing complete reversibility, can be an effective strategy for realizing energyefficient computing systems at finite operating frequencies" (Conclusions, p. 8)

**Internal evidence.** Follows from the two-orders-of-magnitude gap between erasure and switching terms (A-05).

**Literature.** Consistent with a theoretical preprint on when erasure is energy-optimal [C-009].

**Alternatives.** With much slower clocks the conclusion could reverse.

**Standard practice.** Hedged wording matches the evidence.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 3b; C-009
- **Summary:** Worded as a possibility, and the paper's numbers support it for AQFP at GHz.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
