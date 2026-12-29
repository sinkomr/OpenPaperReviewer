# Review of "Robust parametric generation of nonlinear magnonics for unconventional information processing"

| | |
|---|---|
| Paper | arXiv:2612.39127v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pumps a 100 nm YIG delay line at 7.08 GHz and observes a four-wave-mixing tone near 7.25 GHz, which it follows in the time domain with an IQ mixer. The existence of the tone, its narrow line (at most about 2 kHz), its delayed onset of about 0.7 µs and its 2.2 MHz shift with a 2 dB pump step are supported by the data shown. The efficiency claims need narrowing. The quoted 20-25% is the ratio of the tone to the pump *at the output port*; from the same raw numbers the tone is about 0.1% of the input pump power. In addition, the two spectrum-analyzer panels disagree by about 10 dB on the tone's power. Comparative statements (orders of magnitude, improvement through the detection antenna) have no like-for-like data.

**In plain language.** A microwave signal sent into a thin magnetic film produces a second signal at a slightly different frequency, and the paper shows convincingly that this happens and can be switched and tuned quickly. The new signal is strong compared with what comes out of the film at the original frequency, but most of the input power never comes out at all. So the device has not been shown to be efficient in the everyday sense.

## 2. What the paper establishes

- A third and fourth tone appear under strong pumping and satisfy energy balance (B-01, B-02). The wavevector assignment is inferred; a dispersion estimate by this review is consistent with it but depends strongly on the assumed magnetization and field.
- The spontaneous tone's linewidth is at most about 2 kHz (B-05).
- IQ down-conversion follows the tone in real time (C-01). It appears about 0.5 µs after a pump pulse and saturates by about 0.7 µs, while the pump output drops slightly (D-01 to D-04).
- At the output port the tone is about a quarter of the transmitted pump power in the oscilloscope data (D-06).
- Stepping the pump by 2 dB changes amplitude at once and frequency by 2.2 MHz, and both return (E-01, E-02). The traces and FFT agree.
- Added amplitude noise is below what the instrument chain can see (D-10).
- With the earlier work [14], generation is robust and tunable (F-01, F-03).

Done well: the RBW filter shape is drawn over the measured line; pump and spontaneous tones are compared through the same chain; the pulsed measurement is a clear control against a linear spur.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The efficiency figure is output-to-output, and the two analyzer panels disagree (B-04, D-07, D-08)

*Fact (from the paper).* The input pump is −16.5 dBm, the transmitted pump −38.9 dBm, and the tone −45.9 dBm (Fig. 1d label). *Calculation.* Tone/transmitted pump = 10^(−0.70) = 20%. Tone/input pump = 10^(−2.94) = 0.11%. These are raw levels: cable and probe losses are not given, and de-embedding would raise the second number, to about 1% for 5 dB per side (assumed). The abstract's "up to 25% of the pump power" and the introduction's "power conversion efficiency of 25%" therefore hold only if "pump" means the transmitted pump, which the conclusion does say. The ratio also depends on how the narrower detection antenna responds to the two wavevectors.

*Fact (read from the figure).* In Fig. 1c the spontaneous line reaches only about −56 ± 1 dBm, against −45.9 dBm in Fig. 1d, while the pump line reaches its label. From Fig. 1c alone the ratio is about 2%. The time-domain data (Fig. 3c, ratio 0.26, about 0.20-0.34 with reading error) side with the larger value, so the likely explanation is in how Fig. 1c was acquired or drawn (speculation: a wide sweep under-reading a very narrow line). The paper does not say.

![Fig. 1c and 1d with the level of the panel d label drawn on panel c](figures/fig1cd_overlay.jpg)

*What to look at: the gap between the red dashed line and the top of the spontaneous-mode line. From Fig. 1 of Song et al., arXiv:2612.39127v1; panels c and d cropped and enlarged, red line and label added by this review.*

**Resolve by:** pump and tone peaks from one analyzer setting; "relative to transmitted pump" in the abstract; a de-embedded input-referred efficiency.

#### I-2: The computing-performance factor has no comparison (F-05)

*Fact (from the paper).* The conclusion says the device "may provide a solution" for reservoir computing, neuromorphic computing and pattern recognition "with order-of-magnitude better output performance". No system, metric or baseline is named, and no computing task is run. **Resolve by:** a benchmarked task against a named baseline; otherwise drop the factor.

#### I-3: The gain from the narrower detection antenna is not isolated (F-02)

The 20% here and the 5% in [14] (preprint) come from different fields, frequencies, powers and ways of summing power. A detector can also change what is detected without changing what is generated. **Resolve by:** both antenna designs on one film under matched conditions.

## 4. Minor and cosmetic points

