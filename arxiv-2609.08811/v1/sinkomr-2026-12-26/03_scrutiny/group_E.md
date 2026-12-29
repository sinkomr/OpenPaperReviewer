# Group E: Significance and outlook

### E-01: Limits of conventional readout

**Claim (verbatim).** "However, conventional single-channel edge-triggered readout struggles to resolve the photon number n in real time or to characterize how timing jitter depends on n." (Abstract)

**Internal evidence.** Introduction argues from the need to change μ and threshold.

**Literature.** Tiedau et al. resolve pixel number with one channel using both edges [C-001]; Sidorova et al. model jitter against photon number [C-006].

**Alternatives.** 'Conventional' may mean one rising threshold only.

**Standard practice.** P-25.

**Strongest reading.** A single rising threshold does not give n.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-006
- **Would settle it:** Narrow the sentence to single-threshold rising-edge readout.
- **Summary:** True of a single rising-edge threshold; single-channel dual-edge readout and jitter-versus-n studies existed.

### E-02: Robust, low-latency scheme

**Claim (verbatim).** "Altogether, our results establish dual-triggering as a robust, low-latency readout scheme for PNR detectors" (Abstract)

**Internal evidence.** One device, one bias, one rate, one μ; assignment made offline from fits. No latency number. Arrival at the falling threshold takes of order 10–20 ns after the rising edge (Fig. 1), which bounds but does not measure latency.

**Literature.** Time-over-threshold readout of series SNSPDs is established [C-001].

**Alternatives.** Drift of baseline or gain would move fixed Δt windows. The boundaries do not move when the prior changes (p. 5, C-06), which is robustness to the prior only, not to operating conditions.

**Standard practice.** P-27 not met.

**Strongest reading.** Dual-edge timing gave clean click-number separation in this run.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III; Sec. IV
- **Would settle it:** Real-time assignment with measured latency, repeated over rates, intensities, bias and days.
- **Summary:** The scheme separates click numbers in one data set; neither latency nor robustness to rate, bias, intensity or time was measured.

### E-03: No splitting into many channels

**Claim (verbatim).** "It removes the need to split the signal into many channels for coincidence counting, which comes with the downside of requiring multiple coax lines and reduced amplitude" (Sec. IV, p. 7)

**Internal evidence.** Fig. 2 uses a 1×4 splitter; amplitudes drop from 128 to 35 mV.

**Literature.** Single-channel both-edge readout was shown in [C-001].

**Alternatives.** A time tagger that records both edges on one input removes the split.

**Standard practice.** P-11.

**Strongest reading.** The series architecture needs one cryogenic readout line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Data from a single channel with both edges, or a two-way split.
- **Summary:** One cryogenic line suffices, but this demonstration itself split the signal four ways.

### E-04: Real-time use and further metrics

**Claim (verbatim).** "Moreover, this separation makes complex post-signal processing14 no longer necessary, allows for real-time signal processing, and enables the determination of n-dependent detector metrics." (Sec. IV, p. 7)

**Internal evidence.** Fig. 6 gives two metrics. Dead time and efficiency are named but not measured.

**Literature.** Hao et al. process oscilloscope records offline [C-010].

**Alternatives.** Fixed time windows are simple enough for hardware, which is plausible but not shown.

**Standard practice.** P-27.

**Strongest reading.** Window thresholding on Δt is computationally simple.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** An online implementation with throughput and latency.
- **Summary:** Only jitter and mean delay were extracted, offline; no real-time processing is shown.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
