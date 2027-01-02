# Group E: Significance

### E-01: Viable low-cost platform

**Claim (verbatim).** "These results establish the Red Pitaya as a viable low-cost platform for multiplexed MKID readout" (Sec. V)

**Internal evidence.** Three pixels are read together and respond to light. No readout noise spectrum, noise against the HEMT or device limit, crosstalk or cost is reported.

**Literature.** The title of a 2016 paper describes a Red Pitaya readout for kinetic inductance detectors (record only reached, so unverified) [C-003]. Established multiplexed readouts are assessed by noise spectral density [C-007].

**Alternatives.** None.

**Standard practice.** Viability for detector work normally requires showing that the electronics do not limit detector noise (P-10).

**Strongest reading.** A proof of concept: a Red Pitaya can demodulate three MKID tones and follow millisecond optical pulses.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; paper: Fig. 8; C-003; C-007
- **Would settle it:** Measure the readout noise spectrum, compare it with the detector noise and state the system cost.
- **Summary:** Shown as a three-pixel proof of concept; noise, crosstalk and cost are not reported.

### E-02: Path to larger arrays

**Claim (verbatim).** "opening a path toward larger arrays and more demanding applications in astrophysics and particle physics" (Sec. V)

**Internal evidence.** The design uses 64 of 80 DSP slices for 16 channels and about 50 MHz of IF bandwidth, already less than the span of the 15-pixel array. No scaling route (more boards, LO plan, polyphase filter bank) is given.

**Literature.** Larger systems use much wider bandwidth, for example 2 GHz [C-007].

**Alternatives.** None.

**Defence.** Sec. V words this as an outlook ("opening a path toward"), and Sec. III-B notes that one set of 16 DDS cores could serve both generation and demodulation, which would free resources. No result depends on the sentence.

**Standard practice.** A stated scaling plan with resource and bandwidth numbers would make the statement testable.

**Strongest reading.** The work is a small-scale starting point.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; paper: Sec. III-B; paper: Sec. III-D
- **Would settle it:** State the scaling architecture and its limits in tones, bandwidth and noise.
- **Summary:** No route past the bandwidth, DSP or channel limits is shown.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
