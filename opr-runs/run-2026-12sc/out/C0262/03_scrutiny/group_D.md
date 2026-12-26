# Group D: Readout, comparisons and significance

### D-01: 500 ns readout without JPA

**Check.** Fig. 4(d) without reset gives (98.60 + 92.67)/2 = 95.6 % mean assignment fidelity at 500 ns, and Fig. 5 shows no parametric amplifier.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Summary:** Single-shot histograms are shown, with about 96 percent mean assignment fidelity.

### D-02: scalable solution resolving the trade-off

**Claim (verbatim).** "Our work provides a scalable hardware solution that resolves the traditional trade-off between fast qubit operations and qubit protection" (Abstract; Sec. V)

**Internal evidence.** Protection, readout and reset are shown together for Q1. No multiplexed readout, simultaneous reset, interaction measurement or second qubit appears.

**Literature.** Broadband shared Purcell filters and filter-based reset exist in the cited work [C-004], [C-005].

**Alternatives.** Crosstalk, frequency crowding and fabrication spread could limit scaling.

**Standard practice.** Multi-qubit operation (P-7).

**Strongest reading.** For one qubit, a compact distributed filter gives a Purcell limit above 1 ms over about 0.9 GHz with 500 ns readout and 100 ns reset.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; paper: Fig. 3; paper: App. C
- **Would settle it:** Simultaneous operation of several qubits on the shared filter.
- **Summary:** One qubit shows protection with fast readout and reset; scaling is not tested.

### D-03: design flexibility beyond earlier multimode filters

**Claim (verbatim).** "The readout, protection, and reset bands are independently parameterizable, offering greater design flexibility than previous multi-mode filters [31]." (Sec. V)

**Internal evidence.** The reset frequency has its own stub length; its linewidth follows the bandstop length and the readout needs compensation (Appendix B).

**Literature.** Gu et al. (preprint) use two modes of one resonator, which ties reset and readout frequencies more tightly [C-005].

**Alternatives.** None.

**Standard practice.** Compare tunable ranges quantitatively (P-7).

**Strongest reading.** The reset frequency is adjustable more freely than in a design using harmonics of one resonator.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B; C-005
- **Would settle it:** A table of which parameters set which band property.
- **Summary:** A separate reset stub adds a degree of freedom, but the bands are not fully independent.

### D-04: stray interactions in previous architectures

**Claim (verbatim).** "In contrast to previous multi-purpose architectures that rely on direct qubit-filter coupling and suffer from stray interactions [30, 31]" (Sec. V; Sec. IV)

**Internal evidence.** Sec. IV words this as 'can introduce'; Sec. V as 'suffer from'.

**Literature.** Gu et al. write that parasitic interactions 'must be carefully addressed' [C-005]. The Ding et al. preprint couples qubits to a shared dissipative line and reports no measured stray interaction [C-004]. Published versions were not opened.

**Alternatives.** None.

**Standard practice.** Word as a risk.

**Strongest reading.** Direct coupling to a shared filter can mediate qubit interactions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005
- **Would settle it:** A cited measurement of the interaction in such a device.
- **Summary:** The preprints couple qubits to shared lines; one names interaction as a concern, neither reports measuring it.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
