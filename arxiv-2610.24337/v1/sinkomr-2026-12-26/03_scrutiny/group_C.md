# Group C: Readout cross-talk

### C-01: the -40 dB reference level

**Claim (verbatim).** "The readout electronics ideally would have a readout channel cross-talk below this intrinsic detector level which from Bisigello13 we can conservatively place at -40 dB." (Sec. 2.3)

**Internal evidence.** The number is used only as a target that the measurement then exceeds.

**Literature.** C-002 measured beam-map (optical) cross-talk on an 880-KID, 4-8 GHz array, found about 48% of detectors coupled above -20 dB, identified cross-talk above -30 dB, and 'assigned a crosstalk level of -40 dB to isolated detectors'. It does not measure a -40 dB intrinsic level, and it is not a PRIMA array.

**Alternatives.** None needed.

**Standard practice.** State the PRIMA array or instrument cross-talk requirement.

**Strongest reading.** -40 dB lies below the cross-talk that the cited array showed, so it is a strict target for the electronics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** The PRIMA cross-talk requirement or a measured value for the FIRESS array.
- **Summary:** In the cited work -40 dB is a value assigned to isolated detectors in a different array, not a measured intrinsic level; as a target it is strict.

### C-02: orthogonal tone placement

**Check.** Tones separated by multiples of 1/T are orthogonal over an accumulation of length T. The paper rightly notes that hardware non-idealities make a measurement necessary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.3
- **Summary:** Standard property of integrate-and-dump demodulation.

### C-03: 60 dB isolation

**Claim (verbatim).** "The electronics cross-talk between separate detector channels was measured to have at least 60 dB of isolation." (Sec. 4 (also Sec. 2.3, Fig. 2))

**Internal evidence.** Fig. 2: modulated-channel peak about -18.7 dBc/Hz; envelope of the other 511 channels near 1.8 Hz about -80 to -84 dBc/Hz. Difference 61 to 65 dB, so the margin over 60 dB is about 1 to 5 dB. For a coherent line compared with noise in the same bin the resolution bandwidth cancels, so the difference is a fair upper limit on the leaked line. A faint localised rise in the envelope at the modulation frequency in the right panel may be real pickup near -82 dBc/Hz (about -63 dB); this is a visual reading.

**Literature.** None needed.

**Alternatives.** The bound is set by the noise floor, raised here by the lowered tone power, so true isolation may be better. Cross-talk from other aggressor frequencies, or intermodulation from several simultaneously changing tones, is not probed.

**Standard practice.** More than one aggressor position across the band, modulation depth stated, and a modulation-off control (P-15, P-5). These are refinements; the neighbours and all other channels were monitored.

**Strongest reading.** For the tested aggressor, warm loopback and phase quadrature, no other channel shows leakage above about -60 dB.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** One modulated channel against all 511 others gives at least about 60 dB at the modulation line.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
