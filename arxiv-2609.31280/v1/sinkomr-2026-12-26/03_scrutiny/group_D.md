# Group D: Interpretation and implications

### D-01: TLSs are intrinsic

**Check.** Long-lived resonances appear in a single transmon with no junction array, so arrays are not required; their location (junction, interface or elsewhere) is not determined, and the sentence is worded "suggest". Prior transmon work [C-001] points the same way.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Presence without a junction array is shown.

### D-02: Only fluxonium before

**Claim (verbatim).** "Previously, they have only been reported in fluxonium qubits, where they were associated with JJ arrays [20–22]." (p. 1)

**Internal evidence.** The statement rests only on citations.

**Literature.** Odeh et al. report long-lived TLSs, with 34 µs lifetime against a qubit T1 of 0.42 µs, and non-Markovian dynamics in a flux-tunable transmon on a phononic-bandgap membrane [C-001]. Ref. [22] itself cites that work. Also, [20] and [21] use granular-aluminium fluxonium, not junction arrays [C-003, C-004]; only [22] associates the TLSs with a junction chain [C-005].

**Alternatives.** The Odeh device's long TLS lifetime comes from an engineered phonon bandgap, so a narrower statement (ordinary planar transmons) might hold; the paper does not make it. The paper's own conclusion that such TLSs are not specific to junction arrays (p. 4) survives the correction.

**Standard practice.** Cite and distinguish prior transmon observations.

**Strongest reading.** Long-lived TLSs have been studied mainly in fluxonium, and in transmons with engineered phonon bandgaps.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-003; C-004; C-005
- **Would settle it:** Revise the prior-work statement.
- **Summary:** A transmon observation predates this; the correction leaves the conclusions standing.

### D-03: Long-lasting excitation

**Check.** Fitted lifetimes of 20 µs to 1 ms exceed single-qubit and two-qubit gate times of tens of nanoseconds by three orders of magnitude.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the measured lifetimes.

### D-04: Hundreds of QEC cycles

**Check.** 20 µs to 1 ms over a 1 µs cycle is 20 to 1000 cycles; "can ... for hundreds" holds for the slower TLSs. Effects of QEC resets on the TLS are not studied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic is right.

### D-05: Gate fidelity protocol-dependent

**Claim (verbatim).** "Consequently, the environment retains a memory of prior dynamics, and properties like gate fidelity become non-Markovian and protocol-dependent." (Abstract, p. 1)

**Internal evidence.** Memory is supported by Figs. 3 and 4. No gate, benchmarking or error-rate measurement appears anywhere in the paper.

**Literature.** [35] is a tunable-coupler gate proposal with no memory or history dependence [C-006]; [37] is on ultrafast gates and leakage [C-007]; [36] and [38] are numerical studies of gates with non-Markovian reservoirs [C-008, C-011].

**Alternatives.** The effect on gate error depends on g, detuning and the sequence; with 9 % of the band affected, idle operating points may avoid it.

**Standard practice.** Benchmarking at a TLS frequency after different histories (P-4).

**Strongest reading.** The environment keeps a memory; theory indicates gate performance can then depend on history.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4; C-006; C-007; C-008
- **Would settle it:** Interleaved benchmarking on and off a long-lived TLS with controlled prior excitation.
- **Summary:** No gate data; the protocol dependence is an inference, and two of four citations do not address it.

### D-06: Identify and bypass

**Check.** The pump–probe locates resonances, and a tunable qubit can then avoid those frequencies; avoidance itself is not demonstrated but needs no further physics.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Identification is shown; avoidance follows.

### D-07: Relaxation spectroscopy biased

**Claim (verbatim).** "traditional relaxation spectroscopy inherently excites long-lived TLSs, biasing the characterization of qubit excitation by the non-Markovian behavior" (p. 3)

**Internal evidence.** SM III argues that relaxation traces (Fig. S2) deviate subtly and ambiguously when long-lived TLSs are present. No side-by-side measurement shows a bias in excitation values, and "inherently excites" applies only when the qubit is near resonance with a TLS long enough.

**Literature.** Pumping of long-lived TLSs by repeated qubit excitation is reported in [20] [C-003].

**Alternatives.** A relaxation protocol with long waits would not accumulate polarization.

**Standard practice.** A measured comparison.

**Strongest reading.** Relaxation protocols that excite the qubit can populate long-lived TLSs and bias later excitation measurements.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Sec. III; C-003
- **Would settle it:** Excitation spectrum with and without preceding relaxation runs.
- **Summary:** Possible bias, not measured here.

### D-08: Contrast with calibration

**Claim (verbatim).** "these findings are distinct from the notion underlying continuous qubit calibration that the qubit environment is Markovian [9]." (p. 5)

**Internal evidence.** Citation statement only.

**Literature.** [9] studies T1 fluctuations from TLS spectral diffusion and their relevance to calibration; the preprint read states no Markovian assumption [C-009]. The published text was not opened.

**Alternatives.** The notion may be implicit in the use of a single T1.

**Standard practice.** None.

**Strongest reading.** Calibration practice usually treats decay as a single time-local rate.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** Read the published Ref. [9] or reword without the citation.
- **Summary:** The published source was not opened and the preprint does not say this.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