- Sec. II says the tone is "only 10 dB lower" and "20%"; 10 dB is 10%, and Sec. IV says 7 dB (B-03).
- Sec. IV swaps the 23 mV and 45 mV values (D-05).
- "Orders of magnitude more efficient than most other nonlinear dynamic systems" (Sec. IV) names no system or definition; dropping it leaves the reported ratios unchanged (D-09).
- The transmission band (A-01) and the threshold (A-02) are stated without data.
- φ(t) formula lacks 2π and a sign convention (C-02).
- Oscilloscope bandwidth and sample rate are not given. The pump IF is near 169 MHz and could alias into the record at a low sample rate (speculation) (C-03).
- The amplitude noise in Fig. 2c is later attributed to the equipment (C-04).
- Phase drift is ascribed to vibration and field drift without a test; free phase diffusion and unlocked generators are alternatives (C-05).
- Repeatability and fast frequency response rest on one modulation cycle and section-wide FFTs (E-03, E-04).
- fspon is given as 7.2503 GHz (text), 7.25203 GHz (Fig. 1d) and 7.2516 GHz (Fig. 4) at nominally the same pump; the 1.7 MHz spread is comparable to the 2.2 MHz modulation and deserves a drift figure.
- No uncertainties and no data statement.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[14] was read as its preprint (arXiv:2602.13608v1) and supports what it is cited for: the mechanism and the pump-power tuning. It reports up to 5% output ratio and a 23.5 kHz linewidth under other conditions. Other references are background; their records match except that [1] carries a later e-book year in the DOI record. [16] has no identifier and was not checked.

## 7. Methods

The pulsed on/off and power-step measurements are sound qualitative demonstrations. Power calibration, the efficiency definition, analyzer settings, sampling and filtering, a shared frequency reference, IQ calibration, repeats and uncertainties are missing.

## 8. What would settle the open questions

1. Pump and tone powers from identical analyzer settings (settles the Fig. 1c/1d conflict).
2. Calibrated input, reflected and transmitted powers at the chip.
3. Equal-antenna against narrow-detector devices on one film.
4. Threshold sweep and S21 for this device.
5. Onset-time statistics and instantaneous frequency across pump steps.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-07: up to 25% of the pump power | established in part |
| B-04: up to 20% of pump output (SA) | established in part |
| D-06: up to 25% of pump output (oscilloscope) | established |
| B-05: linewidth below 2 kHz | established |
| C-01: time-domain IQ measurement | established |
| D-01: 700 ns onset | established |
| E-02: 2.2 MHz frequency modulation | established |
| F-03: robust generation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Transmission band at the operating field | 1 | Unsupported | Minor | High |
| A-02 | Pump 5 dB above threshold | 1 | Unsupported | Minor | High |
| B-01 | Three output tones | 1 | Supported | none | High |
| B-02 | Four-wave-mixing assignment | 2 | Supported | none | Medium |
| B-03 | "Only 10 dB lower" and 20% | 2 | Contradicted | Minor | High |
| B-04 | Up to 20% of pump output power by SA | 2 | Partially Supported | Major | Medium |
| B-05 | Linewidth below 2 kHz | 2 | Supported | none | Medium |
| C-01 | Time-domain measurement by IQ mixing | 1 | Supported | none | High |
| C-02 | Phase formula | 1 | Partially Supported | Cosmetic | High |
| C-03 | Pump removed by scope bandwidth limit | 1 | Unsupported | Minor | Medium |
| C-04 | High-frequency amplitude noise of the mode | 1 | Partially Supported | Minor | Medium |
| C-05 | Cause of phase noise and drift | 2 | Unsupported | Minor | Medium |
| D-01 | 700 ns onset | 2 | Supported | none | Medium |
| D-02 | Pump ramp-down | 1 | Supported | none | Medium |
| D-03 | Onset shows a nonlinear process | 1 | Supported | none | Medium |
| D-04 | Growth from thermal noise to saturation | 1 | Supported | none | Medium |
| D-05 | Amplitudes assigned to the modes | 1 | Contradicted | Cosmetic | High |
| D-06 | 25% of pump output by oscilloscope | 2 | Supported | none | Medium |
| D-07 | "Up to 25% of the pump power" | 2 | Partially Supported | Major | High |
| D-08 | "Power conversion efficiency of 25%" | 2 | Partially Supported | Major | High |
| D-09 | Orders of magnitude more efficient | 3 | Unsupported | Minor | High |
| D-10 | No significant added noise | 1 | Supported | none | Medium |
| E-01 | Immediate amplitude response | 1 | Supported | none | High |
| E-02 | 2.2 MHz frequency shift | 2 | Supported | none | High |
| E-03 | Highly robust, repeatable, fast | 2 | Partially Supported | Minor | High |
| E-04 | Negligible onset time | 2 | Partially Supported | Minor | Medium |
| E-05 | Earlier work on pump-power tuning | 1 | Supported | none | High |
| E-06 | Why modulation is faster than start-up | 1 | Supported | none | Medium |
| F-01 | Tunable spontaneous mode | 2 | Supported | none | Medium |
| F-02 | Efficiency raised by the narrower detector | 2 | Unsupported | Major | Medium |
| F-03 | Robust generation | 2 | Supported | none | Medium |
| F-04 | Outlook for information processing | 1 | Supported | none | Medium |
| F-05 | Order-of-magnitude better computing output | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., Magnonic spontaneous oscillation induced by parametric pumping (read as arXiv:2602.13608v1) | full_text | confirmed |
| C-002 | Jolin et al., IQ mixer calibration for superconducting circuits, arXiv:2008.07265 | full_text | confirmed |

## Appendix C: Limits of this review

- [14] was read only as its preprint; its Supplemental Information and published version were not opened.
- [16] was not checked (no identifier). Background references were checked for record and notices only.
- Figure values were read from embedded 300 dpi images; no raw data are available.
- The dispersion estimate uses a textbook formula and material constants not verified against a source.
- The oscilloscope's specification sheet could not be reached (host blocked), so the aliasing point is speculation.
