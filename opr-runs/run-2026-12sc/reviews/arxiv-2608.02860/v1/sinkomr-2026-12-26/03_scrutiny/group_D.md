# Group D: Converter and loopback noise

### D-01: ADC SNR and SFDR

**Claim (verbatim).** "the digitized SNR was measured at 56.2 dB … the spur-free dynamic range was found to be 75.7 dB." (§4.1)

**Internal evidence.** Fig. 6 left shows both. The largest spurs are near −76 dBc, matching the SFDR. The strongest line sits at 0.254 ± 0.003 GHz (600 dpi reading), with harmonics at 0.51 and 0.76 GHz, although the legend and text say 240 MHz. A frequency axis built with 4.096 instead of 3.932 GS/s would move 240 to 250 MHz, not fully the offset seen.

**Literature.** The datasheet could not be reached in this run.

**Alternatives.** The offset may be a generator setting or an axis-scaling error; neither changes the dB values.

**Standard practice.** SNR needs the integration band and which spurs are excluded (P-2); neither is stated.

**Strongest reading.** The measured SNR and SFDR are as shown, for a tone near 250 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6 left
- **Would settle it:** The sample rate used for the axis and the generator frequency.
- **Summary:** Values are shown; the plotted tone frequency disagrees with the label.

### D-02: ADC noise density

**Claim (verbatim).** "Given the sample rate, this corresponds to a digitization noise of −149.2 dBm Hz−1." (§4.1)

**Internal evidence.** The band is 3.932/2 = 1.966 GHz, or 92.9 dB-Hz. With the stated +5 dBm input and 56.2 dB SNR, the density is 5 − 56.2 − 92.9 = −144.1 dBm/Hz. The quoted −149.2 equals −56.2 − 92.9 = −149.1, the density relative to the carrier (dBc/Hz), to 0.1 dB. It would be dBm/Hz only for a 0 dBm carrier at the ADC, which is not stated.

**Literature.** Not needed.

**Alternatives.** Loss between generator and ADC would leave less than +5 dBm at the ADC pins, and with 0 dBm there −149.2 would be right at that point. The paper states no loss. It also adds the value to DAC noise and compares it with tone powers quoted at the connectors (−151.7 and −44 dBm, §4.1–4.2), and sets it against −25 dBm per tone, which is +5 dBm shared by 1000 tones. In that reference the density is −144.1. The ADC still meets the requirement (D-04) and the measured loopback noise (Fig. 8) does not depend on this value, so correcting or re-labelling it leaves the conclusions standing.

**Standard practice.** Absolute densities need the reference plane and input power there (P-2, P-10).

**Strongest reading.** The ADC noise is about 149 dB per Hz below the test carrier.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.1, Fig. 6 (+5 dBm, 56.2 dB, 3.932 GHz)
- **Would settle it:** The power at the ADC pins for the +5 dBm setting.
- **Summary:** The stated inputs give −144 dBm/Hz; −149 is the dBc/Hz value.

### D-03: agreement with Xilinx specifications

**Claim (verbatim).** "All of these values are in good agreement with the published specifications from Xilinx" (§4.1)

**Internal evidence.** No specification value, document number or reference is given. The same section mentions a Xilinx white paper that is not in the reference list.

**Literature.** The AMD datasheet site could not be reached in this run, so the comparison was not checked.

**Alternatives.** Not applicable.

**Standard practice.** A comparison states both numbers and the source (P-2).

**Strongest reading.** The paper reports its own values; the agreement is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §4.1, reference list
- **Would settle it:** A table of measured and datasheet values with the document cited.
- **Summary:** No specification is quoted or cited.

### D-04: −124 dBc/Hz floor

**Claim (verbatim).** "this suggests that noise levels as low as −124 dBc Hz−1 are possible, and are well below the requirement" (§4.1)

**Internal evidence.** −149.2 − (−25) = −124.2. With the density of D-02 corrected to −144 dBm/Hz, the same arithmetic gives −119 dBc/Hz. The −25 dBm per tone is 5 dBm − 30 dB, which assumes 1000 tones add in power with no crest-factor back-off; random-phase combs need roughly 10 dB more (Sinclair et al. cite 12 dB [C-002]), giving about −109 dBc/Hz. The −119 does not depend on where the power is referred: with 0 dBm at the ADC the tones would be −30 dBm each, and −149.2 − (−30) is again −119.

