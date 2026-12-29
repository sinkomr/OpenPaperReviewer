# Group A: Instrument and data processing

### A-01: three orders of magnitude faster

**Claim (verbatim).** "Compared with a conventional Globar source, synchrotron radiation reduces the far-infrared measurement time by three orders of magnitude." (Abstract)

**Internal evidence.** Two noise comparisons on one setup: ~35× lower noise in Fig. 1b (BLG, 5–10 meV, ~2 min) and ~40× in ED Fig. 1 (Device 2, 30–40 meV, 100% lines). The time factor is not measured; it follows from SNR ∝ √t: 35² ≈ 1.2×10³, 40² = 1.6×10³. The arithmetic is right. ED Fig. 1b shows Globar excursions of ±0.2 or more against about ±0.01 for the synchrotron.

**Literature.** √t averaging of uncorrelated noise is standard.

**Alternatives.** A Globar path that is not optimized (1 mm spot against ~100 µm, Methods) would make the ratio specific to this setup. The claim is about this comparison, and the paper's geometric estimate (area ratio ~100) is consistent in order of magnitude.

**Standard practice.** A direct equal-SNR timing comparison, or a noise-versus-time curve, would test the √t step (P-16). Optional: the factor of 10³ leaves margin.

**Strongest reading.** At equal time on this setup the synchrotron gives 35–40× lower noise, which for averaging-limited noise implies ~10³ less time. That is the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two measured noise ratios of 35–40 and √t scaling give the stated factor on this setup.

### A-02: 35-fold SNR and 8 meV range

**Check.** Fig. 1b and ED Fig. 1 show the noise reduction, and Fig. 2e–g plot data down to 8 meV, although several Fig. 3 spectra are noisy below about 15 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The noise comparison and the plotted range show what is stated.

### A-03: diffraction-limited spot

**Claim (verbatim).** "we obtain a more tightly focused beam-spot that is determined by the diffraction limit of the synchrotron beam." (p.4)

**Internal evidence.** No spot measurement (knife edge or photocurrent map) is shown. Methods give a calculated Airy diameter (~100 µm at 30 meV, NA 0.5) and say imperfect alignment and pupil filling "can reduce" the enhancement.

**Alternatives.** The SNR gain could come with a spot well above the diffraction limit.

**Standard practice.** A measured spot profile.

**Strongest reading.** The synchrotron spot is expected to be much smaller than the 1 mm Globar spot.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4; Methods p.16
- **Would settle it:** a photocurrent map of the beam across the device.
- **Summary:** The diffraction-limited spot is calculated, not measured.

### A-04: splitting survives the choice of reference

**Check.** ED Fig. 5 shows the CI spectra divided by references at 0.242, 0.253 and 0.094 V/nm; the low edge moving down and the step near 25 meV appear in all three, with the stated partial cancellation at 0.077 V/nm in panel c. ED Fig. 4a shows the 21 meV feature in the raw spectrum (P-14, P-23).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Three references and raw data show the features are not made by the normalization.

### A-05: second derivative agrees with peak maxima within 1 meV

**Claim (verbatim).** "In the band-insulator regime, these minima agree with the peak maxima to within 1 meV" (Methods)

**Internal evidence.** ED Fig. 7 shows three BI spectra (0.345, 0.367, 0.402 V/nm) where they agree. The statement for the whole BI set rests on Supplementary Table 1, which is not available.

**Strongest reading.** Agreement holds for the three spectra shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p.17; ED Fig. 7
- **Would settle it:** Supplementary Table 1.
- **Summary:** The table that covers all BI spectra was not supplied.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
