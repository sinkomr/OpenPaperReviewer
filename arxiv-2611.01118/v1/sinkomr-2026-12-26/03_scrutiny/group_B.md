# Phase 3: Group B, Spectral analysis

### B-01: La edge as isotropic reference

**Claim (verbatim).** "As the La contribution is isotropic (see Suppl. Mat.), it can can be used to normalize the Ni M1 signal from possible intensity variations arising from changes in the scattering volume upon rotation, as well as variations in absorption and incident-beam intensity." (p. 2)

**Internal evidence.** SM 2 argues that for a closed 4d shell each multipole rank reaches only J_f = k, so the sum over M_f is independent of q̂, up to small crystal-field effects. The argument is sound for the energy-integrated edge. The edge is measured on the same pixels as the Ni peak.

**Literature.** Not needed beyond standard angular-momentum algebra.

**Alternatives.** Absorption changes cancel in the ratio because the two edges are about 5 eV apart. An isotropic leakage of La into the Ni window would add the same amount at all angles; the free dxz term (At/Az = −0.03 ± 0.06) and the deep minimum near 45° limit it.

**Standard practice.** Showing the fitted La scale against angle would be a useful extra (P-25), not a requirement.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM 2
- **Summary:** Closed-shell 4d initial state gives a direction-independent integrated intensity.

### B-02: La shape on a Ni-free compound

**Claim (verbatim).** "After the rigid energy shift of 0.06 eV used in the fits, which is within the calibration uncertainty, the rms difference between 97 and 108 eV is 1.3% of the maximum, and the largest deviation is 3% (Fig. S1c, bottom), i.e. 1.2 times the noise." (SM 2, Fig. S1c)

**Internal evidence.** The control is a real strength: a Ni-free La compound measured at the same |q|. In Fig. S1c (bottom), read from a 300 dpi crop, the largest difference is 0.031 ± 0.003 and the grey ±1σ band is ±0.011 ± 0.002, a ratio of about 3, not 1.2 (P-18). The structure near 102 and 106.5 eV is coherent over many points.

**Literature.** None needed.

**Alternatives.** The noise near the La maximum may be larger than the constant band drawn; the text does not say so.

**Standard practice.** State the noise value used (P-3).

**Strongest reading.** The two La edges agree to 1.3% rms and 3% at most, which is small on the scale of the La edge. It is not negligible on the scale of the Ni peak (about 0.09 at its strongest in the same units), but a residual common to all angles is limited by the free dxz term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1c
- **Would settle it:** State the noise used and refit the nickelate with a La shape allowed to vary within the two measurements.
- **Summary:** The figure shows the 3% deviation at about three times the plotted 1σ band.

### B-03: Width fixed by the data, same for all directions

**Claim (verbatim).** "The width is determined by the data, and its statistical uncertainty, ±0.22 eV, changes the ratio by ±0.02 [30]." (p. 3; SM 3, 6)

**Internal evidence.** Width 5.57 ± 0.22 eV and position 110.76 eV are fitted on spectra at nominal −20° to 30° (almost purely dz2) and imposed on all (SM 3). The ratio moves by about −0.11 per eV (Table S2). No variant lets the shape depend on direction. The paper attributes the width sensitivity to the La tail and background (SM 4); that does not test direction dependence.

**Reanalysis (this review; digitised Fig. S2).** A common z-fit shape gives 0.940 ± 0.055. Summed near-z spectra (θ < 30°) prefer FWHM 6.15 eV (the paper's own z fit: 5.57), near-x (θ > 60°) 7.50 eV; difference 1.35 ± 0.40 eV; permutation p ≈ 0.03. Following this with direction-dependent widths lowers the ratio to 0.80–0.85 without an added baseline; with a baseline it is poorly constrained (methods, Topic 2).

**Literature.** Ref. [28] reports for La2NiO4 that the Ni M1 dz2 and dx2−y2 components sit 0.9 eV apart (110.7 and 111.6 eV) [C-002]. A direction-dependent line shape in a nickelate is therefore an ordinary possibility. Here the summed peak positions differ by only 0.1 ± 0.1 eV; the difference seen is in width.

**Alternatives.** Digitisation; the prior fixed-shape subtraction of La and background (the paper notes residual structure from it); chance (p ≈ 0.03). The Gaussian fits the near-z sum poorly, so neither width is precise.

**Standard practice.** Fit energy-integrated intensity, or let width and position vary with direction, or decompose into two components as [28] does (P-24).

**Strongest reading.** The ±0.02 is the effect of the statistical error of a width assumed common to all directions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM 3, Table S2, Fig. S2; C-002
- **Would settle it:** Refit the raw spectra with position and width free for near-x and near-z groups, or integrate the background-subtracted intensity over a fixed window.
- **Summary:** The width was determined from near-z spectra only; near-x spectra prefer a broader peak.

### B-04: Variants stay above 2/3

**Check.** Table S2: non-width variants span 0.932–1.020; widths 4, 5, 6, 7 eV give 1.131, 1.023, 0.909, 0.825. All exceed 2/3. The statement covers only the variants tried, all with one line shape for every direction (see B-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2
- **Summary:** Matches Table S2 row by row.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
