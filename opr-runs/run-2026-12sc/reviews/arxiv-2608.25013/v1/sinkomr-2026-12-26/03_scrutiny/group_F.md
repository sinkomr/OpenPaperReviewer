# Phase 3: Group F, Overall performance and outlook

### F-01: As good as or better than current TDM

**Claim (verbatim).** "Measurements made through legacy single-ended warm readout electronics show the upgraded cryogenic readout chain performs as well as or better than the TDM system currently fielded" (Abstract)

**Internal evidence.** Settling (Fig. 2) and crosstalk (Fig. 4 against literature). Fig. 5 compares SSAs that were not in the settling measurement, which used single-ended SSAs. No noise data anywhere.

**Literature.** The multiplexer design paper reports resolution and power for X-ray use [C-004], not for this CMB module.

**Alternatives.** Unmeasured quantities could be worse.

**Standard practice.** A readout comparison for CMB includes input-referred noise (P-11).

**Strongest reading.** On settling time and time-forward crosstalk, the bare mux21 module does better than the current system.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.1–2.3, Sec. 3
- **Would settle it:** Referred-to-input noise (with aliasing) at the operating t_row, plus yield and dynamic range, for both systems.
- **Summary:** Only settling time and crosstalk are compared; noise, yield, dynamic range and linearity are not.

### F-02: Mitigates readout systematics

**Claim (verbatim).** "This new TDM system mitigates readout-induced systematics that are beginning to emerge above the noise floor" (Abstract)

**Internal evidence.** Measurements on a module without detectors; the paper says the components are still in characterization and on-sky demonstration is to come.

**Literature.** BICEP3 gives the current crosstalk level [C-001].

**Alternatives.** RF pickup cannot be tested until the differential electronics exist (stated in Sec. 2.3).

**Standard practice.** Mitigation is shown in the quantity said to be affected (P-5).

**Strongest reading.** The design is expected to mitigate them; settling and bare-module crosstalk improvements are measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, Sec. 3
- **Would settle it:** On-sky or with-detector measurement of crosstalk leakage and aliased noise, propagated to maps.
- **Summary:** Bench results reduce two contributing quantities; no effect on maps or with detectors is shown.

### F-03: Planned warm electronics

**Claim (verbatim).** "New warm electronics currently in development at SLAC National Accelerator Laboratory will provide matched fully differential circuits and higher bandwidth, reducing RF susceptibility and aliased noise contributions." (Abstract)

**Internal evidence.** None.

**Literature.** Differential input coils lower EMI susceptibility [C-003].

**Alternatives.** Performance may differ from design.

**Standard practice.** A design specification would let the forecast be judged.

**Strongest reading.** A stated development goal.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1, Sec. 2
- **Would settle it:** Measurements with the new electronics.
- **Summary:** Describes hardware that does not yet exist.

### F-04: Future architecture

**Claim (verbatim).** "On-sky demonstration of this technology will establish a new low-noise, high-bandwidth TDM architecture for future CMB observatories." (Abstract)

**Internal evidence.** None; noise and bandwidth are not measured here.

**Literature.** None.

**Alternatives.** On-sky results may not show the advantage.

**Standard practice.** Not applicable to an outlook.

**Strongest reading.** An expectation.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Would settle it:** The on-sky demonstration with noise and bandwidth measured.
- **Summary:** An outlook that depends on a future demonstration.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
