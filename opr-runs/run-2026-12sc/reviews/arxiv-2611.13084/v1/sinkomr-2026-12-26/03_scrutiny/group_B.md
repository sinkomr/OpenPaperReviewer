# Group B: Gain measurements

### B-01: 4WM gain at zero flux, higher at half-integer points

**Check.** Fig. 2a shows gain around zero and narrow maxima close to Φ = 0.5, 1.5 and 2.5 Φ0. The reversed-Kerr mechanism at half flux is established for SNAIL lines [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2a and consistent with the cited mechanism.

### B-02: 4WM gain falls monotonically and vanishes at large flux

**Claim (verbatim).** "we observe that the 4WM broadband gain regime is monotonically suppressed with an increasing flux offset and completely disappears for m ≫ 1" (Sect. III)

**Internal evidence.** In Fig. 2a the gain falls from m = 0 to m ≈ 4 and is near zero from 4 to 5.5, but a clear gain streak returns near Φ ≈ 6.2 Φ0 for pump powers of about −69 to −72 dBm. The revival is at the same flux as the 3WM working point starred in Fig. 2b.

**Literature.** None needed.

**Alternatives.** The revival could be a flux at which the local biases along the chain happen to add favourably for both processes; the paper does not discuss it.

**Standard practice.** A trend statement should agree with the whole plotted range (P-10).

**Strongest reading.** 4WM gain is strongly reduced overall as the flux offset grows, with at least one revival near 6.2 Φ0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Fig. 2a extended to larger flux, with the revival discussed.
- **Summary:** Fig. 2a shows 4WM gain returning near 6.2 Φ0.

### B-03: 3WM gain absent at low flux and emerging at high flux

**Claim (verbatim).** "at low magnetic fields, we have observed no measurable gain in this regime, while at higher fields … a broadband amplification region with an approximate bandwidth 4 − 8 GHz emerges." (Sect. VI)

**Internal evidence.** Fig. 2b (12 GHz pump) shows no mean gain below about 3 Φ0 and clear gain above; Fig. 4a shows the same for 12 GHz and, at lower onsets, for 10 and 11 GHz. Fig. 2d shows the spectrum at the starred point: mean about 10.5 dB, falling to about 0 dB at 4 GHz and 2 dB at 8 GHz, with narrow peaks to about 30 dB. "4–8 GHz" is the measured window; the usable width is nearer 3 GHz (reading from Fig. 2d), which the word "approximate" covers only loosely.

**Literature.** 3WM gain in SNAIL lines has been reported elsewhere with dispersion engineering [C-005].

**Alternatives.** Not relevant to the bare observation; see E-05 for its cause.

**Standard practice.** Gain referenced to pump-off at the same flux is normal; the reference is not stated explicitly (P-6).

**Strongest reading.** The claim as written, for this device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 2b and 4a show the absence and onset directly.

### B-04: Onset at about 6 Φ0 for a 12 GHz pump

**Check.** Fig. 4a (−74 dBm) places the onset of the strong low-frequency lobes near 6 Φ0. Fig. 2b, the same pump frequency, shows mean gain already at about 4.3 and 5.3 Φ0 across −69 to −76 dBm, weaker than at 6.2. So "≳6" describes the onset of the strongest gain, not of measurable 3WM gain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 4a
- **Would settle it:** a stated gain threshold and band applied to the maps.
- **Summary:** Fig. 2b shows 3WM gain from about 4 Φ0.

### B-05: 3WM gain comparable to 4WM

**Check.** Mean lines in Fig. 2c,d are about 12 dB (4WM) and 10.5 dB (3WM), read ±0.5 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two means agree within about 2 dB.

### B-06: Onset moves to lower flux at lower pump frequency

**Claim (verbatim).** "Furthermore, the onset of the 3WM amplification strongly depends on the pump frequency, with lower pump frequencies shifting the amplification region to lower threshold magnetic flux offsets." (Sect. VI)

**Internal evidence.** Fig. 4a shows onsets near 2, 3.3 and 6 Φ0 for 10, 11 and 12 GHz. The three measurements used different pump powers (−71, −72, −74 dBm), so frequency and power change together. Fig. 2b suggests that at 12 GHz the onset changes little between −69 and −76 dBm, and the models of Fig. 4b,c at a fixed −74 dBm show the same ordering.

**Literature.** Stronger dispersion at higher pump frequency is expected [C-001].

**Alternatives.** Power dependence: not excluded by a fixed-power measurement, but too weak in Fig. 2b to explain a 4 Φ0 spread.

**Standard practice.** Vary one parameter at a time; a fixed-power set would be good to have (P-4).

**Strongest reading.** The claim as written; the confound is a note.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The large shift is visible; differing pump powers are a caveat.

### B-07: Threshold values 1.74, 2.81, 6.29 Φ0

**Claim (verbatim).** "Dashed black lines indicate threshold value Φt ({10, 11, 12 GHz}) = {1.74, 2.81, 6.29}Φ0 corresponding to the emergence of the broadband 3WM parametric gain" (Fig. 5 caption)

**Internal evidence.** The arrows labelled Φt in Fig. 4, read at 300 dpi, end at about 2.0, 3.3 and 5.9–6.0 Φ0 (±0.1). The differences, about +0.3, +0.5 and −0.3 Φ0, exceed the reading error. No criterion for Φt is given. The values matter for Fig. 5: with the digitized profile of Fig. 3b, at Φ = 2.0 Φ0 c3 has the same sign on every SNAIL (calculation by this review), while at 1.74 it reverses over the end 56 cells.

**Literature.** None.

**Alternatives.** The two sets may come from different criteria.

**Standard practice.** A threshold needs a definition and an uncertainty (P-2).

**Strongest reading.** Thresholds rise with pump frequency; the values are uncertain by about 0.5 Φ0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 arrows; Fig. 5 caption
- **Would settle it:** a stated gain criterion and the Φt it returns from the Fig. 4a data.
- **Summary:** Fig. 4 and Fig. 5 give different thresholds.

### B-08: 4WM fades and 3WM appears with rising flux

**Check.** Fig. 4a shows gain around the pump at low flux that weakens as broadband gain below the pump appears. The statement is qualitative and matches the maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with Fig. 4a.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06
- Registry changes made in this phase: the low-flux observation was split from the 6 Φ0 value (B-03, B-04).
