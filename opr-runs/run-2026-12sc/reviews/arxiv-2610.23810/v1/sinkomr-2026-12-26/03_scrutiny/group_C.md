# Phase 3: Group C, Balanced performance

### C-01: Balanced gain

**Claim (verbatim).** "we demonstrate approximately 20 dB of signal gain across nearly an octave of bandwidth" (Abstract; Sec. 3.3; Sec. 5)

**Internal evidence.** Digitised mean 19.0 dB, mostly 18-20 dB; 3.2/1.8 = 1.78, or 0.83 octave. The text says the bare-hybrid path serves as gain reference.

**Alternatives.** Gain depends on the 0 dB reference; a pump-off reference would differ from the bare-hybrid one by the TWPA insertion loss. The bare-hybrid reference, if used, is the conservative choice.

**Standard practice.** Reference plane and uncertainty are not spelled out (P-2, P-3).

**Strongest reading.** As written, with "approximately" covering about 1 dB and ripple of several dB.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 averages 19 dB over 1.8-3.2 GHz (0.83 octave), with ripple between about 15 and 25 dB.

### C-02: Pump rejection

**Claim (verbatim).** "together with pump rejection below –20 dB" (Abstract; Sec. 3.3, Fig. 5)

**Internal evidence.** Digitised peaks -28.7 and -49.8 dBm give 21.1 dB; the caption gives 21.37 dB, consistent with a small cable-loss correction. The pump is one tone, so no bandwidth question arises for this number.

**Alternatives.** Unequal cable loss between the two output paths would shift the ratio directly; the paper says it is calibrated but not how. Fig. 3 red reads about -10 dB at 4.75 GHz, which by R = tan²(ε/2) is ε ≈ 37° against ≈ 10° for -21 dB. The two were probably taken in different bias and pump states, which the paper does not state.

**Standard practice.** One setting, no uncertainty (P-2); the margin to -20 dB is about 1 dB.

**Strongest reading.** At the reported operating point the measured ratio is about -21 dB.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5 shows 21 dB between the ports at 4.75 GHz in one setting.

### C-03: Average image rejection

**Claim (verbatim).** "and an average image rejection of approximately –15 dB over the operating band" (Abstract; Secs. 3.3, 5; Fig. 4)

**Internal evidence.** Digitised Fig. 4 over 1.8-3.2 GHz: -14.4 dB (mean of dB), -13.2 dB (mean power), peaks up to about -4 dB near 3.1 GHz. That supports "approximately -15 dB" for the plotted trace. But Fig. 4's caption calls it "signal/idler rejection", its axis "Image Rejection Ratio", and Fig. 7, with the same stated pump and DC, separates "signal leakage" (red) from "idler image rejection" (yellow). Peak by peak in band, the Fig. 4 trace lies about 0.9 dB above Fig. 7 red and about 1.2 dB below Fig. 7 yellow (about 1.8 dB for both above 3 GHz), so it matches neither. A mean for the yellow trace cannot be read reliably because the red trace hides part of it.

**Alternatives.** App. 6.3 says Fig. 7 was taken in a "similar biasing condition", but the in-band gain envelopes of Figs. 4 and 7 coincide (median difference about 0.01 dB), so a different sweep is unlikely. Fig. 4 may combine the two ratios; the paper does not say.

**Standard practice.** The idler measurement, the averaging convention and an uncertainty are missing (P-2, P-6, P-11).

**Strongest reading.** Port leakage averages about -13 to -14 dB; the idler image rejection alone may be 1-2 dB worse than the Fig. 4 trace.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Fig. 7
- **Would settle it:** Release the two port spectra at the idler frequency and state which ratio Fig. 4 plots and how it was averaged.
- **Summary:** Fig. 4 averages about -14 dB, but it does not match the trace Fig. 7 labels as idler image rejection, which peaks about 1 dB higher.

### C-04: Rejection matches the bare hybrids

**Claim (verbatim).** "We see that the idler rejection ratio averages at the –15 dB level, closely corresponding to the imbalance measured in the bare back-to-back hybrid configuration shown in Figure 3" (Sec. 3.3)

