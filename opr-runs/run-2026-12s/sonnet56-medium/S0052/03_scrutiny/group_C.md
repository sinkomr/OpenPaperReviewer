# Scrutiny: Group C, SAW transmission results

### C-01: Field-dependent modulation

**Check.** The plotted surface rises about 4 dB above the ridge near mid-field, unlike Fig. 3b. Whether that signal is acoustic is judged in A-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Fig. 3a shows a field-dependent bump above the otherwise flat ridge.

### C-02: Maximum follows Kittel curve

**Claim (verbatim).** "The close agreement between the experimental transmission maximum and the calculated resonance curve demonstrates that the observed modulation is directly associated with resonant magnetization dynamics." (p.6)

**Internal evidence.** The window is 3.3 to 3.7 GHz; the maximum sits near 220 Oe, where the Kittel fit gives 3.52 GHz (222 Oe from B-04's formula). The drawn curve is solid with arrows, not dashed as the caption says, and a single passband gives only one crossing, so no dispersion can be tracked.

**Literature.** Established SAW-FMR work tracks the field of the feature over several frequencies and angles [C-001, C-002, C-003].

**Alternatives.** A coincidence at one frequency; a feature from film permeability on electromagnetic leakage at FMR.

**Standard practice.** P-25 and P-13.

**Strongest reading.** The plotted maximum at 3.52 GHz lies near the FMR field measured by microwave FMR.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3a, 4
- **Would settle it:** The same feature at other harmonics with the field following Kittel.
- **Summary:** One maximum at one frequency agrees in field with Kittel; this does not show resonant dynamics caused it.

### C-03: Bare substrate flat

**Check.** Fig. 3b is flat along the field axis at the plotted scale. It does not say how small a variation would have been seen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Fig. 3b shows a ridge that does not vary with field.

### C-04: Localized enhancement

**Claim (verbatim).** "A highly localized enhancement of the transmitted acoustic signal appears only within a narrow magnetic-field and frequency window centered at the ferromagnetic resonance condition." (p.6-7, Fig. 3c)

**Internal evidence.** Fig. 4: peak 3.8 dB at 220 Oe, full width at half height about 10 Oe. Fig. 3a: the rise spans roughly 70 Oe at half height (read from a perspective view, ± 30 Oe). Fig. 3c: surface at z ≈ 0 with a broad coloured patch spanning much of the field and frequency ranges, not a 3.8 dB peak on a 16 dB axis. Frequency localization is set by the IDT passband itself (Fig. 3b), so it is not independent evidence.

**Alternatives.** Different processing for Figs. 3 and 4; colour scale artefact in 3c.

**Standard practice.** One data set should give one width in all panels.

**Strongest reading.** The plotted data for the Co device contain an excess near 220 Oe at about 3.52 GHz; its width and shape are not consistently shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3c, 4
- **Would settle it:** Line cuts at fixed frequency of the arrays behind Fig. 3, with the same processing as Fig. 4.
- **Summary:** Fig. 4 shows a narrow field peak, but Fig. 3c is flat and broad and Fig. 3a's bump is much wider.

### C-05: 7th and 9th flat

**Check.** Fig. 4 shows both lower traces flat at 0 ± 0.1 dB (the 9th is noted in the next sentence of the text).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The 7th and 9th traces stay at 0 within about 0.1 dB.

### C-06: 11th harmonic peak

**Check.** The plotted 11th-harmonic trace peaks at 220 ± 2 Oe; the fit predicts 222 Oe. This is a statement about the plotted trace, not about its cause (see A-05, C-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Fig. 2b
- **Summary:** Fig. 4 shows a 3.8 dB peak at 220 Oe against a predicted 222 Oe.

### C-07: Lower harmonics off resonance

**Claim (verbatim).** "No resonance-related enhancement is observed for the seventh and ninth harmonics because their frequencies do not satisfy the ferromagnetic resonance condition within the investigated magnetic-field range." (Fig. 4 caption; p.9)

**Internal evidence.** Solving (f/2.8)² = H(H+6.9): 7th (2.25 GHz): H = [-6.9 + sqrt(47.61 + 4×0.646)]/2 = 0.092 kOe. 9th (2.89 GHz): H = [-6.9 + sqrt(47.61 + 4×1.065)]/2 = 0.151 kOe. Fig. 4 sweeps about 30 to 120 Oe (7th) and 120 to 200 Oe (9th), and its arrows mark 92 and 150 Oe. Both harmonics therefore meet the condition and show no peak.

**Alternatives.** Weaker coupling at lower frequency, a broader line, or a film not yet saturated at 92 to 151 Oe (the Kittel points start at 220 Oe, so these fields are extrapolations of the fit) could hide a signal. The paper argues none of these. Its stated reason rests on its own curve, and SAW-FMR in Ni is strong at 2.24 GHz [C-002].

**Standard practice.** P-17.

**Strongest reading.** No feature is plotted at the 7th and 9th at their own resonance fields.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.5 Kittel equation and parameters; paper: Fig. 4
- **Would settle it:** An explanation with numbers for why coupling is absent at 92 and 151 Oe, or repeat measurements.
- **Summary:** The paper's own Kittel fit puts the 7th and 9th resonances at about 92 and 151 Oe, inside their measured ranges.

### C-08: Only 11th intersects

**Claim (verbatim).** "Within the experimentally accessible magnetic-field window, only the eleventh harmonic intersects the resonance curve" (p.9)

**Internal evidence.** Same calculation as C-07. A Kittel curve rising from 0 crosses every harmonic at exactly one positive field; the 5th would cross at 48 Oe.

**Alternatives.** None under the stated equation. Reading 'window' as the 120 to 320 Oe of Fig. 3 does not help: the 9th resonance (151 Oe) lies inside it.

**Standard practice.** P-17.

**Strongest reading.** Each harmonic has its own resonance field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.5 Kittel equation; paper: Fig. 4
- **Would settle it:** Correcting the statement.
- **Summary:** The 7th and 9th also intersect the Kittel curve at fields inside the plotted window (about 92 and 151 Oe).

### C-09: Localization excludes artifacts

**Claim (verbatim).** "Such localization is a characteristic signature of resonant energy transfer and would not be expected from purely electromagnetic coupling or instrumental artifacts." (p.7)

**Internal evidence.** Fig. 4 width about 10 Oe; Fig. 2a dip width about 115 Oe at the same frequency. The paper does not compare them. The trace is exactly zero up to sharp corners at about 213 and 227 Oe, not a Lorentzian.

**Literature.** SAW-driven linewidths are reported as at least as large as, often several times, those of microwave FMR: Ni/LiNbO3 transmission dips of 500 Oe against 290.6 Oe at 3.56 GHz [C-001]; see also [C-003].

**Alternatives.** A thresholded or constructed feature, a narrow instrumental or processing feature, or a mode in the film with a different linewidth.

**Standard practice.** P-27.

**Strongest reading.** A sharp feature is plotted at the FMR field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 4; C-001; C-003
- **Would settle it:** Raw S21 against field, unprocessed, at finer steps, with a fit of the line shape.
- **Summary:** The SAW peak is about ten times narrower than the film's own FMR line, which resonant transfer does not explain.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-07, C-08
- Registry changes made in this phase: none
