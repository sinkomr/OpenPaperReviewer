# Group C: Noise and sensitivity

### C-01: sub-100 aT/√Hz at tens of kHz

**Claim (verbatim).** "A state-of-the-art broadband magnetometer with a sensitivity of sub-100 aT/Hz1/2 at tens of kHz has been realized" (Abstract)

**Internal evidence.** Fig. 2b (1024 spectra of 1 s): between about 20 and 40 kHz the noise floor lies at 70–90 aT/√Hz, below the 100 aT line apart from narrow peaks. Below about 11 kHz it is above 100. Fig. 10 shows that the floor is the readout SQUID's, so the value is SQUID noise divided by the model gain. Sanity check: 80 aT × 6e-5 Wb/T = 4.8e-21 Wb/√Hz = 2.3 µΦ0/√Hz, an ordinary SQUID flux noise.

**Literature.** SHAFT reports 150 aT/√Hz, "at the level of" the most sensitive broadband measurements [C-001]. PTB quotes about 61 aT/√Hz intrinsic for a large pickup coil, computed from flux noise, with measured noise dominated by ambient [C-013].

**Alternatives.** An overestimated gain would lower the quoted noise. The direct calibration (B-04) lies about 10–20 % below GAη near 20–30 kHz (floor still below 100) and about 35 % below near 40 kHz (floor then about 120).

**Standard practice.** An uncertainty from gain and coupling is absent (P-3, P-4).

**Strongest reading.** A measured floor below 100 aT/√Hz in part of the tens-of-kHz range, at least about 20–30 kHz. That is what the claim says. The band over which it holds depends on the gain.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 9c, 10; C-001
- **Summary:** Floor near 75–80 aT/√Hz at 20–30 kHz, conditional on the modelled gain.

### C-02: 66 aT/√Hz, nearly three-fold better

**Claim (verbatim).** "At 24 kHz, the sensitivity was 66 aT/Hz1/2, representing a nearly three-fold improvement over the previous best result demonstrated with a single SQUID [33]." (p. 3)

**Internal evidence.** In Fig. 2b, 66 aT is at the lower edge of the noise band near 24 kHz (about 68–82). No averaging window is given.

**Literature.** [33] gives 150 aT/√Hz [C-001]. 150/66 = 2.3; with a typical 75–80 aT it is about 1.9. [33] does not describe its value as a single-SQUID record.

**Alternatives.** A single low bin of a noisy spectrum.

**Standard practice.** Quote a band median with an uncertainty.

**Strongest reading.** About a two-fold lower floor than SHAFT's.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** C-01
- **Basis:** paper: Fig. 2b; C-001
- **Would settle it:** The median floor around 24 kHz.
- **Summary:** The ratio is 2.3 at best, about 1.9 for a typical floor.

### C-03: never achieved by any other broadband magnetometer

**Claim (verbatim).** "a regime that has never been achieved by any other broadband magnetometers." (Summary)

**Internal evidence.** Asserted; the only comparison is with [33].

**Literature.** A PTB multichannel SQUID system quotes about 61 aT/√Hz intrinsic white noise for its large coil, but its measured noise was ambient-dominated [C-013]. I found no measured lower value, and my search was brief.

**Alternatives.** Not applicable.

**Standard practice.** A priority claim needs a survey and a definition (measured field noise, bandwidth).

**Strongest reading.** Below the compared value [C-001].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** C-01
- **Basis:** paper: Summary; C-013
- **Would settle it:** A table of measured broadband field noise.
- **Summary:** "Never" is not shown.

### C-04: peaks come from the environment

**Check.** Fig. 10: peaks are strong with the input circuit connected and weaker with the SQUID input shorted, so most enter through the pickup path. Specific sources are not identified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Peaks mostly disappear when the input is disconnected.

### C-05: floor limited by the readout SQUID

**Check.** In Fig. 10 the floors of the complete system, without ferrite, and with shorted SQUID input coincide, and the room-temperature electronics lie far below. Only one y tick is labelled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Substitution measurements give the same floor.

### C-06: simulated ferrite noise

**Claim (verbatim).** "Following the method describe in [32], the intrinsic magnetization noise of the MnZn ferrite can be simulated, as the green line in Fig. 10 shows." (App. D)

**Internal evidence.** The method computes noise from power loss in the material [C-015]. The loss (μ″ or tan δ, conductivity) of this ferrite at 7 mK, and its dimensions, are not given.

**Literature.** Method as cited [C-015].

**Alternatives.** Not applicable. The measurement shows only that ferrite noise is below the readout floor.

**Standard practice.** State the loss data used (P-9).

**Strongest reading.** Ferrite noise is below the present floor (from C-05); the level of the green line cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. D, Fig. 10; C-015
- **Would settle it:** Measured μ′, μ″ at 7 mK and the rod dimensions.
- **Summary:** Inputs of the simulation are not given.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
