# Phase 3: Group B, Magneto-photocurrent: symmetry and extraction

### B-01: Linear in field

**Claim (verbatim).** "It scales linearly with 𝑩ext" (Abstract; Fig. 1d)

**Internal evidence.** Fig. 1d: r.m.s. S_x− at 50–300 mT is proportional to Bext; the residuals are smaller than the symbols.

**Literature.** Linear odd-in-B response is what symmetry allows at small field.

**Alternatives.** Field-dependent stray effects would not generically be linear and odd; a B-odd signal of the ZnTe detector is not expected with the field at the sample, though no substrate-only null is shown.

**Standard practice.** One sample (16 QL) is shown; Supplemental figures are said to add more (not seen).

**Strongest reading.** As written, for the 16 QL film up to 0.3 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** Six field values up to 300 mT lie on a line through the origin.

### B-02: Perpendicular to field

**Claim (verbatim).** "is perpendicular to 𝑩ext" (Abstract; Fig. 1c)

**Internal evidence.** Fig. 1c: S_y− is flat within about 0.1e-7 while S_x− peaks at 3.7e-7.

**Literature.** Consistent with a Hall-like (B × z) geometry.

**Alternatives.** Polarizer cross-talk would raise, not lower, S_y−.

**Standard practice.** Shown for one sample.

**Strongest reading.** As written, for the 16 QL film.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** The field-odd signal polarized along the field is at the noise level.

### B-03: Factor of 50 anisotropy

**Check.** 3.7e-7 against a dashed trace of at most about 0.1e-7 gives ≳ 40; the precise factor depends on the metric in Fig. S4b, not seen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** The plotted ratio is consistent with roughly 40 or more, limited by noise.

### B-04: Sign reversal on turning implies SIA

**Claim (verbatim).** "𝑆x− reverses nearly completely when the sample is turned by 180° [Figs. 1(c) and S7] and, therefore, predominantly arises from SIA." (p. 3)

**Internal evidence.** Peaks 3.66 and −3.05 (×1e-7): reversing part (3.66+3.05)/2 = 3.36, non-reversing (3.66−3.05)/2 = 0.31, about 8–10%.

**Literature.** The symmetry argument is standard: a pump-gradient current is fixed in the laboratory frame and does not reverse.

**Alternatives.** Turning also swaps front- and back-side pumping and adds substrate THz absorption, corrected as stated in the caption; the correction itself is in the supplement.

**Standard practice.** P-6: the correction factor is not given in the main text.

**Strongest reading.** As written, for the 16 QL film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** The turned-sample trace is about −0.83 of the original, so the part that does not reverse is about 10%.

### B-05: Eq. (1) decomposition as plotted

**Claim (verbatim).** "Waveforms of the THz electro-optic signals 𝑆x−(𝑡) and 𝑆y−(𝑡) odd in 𝐵ext [see Eq. (1)]." (Fig. 1 caption)

**Internal evidence.** Fig. 1b: S(+B) peak 2.58, S(−B) peak −1.09 (×1e-7). Eq. (1): (2.58 − (−1.09))/2 = 1.84. Fig. 1c plots 3.66 ± 0.08, which equals S(+B) − S(−B) = 3.67. The factor 1.99 far exceeds the reading uncertainty.

**Literature.** No literature needed.

**Alternatives.** Fig. 1b and 1c could come from different runs or scalings; neither the text nor the caption says so.

**Standard practice.** P-9.

**Strongest reading.** The field-odd waveform has the plotted shape; its absolute scale is ambiguous by a factor of 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b, Fig. 1c, Eq. (1)
- **Would settle it:** Replot Fig. 1c or correct Eq. (1), and say which convention Figs. 1d, 2, 3b and the quoted current in A/m use.
- **Summary:** Fig. 1c's S_x− peak is twice the value Eq. (1) gives from Fig. 1b.

### B-06: Proportional to pump power

**Check.** Only the field part is visible (B-01).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Fig. S2(h).
- **Summary:** The pump-power dependence is only in the supplement (field linearity is judged in B-01).

### B-07: Azimuth and polarization independence

**Check.** The conclusion that shift currents contribute little to S_x− (finding F3) depends on these unseen data.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Figs. S3(c,d).
- **Summary:** The evidence is only in the supplement.

### B-08: Se cap effect small

**Check.** Nothing in the main text shows capped against uncapped films.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Fig. S5.
- **Summary:** The control is only in the supplement.

### B-09: Even part is a shift current

**Check.** No main-text figure shows S_x+. No headline claim depends on this.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Supplemental Section II-A.
- **Summary:** The field independence and azimuthal tests are in supplementary material.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
