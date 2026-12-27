# Group E: Broadband detection and sensitivity

Re-read before this group: Sec. 2.4 (p. 7), Sec. 4.3, Fig. 5 and caption (300 dpi crops of panels a, c, d). Supplementary Notes 5–7 and Fig. S8 are not available.

### E-01: DC response up to 34.6 GHz

**Claim (verbatim).** "We conducted RF detection measurements up to 40 GHz and found that the DC response in the infinite-layer nickelate rectenna remains up to 34.6 GHz (Figure 5a)." (Sec. 2.4, p. 7; Abstract)

**Internal evidence.** From 0.1 to about 13 GHz (10 dBm), Fig. 5a shows a continuous but strongly structured response of 5–100 μV, falling towards 12–13 GHz. From 14 to 40 GHz (20 dBm, plotted ×20) the trace lies inside the grey noise band except for narrow peaks at about 14.8, 21.6, about 33 and 34.6 GHz. The 34.6 GHz peak is about 13 on the ×20 scale, i.e. about 0.65 μV, against a band of about −0.25 to +0.3 μV. Fig. 5b confirms on/off steps at 14.8 GHz (about 1.5 μV), 21.6 GHz (about 0.55 μV) and 34.6 GHz (about 0.6 μV), clean against about 0.05 μV noise; these agree with the Fig. 5a peaks divided by 20 (P-6). So a DC response at 34.6 GHz is shown. Between the peaks above 14 GHz no response is resolved, even at 100 mW source power: the response is at discrete frequencies there, not broadband. T and B for Fig. 5, and whether the high-frequency responses are odd in field like those of Fig. 4, are not stated (Q-14, P-71). Per unit source power, the response above 14 GHz is about 10^2–10^3 times weaker than near 2–5 GHz (for example about 1.5 μV at 100 mW at 14.8 GHz against about 90 μV at 10 mW at 2.05 GHz).

**Literature.** Earlier rectenna work reports response over 5–900 MHz, limited by equipment [C-001].

