# Phase 3: Group E: Novelty, scalability and architecture

### E-01: Introduction of the edge-pass filter

**Claim (verbatim).** "Here we introduce a scalable edge-pass Purcell filter that separates the readout band from the protected qubit band by a single transmission edge" (Abstract)

**Internal evidence.** The paper shows two-section filters with up to five qubits per feedline, readout and T1 on three of them, and no simultaneous multiplexed readout.

**Literature.** Ref. [39] uses interdigitated capacitors and spiral inductors, a high-pass cutoff of 6.50 GHz, readout resonators in its passband above the qubits, and a standing-wave mode between two filters for reset [C-001]. Ref. [40] demonstrates an on-chip lumped high-pass ladder as a Purcell filter, operated sub-resonantly, with four resonators over 7.05-7.82 GHz [C-002]. A broadband stepped-impedance Purcell filter was reported in 2015 [C-003]. The paper cites [39] and [40] as a diplexer and its high-pass filter and calls the diplexer a bulky composite (p. 1); it does not compare its HPF with either.

**Alternatives.** The new element is the use of one filter type, high-pass or low-pass, on the feedline for both protection and reset, without the diplexer.

**Standard practice.** P-10.

**Strongest reading.** A two-section Chebyshev high-pass or low-pass feedline filter gives high-fidelity readout, several-fold T1 gain over a computed limit for most qubits, and a reset mode, on small test chips.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003
- **Would settle it:** A comparison table against [39] and [40], and a multiplexed demonstration.
- **Summary:** The HPF/LPF devices are demonstrated, but lumped high-pass Purcell filtering and a 6.5 GHz high-pass readout line with standing-wave reset exist; scaling is not shown.

### E-02: Bandwidth freedom

**Claim (verbatim).** "freeing the readout resonators from bandwidth constraint." (Abstract; p. 6)

**Internal evidence.** Resonators were placed at 6.7-6.9 GHz (HPF) and 4.5-4.7 GHz (LPF). Measured kappa_r/2pi: 6.85, 5.58, 2.58 MHz (HPF) and 10.00, 12.61, 3.00 MHz (LPF), a factor 2.7 and 4.2. Design values for kappa_r are not given. Measured passbands are finite (about 6.5-8.4 GHz and 3-5 GHz; upper and lower ends may include the measurement chain). The simulated HPF passband is flat to 8 GHz.

**Literature.** Ref. [40] treats a flat external linewidth across the band as the thing to engineer, and measures 7.6-10.7 MHz over 7.05-7.82 GHz [C-002].

**Alternatives.** The kappa spread can come from intended design, position on the 5 mm line (a standing wave) or passband ripple; the paper does not separate these.

**Standard practice.** P-10: no broad-band multiplexing test.

**Strongest reading.** The filter has no upper (HPF) or lower (LPF) passband corner in its ideal circuit, so resonator frequencies are less restricted than with a bandpass filter. Real devices retain ripple, position dependence and parasitic limits.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; p. 5; Fig. 1d,h; C-002
- **Would settle it:** Measured external linewidth against frequency over at least 1 GHz, compared with design.
- **Summary:** A wide passband is simulated, but only a 0.2 GHz span was used, and resonator linewidths vary two- to four-fold within it.

### E-03: Limit of bandpass filters

**Check.** Single-pole resonant filters have a known trade-off between resonator bandwidth and protection [C-002]; the footprint of distributed filters is of order a wavelength fraction. Broadband bandpass designs soften but do not remove this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The bandwidth-protection trade-off of resonant filters is established.

### E-04: Integration compatibility

**Check.** Both geometries were fabricated and measured. The wording is modest ('indicate').

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Filters were built and operated in both planar and flip-chip geometries.

### E-05: Footprint and wiring

**Claim (verbatim).** "this architecture reduces both the footprint and the wiring overhead per qubit" (p. 6)

**Internal evidence.** Fig. 4d is schematic, captioned "envisioned". The paper says experimentally validating it remains to be addressed (p. 6, last paragraph).

**Literature.** None needed.

**Alternatives.** Qubit-to-filter couplers add area and capacitance, which may offset the saving.

**Standard practice.** P-10.

**Strongest reading.** Sharing one feedline filter for readout and reset avoids a separate reset structure in principle.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; p. 6
- **Would settle it:** Area and line counts per qubit against a stated baseline for a laid-out unit cell.
- **Summary:** The saving is asserted for an envisioned, unbuilt architecture with no area or line count; the paper says validation remains.

### E-06: Unified architecture

**Claim (verbatim).** "This leads to a compact architecture that unifies fast, high-fidelity readout, Purcell protection, and effective reset within a single filter" (Abstract)

**Internal evidence.** Readout and T1 for the HPF come from different chips (flip-chip and planar). Reset was shown only for the LPF. The 150 ns reset uses the readout resonator, which does not need the filter's mode. The filter's own mode takes 8.5 us, with no residual stated. The discussion states that faster reset and validation of the integrated architecture "remain to be addressed".

**Literature.** Ref. [39] reports 100 ns reset on a filter-defined mode [C-001].

**Alternatives.** A broader mode at lower order would speed reset and lower protection.

**Standard practice.** P-10: conclusion is stronger than the results.

**Strongest reading.** One filter type supports high-fidelity readout and Purcell suppression, and has a mode that can empty a qubit slowly. A unified fast architecture is a proposal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; Fig. 4b,c
- **Would settle it:** One device showing readout, T1 and filter-mode reset with residual and time competitive for error correction.
- **Summary:** Each function is shown in part on separate devices; fast reset used the resonator, the filter-mode reset takes 8.5 us, and the architecture is unbuilt.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: none
- Registry changes made in this phase: none
