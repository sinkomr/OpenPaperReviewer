# Group B: PL spectra and extraction of the band gap

### B-01: Blueshift of the PL at higher temperature

**Check.** Fig. 1(b): the normalized peak moves from ≈ 1.273 eV (6 K) to ≈ 1.29 eV (100 K), ≈ 1.30-1.31 eV (200 K) and ≈ 1.32 eV (300 K), read ± 0.005 eV from the 300 dpi crop. The shift of ≈ 45 meV is many times the reading uncertainty and the broadening, and the 300 K peak lies beyond the shift of the fitted Eg (≈ 1.298 eV, Fig. 3), as expected for a thermal-tail model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The PL peak rises by ≈ 45 meV between 6 and 300 K in Fig. 1(b).

### B-02: Small redshift of the PL peak at the lowest temperatures

**Claim (verbatim).** "a small redshift of the PL peak is observed with increasing temperature in the lowest-temperature region" (Sec. III A, p. 3)

**Internal evidence.** Fig. 1(c) shows the 6, 14, 18, 30, 35, 40, 50 and 100 K spectra on a 1.255-1.290 eV axis, with a dashed line at ≈ 1.2735 eV (6 K) and a dash-dotted line at ≈ 1.2722 eV (30-35 K), read ± 0.0005 eV: a shift of ≈ 1.3 meV. The peak is about 15 meV wide, flat-topped and noisy, so the position is found to ≈ 0.5 meV by eye; the 14 and 18 K traces lie between the two lines. No peak position is plotted against temperature and the lines are described as "guides to the eye". A 1.3 meV shift on a line this wide is small but visible in the traces.

**Literature.** None needed.

**Alternatives.** A change in the shape of the unresolved low-energy shoulder, or in the relative weight of two overlapping components, would also move the apparent peak by about 1 meV (see B-04).

**Standard practice.** The peak position (by a fit, with uncertainty) against T would carry the claim (P-3, P-21).

**Strongest reading.** The PL peak of this pellet moves ≈ 1.3 meV to lower energy between 6 K and 30-35 K, resolvable in the traces but not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1(c) shows a ≈ 1.3 meV peak redshift between 6 and 30-35 K, by eye.

### B-03: The convolution model reproduces the PL "over the fitting range"

**Claim (verbatim).** "the measured PL spectra are well reproduced by the convolution model over the fitting range" (Sec. III A, p. 3)

**Internal evidence.** Fig. 2(a) (6 K): the model follows the narrow main peak and its sharp high-energy edge but not the low-energy shoulder, which is ≈ 0.1-0.4 of the peak height at 1.24-1.26 eV and absent from the model. Fig. 2(b) (300 K): the fit lies below the data on the low-energy side (data ≈ 0.3, fit ≈ 0.1 at 1.26 eV, ± 0.05). The text says the fit emphasised the high-energy side and that the low-energy side "may contain additional emission components". The fit range is not stated (P-9, P-22), no residuals or goodness of fit are given, and SM Fig. S3 shows the same pattern at 30-200 K. The Gaussian width and the Boltzmann factor are partly interchangeable at low T, where kBT = 0.52 meV (6 K) is ten times smaller than the ≈ 12-15 meV width, so the edge there reflects b, not T (B-05). The fitted b(T) and a(T) are not reported.

**Literature.** C-001 and C-002: emission from localized or band-tail states has a shape set by the state distribution, not by a thermal distribution at lattice temperature.

**Alternatives.** The unfitted shoulder is a second emission component; whether it changes with T is not shown.

**Standard practice.** Fit range stated, residuals shown, one alternative line shape tried (P-9, P-10, P-11).

**Strongest reading.** In an unstated window on the high-energy side the model follows the data at six temperatures; the low-energy side, a sizeable part of the intensity, is not described.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), (b), p. 3; SM Fig. S3
- **Would settle it:** Fit range and residuals at every T, and a two-component fit that includes the shoulder.
- **Summary:** The model follows the high-energy edge only; the shoulder and the fit window are not described.

