# Group G

### G-01: Demonstration of NN readout

**Claim (verbatim).** "We demonstrated full-waveform neural-network readout of 15 ns optical pulses using a 28-pixel P-SNSPD." (Conclusion)

**Internal evidence.** Waveforms from 140 probe intensities are read by the trained network and give a POVM with monotonic, near-diagonal structure up to about m = 6 (Fig. 4(d)). The "15 ns" duration is not defined; I(t) in Fig. 2(a) has a half-maximum width of about 9 ns.

**Literature.** No cited work is needed.

**Alternatives.** A trivial output would not track n; the tomography excludes that.

**Standard practice.** P-6.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4(d), A5
- **Summary:** Tomography shows a working readout.

### G-02: Controlled comparison on same waveforms

**Check.** Stated in Sec. III.C. The threshold rule is not given (see D-03), but data are common to both.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Summary:** Same data, two readouts.

### G-03: Improvement is from readout

**Check.** Follows from the common data and from post-processing not recovering lost photons.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Summary:** Logical consequence of the design.

### G-04: FPGA real-time heralding

**Check.** No inference time, latency or hardware estimate is given; the CNN has about 1.1e5 parameters and pulses arrive at 10 MHz.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** A latency and resource estimate for the network on an FPGA.
- **Summary:** Feasibility is not examined.

### G-05: Extension to other detectors

**Check.** The stated recipe (measure response, noise, pulse profile; train on synthetic data) is general where responses add; no other detector is tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** Low
- **Summary:** A method that can be applied, not a performance claim.

## Group G summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-01
- Registry changes made in this phase: none
