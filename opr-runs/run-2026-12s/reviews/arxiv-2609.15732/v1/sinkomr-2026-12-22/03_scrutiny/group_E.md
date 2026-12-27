# Phase 3: Group E, Noise

### E-01: Predominantly 1/f noise

**Claim (verbatim).** "Noise measurements reveal predominantly 1/f-type behavior" (Abstract; p. 15, Fig. 4d, e)

**Internal evidence.** Fig. 4e: exponents 0.91 to 1.50, mean about 1.17, ten of sixteen within 0.25 of 1. A constant error in the sampling interval shifts the frequency axis but not these slopes.

**Literature.** 1/f noise is usual in resistive devices.

**Alternatives.** A sum of a few Lorentzians or drift can raise the exponent toward 1.3-1.5.

**Standard practice.** Fit range and uncertainty should be stated (P-4).

**Strongest reading.** Low-frequency spectra are broadly 1/f-like, with exponents 0.9 to 1.5.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4d, 4e
- **Summary:** Fitted exponents run 0.9 to 1.5, mostly near 1 to 1.2.

### E-02: Minimal RTN

**Claim (verbatim).** "with minimal random telegraph noise" (Abstract; p. 15, Fig. 4a-c)

**Internal evidence.** Fig. 4b: G5 has frequent spikes of about 0.15 uA on 2.86 uA; G12 has steps of about 0.4 uA on 7.5 uA. Other traces in Fig. 4a show bursts. Only two time-lag plots are in the main text, and no amplitude or occupancy statistics are given. Records are 160 s at one temperature.

**Literature.** Ref. 39's abstract and figure titles describe limits on the number of conductance levels and a denoising protocol [C-006]; that RTN relative to level spacing is what matters is the reviewer's judgement (P-11).

**Alternatives.** Slow drift and sampling too coarse to resolve fast RTN.

**Standard practice.** RTN amplitude per state relative to level spacing (P-11).

**Strongest reading.** Relative fluctuations are a few percent in the two worst states shown, over 160 s.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 4b, 4c
- **Would settle it:** Delta I / I for all states at a faster sampling rate, compared with level spacing.
- **Summary:** Several traces show telegraph-like switching; amplitudes near 5% are shown, but no RTN measure across states.

### E-03: Stability across the window

**Claim (verbatim).** "indicating robust conductance stability across the programmable window." (Abstract)

**Internal evidence.** Fig. 4a states (0.6 to 12.6 uA at 0.7 V) stay ordered over 160 s. Their range matches neither Fig. 3 (about 1e-8 to 2e-7 A) nor the memory states of Fig. 2, and how they were set is not stated.

**Literature.** None.

**Alternatives.** Longer-term drift.

**Standard practice.** Retention of the actual 16 levels.

**Strongest reading.** One set of 16 levels stays separated for 160 s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; paper: Figs. 2i, 3c
- **Would settle it:** Retention of 16 programmed levels for 1e4 s or more on several devices.
- **Summary:** Shown for 160 s on apparently one device and a conductance range unlike those of the other figures.

### E-04: Exponent 1.5 excludes strong RTN

**Claim (verbatim).** "Only the two conductance states (red symbol) approach 𝛾 ≈ 1.5, closer to the ideal two-level RTN signals, i.e., 𝛾 ≈ 2, confirming the absence of strong discrete RTN." (p. 15)

**Internal evidence.** Several other states have exponents 1.3 to 1.4, so "only two" approach 1.5 is loose. Exponents reaching toward 2 would, on the paper's own logic, indicate some telegraph contribution rather than confirm absence.

**Literature.** Textbook Lorentzian spectrum.

**Alternatives.** Drift.

**Standard practice.** Fit Lorentzian plus 1/f.

**Strongest reading.** Spectra of G5 and G12 are steeper than most.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4d, 4e
- **Would settle it:** Spectral decomposition per state.
- **Summary:** An exponent does not measure RTN amplitude; a Lorentzian is flat below its corner and 1/f2 only above it.

### E-05: Sampling interval

**Claim (verbatim).** "with the current sampled at a sampling interval of 10 ms." (p. 14)

**Internal evidence.** 4096 x 10 ms = 41 s; 4096 x 30 ms = 123 s; 160 s / 4096 = 39 ms, Nyquist 12.8 Hz, matching the end of Fig. 4d. 

**Literature.** None.

**Alternatives.** Instrument dead time making the real interval longer than the set one.

**Standard practice.** State the measured time base.

**Strongest reading.** The record is about 160 s at about 40 ms spacing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 20; paper: Fig. 4d
- **Would settle it:** The raw time stamps.
- **Summary:** Methods give 30 ms; 160 s with 4096 points and the 12.5 Hz upper frequency imply about 40 ms.

### E-06: RTN as primary noise source

**Claim (verbatim).** "previous report has shown it to be the primary source of large-amplitude noise in memristive devices, while other noise mechanisms contribute negligibly to overall performance39." (p. 14)

**Internal evidence.** Used to focus the analysis on RTN.

**Literature.** Only abstract and figure titles of ref. 39 were read [C-006].

**Alternatives.** Other noise terms may matter in other devices.

**Standard practice.** Quote within the source's regime.

**Strongest reading.** Ref. 39 studies denoising of HfO2-based memristors.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Read the ref. 39 full text.
- **Summary:** The source full text was not accessible; its abstract does not say this.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
