# Group C: Red Pitaya measurements of the array and VNA comparison

### C-01: Validation against the VNA

**Claim (verbatim).** "The readout is validated against a vector network analyzer (VNA)" (Abstract; Sec. IV-A; Sec. V)

**Internal evidence.** Fig. 6 compares the amplitude of one resonator. Sec. IV-A states that for this measurement the ADC samples were stored and demodulated offline, so the on-board demodulator, which is the new part, is not what was compared. No phase comparison is shown, although Sec. I announces that amplitude and phase of each resonance will be recovered and compared. Amplitude is in arbitrary units.

**Literature.** No outside source is needed.

**Alternatives.** An error in the programmable-logic mixer or integrator would not show in an offline comparison. Figs. 7 and 8 use Red Pitaya data with resonances and responses at sensible places, which is indirect evidence that the on-board chain works.

**Standard practice.** A comparison of complex S21 from the on-board demodulator with the VNA, for several resonators, would be normal.

**Strongest reading.** The DAC, mixers, ADC and an offline copy of the demodulation reproduce the VNA amplitude line shape of one resonator.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; paper: Sec. IV-A
- **Would settle it:** Repeat the sweep with the on-board demodulator and overlay amplitude and phase with the VNA for all resonators measured.
- **Summary:** Only one resonator amplitude is compared, with offline demodulation.

### C-02: All fifteen resonances seen with the Red Pitaya

**Claim (verbatim).** "The Red Pitaya resolves all 15 resonances observed with the VNA" (Sec. IV-A)

**Internal evidence.** The sentence cites Fig. 3, whose caption says it was measured with a VNA. Red Pitaya spectra or time streams appear for one resonator in Fig. 6 and for pixels 5-7 in Figs. 7 and 8. The other pixels have no Red Pitaya data anywhere in the paper, nor is there the phase for each resonance announced in Sec. I.

**Literature.** None needed.

**Alternatives.** The statement may well be true; it is not shown.

**Standard practice.** A figure or table of the Red Pitaya sweep of each resonance is the direct evidence.

**Strongest reading.** The VNA resolves 15 resonances and the Red Pitaya is shown to read at least three of these pixels.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV-A; paper: Fig. 3 caption
- **Would settle it:** Show the Red Pitaya sweeps of all 15 resonances.
- **Summary:** No Red Pitaya data for the array are shown; the figure referred to is from the VNA.

### C-03: Readout of a 15-pixel array

**Claim (verbatim).** "We demonstrate the readout of a 15-pixel MKID array" (Abstract; Sec. I; Sec. V)

**Internal evidence.** Red Pitaya data exist for three pixels (Sec. IV-B, IV-C; Fig. 6 lies at the frequency of one of them). Sec. III-B gives about 50 MHz of usable IF bandwidth (Nyquist 62.5 MHz), while the fifteen resonances in Fig. 3b span about 180 MHz. With one local oscillator and one board the array cannot be read simultaneously as built, even counting both sidebands of the I/Q pair (at most 125 MHz). The paper does not say this.

**Literature.** Simultaneous readout of 15 resonators with a commercial FPGA board has been reported elsewhere [C-004].

**Alternatives.** Stepping the LO could reach every pixel in turn; that would be sequential, not frequency-multiplexed, readout of the array, and it is not shown either.

**Standard practice.** A demonstration would read all pixels, or state how many fit in one band.

**Strongest reading.** A 15-pixel array was characterized with a VNA, and three of its pixels were read simultaneously with the Red Pitaya.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Figs. 3, 6, 7, 8; paper: Sec. III-B
- **Would settle it:** Show all 15 pixels read by the Red Pitaya and state how many can be read at once; or restate the claim for three pixels.
- **Summary:** Readout is shown for three pixels, and the stated IF bandwidth cannot hold the whole array at once.

### C-04: Same line shape on one resonator

**Check.** From the figure's vector paths, the minima are 5098.650 (VNA) and 5098.652 MHz, the half-power widths about 96 and 102 kHz, and the dip depths 20.2 and 18.0 dB. The curves agree closely in shape; the 2 dB shallower Red Pitaya dip is not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Centre within 3 kHz and width within 6%.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
