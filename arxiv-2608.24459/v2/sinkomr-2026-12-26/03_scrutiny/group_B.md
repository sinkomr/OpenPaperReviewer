# Group B: Exported series

### B-01: Export period

**Check.** The quoted range of dv supports dfT within 2e-6 of an integer. It cannot by itself tell 1 us from 2 us; the pulse data (one code per sample) fix the integer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Holds; the phase test alone fixes the product only modulo an integer.

### B-02: 1 MS/s export

**Claim (verbatim).** "with its modulation inside the flat margin of ±0.376 MHz, the occupied band is at most 0.752 MHz wide and fits in the 1 MHz interval of the exported series wherever the tone lies" (Sec. 4.4)

**Internal evidence.** The channel passes +/-0.876 MHz flat and is exported at 1 MS/s by dropping every other frame, with no further filter. Anything in the passband folds into the 1 MHz interval. The paper's own number shows the effect: the tone at 1192.875 MHz reaches channel 1192 at -0.1 dB, where at 1 MS/s it appears at -0.125 MHz, exactly where a tone at 1191.875 MHz would. For two tones spaced 1 MHz, one then sits on the other at nearly 0 dB. The noise bandwidth of 1.94 MHz (Sec. 6.2) also folds into 1 MHz.

**Literature.** The second-generation readout cited for the same rate low-pass filters each resonator (100 kHz) before downsampling to 1 MHz [C-004]; the third-generation one low-pass filters each down-converted tone "to remove other MKID readout signals" in the same bin before decimating to 1 MHz [C-002].

**Alternatives.** The authors could reply that the sentence concerns the one tone the channel is read for, and that the system reads one tone per channel. The sentence is true of that tone's own modulation. It does not cover the rest: each channel passes +/-0.876 MHz, so the tone belonging to the next channel can lie inside it, and the in-band noise density of the 1 MS/s series is about 1.9 times that of a filtered-then-decimated one (a model estimate; the per-sample SNR of D-04 is unaffected). The paper does not mention either. A later digital filter cannot separate components already aliased to the same frequency.

**Standard practice.** Anti-alias filtering before decimation (P-9) [C-009].

**Strongest reading.** Holds for a lone tone; other signals in the 2 MHz channel, and noise, alias into the 1 MS/s series.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.4; paper: Sec. 7.1; C-004; C-002
- **Would settle it:** A two-tone measurement with the neighbour within the passband, or a per-resonator down-conversion and low-pass at 2 MS/s before decimation.
- **Summary:** Holds for a lone tone; other signals in the 2 MHz channel alias into the 1 MS/s series.

### B-03: Comparison with [8]

**Claim (verbatim).** "The rate is also that of the second-generation optical readout, which samples each channel every 1.024 µs [8]" (Sec. 4.4)

**Internal evidence.** Offered as support for the chosen rate.

**Literature.** Fruitwala et al. keep 2 MS/s per bin through down-conversion and low-pass filter, then downsample to 1 MHz [C-004]; the 1.024 us sampling interval is in their figure caption.

**Alternatives.** None.

**Standard practice.** Not applicable to a statement of a rate.

**Strongest reading.** The claim as written.

**Note.** The cited readout reaches that rate after filtering each resonator, which this design does not do (B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The cited readout does sample every 1.024 µs, though only after filtering each resonator.

### B-04: Passband ripple

**Check.** Points in Fig. 6b lie within about +/-0.01 dB inside the flat region, consistent with the value; model ripple recomputes to 0.017 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with Fig. 6b.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
