# Group C scrutiny

### C-01: off-focus shape agreement

**Check.** Individual off-focus spectra are not shown; the 68% band in Fig. 3 is consistent with variation of this order.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** the plotted band is consistent with the stated variation

### C-02: Fano factor 12 below 40 meV

**Check.** No figure gives the hourly rates. The statement matters: the likelihood treats counts as Poisson about a channel-to-channel rate distribution, and time variation common to channels would correlate the four channels that the background model convolves as independent.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.8
- **Would settle it:** Hourly rates per channel above and below 40 meV, and the channel-to-channel correlation.
- **Summary:** no time series or rates are shown

### C-03: unlensed pixels see only out-of-cone background

**Claim (verbatim).** "these unlensed detectors record essentially only the photon background from outside the lens acceptance cone, disentangling it from the in-cone background measured by the lensed pixels." (p.5)

**Internal evidence.** The collection-area ratio (70/870)² = 0.65% supports '<1%'. No unlensed spectrum is shown. The 37 'background channels' evidently include the eight unlensed ones (41 − 4).

**Literature.** [C-001] finds lensed pixels detect about 50 times the power of unlensed ones, not the 150 expected from area.

**Alternatives.** Unlensed pixels also see substrate light and phonons, so they are not a pure out-of-cone monitor.

**Standard practice.** A control should be shown and kept separate from the background sample if it differs by design (P-3).

**Strongest reading.** Unlensed pixels collect much less direct light.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p.5, p.8, p.17
- **Would settle it:** Spectra of lensed off-focus and unlensed pixels shown separately, and limits with unlensed pixels removed from the model.
- **Summary:** no lensed/unlensed comparison is shown, and the unlensed pixels enter the background median

### C-04: blinding of on-focus channels

**Check.** Selection developed on off-focus channels with on-focus blinded is a sound design. It applies to the hidden-photon search only; the recoil limits use all 41 channels, including those used to tune the cuts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.8, p.14
- **Summary:** stated procedure for the hidden-photon search

### C-05: coincidence window 0.2 ms

**Check.** Asserted without the multiplicity-against-window data. A too-short window would leave substrate events in the signal-like sample, which weakens rather than falsely strengthens limits.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.14
- **Would settle it:** Coincidence counts against window length with the accidental expectation.
- **Summary:** the window scan is not shown

### C-06: other housing reduces rate tenfold

**Check.** Cited as an ongoing study. If correct, most of the present signal-like rate depends on the housing, which bears on F-01.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.10
- **Would settle it:** Spectra from the two housings.
- **Summary:** no data, energy range or configuration given

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
