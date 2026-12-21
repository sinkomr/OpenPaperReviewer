# Phase 3, Group D: SOFC experimental maps

Passages re-read: Sec. 3.2 (pp. 8–9); Fig. 7 (embedded image, 3395 × 2925 px). Values read by colour-bar inversion as described in `00_extraction.md` §3, Fig. 7. A null comparison was added in this phase (calculation): for each phase, a "constant predictor" that assigns every phase-bearing pixel (Rietveld value > 10 % of its colour-bar maximum, inset excluded) the median Rietveld value of those pixels. It knows where the phase is and its typical level, but nothing about variation within the region; an HQNN error no smaller than this predictor's means the map's quantitative agreement there comes from getting the regional level right, not from resolving variation within it.

| Phase | Rietveld median (IQR), wt.% | HQNN median relative error | Constant-predictor median relative error |
|---|---|---|---|
| LSM | 38 (23–55) | 0.11 | 0.40 |
| YSZ | 43 (42–46) | 0.06 | 0.04 |
| NiO | 59 (56–60) | 0.05 | 0.03 |

Reading uncertainty on each median about ±0.02 (colour quantisation, antialiasing, inset masking).

### D-01: maps resolve the SOFC regions

**Check.** Fig. 7's HQNN row reproduces the Rietveld row's geometry: the NiO–YSZ anode body with its seven channels, the YSZ-rich outer electrolyte strip (yellow edge in the YSZ inset) and the thin LSM ring. The three regions are separated as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7, p. 10
- **Summary:** The anode, electrolyte and cathode regions appear in the HQNN maps as in the Rietveld maps.

### D-02: strong structural alignment across the slice

**Check.** Visually the HQNN and Rietveld maps align pixel for pixel in geometry for all three phases, with HQNN maps noisier (speckle in the NiO and YSZ bulk). "Structural alignment" refers to geometry, which Fig. 7 shows; quantitative agreement is D-06. No aggregate metric is given (P-21).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** Geometry agrees across the slice; the HQNN maps are noisier but aligned.

### D-03: anode backbone reproduced without blurring or bleed-through

**Check.** The channel edges in the HQNN NiO and YSZ maps are as sharp as in the Rietveld maps, and no NiO signal appears inside the channels or in the electrolyte strip. The HQNN maps do add pixel-level noise, which the sentence does not mention but which is not blurring.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** Edges are as sharp as Rietveld's; added speckle is noise, not blurring.

### D-04: LSM cathode layer captured

**Check.** The thin LSM ring, including the inset segment, appears in the HQNN map with the same course and similar intensity. Median relative error on LSM-bearing pixels is ≈ 0.11 (table above), larger than for YSZ and NiO but far below the constant predictor's 0.40, so the HQNN does follow variation along the ring. How the inset was chosen is not stated (P-22).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** The LSM ring is reproduced and its variation tracked better than by a constant.

### D-05: subtle, localised signals preserved

**Claim (verbatim).** "demonstrating that subtle, localised diffraction signals are successfully preserved within the compressed 18-dimensional quantum feature space" (Sec. 3.2, p. 9)

**Internal evidence.** The paper itself calls the LSM layer "high-concentration"; its Rietveld values on the ring are ≈ 20–55 wt.% (IQR), reaching ≈ 100 at places. A thin layer of a major phase is localised but not subtle. No trace-level phase or weak reflection is shown. In the simulated test (Fig. 5), targets near 0 wt.% are predicted up to ≈ 15–20 wt.%, which bounds how subtle a signal the model can resolve.

**Literature.** None cited.

**Alternatives.** Partial-volume pixels at the ring edge carry diluted LSM signal; errors there (bottom-row LSM panel, bright edge pixels) are where subtle signal would be tested, and they are the larger errors.

**Standard practice.** A detection-limit test with low-fraction phases (P-8).

**Strongest reading.** Localised signals from a thin layer of a major phase are preserved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Fig. 5; Sec. 3.2
- **Would settle it:** simulated and experimental tests with phases at a few wt.%.
- **Summary:** A thin, high-concentration layer is captured; subtle (low-fraction) signals are not tested.

### D-06: relative errors typically below 5–10 % in the bulk

**Claim (verbatim).** "Across the vast majority of the bulk active ceramic matrix, relative errors remain minimal, typically below 5–10%" (Sec. 3.2, p. 9)

