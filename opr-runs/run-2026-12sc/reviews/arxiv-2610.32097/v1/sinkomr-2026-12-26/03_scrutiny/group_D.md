# Group D: STM gap inhomogeneity

### D-01: central new result

**Claim (verbatim).** "A combination of thermodynamic, electrical transport and scanning tunneling microscopy experiments reveals a heterogeneous superconducting state beyond xc" (Abstract, sentence 5)

**Internal evidence.** "Beyond xc" read alone could mean every x above 0.07, where x = 0.12 and 0.30 behave ordinarily (Figs. 1m-o, S3f-h, S14). The paper bounds it: the state emerges "uniquely from the (short-range) single-Q CDW phase" (Introduction, p. 2) and develops "peculiarly in the charge-stripe phase regime (II)" (Discussion, p. 7). Within that window, transport, magnetization and heat capacity show it at x = 0.07 and 0.09, and STM at x = 0.09; x = 0.07 has no gap maps.

**Literature.** None needed.

**Alternatives.** See B-05 and D-07.

**Standard practice.** Gap maps at x = 0.07.

**Strongest reading.** A heterogeneous superconducting state exists in the window x = 0.07-0.09: macroscopically at both, microscopically shown at 0.09. This is what the paper claims.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 3, S14; Table S2
- **Summary:** Shown by STM at x = 0.09 and by macroscopic probes at x = 0.07 and 0.09, the window to which the paper confines it; gap maps at x = 0.07 are lacking.

### D-02: microscopic evidence

**Claim (verbatim).** "pronounced real-space variations (Fig. 3e and f). The gradual variation observed for both ∆(r) and H(r) marks a clear departure from the homogenous spatial distributions of Sn atoms and the normal state DOS" (Results, p. 5)

**Internal evidence.** The variation appears in 70 x 10, 40 x 40, 20 x 20 and 60 x 60 nm maps and a 500 nm map, with sigma about 16 ueV. In each of the small maps the gap changes monotonically across the frame; acquisition order and duration are not given, so slow drift is not formally excluded there. The 500 nm map shows patches, which drift along a scan direction would not give.

**Literature.** None needed.

**Alternatives.** Tip or junction drift; set-point effects.

**Standard practice.** Repeat of one area with rotated scan direction.

**Strongest reading.** The measured gap varies smoothly by about +/- 10 % with no matching variation in dopants or normal-state DOS.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c-g, S8, S11
- **Summary:** Gap maps in several fields of view vary smoothly while dopant and normal-state maps do not; the spread is about 5 %.

### D-03: descriptive statistic

**Check.** 16.6/323 = 0.0514 and 16.4/303 = 0.054, as quoted. Measurement noise in Delta is not separated from the spread.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3g, S8e
- **Summary:** The values agree with the histogram and a second field of view gives a similar relative spread (303, 16.4 ueV).

### D-04: comparison with literature

**Check.** Table I of Sacepe et al. [C-010] gives sigma/Delta = 0.04 and 0.06. Ref. [53] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-010
- **Summary:** Sacepe et al. report relative gap spreads of 0.04 and 0.06 in TiN films.

### D-05: routine correlation

**Check.** Fig. 3h blue curve is about 0.1 or less, Fig. S8k green about 0. Point positions were not coarse-grained; a correlation with local density on the gap length scale is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3h, S8k
- **Summary:** Both fields of view show correlation near zero between gap and dopant positions.

### D-06: key control comparison

**Claim (verbatim).** "remains small for x = 0.06, 0.12 and 0.30 with values of 0.012, 0.010 and 0.020, respectively, whereas it reaches 0.051" (Results, p. 6, Table S2)

**Internal evidence.** 5/425 = 0.012, 4/390 = 0.010, 13.7/670 = 0.020. The x = 0.30 map was taken over 50 nm; resolution and noise may differ between compositions and are not quoted.

**Literature.** None needed.

**Alternatives.** Different noise or set point between runs.

**Standard practice.** Matched conditions and more than one area per control.

**Strongest reading.** The control compositions have visibly narrower gap distributions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S2; Figs. S13, S14
- **Summary:** Table S2 and the histograms agree; one crystal and field of view per control composition.

### D-07: argues the variation is intrinsic

**Claim (verbatim).** "an autocorrelation analysis of the gap map over this larger range yields a decay length L∆ ≈ 58 nm (Supplementary Fig. 7), which is consistent with the expectation for the spatial variation of superconducting order parameter" (Results, p. 5)

**Internal evidence.** Fig. S7b is 500 x 500 nm; "this larger range" follows a sentence about 40 x 40 nm. The autocorrelation is about 0.42 at the first point, so more than half the pixel variance is uncorrelated on that scale. xi_ab is given as 22.5-33 nm (Hc2), 41 nm (vortex), and quoted as 28-41, 30-40 and 20-40 nm in different places.

**Literature.** None needed.

**Alternatives.** Any long-wavelength variation, including composition, of similar scale.

**Standard practice.** One xi value with uncertainty.

**Strongest reading.** The gap has correlations on a tens-of-nanometre scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7; Note 3
- **Would settle it:** Wording fix and a map size statement.
- **Summary:** The 58 nm comes from a 500 nm map, not the 40 nm one the sentence follows, and consistency with a coherence length of 22 to 41 nm is only an order-of-magnitude agreement.

### D-08: spectral correlation

**Check.** Figs. 3j, l and S8g show the correlation (coefficient about 0.8). Constant-current set point at -1 mV, near the gap, may contribute part of it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3j, l, S8g
- **Summary:** Seen in the linecut, the averaged spectra and two fields of view.

### D-09: support for inhomogeneous pair breaking

**Claim (verbatim).** "local spectral fitting using the Dynes formula" (Results, p. 5, Fig. S8h-k)

**Internal evidence.** The Dynes fit uses Delta0 + Delta6 cos 6theta; one representative fit is shown. Zero-bias Dynes density Gamma/sqrt(Gamma^2 + Delta^2) with Gamma = 0.1 and Delta = 0.3 meV is 0.32, consistent with the data.

**Literature.** Dynes form, ref. [54], not opened.

**Alternatives.** Spatial variation in thermal or instrumental broadening, or parameter covariance.

**Standard practice.** Fit covariance and a fit with fixed Gamma for comparison.

**Strongest reading.** Smaller gaps go with more filled-in spectra.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8h-k
- **Would settle it:** Covariance analysis of the pixel fits.
- **Summary:** Fitted Gamma anticorrelates with Delta, but Gamma, gap anisotropy and set point are correlated in such fits and no fit uncertainty is given.

### D-10: literature value used as the zero-doping control

**Claim (verbatim).** "for pristine CsV3Sb5" (Results, p. 6)

**Internal evidence.** Stated without derivation.

**Literature.** The preprint of Chen et al. [C-011] reports a gap of 0.52 +/- 0.1 meV over nearly fifty regions and a gap modulation of about 7 %; 0.018 does not appear in it.

**Alternatives.** The value may be in the published version or derived from its data.

**Standard practice.** State how the number was obtained.

**Strongest reading.** Pristine CsV3Sb5 has a modest gap spread.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011
- **Would settle it:** The published figure or calculation behind 0.018.
- **Summary:** The value 0.018 was not found in the preprint of the cited work, and the published version was not opened.

## Group D summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
