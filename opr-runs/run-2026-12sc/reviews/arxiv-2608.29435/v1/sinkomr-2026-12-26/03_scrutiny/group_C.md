# Group C: Red-detuned response and idler

### C-01: Idler mode with net gain

**Claim (verbatim).** "We further apply a red-detuned pump to go beyond the bifurcation threshold and observe the appearance of an additional idler mode with net gain." (Abstract)

**Internal evidence.** Fig. 3(a) shows the jump near −58 dBm and two branches; Fig. 3(b) at −55 dBm shows a dip at about 5.6259 GHz and a raised feature near 5.6269 GHz at about −2 dB on a −5 dB baseline, about 3 dB above baseline. The same is seen at much higher level in Fig. 4.

**Literature.** [C-002] reported the same kind of idler resonance with net output gain in an Al nanobridge cavity.

**Alternatives.** Noise or a self-oscillation could raise the trace; the feature tracks pump power and frequency smoothly, which argues for a driven linear response.

**Standard practice.** A pump-off reference trace and stated probe power for each figure (P-16). Fig. 3 states −115 dBm.

**Strongest reading.** An image-frequency resonance with transmission above the off-resonant baseline appears beyond a pump threshold.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), 3(b); C-002
- **Summary:** Visible in Fig. 3 and confirmed at higher level in Fig. 4.

### C-02: Four-wave-mixing symmetry in Fig. 3(b)

**Check.** The dip (about 5.62591 GHz) and raised feature (about 5.62690 GHz) sit symmetrically about the 5.62645 GHz pump to within the ±50 kHz reading uncertainty of the broad feature. A VNA sees only the response at its own frequency, so this shows mirrored resonances, not the generated tone; C-03 addresses the tone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Mirrored features about the pump.

### C-03: Idler tone on the spectrum analyser

**Check.** Fig. 3(c) shows two lines of opposite slope crossing on the pump line, as fi = 2fp − fs requires. The x-axis labels all read '5.62657', so the slope cannot be checked against numbers, but the mirror geometry is plain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Mirror-image lines through the pump.

### C-04: Pump frequency of the mixing experiment

**Claim (verbatim).** "a strong pump tone of -68 dBm at a frequency of 5.62645 GHz was generated using a Keysight signal generator" (Sec. 3.2)

**Internal evidence.** In Fig. 3(c) the signal and idler lines cross on the pump line where fs = fp. Measured from the embedded image the crossing is at fs = 5.626573 GHz (±0.2 kHz), on a y axis spanning 5.626569–5.626575 GHz. The text gives 5.62645 GHz, 123 kHz lower. The plotted axis and the stated setting cannot both be right.

**Literature.** No outside source is involved.

**Alternatives.** A frequency-reference offset between the synthesiser and analyser would have to be 22 ppm; a typo in the text or a different run are the ordinary explanations. Which applies cannot be told from the paper.

**Standard practice.** Label the x axis and state the pump frequency of each data set (P-3, P-5).

**Strongest reading.** Idler generation about a pump near 5.6266 GHz is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); Sec. 3.2
- **Would settle it:** The raw spectra and the generator setting.
- **Summary:** Fig. 3(c) puts the pump at 5.626573 GHz, not 5.62645 GHz.

### C-05: Noise floor sets the idler threshold

**Check.** No data below −68 dBm and no noise-floor or power-law analysis are shown. The statement is hedged ('likely') and nothing rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2
- **Would settle it:** Idler power versus pump power against the analyser noise floor.
- **Summary:** Asserted without data.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
