# Group D: Leakage and noise

### D-01: Far-channel leakage

**Claim (verbatim).** "Leakage into every measured channel 1.875 MHz or more from the tone is −94 dBc or lower, apart from images attributed to converter interleaving" (Abstract; Sec. 7.4; Fig. 7; Sec. 9)

**Internal evidence.** Fig. 7 shows 62 near and 14 distant channels, all at or below -94.2 dBc, for a tone at 1192.875 MHz (125 kHz below a channel centre). Sec. 7.4 adds a tone at the channel centre, for n = 2 to 5 only (-99.6 to -119.4 dBc). Sec. 3 gives the table stopband as below -82 dB beyond 1.34 MHz, 12 dB above the measured bound. Rebuilding the table and sweeping the tone over a full channel spacing (|n| up to 60): the worst channel at 1.875 MHz or more reaches -82.4 dB (tone about 50 kHz below centre, n = -3), and about 29% of tone positions put some channel above -94 dB. The rebuild agrees at both measured positions: -94.8 dB at n = -2 for the offset tone (paper: -95.3) and -99.7 dB at n = +/-2 for the centred one (measured -99.6 and lower). These are model results, not measurements. The abstract and Sec. 9 give the figure without tone position.

**Literature.** Not needed.

**Alternatives.** The authors could reply that "measured" limits the claim and that Sec. 3 and Table 3 give the -82 dB table bound beside it. "Measured" qualifies the channels, not the tone positions, and the paper nowhere says that leakage varies with position by enough to break the bound.

**Standard practice.** Leakage of a channelizer depends on where the tone lies in its channel, so an isolation figure is normally given over tone position or as a worst case (P-8; judgement, not checked against a source). The coherent estimator of Eq. (4) sees components rotating with the tone, which covers linear leakage.

**Strongest reading.** True for the tone positions measured; the paper's own table allows -82 dB at others.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Sec. 3; paper: Sec. 7.4
- **Would settle it:** Repeat the leakage measurement over tone offsets spanning one channel spacing (steps of about 15 kHz), especially near +/-50 kHz with n = +/-3.
- **Summary:** True for the tone positions measured; a rebuild of the coefficient table allows about -82 dB at others.

### D-02: Adjacent channel

**Check.** The rebuilt table gives -39.37 dB at 1.125 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed model value -39.4 dB.

### D-03: Interleaving images

**Claim (verbatim).** "We attribute these lines to the converter and not to the channelizer" (Sec. 7.4)

**Internal evidence.** Image positions recompute: 681, 1705, 169, 343, 855, 1879 are at +/-f + k x 512 MHz; the seventh (1367) was not measured. Levels differ between the two ADCs, drift, and move by 6-7 dB with the background-calibration mode while the digital path is identical.

**Literature.** Liu et al. report calibration-dependent interleaving spurs on this board at multiples of 512 MHz [C-007].

**Alternatives.** A lane mismatch in the FPGA would be deterministic and equal in both chains; excluded by the calibration and chain dependence.

**Standard practice.** Adequate discriminating test (P-11).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 7.4; C-007
- **Summary:** Positions, chain dependence, drift and calibration dependence all point to the ADC.

### D-04: SNR vs limit

**Claim (verbatim).** "The signal-to-noise ratio per sample lies within 1.7 dB of the limit set by the data-sheet noise density of the converter" (Abstract; Sec. 7.5; Table 2)

**Internal evidence.** SNR = A^2/(2 sigma^2) gives 55.6 and 60.1 dB from Table 2 and sigma; the limit -151 dBFS/Hz over 1.94 MHz at -1 dBFS is 87.1 dB (recomputed). The distance depends only on sigma and the simulated counts-per-dBFS, as Sec. 6.3 says; the board's level scale is not calibrated independently. sigma is measured with the source off (Sec. 6.2); the tone-on baseline phase noise is 0.085 deg against 0.078 predicted, about 0.7 dB more.

**Literature.** The data-sheet value was not verified in this review [C-010].

**Alternatives.** Signal-dependent noise (clock jitter, source noise) is outside this definition.

**Standard practice.** SNR with the signal present is normally also reported (P-12); the paper states its definition, so this is a caveat rather than a failure.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Sec. 6.3
- **Summary:** Recomputes, as a source-off noise floor referred through the simulated scale.

### D-05: Channelizer no longer limiting

**Claim (verbatim).** "In the design measured here the channelizer is no longer what limits the measurement: the lines that remain are attributed to the converter, and the SNR per sample is set by the converter noise to within 1.7 dB" (Sec. 8)

**Internal evidence.** Data-sheet converter noise alone corresponds to sigma = 0.456 counts (from 87.1 dB and A = 14 604 counts at -1 dBFS). Measured sigma is 0.554, so 32% of the measured noise variance is beyond that. In simulation, with a data-sheet stimulus, sigma is 0.59: arithmetic then adds about 0.37 counts, 46% of the measured variance, and would put the real converter near -152 dBFS/Hz. The -0.53-count mean confirms truncation. A single final truncation alone contributes 1/12 count^2, 27% of the measured variance. So arithmetic is a substantial term, though the converter remains the larger one. The simulated sigma rests on 11 frames, so its share is uncertain; the 27% floor assumes unit-step output truncation. The 'within 1.7 dB' wording is correct; 'channelizer no longer limits' is not shown.

**Literature.** Not needed.

**Alternatives.** The authors can reply that the sentence itself says "to within 1.7 dB", which is the margin the channelizer and everything else occupy, and that Sec. 7.5 gives the -0.53-count truncation bias. That answers most of the objection: the converter is still the largest term. What is missing is how the 1.7 dB divides.

If the board's converter were noisier than the data sheet the arithmetic share would fall; the source-off data cannot separate the two.

**Standard practice.** A noise budget separating converter and arithmetic terms, e.g. a zero-input or rounded-arithmetic comparison (P-3).

**Strongest reading.** The converter is the largest noise term; channelizer arithmetic is a non-negligible second one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 7.5; paper: Sec. 7.1; paper: Sec. 4.4
- **Would settle it:** Source-off noise with rounding instead of truncation, or a bit-true simulation fed noiseless input, to give the arithmetic term.
- **Summary:** Converter noise is the largest term, but by the paper's own numbers channelizer arithmetic is a substantial share of the 1.7 dB margin.

### D-06: Estimator floor

**Check.** sqrt(2) x 0.553 / (794.7 x sqrt(1.6e6)) = 7.8e-7, or -122 dBc, inside the quoted range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Order of magnitude recomputes from the noise and sample count.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
