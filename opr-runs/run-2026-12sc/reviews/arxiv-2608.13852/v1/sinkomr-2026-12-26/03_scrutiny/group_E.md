### E-01: Two-octave chip and full-band sweep

**Claim (verbatim).** "has been tested on two test chips, one of which spans two octaves of bandwidth, enabling a full-band sweep that Gen1 cannot perform" (Sec. 1, p.3; Abstract)

**Internal evidence.** Fig. 7 sweeps 200-1200 MHz, wider than Gen1 512 MHz. The ch3 resonators span 295.3-1089.5 MHz: 794 MHz, or log2(1089.5/295.3) = 1.9 octaves, about 78 % of 1.024 GHz. The abstract says the chip spans the full two-octave band.

**Literature.** None needed.

**Alternatives.** Unidentified resonators outside the marked range are possible.

**Standard practice.** P-7.

**Strongest reading.** One chip has resonators over 1.9 octaves, more than Gen1 can read in one acquisition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 legend
- **Would settle it:** State the designed frequency range of the chip.
- **Summary:** The chip spans about 0.8 GHz of the 1.024 GHz band.

### E-02: 272 and 22 dips

**Check.** Fig. 7 gives the counts and Fig. 8 histograms sum to the same (P-8). The design number for each chip is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Counts agree between figures.

### E-03: Most channels above 3 dB

**Check.** Read from Fig. 8: at least 204 of 272 on ch3 (the bin containing 3 dB is ambiguous) and at least 19 of 22 on ch4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Histograms show a large majority above 3 dB.

### E-04: Detector-noise-limited operation

**Claim (verbatim).** "preliminary on/off-resonance measurements indicate detector-noise-limited operation for the majority of channels" (Abstract, p.1; Sec. 5.2; Sec. 6)

**Internal evidence.** The metric is the PSD of arg(I+jQ) in dBc/Hz, taken about the origin. Derivation: for a voltage noise S in the quadrature normal to the signal phasor V, phase noise is proportional to S/|V|^2. Then on/off = [(S_det + S_ro)/S_ro] x |V_off/V_on|^2, taking S_ro unchanged, as the paper assumes. The second factor is the resonance dip depth D, present with no detector noise at all, provided readout noise is additive (independent of carrier amplitude); purely multiplicative noise would not carry it. Fig. 7 shows dips of roughly 5-25 dB (ch3) and 6-17 dB (ch4), the same size as the ratios in Fig. 8. The 3 dB criterion therefore needs to be 3 dB + D. Sensitivity for ch3, read from the histogram: D = 0: 75-92 % of channels pass; D = 5 dB: about 60 %; 10 dB: about 29 %; 15 dB: about 8 %. D varies by channel and was not divided out. Against this, the ch4 on-resonance spectra (Fig. 8) fall by about 4-5 dB (pixel medians, +-1 dB) from 10 to 100-200 Hz while the off-resonance spectra are flat there. Scaled readout noise would be flat, so near 10 Hz at least about half to two thirds of the on-resonance noise is not readout noise, whatever D is.

**Literature.** The cited method compares the summed I and Q noise power spectral densities, which are not divided by the carrier [C-001]. The paper states that it departs from this.

**Alternatives.** Readout noise divided by a smaller carrier: not excluded. Off-resonance tone landing on another resonance: not addressed. Some ch3 spectra at -10 to -30 dBc/Hz have phase excursions too large for the small-angle assumption. The falling ch4 spectra are device noise by their shape; at the high offsets used for the histogram they flatten and the test cannot separate them.

**Standard practice.** P-9, P-4: compare absolute noise powers or project onto the resonance-circle tangent and normalize on and off by the same amplitude. The paper calls the result preliminary (dark, unoptimized, uncalibrated); those caveats do not cover this bias.

**Strongest reading.** On the 22-resonator TLS-noise chip (ch4), typical channels are detector-noise-limited at offsets near 10 Hz. For most of the 294 channels the ratio does not show which noise dominates.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.2, Figs. 7 and 8; C-001
- **Would settle it:** Recompute both timestreams as summed I and Q PSDs in the same raw units, or divide each channel ratio by its measured dip depth.
- **Summary:** The ratio includes the dip depth; only ch4's spectral shape, near 10 Hz, shows detector noise dominating, not a majority of channels.

### E-05: Matches Gen1 findings

**Claim (verbatim).** "the on/off ratios suggest detector-noise-limited performance for a large fraction of channels, matching the Gen1 findings of Sinclair et al." (Sec. 5.2, p.12)

**Internal evidence.** No Gen1 data or number is shown beside Fig. 8, and the metric differs (E-04).

**Literature.** Sinclair et al. report detector-noise-limited cases with a different metric, under optical load and dark, and also cases below 3 dB [C-001].

**Alternatives.** The agreement may be only qualitative.

**Standard practice.** P-9.

**Strongest reading.** Both studies see larger noise on resonance than off.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 5.2; C-001
- **Would settle it:** The same chip read by both generations and analysed one way.
- **Summary:** Agreement cannot be claimed across different metrics without shared data.

### E-06: Off-resonance shift and linewidth

**Claim (verbatim).** "with the tones moved 1 MHz away (many linewidths, which are of order 10 kHz for FYST-class arrays2, 18 ), the detector contribution is negligible" (Sec. 5.2, p.11)

**Internal evidence.** 1 MHz is used as the off-resonance shift.

**Literature.** The cited Sinclair et al. paper gives total Q of 6 x 10^3 to 1.3 x 10^4 at 510-900 MHz, that is linewidths f0/Qr of about 40-145 kHz (derived), not of order 10 kHz; it places 1 MHz at more than 5 linewidths [C-001]. Ref. 2 was not opened.

**Alternatives.** FYST 850 GHz resonators may be narrower; the paper gives no Q for the chips used.

**Standard practice.** P-7.

**Strongest reading.** A 1 MHz shift is many linewidths, so the detector contribution is small; the 10 kHz figure is not shown by the source opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001, Table 1
- **Would settle it:** Measured Qr of the resonators on ch3 and ch4.
- **Summary:** The conclusion holds; the quoted linewidth is not what the opened source reports.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04
- Registry changes made in this phase: none