**Literature.** Crest-factor point from [C-002].

**Alternatives.** Not applicable.

**Standard practice.** A headroom estimate should include the peak-to-average ratio (P-10).

**Strongest reading.** The ADC floor is still below −100 dBc/Hz, by roughly 9 to 19 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: §4.1; C-002
- **Would settle it:** Measured ADC noise with the 1000-tone comb applied.
- **Summary:** The margin holds; −124 does not follow.

### D-05: DAC-limited −108 dBc/Hz

**Claim (verbatim).** "single-tone noise performance near −108 dBc Hz−1 is thus possible from the combination of the DACs when outputting 1000 total tones" (§4.1)

**Internal evidence.** −141.7 dBm in 10 Hz is −151.7 dBm/Hz; minus −44 dBm gives −107.7 dBc/Hz. Fig. 6 right covers ±0.4 kHz around one tone. No analyzer floor with the DAC off is shown (P-3), so the DAC noise may be an upper limit.

**Literature.** Not needed.

**Alternatives.** Analyzer noise would raise the reading, making the DAC better than quoted.

**Standard practice.** A floor trace of the analyzer and amplifier is the usual control.

**Strongest reading.** DAC noise near one tone is at or below −108 dBc/Hz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6 right
- **Summary:** Arithmetic agrees and any analyzer floor only helps.

### D-06: common-mode removal in digital loopback

