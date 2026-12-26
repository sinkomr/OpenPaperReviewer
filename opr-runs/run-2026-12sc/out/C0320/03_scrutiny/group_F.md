# Group F: Veto compatibility and readiness

### F-01: simultaneous operation without cross-talk

**Claim (verbatim).** "The target detector module was successfully operated simultaneously with the surrounding Cryogenic Outer Veto … showing no measurable cross-talk." (Abstract; p. 22)

**Internal evidence.** The test used one TES channel of detector D, which is not among the four to be deployed, and one of six COV crystals (p. 22). The evidence is two example events (Fig. 11a). No number of events, coincidence-time analysis, triggered-average or upper limit on a cross-talk amplitude is given, although the text says the behaviour was observed consistently (P-3, P-8).

**Authors' reply considered.** Sec. 5.6 states that one TES channel and one crystal were analysed and that the behaviour was observed consistently. The abstract and conclusion drop that restriction, and no count or limit is given.

**Literature.** None cited.

**Alternatives.** Small or rare pickup, or coupling to other channels or crystals, would not show in two hand-shown events; a triggered average of TES traces on COV pulses would test it.

**Standard practice.** Coincidence or averaged-response analysis over all deployed channels and crystals, with a limit.

**Strongest reading.** For detector D, one channel, and one COV crystal, no large cross-talk pulse is visible and the noise is unchanged (F-02).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 5.6, Fig. 11
- **Would settle it:** Averaged TES traces triggered on COV pulses (and the reverse) for the deployed set, with an amplitude limit.
- **Summary:** One channel of a non-deployed detector and one veto crystal, shown by two example events.

### F-02: COV bias does not raise TES noise

**Claim (verbatim).** "operation of the COV electrodes does not measurably degrade the TES noise performance." (p. 22)

**Internal evidence.** Fig. 11b: the relative noise-power difference stays within about ± 9 % from 10 Hz to 12 kHz, fluctuating around zero. The statement that resolutions with electrodes on and off agree gives no numbers. One channel, detector D (P-8).

**Literature.** None cited.

**Alternatives.** A difference of a few percent would be hidden in the scatter, which is small next to the goal margin.

**Standard practice.** Quote the two resolutions.

**Strongest reading.** No noise increase above about 10 % in the tested channel.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 11b
- **Summary:** The noise comparison shown supports it for the channel tested.

### F-03: COV unaffected by TES operation

**Claim (verbatim).** "No measurable change in the COV signal or noise performance was observed" (p. 23)

**Internal evidence.** No COV noise or resolution with TESs on and off is shown (P-3). The second event of Fig. 11a (a TES pulse with a flat COV trace) is one example against pulse cross-talk into the COV; it does not bear on COV noise performance.

**Literature.** None cited.

**Alternatives.** Pickup from heater or bias lines into the COV cannot be assessed.

**Standard practice.** COV baseline resolution with TES bias and heaters on and off.

**Strongest reading.** The authors report no change.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 23
- **Would settle it:** COV noise spectra and resolution with the TES system on and off.
- **Summary:** No data on COV noise or signal performance with the TESs operating.

### F-04: readiness for the Technical Run

**Claim (verbatim).** "These results demonstrate the readiness of the target-detector system for the Nucleus Technical Run at Chooz" (Abstract; Sec. 6)

**Internal evidence.** Detectors were built, integrated and characterised, and resolutions meet 4 eV on the 55Fe scale (E-05); for D also on the LED scale. Not shown: stability data (E-01), resolutions of A, B, C, E in the configuration they will run in (F-05), an LED calibration of any deployed detector (LED is the planned in-situ method), and COV compatibility for the deployed set (F-01). The test site was above ground at TUM (P-7).

**Literature.** Ref. [8] documents a commissioning with stability and efficiency data for comparison [C-001].

**Alternatives.** Performance can change after transport and at the reactor site; the Technical Run is meant to test this.

**Standard practice.** A per-deployed-detector summary in the run configuration.

**Strongest reading.** The hardware exists and has operated with performance near or better than the goal; readiness is indicated, not fully documented.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs 5.4–5.6
- **Would settle it:** Stability, resolution (LED scale) and threshold for A, B, C, E operating together with the COV.
- **Summary:** Key evidence for the deployed set is missing.

### F-05: deployed detectors operated together

**Claim (verbatim).** "These detectors were operated together in the latest tested configuration and can therefore be deployed without further detector replacement, additional handling, or recommissioning" (p. 21)

**Internal evidence.** No data of the joint configuration are shown, and Table 1 lists each detector's best-performing configuration, not necessarily that one (P-4).

**Literature.** None cited.

**Alternatives.** Common heaters and crosstalk between detectors can force different operating points when run together.

**Standard practice.** Table of resolutions and bias settings in the final joint run.

**Strongest reading.** The four were operated together; their performance in that configuration is not reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 21
- **Would settle it:** Resolutions of A, B, C, E from the latest joint run.
- **Summary:** The performance of the to-be-deployed configuration is not given.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