### B-04: PL-edge correspondence shows interband emission

**Claim (verbatim).** "the absorption-edge features in the F (R) spectra indicates that the PL emission can be understood in terms of an interband-transition picture" (Sec. III A, p. 3; the sentence begins "The correspondence between the PL-derived band-gap energies and")

**Internal evidence.** F(R) was taken at 6 and 300 K only (Fig. 2, lower panels). At 6 K it is very noisy below 1.28 eV with a small step at ≈ 1.28-1.31 eV; the grey tangent meets the baseline at ≈ 1.272 eV (± 0.005, read). At 300 K the step spreads over ≈ 1.29-1.34 eV and the tangent crosses at ≈ 1.298 eV (± 0.005). Tangents and baselines are drawn by hand (P-9, P-27). The edges agree with the PL-fit Eg (1.272, 1.298 eV) to ≈ 5 meV at both temperatures and show the 26 meV shift, which supports the high-T rise and the placement of the PL at the edge. The edge cannot test a 3-4 meV shift: it is read to ± 5 meV and there is no spectrum between 6 and 300 K. The PBE gap is 0.623 eV against 1.27 eV (E-01); no other gap measurement is compared.

**Literature.** C-001 and C-002: localized or band-tail emission gives a peak that moves red then blue while the absorption edge behaves differently. C-003 and C-004 show that anomalous Eg(T) is real elsewhere.

**Alternatives.** (1) Free-carrier band-to-band emission, as modelled. (2) Free or bound exciton emission, for which Eg in the fit is the exciton energy, below the gap by a binding energy that may itself vary. (3) Localized or band-tail emission (C-001). (4) Defect-related emission. No time-resolved PL, excitation spectrum, width analysis or second sample excludes any; the sharp 6 K line with a low-energy shoulder is also what bound-exciton emission looks like.

**Standard practice.** An emission-derived gap is supported by absorption or excitation spectra at several temperatures with a stated edge rule, plus width, intensity and excitation analysis separating intrinsic from localized emission (P-13, P-24, P-25, P-27).

**Strongest reading.** At 6 and 300 K the PL-fit Eg coincides with the DR edge to ≈ ± 5 meV, as expected for band-edge emission. That the emission is free-carrier interband, and that Eg tracks the gap to the precision of the dip, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, p. 3; C-001
- **Would settle it:** F(R) or PL-excitation spectra at 6, 20, 40, 60, 100 K on one pellet with a stated edge fit, with time-resolved PL and width and intensity against T.
- **Summary:** PL and DR edge agree to ± 5 meV at 6 and 300 K only; this cannot identify the emission or test a 4 meV dip.

### B-05: Non-monotonic Eg(T) with a minimum near 50 K

**Claim (verbatim).** "As the temperature increases, Eg initially decreases, reaches a minimum around 50 K, and then increases at higher temperatures." (Sec. III B, p. 4; Abstract)

**Internal evidence.** Fig. 3 (read ± 0.0005 eV): Eg(6 K) ≈ 1.2722 eV; ≈ 12 points between 6 and 50 K scatter by ≈ 1 meV and lie ≈ 3-4 meV below Eg(6 K) at 30-50 K; 100 K ≈ 1.2726, 150 K 1.2794, 200 K 1.2840, 250 K 1.2910, 300 K 1.2983 eV; no point between 50 and 100 K; no error bar anywhere. The rise of ≈ 26 meV is large, appears in the raw peak (Fig. 1b) and agrees with the DR edge (B-04), so it stands. The fall is a ≈ 4 meV effect; Table I's curve has its minimum at ≈ 41 K, 3.7 meV below Eg(6 K) (recomputed); the lowest plotted point is at 50 K, the last before the gap to 100 K, so the data do not fix where the minimum lies ("around 50 K" is consistent with the points).