**Check.** Fig. 7 left shows raw noise about −80.5 dBc/Hz at 0.1 Hz and a cleaned median within about 2 dB of flat, using two components; raw and cleaned are both shown (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure shows it.

### D-07: 10 dB per decade of tones

**Claim (verbatim).** "These data closely match expectations, with a decrease of approximately 10 dBc Hz−1 for each factor of 10 reduction in tone count." (§4.2)

**Internal evidence.** Fig. 8 gives steps of 12.3 dB (1000 to 100) and 10.5 dB (100 to 10). The first is 2.3 dB more than 1/N power sharing predicts.

**Literature.** Not needed.

**Alternatives.** Waveform scaling to peak with a tone-number-dependent crest factor, or removing components from few tones, could give extra decrease; the paper tests neither (P-7).

**Standard practice.** State the per-tone power at each tone count.

**Strongest reading.** Noise falls as tones are removed, by 12.3 and 10.5 dB per decade.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8 left
- **Would settle it:** Measured per-tone power for 1000, 100 and 10 tones.
- **Summary:** One step is 12.3 dB, not 10.

### D-08: budget agrees with loopback

**Claim (verbatim).** "we thus expect a noise level of −103 dBc Hz−1, consistent with our average measured value of −102.7 dBc Hz−1." (§4.2)

**Internal evidence.** −149.2 and −151.7 dBm/Hz sum to −147.3; minus −44 gives −103. With −144.1 for the ADC (D-02) the sum is −143.4 and the expectation about −99.4 dBc/Hz, 3 dB above the measurement. The PSD definition is also unstated: additive noise splits between amplitude and phase, a further 3 dB choice (P-14).

**Literature.** Sinclair et al. 2022 define their phase PSD explicitly [C-002].

**Alternatives.** The agreement may be coincidental; loopback input range and attenuation at the ADC are not given.

**Standard practice.** A noise budget needs reference planes and matching definitions.

**Strongest reading.** The measured −102.7 stands; its agreement with the converter budget is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: §4.1, §4.2; C-002
- **Would settle it:** The ADC noise density at the loopback reference plane and the PSD formula.
- **Summary:** The agreement relies on the doubtful dBm value.

### D-09: IF adds 2 dB

**Check.** −102.7 to −100.6 dBc/Hz is 2.1 dB (Fig. 8). This is after removing 8–10 components, against 2 in digital loopback, as §4.3 states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure values agree.

### D-10: IF floor near −110

**Check.** Fig. 8 right gives −109.8 (100 tones) and −110.8 (10 tones). The number of components removed at these tone counts is not stated (P-16); 8–10 could not sensibly be used with 10 tones.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two tone counts level off near −110.

### D-11: LO phase noise as cause of the floor

**Claim (verbatim).** "We attribute this noise floor to imperfect cancellation of LO phase noise in the homodyne mixing setup … reduces this noise by approximately 25 dB." (§4.3)

**Internal evidence.** The 25 dB is the difference −85 − (−110), so it assumes the attribution. For one LO with path delay τ the residual phase noise is scaled by |1 − exp(−i2πfτ)|². At f = 100 Hz a 25 dB suppression needs 2πfτ = 0.056, τ ≈ 90 µs, about 18 km of cable. For τ ≤ 1 µs the suppression is at least 64 dB, which puts delay-limited residue below −149 dBc/Hz. A delay residue would also scale with f and τ, and no spectrum or delay test is shown.

**Literature.** Derivation from first principles; no source needed.

**Alternatives.** Phase noise added after the LO splits (buffers, drivers), LO amplitude noise, mixer or amplifier 1/f or additive noise, and the ADC at this input level. None is tested (P-4). Additive noise that scales with tone power could also give a tone-independent floor.

**Standard practice.** An attribution is tested by changing the suspected source.

**What rests on it.** The measured floor (Fig. 8) and the abstract's −110 dBc/Hz do not depend on its cause, and neither the abstract nor §5 repeats the attribution. Dropping it leaves those conclusions standing.

**Strongest reading.** There is a floor near −110 dBc/Hz of unidentified origin; delay-mismatch cancellation cannot explain its level.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §4.3, Fig. 8; the delay estimate above
- **Would settle it:** Repeat at a different LO frequency and with a lower-noise synthesizer; see whether the floor moves.
- **Summary:** No test; delay mismatch in the box is far too small.

### D-12: −100 dBc/Hz flat to 100 mHz

**Claim (verbatim).** "the achieved noise spectrum of the full system is flat down to at least 100 mHz with an amplitude relative to the carrier tone of −100 dBc Hz−1." (Abstract)

**Internal evidence.** Fig. 8 right shows −100.6 flat for 1000 tones in IF loopback after removing 8–10 principal components. Raw data rise to about −81 dBc/Hz at 0.1 Hz and have lines near 100 and 200 Hz (Fig. 7 right). Through the cryostat, off-resonance noise in Fig. 9 rises about 8 dB (100 tones) and 3 dB (869 tones) at 0.1 Hz. The abstract states neither the cleaning nor that "full system" here means the readout in loopback, without a cryostat. The authors can answer that §4.2–4.3 and the Fig. 8 caption state the cleaning, that common-mode removal is routine for KID imagers, and that the abstract elsewhere speaks of the "complete readout system in isolation". The body does state it; the abstract's number is nevertheless about 19 dB below the raw spectrum at 0.1 Hz.

**Literature.** Sayers et al. report −98 to −105 dBc/Hz off resonance, flat above 0.5 Hz, for the SKIPR readout [C-001].

**Alternatives.** Cleaning also removes any common signal of real arrays, such as atmosphere, so loopback levels do not transfer without care.

**Standard practice.** Headline noise values should name the processing and the configuration (P-6, P-8).

**Strongest reading.** In IF loopback with 1000 tones, after common-mode removal, the median tone noise is flat to 0.1 Hz at −100.6 dBc/Hz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 7–9
- **Would settle it:** State the two conditions, or show raw full-system noise meeting the level.
- **Summary:** Holds only for cleaned IF-loopback data.

### D-13: −110 dBc/Hz with fewer tones

**Check.** Fig. 8 right shows flat levels of −109.8 and −110.8 dBc/Hz. These are flat levels after cleaning; at 0.1 Hz the 100- and 10-tone medians are about −106 and −98 dBc/Hz, so the sentence must not be read as extending the flatness claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated level is reached.

## Group D summary

- Verdicts: 5 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05
- Registry changes made in this phase: none