**Alternatives.** Resonances of the emitter, wiring or sample holder determine where power reaches the sample (the paper's own reading, E-02); heating at those frequencies (D-06).

**Standard practice.** A bandwidth claim gives the frequency response with the noise floor, states the operating point, and separates the device response from the coupling (P-44, P-70, P-71).

**Strongest reading.** The device gives a clear, switchable DC response at selected frequencies up to 34.6 GHz at 20 dBm source power, and a continuous response from about 0.1 to 13 GHz at 10 dBm.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, 5b and caption
- **Would settle it:** the frequency response normalized by the power actually delivered (calibrated emitter or VNA transfer), with the field-odd test at 14.8, 21.6 and 34.6 GHz.

### E-02: Discrete spectral features come from the emitter

**Claim (verbatim).** "the discrete spectral features arise from the emitter response rather than the sample (Supplementary Note 5)" (Sec. 2.4, p. 7)

**Internal evidence.** The evidence is only in Supplementary Note 5, which was not supplied. The main text shows no emitter characterization.

**Literature.** None.

**Alternatives.** Not assessable without the note.

**Standard practice.** A transfer function of the emitter and wiring measured with a VNA (P-70).

**Strongest reading.** Nothing beyond the attribution.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, p. 7 (Supplementary Note 5 not supplied)
- **Would settle it:** Supplementary Note 5 with the emitter transfer function over 0.1–40 GHz.

### E-03: Intrinsic cutoff well beyond 34.6 GHz

**Claim (verbatim).** "Crucially, the highest detectable frequency is not limited by the intrinsic material response but by the bandwidth of our home-made RF emitter; ... indicating that the intrinsic cutoff likely extends well beyond 34.6 GHz." (Sec. 2.4, p. 7)

**Internal evidence.** No main-text evidence: the claim rests on Supplementary Note 5. The main-text data (E-01) show the response per unit source power falling by two to three orders of magnitude from a few GHz to 15–35 GHz; whether that fall belongs to the emitter or the film cannot be told without the note.

**Literature.** None that settles it.

**Alternatives.** Intrinsic roll-off of the film's nonlinear response; roll-off of the coupling.

**Standard practice.** Normalize by delivered power, or measure with a second, calibrated source (P-70).

**Strongest reading.** Not judgeable from the material available.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, p. 7 (Supplementary Note 5 not supplied); Fig. 5a
- **Would settle it:** the delivered-power-normalized response from 1 to 40 GHz.

### E-04: On/off switching shows the signal comes from the RF input

**Check.** Fig. 5b shows VDC stepping up and down in step with the RF at three frequencies, repeatedly, with a stable RF-off baseline of about 1.1–1.2 μV. This shows the step is caused by the applied RF, not by ambient fluctuations. It does not by itself say how the RF produces it (D-06), which the claim does not address.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-05: Non-zero response down to −20 dBm

**Claim (verbatim).** "In Figure 5c, we resolve a non-zero DC response down to −20 dBm input at four selected frequencies." (Sec. 2.4, p. 7)

**Internal evidence.** At −20 dBm (10 μW) all four curves in Fig. 5c sit at about 1–2 μV. The RF-off baseline in Fig. 5b is about 1.1–1.2 μV, and in Fig. 5d the low-power points lie above the linear fits by about 1–2 μV, as a constant offset would make them. Fig. 5c shows no RF-off reference, so a response at −20 dBm is not distinguished from the offset (P-43, P-44). The same section gives the "lowest detection power" as 0.3 mW (E-06), about 15 dB higher than −20 dBm (0.3 mW = −5.2 dBm), so the two statements of the detection threshold disagree (P-3).

**Literature.** None.

**Alternatives.** DC offset, thermal EMF, or drift of the nanovoltmeter reading.

**Standard practice.** Subtract an RF-off reference at each power and show the noise (P-67, P-68).

**Strongest reading.** VDC is resolved at least down to about −10 dBm at 2.05–3.6 GHz, where the curves rise clearly above the low-power level; below that the data do not separate signal from offset.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, 5c, 5d; Sec. 2.4, p. 7
- **Would settle it:** RF-on minus RF-off VDC at each power from −30 to 0 dBm, with its standard deviation.

### E-06: Lowest detection power 0.3 mW at 3.6 GHz

**Claim (verbatim).** "The lowest detection power is 0.3 mW for the 3.6 GHz RF signal." (Sec. 2.4, p. 7)

**Internal evidence.** The paper defines the detection limit as the power below which VDC "deviates from the linear relation" (Fig. 5d caption). In Fig. 5d the 3.6 GHz points extend down to about 0.1 mW (about 3 μV), and the deviation at low power is upward, the direction a constant offset produces (E-05). A departure from linearity is not a detection limit: that is set by the noise, through a noise-equivalent power (responsivity divided into the voltage noise in a stated bandwidth) (P-68, P-69). The noise is not given, apart from the grey band of Fig. 5a. The value also disagrees with E-05.

**Literature.** None needed; the point is internal.

**Alternatives.** The low-power deviation reflects an offset, not a loss of sensitivity.

**Standard practice.** Measured voltage noise, responsivity and NEP at one operating point (P-67, P-68, P-69, P-71).

**Strongest reading.** VDC is linear in source power from about 0.1–0.3 mW up to about 1 mW at 2.05 and 3.6 GHz; no detection threshold is established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d and caption; Fig. 5b (RF-off baseline); Sec. 2.4, p. 7
- **Would settle it:** the measured voltage noise in a stated bandwidth, and the resulting NEP, at 3.6 GHz.

### E-07: Detection down to a few μW incident power

**Claim (verbatim).** "we estimate that the attenuation of the RF signal in the wiring and emission is approximately 15-20 dB around 3.6 GHz, suggesting that the Nd0.8Sr0.2NiO2 rectenna is capable of microwave detection down to incident powers on the order of a few μW." (Sec. 2.4, p. 7; Abstract)

**Internal evidence.** The arithmetic is right: 0.3 mW reduced by 15 dB is 9.5 μW and by 20 dB is 3.0 μW (P-4). But the starting value is not a detection threshold (E-06), and the attenuation comes from Fig. S8 (not supplied), measured "between two RF emitters", i.e. a transmission between two resistors, not the power absorbed by the film (P-23, P-65). No uncertainty is carried (P-22).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Incident or absorbed power from a calibrated transfer measurement, with uncertainty, combined with a noise-based NEP (P-23, P-65, P-69).

**Strongest reading.** A clear response is shown at source powers down to about 0.1 mW at 2.05 and 3.6 GHz (Fig. 5d, about 3–4.5 μV against a 1–2 μV offset). If the source power is reduced by 15–20 dB on the way to the film, that corresponds to roughly 1–10 μW (0.1 mW less 20 dB to 0.3 mW less 15 dB); the attenuation itself cannot be checked (Fig. S8 missing) and is an emitter-to-emitter transmission, and no noise-based detection limit is established (E-06).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, p. 7; Fig. 5d; Fig. S8 not supplied
- **Would settle it:** a noise-based NEP at 3.6 GHz referred to a calibrated power at the film.

### E-08: Responsivity 10^−2–10^−1 V/W

**Claim (verbatim).** "We further estimate the responsivity in Supplementary Note 7; the device achieves a responsivity of 10-2–10-1 V W-1." (Sec. 2.4, p. 7)

**Internal evidence.** The method is in Supplementary Note 7 (not supplied). From the slopes in Fig. 5d, against source power: 2.05 GHz about 22 μV/0.8 mW ≈ 0.028 V/W; 3.6 GHz about 20 μV/0.9 mW ≈ 0.022 V/W; 7.55 GHz about 9 μV/1.9 mW ≈ 0.005 V/W; 12.15 GHz about 3 μV/2 mW ≈ 0.0015 V/W. The quoted range matches the lower two frequencies on a source-power basis; the upper end (10^−1) and whether an attenuation correction was applied cannot be checked.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** State the power reference and the operating point (P-71).

**Strongest reading.** On a source-power basis the responsivity is about 0.02–0.03 V/W at 2–3.6 GHz and lower above.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, p. 7 (Supplementary Note 7 not supplied); Fig. 5d
- **Would settle it:** Supplementary Note 7 with the power reference used.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: E-01, E-07 (F-01, F-02, F-03, F-04)
- Registry changes made in this phase: none
