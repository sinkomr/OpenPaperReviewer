# Group E: Cosmic-ray glitches

### E-01: L2 environment

**Check.** C-007 gives the Planck particle flux and energies at L2; C-008 gives JWST hit rates and their solar-cycle dependence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Summary:** The cited missions characterised the L2 particle environment.

### E-02: array-level mitigation

**Claim (verbatim).** "have incorporated those principles into the design of both FIRESS and PRIMAger arrays.16, 17" (Sec. 3.1)

**Internal evidence.** Stated without further evidence.

**Literature.** C-003 demonstrates phonon down-conversion layers and membranes. C-004 says a low-Tc Ti layer 'has been implemented in a PRIMA FIRESS prototype array with 1008 pixels'. Neither passage covers PRIMAger arrays.

**Alternatives.** PRIMAger arrays may well include the layer; the point is only what is cited.

**Standard practice.** A citation for the PRIMAger design.

**Strongest reading.** The mitigation is in a FIRESS prototype design.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** A reference describing the PRIMAger array design.
- **Summary:** The cited works show the technique and its use in a FIRESS prototype array; neither shows it for PRIMAger.

### E-03: glitch decay time

**Claim (verbatim).** "Subsequent pair recombination and phonon dissipation lead to an exponentially decaying tail with characteristic times of less than 1 ms." (Sec. 3.1)

**Internal evidence.** The Fig. 4 pulses last about 0.5 ms and have flat tops and abrupt ends, not visible exponential tails.

**Literature.** C-004 measures a quasiparticle lifetime near 250 microseconds. C-001 says PRIMA KIDs have time constants of approximately 1 ms. C-003 notes lifetimes above 1 ms at the low backgrounds of space.

**Alternatives.** The lifetime depends on the material and loading.

**Standard practice.** Fitted decay times from the lab data.

**Strongest reading.** Decay times are of order 1 ms or shorter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-001; C-004
- **Would settle it:** Pulse fits on the FIRESS array under representative loading.
- **Summary:** Typical PRIMA lifetimes are below or near 1 ms, but not a strict bound.

### E-04: hits per science sample

**Check.** The claim speaks of "the detectors", plural. C-004 (ref. [17]) measures 0.1 to 0.38 glitches per second per pixel on a FIRESS prototype and scales by 75 for L2: 7.5 to 29 per second per pixel. Over 2.5 to 10 ms (100 to 400 Hz) that is 0.02 to 0.29 hits per detector per sample, or about 19 to 290 over 1008 detectors (calculation). The statement holds for the array. It would not hold for a single detector, so the paper could say which is meant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-007
- **Summary:** Holds over an array of detectors; for one detector the cited projection gives fewer than one hit per sample.

### E-05: module implemented

**Check.** The twin-output design (same channel, removal on and off) is a clean control: outside the pulses the traces coincide, and during them the filtered output holds a constant value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 shows parallel pass-through and filtered outputs of one channel.

### E-06: resource use

**Claim (verbatim).** "This method is low on resource utilization" (Sec. 3.1)

**Internal evidence.** No LUT, register, BRAM or DSP numbers are shown.

**Literature.** None cited.

**Alternatives.** A running mean per channel for about a thousand channels needs memory; it may well be small on a KU060.

**Standard practice.** A utilisation table.

**Strongest reading.** The algorithm is simple in form.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1
- **Would settle it:** Post-implementation utilisation of the module for 1008 channels.
- **Summary:** No resource figures are given.

### E-07: performance at expected rates

**Claim (verbatim).** "performs well for the expected count rates" (Sec. 3.1)

**Internal evidence.** The only test shown is two events in 4 s on one channel, about 0.5 per second. No simulation, efficiency, false-trigger rate or live-time fraction is given.

**Literature.** C-004 projects about 7.5 to 29 glitches per second per pixel at L2, 15 to 60 times the rate in the test.

**Alternatives.** Small pulses, pile-up during a hold and baseline drifts could degrade a threshold-and-hold filter.

**Standard practice.** Injected-pulse tests over amplitude and rate (P-16).

**Strongest reading.** The module removed most samples of two large isolated pulses.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1, Fig. 4; C-004
- **Would settle it:** Efficiency, false-trigger rate and dead fraction from injected or source-driven pulses at L2 rates.
- **Summary:** No expected rate is stated and no efficiency, false-trigger or lost-data figure is measured.

### E-08: origin of the pulses

**Claim (verbatim).** "During the 4 second timestream two cosmic ray hits were observed" (Sec. 3.1)

**Internal evidence.** One channel; no coincidence with other channels and no other discriminator.

**Literature.** C-004, on a FIRESS prototype, concluded that most low-multiplicity glitches it saw were not caused by cosmic rays. Its lab rate of 0.1 to 0.38 per second per pixel is compatible with two events in 4 s.

**Alternatives.** Gamma rays from radioactivity, electronic transients or other low-multiplicity glitches. Nothing shown excludes them.

**Standard practice.** Coincidence across channels (P-17).

**Strongest reading.** Two large fast pulses occurred and are of the kind the module is meant to remove.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-004
- **Would settle it:** Simultaneous timestreams of other channels at those two times.
- **Summary:** Two pulses in one channel are not shown to be cosmic rays.

### E-09: removal of the two pulses

**Claim (verbatim).** "and successfully removed by the module." (Sec. 3.1)

**Internal evidence.** Pulse 1 is replaced by the held value. In pulse 2 the output passes a sample at about -1.41 rad, 0.8 rad above baseline, about a third of the 2.4 rad height. The paper states this in the next sentence and the caption.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Quote the residual.

**Strongest reading.** The first pulse and all but one sample of the second were removed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4, Sec. 3.1
- **Would settle it:** The same test with a lower de-trigger threshold.
- **Summary:** One pulse is removed; one sample of the second, about a third of its height, passes.

### E-10: de-trigger threshold

**Check.** The claim, "above 5-sigma", is true as written and agrees with the caption. Under the described logic, a sample is output unchanged only after de-triggering. The passed sample of pulse 2 lies 0.80 rad from the held mean, while a pulse-1 sample 0.97 rad away was still held, which puts the low threshold at about 0.80 to 0.97 rad (assumption: comparison with the held mean, no pipeline offset). Baseline scatter read from Fig. 4 is about 0.03 to 0.04 rad, so the level is of order 20 to 30 sigma. Stating the value in radians would help.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Sec. 3.1
- **Summary:** True as written; the plot suggests the level was much higher, roughly 20 sigma or more.

### E-11: adjustable threshold

**Check.** A statement of capability. Behaviour at 1 to 2 sigma, mentioned in the caption, is untested: with a 1 sigma level, Gaussian noise exceeds it about 32% of the time, which could lengthen holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, Fig. 4 caption
- **Summary:** The threshold is described as programmable.

### E-12: real-time demonstration

**Check.** Fig. 4 shows real-time detection and hold in gateware with a pass-through control. 'Cosmic ray' as the origin is judged in E-08 and completeness in E-09; neither is needed for the demonstration of pulse removal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** A real-time demonstration on two pulses is shown, with its residual disclosed.

## Group E summary

- Verdicts: 6 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