**Internal evidence.** Fig. 3 blue is about -17 to -23 dB from 2.0 to 3.2 GHz and the text itself calls it "the level of -20 dB". The red trace (with TWPAs) is -14 to -18 dB. Sec. 4.1 attributes the -15 dB level to TWPA film variation, which agrees with the red trace and not with this sentence.

**Alternatives.** The sentence may mean the red trace; as written it names the bare configuration.

**Strongest reading.** The averaged rejection is close to the leakage of the hybrid-plus-TWPA assembly. Sec. 4.1 already draws that conclusion, hence Minor.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Fig. 4; paper: Sec. 4.1
- **Would settle it:** Name the intended trace.
- **Summary:** The bare-hybrid trace is -17 to -23 dB over 2.0-3.2 GHz; -15 dB corresponds to the with-TWPA trace.

### C-05: What limits the rejection

**Claim (verbatim).** "resulting in the imbalance shown in Figure 3 and limiting our image rejection ratio to the –15 dB level" (Sec. 4.1)

**Internal evidence.** Adding the TWPAs raises leakage from the bare-hybrid -20 to -23 dB to -14 to -18 dB over 2-3.2 GHz (Fig. 3), rising with frequency as a length mismatch would, and Fig. 6 measures a mismatch independently. The roughly 10 dB periodic swing in Figs. 4 and 7 does not by itself show a second cause: with equal reflections in both arms, Eq. 34 gives a leakage proportional to sin(δ/2) + ρ sin(3δ/2) e^{2iφ}, which ripples although it is set by the mismatch δ. The hybrid floor (about 0.01 in power against 0.03) is not negligible, and no test separates the films from the wiring of the two arms.

**Alternatives.** Hybrid imbalance, unequal reflections or cables between arms, unequal pump split.

**Literature.** Ref [16] simulates that signal/idler separation is sensitive to both hybrid and device mismatch [C-004].

**Standard practice.** Attribution needs an intervention: separate DC trim of one arm, or swapping the devices (P-5, P-12).

**Strongest reading.** Mismatch between the two TWPA arms is the main contribution to the -15 dB level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 6; paper: Sec. 4.2, Eq. 34
- **Would settle it:** Bias the two arms independently to null the phase offset, or swap the TWPAs, and remeasure rejection.
- **Summary:** Fig. 3 supports arm mismatch as the main limit, but the hybrid share and film versus wiring are not separated by any test.

### C-06: Degenerate-frequency exception

**Check.** The only isolated spike in Fig. 4 is at 2.375 GHz = 4.75/2; App. 6.4 derives it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. 6.4; paper: Fig. 4
- **Summary:** The single spike sits at half the pump frequency.

### C-07: Residual pump and the HEMT

**Claim (verbatim).** "The leaked pump power to the signal output port is thus well below the saturation power of a typical cryogenic HEMT" (Sec. 3.3)

**Internal evidence.** The sum-port peak is -49.8 dBm after room-temperature amplification; the text then estimates the level at the device output as "roughly 25 dB below", about -75 dBm. No chain gain, attenuation or HEMT compression point is given.

**Alternatives.** The conclusion may well be true, since even -50 dBm is a small input for many cryogenic amplifiers, but that is recollection, not evidence here.

**Sanity check (speculative, Low confidence).** A -75 dBm sum-port level implies about -54 dBm leaving the Δ port. With Eom et al.'s NbTiN device needing about -8 dBm pump [C-005] and a Ka-band KITWPA of another design -27.5 dBm [C-009], -54 dBm looks low for a pumped KITWPA. Devices differ, so this is a flag to check the reference planes, not a finding.

**Strongest reading.** Residual pump is 21 dB below the Δ-port pump.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, Fig. 5
- **Would settle it:** Give the output-chain gain budget and the pump power at the device.
- **Summary:** No gain budget or HEMT saturation value is given; the "25 dB below" figure has no described basis.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