How much of the 4 meV is in the spectrum? The raw peak moves ≈ 1.3 meV between 6 and 30-35 K (Fig. 1c). In the model the peak lies above Eg by an offset that grows with kBT: I computed it for Gaussian widths b = 5-9 meV (assumed, to match the ≈ 12-15 meV line width): 0.52 meV at 6 K and 2.0-2.3 meV at 30 K. A 1.3 meV peak redshift then means Eg falls by ≈ 2.8-3.1 meV, consistent with Fig. 3; ≈ 1.5-1.8 meV of it, about half, comes from assuming the carriers sit at the nominal lattice temperature, which is not fitted. A higher carrier temperature or non-thermal emission changes it similarly (P-24, P-26).

One pellet and one run are described (P-6, P-20).

**Literature.** The decrease-then-increase is the first half of the S-shaped shift of localized emission: "an S-shaped (decrease–increase–decrease) temperature dependence of the peak energy… when Ep redshifts, the spectral width is observed to narrow, while when Ep blueshifts, it broadens" (C-001); band-tail emission gives a blue shift (C-002). Intrinsic non-monotonic gaps exist (C-003, C-004).

**Alternatives.** (1) Localization or band-tail redistribution: the width is not shown against T and no high-T redshift appears to 300 K. (2) Laser heating (A-02). (3) Self-absorption in a pressed powder, with the edge near the peak. (4) A change of emitting channel between 6 and 50 K, suggested by the ≈ 2-fold intensity drop by 35 K (Fig. 1c). 
**Standard practice.** A few-meV anomaly in a fitted parameter is shown with uncertainties, on more than one sample, on cooling and warming, with an independent gap measurement at those temperatures, and with dependence on window and model checked (P-3, P-6, P-11, P-20, P-21).

**Strongest reading.** The PL peak moves ≈ 45 meV up and the fitted edge ≈ 26 meV up between 6 and 300 K, agreeing with the DR edge. Below ≈ 40-50 K the peak moves ≈ 1.3 meV down and the fitted Eg 3-4 meV down, about half from the thermal-offset assumption. The 3-4 meV trend over ≈ 12 points is larger than their ≈ 1 meV scatter, but no fit uncertainty is given, and the dip is not shown to be reproducible or to reflect the gap rather than the emission.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c), Fig. 3, p. 2, p. 4; C-001
- **Would settle it:** Eg with fit uncertainties, b(T) and a fitted carrier temperature on a second pellet, on cooling and warming, with PL width, intensity and excitation spectra at 6, 20, 40, 60, 100 K.
- **Summary:** The 26 meV rise is robust; the 4 meV dip is about half model offset, with no error bars or replication.

### B-06: Contrast with conventional semiconductors

**Claim (verbatim).** "This nonmonotonic behavior is in clear contrast to the monotonic decrease typically observed in conventional semiconductors [11]." (Sec. III B, p. 4)

**Internal evidence.** The statement is a general comparison supported by [11] (Cardona and Kremer, a review). The record matches but the review was not opened (C-006, metadata only). A decrease of Eg with T is the usual behaviour (Varshni and Bose-Einstein forms are monotonic for A > 0); "typically" is hedged. The paper's own refs [14] and [30], opened here, document anomalous cases (CuCl: gap increases with temperature; chalcopyrites: non-monotonic), consistent with "typically" and not in conflict with the paper's wording (C-003, C-004).

**Literature.** C-003, C-004.

**Alternatives.** Not applicable to the comparison; the nature of the TiNCl behaviour is covered in B-05.

**Standard practice.** A comparison of this kind is routinely stated with a review citation.

**Strongest reading.** As written, "typically" is accurate; the "clear contrast" applies to the high-temperature rise (robust) more than to the 4 meV dip.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A monotonic decrease is the usual behaviour; anomalous exceptions exist and the wording says "typically".

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05 (D-01, D-02, F-01, F-02)
- Registry changes made in this phase: none