**Internal evidence.** Read from Fig. 7: median relative error YSZ ≈ 0.06 and NiO ≈ 0.04–0.05; 76 % (YSZ) and 87 % (NiO) of phase-bearing pixels are below 0.10. The statement as written holds. Its meaning is narrower than it looks: the anode bulk is nearly uniform (YSZ IQR 42–46 wt.%, NiO 56–60 wt.%), and a constant predictor reaches median relative errors of 0.04 and 0.03, slightly smaller than the HQNN's. The bulk agreement therefore shows the HQNN gets the bulk composition right to ≈ 5 %, not that it resolves compositional variation within the bulk. "Relative error" is not defined in the paper (it is consistent with |HQNN − Rietveld|/Rietveld, `00_extraction.md`).

**Literature.** Not applicable.

**Alternatives.** As above: uniform composition makes low relative error easy to reach.

**Standard practice.** An aggregate metric with a definition, and a comparison with a trivial predictor (P-21, P-23).

**Strongest reading.** In the YSZ–NiO bulk the HQNN reproduces the Rietveld composition with median relative errors of ≈ 4–6 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 bottom row
- **Summary:** Median bulk relative errors ≈ 4–6 % as stated, though a constant predictor does as well there.

### D-07: compositionally sound weight fractions confirmed

**Claim (verbatim).** "confirming that the hybrid QNN reliably outputs compositionally sound weight fractions" (Sec. 3.2, p. 9; the sentence continues "(Σ wi = 1)")

**Internal evidence.** Σ wᵢ = 1 is imposed by the softmax (Sec. 2.1); it holds for any input and needs no confirmation from the error maps. What the maps can confirm is agreement with Rietveld, D-06, which for the bulk is no better than a constant predictor. "Reliably" rests on one slice and one hardware run.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Conclusions matched to what the result can show (P-14).

**Strongest reading.** The outputs sum to one by construction and agree with Rietveld to ≈ 5 % in the bulk of this slice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, p. 3; Fig. 7
- **Would settle it:** repeat hardware runs on the same slice, with the spread of predictions per pixel.
- **Summary:** The sum rule holds by construction; the maps show bulk agreement on one run, not reliability.

### D-08: discrepancies confined to interfaces, caused by low SNR and partial volume

**Claim (verbatim).** "Minor localised discrepancies are primarily confined to sharp structural interfaces and exterior sample boundaries, where low signal-to-noise ratios and partial volume effects present challenging diffraction profiles for both classical and quantum feature extractors." (Sec. 3.2, p. 9)

**Internal evidence.** The bottom row shows the brighter error pixels at the outer boundary, along the electrolyte strip (the diagonal stripe in the YSZ and NiO insets) and on the LSM ring; this part holds. The cause is asserted: no per-pixel signal-to-noise or Rietveld uncertainty is shown, and no test separates HQNN error from Rietveld error at those pixels ("for both classical and quantum feature extractors" implies the reference is also uncertain there, which would mean the error map does not measure HQNN error at the boundaries).

**Literature.** None cited.

**Alternatives.** Domain shift: boundary pixels mix phases in proportions and with backgrounds unlike the simulated mixtures; reconstruction artefacts at edges.

**Standard practice.** Per-pixel reference uncertainty (P-28).

**Strongest reading.** Larger discrepancies sit at interfaces and boundaries.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 bottom row
- **Would settle it:** per-pixel Rietveld standard uncertainties or Rwp, plotted against HQNN error.
- **Summary:** Where the errors are is shown; why they occur there is asserted.

### D-09: circuits on noisy hardware serve as robust feature extractors

**Claim (verbatim).** "Overall, these spatial reconstructions confirm that parametrised quantum circuits deployed on noisy physical hardware can serve as robust feature extractors for complex multiphase chemical imaging data." (Sec. 3.2, p. 9)

**Internal evidence.** One slice, one backend run, one trained model. That such circuits "can serve as" feature extractors is shown for this slice: the weight-fraction heads see only the 18 hardware features and reproduce the maps (D-01 to D-04). "Robust" would need variation of something (repeat runs, another backend, calibration drift, noise level); none is reported, although a cross-backend subset exists (C-06).

**Literature.** Not applicable.

**Alternatives.** Not applicable to "can serve"; for "robust", untested.

**Standard practice.** Repeat runs and a second backend (P-20, P-26).

**Strongest reading.** Hardware-measured circuit features sufficed, on one run, for SOFC weight-fraction maps that match Rietveld in geometry and bulk level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Sec. 2.7
- **Would settle it:** repeated hardware runs, and a run on the second backend, with per-pixel spread.
- **Summary:** Shown to serve as feature extractors on one run; robustness is not tested.

## Group D summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06
- Registry changes made in this phase: none
