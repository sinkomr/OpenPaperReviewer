# Group B: On-chip filter and drive

### B-01: Unfiltered spiral would limit T1

**Check.** Stated as a simulated value; consistent in order of magnitude with the filtered limits of 145 to 268 us and a filter near -29 dB (1 us x 800 is about 800 us; other circuit details account for the difference). No verification of the simulation is possible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Summary:** A circuit simulation, stated as such.

### B-02: Simulated line T1 limit

**Claim (verbatim).** "raises the simulated T1 limit of the qubit coupled to the line above 140 µs across the tuning range" (Sec. III; App. F)

**Internal evidence.** App. F gives 268 and 145 us at the two flux-insensitive points and a monotonic fall between them; the accuracy of a factor of two is inferred from a 2.6 dB filter deviation. The circuit (values of M, Cc, Cp) is given only in part.

**Literature.** No outside source.

**Alternatives.** Parasitic coupling not in the circuit model (e.g. to package modes) would lower the real limit; no measurement isolates the line.

**Standard practice.** A measured bound would be stronger (P-9).

**Strongest reading.** As a simulated value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. F
- **Summary:** A simulation result with a stated factor-of-two accuracy estimate.

### B-03: Test-filter transmission

**Check.** Fig. 2b shows a flat pass band and a stop band near -28 to -30 dB with measured and simulated curves close. Only one of the three filters is plotted, and the cable-loss correction is not described; the test filter is terminated differently from the one in the qubit device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Fig. 2b agrees; the other two filters are summarized in text.

### B-04: Parasitic mode placed above all frequencies

**Check.** Peak near 8.1 GHz (Fig. 2b, +/-0.1 GHz) against readout resonators at 6.94 and 7.36 GHz (Table I) and qubit frequencies up to 6.11 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Table I
- **Summary:** The mode near 8.1 GHz lies above 7.36 GHz.

### B-05: Drive-amplitude frequency dependence

**Check.** Endpoints read 5.43 and 4.68 uV (-13.8 %); the dashed curve goes from 5.39 to about 4.62 uV (-14 %). The simulation is scaled to the data, so only the shape is tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Endpoint values 5.43 and 4.68 uV give -14 %, matching the scaled simulation.

### B-06: No resonances in the drive band

**Claim (verbatim).** "The line shows no resonances in the drive band, and the qubit can be driven with a similar drive power at all achievable qubit frequencies." (Sec. IV)

**Internal evidence.** Fig. 4b samples ten frequencies spaced up to 0.3 GHz apart; points at 4.36 and 5.16 GHz differ from the simulated curve by about +5 and -6 %, larger than the plotted error bars.

**Literature.** None.

**Alternatives.** A narrow mode between samples, or standing waves in the cryostat wiring, would not show.

**Standard practice.** A dense sweep would be needed for "no resonances".

**Strongest reading.** No large feature at the sampled frequencies; the filter test (Fig. 2b) shows a smooth stop band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** A dense spectroscopy or Rabi-rate sweep across 4.3 to 5.8 GHz.
- **Summary:** Ten sampled points with deviations of up to about 6 % cannot exclude narrow features.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
