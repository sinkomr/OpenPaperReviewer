# Group C: pump–probe observations

### C-01: irradiation modifies transmission

**Check.** Figs. 4 and S3 show systematic, power-ordered changes of up to tens of dB at many pump settings, reproduced across neighbouring settings, with null settings as a built-in comparison (P-7). The word "EMP" assumes the change is in the plasmon path; the observable is the device's |S32|.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Large, power-ordered changes are plainly visible.

### C-02: 4 and 7 GHz leave transmission nearly unchanged

**Claim (verbatim).** "the transmission remains nearly unchanged at selected frequencies, including 4 and 7 GHz." (Abstract)

**Internal evidence.** At 551.5 MHz and over most of the spectrum the 4 and 7 GHz traces overlap to within about 0.5 dB (Fig. 5, Fig. 4d, g). At the 642.3 MHz notch they do not. Digitized from Fig. 5, the 7 GHz trace falls from about −48 dB (plotted) to −53 and −57 dB over −25, −20 and −15 dBm; Fig. S3(e) shows the notch deepening to about −49 dB at the highest power. This is how the responding frequencies begin (the notch deepens before it fills; Fig. S3a, d, f). In linear amplitude, however, it is a change of about 0.005, a few per cent of the 0.1 to 0.43 seen at responding settings. The 4 GHz trace scatters over about 15 dB with no trend, so a change there of the size seen elsewhere at onset would not be resolved. The paper limits the statement to "our experimental sensitivity" and the measured power range (Sec. IV), and calls 7.0 GHz "comparatively insensitive" (Supp. IV).

**Literature.** None cited.

**Alternatives.** Less pump power reaching the device at these two settings (see D-01): not excluded.

**Standard practice.** State the bound on any change, and the delivered power it applies to (P-15). The 7 GHz notch movement is worth stating; it bears on D-06.

**Strongest reading.** As written, "nearly unchanged": the broad spectrum and 551.5 MHz are flat, and the 7 GHz notch movement is small beside the responding settings.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(d), 4(g), 5, S3(b), S3(e)
- **Would settle it:** Repeated sweeps at 7 GHz extending 10 dB higher in delivered power.
- **Summary:** Nearly unchanged as stated; the 7 GHz notch moves slightly in amplitude at the highest powers.

### C-03: pump frequency range

**Check.** Fig. 4 shows nine settings from 1 to 9 GHz and Fig. S3 others up to 10 GHz. The identification of the source is judged separately (C-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The data are labelled across the stated range.

### C-04: temperature held constant

**Claim (verbatim).** "The sample temperature is maintained at a constant value while the pump power is swept." (Sec. IV)

**Internal evidence.** No temperature value, thermometer reading or location is given for the pump–probe runs. Sec. II and Supplementary I agree that the sample is mounted on the mixing-chamber stage; Supplementary I adds that it faces the still stage and sits near 50 mK.

**Literature.** Microwave drive heats charge puddles in QAH films, raising the local electron temperature [C-002].

**Alternatives.** A stable stage thermometer does not exclude electron heating in the film.

**Standard practice.** Report the thermometer reading against pump power (P-16).

**Strongest reading.** The set temperature was probably not changed deliberately.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, Sec. II, Supp. I
- **Would settle it:** Stage temperature logged against pump power and frequency.
- **Summary:** Asserted with no temperature reading for the pump–probe runs.

### C-05: onset power

**Claim (verbatim).** "the most prominent changes occurring approximately above −50 to −40 dBm." (Sec. IV)

**Internal evidence.** In Fig. 5 only 9 GHz departs near −50 dBm. For 1, 2, 3, 5, 6 and 8 GHz the departure begins between about −40 and −30 dBm, and 4 and 7 GHz show little. So the prominent changes lie above −50 to −40 dBm, as stated.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Prominent changes do lie above the stated powers.

### C-06: 30 dB change at 9 GHz

**Check.** Digitized from Fig. 5, the 9 GHz trace at 642.3 MHz goes from −58 dB at −80 dBm (−52 dB averaged over −80 to −55 dBm) to −20 dB at −15 dBm (plotted values): 32 to 38 dB, within the low-power scatter of "approximately 30 dB".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agrees with Fig. 5 within its scatter.

### C-07: nonmonotonic response at 6 GHz

**Check.** Fig. 5 shows a minimum near −71 dB (plotted) at −35 dBm between values near −48 dB and −26 dB at maximum power. It is one point in one sweep, but the same deepen-then-fill sequence appears at other settings (Fig. S3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Figs. 4(f) and 5 and consistent with other settings.

### C-08: 4.5 GHz response

**Claim (verbatim).** "a pronounced power-dependent modification reappears at 4.5 GHz." (Supp. IV)

**Internal evidence.** In Fig. S3(c) the change is a deepening of the 642.3 MHz notch (to about −53 dB) at the two or three highest powers, with about 2 dB or less elsewhere. It is far smaller than at 3.5 GHz, and similar in kind to the 7.0 GHz notch movement that the paper calls comparatively insensitive.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Quote the size of the change (P-12).

**Strongest reading.** A weak, onset-stage response appears at 4.5 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3(c)
- **Would settle it:** Quote the change in dB at both probe frequencies.
- **Summary:** The 4.5 GHz change is modest, not pronounced.

### C-09: pump source

**Claim (verbatim).** "A continuous-wave pump generated by the vector signal generator (Keysight N5182B MXG) is applied to Port 1 (P1)." (Fig. 1)

**Internal evidence.** Pump settings reach 10 GHz (Fig. S3). No multiplier, extender or second source is described.

**Literature.** Web-search summaries of the maker's material give 6 GHz as this model's upper limit, 7.2 GHz with an extender; the maker's pages could not be opened in this run, so this is unverified [C-010].

**Alternatives.** Another generator, or an unmentioned frequency-extension stage, was used for the higher settings.

**Standard practice.** Name the source used for each band, since its output power and harmonics enter the result (P-13).

**Strongest reading.** Cannot be decided from opened material.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010
- **Would settle it:** The instrument's option list and what generated 6.5 to 10 GHz.
- **Summary:** The named model's range appears not to cover the higher pump settings; unverified.

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: C-09 added (pump source)
