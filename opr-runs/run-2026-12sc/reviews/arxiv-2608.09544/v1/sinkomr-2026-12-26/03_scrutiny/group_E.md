# Phase 3: Group E, Spectra and resolution

### E-01: Which lines are resolved

**Claim (verbatim).** "For the detectors with Au and Cu phonon collectors, the Kα and Kβ (6.49 keV) lines are not resolved, whereas the detector with the Al/Au phonon collector clearly resolves both lines." (§4.2, p. 9)

**Internal evidence.** Fig. 6 right: main peak near 5.9 keV (about 117 counts), a low-side structure near 5.4 keV (about 48), a narrow spike near 6.25 keV (about 35) and about 19 counts near 6.5 keV. No fit is drawn.

**Literature.** None.

**Alternatives.** The 6.5 keV structure could be a fluctuation on the tail.

**Standard practice.** Overlay the fit (P-9).

**Strongest reading.** Al/Au spectrum is much narrower, with a feature at the Kβ position.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** The fitted model drawn over the Al/Au spectrum with finer axis range.
- **Summary:** Au and Cu are unresolved; in Al/Au a Kβ feature is only a weak, irregular shoulder on the plotted spectrum.

### E-02: Au and Al/Au line widths

**Claim (verbatim).** "the Au and Cu configurations yield FWHM values of (1370.7 ± 37.1) eV and … while the Al/Au configuration has a narrower value of (109.0 ± 27.0) eV." (§4.2, p. 9)

**Internal evidence.** Measured from a 600 dpi render by pixel columns at half the tallest bin (±0.07 keV): Au 1.94 keV (from about 5.0 to 6.9 keV), Al/Au main peak 0.33 keV (5.71 to 6.02 keV). The same procedure gives 1.31 keV for Cu against the quoted 1.28 keV (E-03), so the method is not the source of the difference. A Kα+Kβ blend cannot widen a 1.37 keV Gaussian to 1.9 keV, since Kβ is about 0.6 keV higher with roughly an eighth of the intensity. The fit model and range are not given.

**Literature.** None.

**Authors' reply considered.** The widths may belong to one component of a multi-peak fit. For Au the half-maximum point on the low side, where Kβ hardly contributes, is 0.8 keV below the peak (5.80 to 4.99 keV), which already implies about 1.6 keV for a symmetric line. The conclusions (§5) rest on the baseline resolutions of Table 1, not on these widths, so they stand once the widths are corrected or explained.

**Alternatives.** A narrow component fitted on top of a broad one could give a small Al/Au width; a restricted fit range could give a small Au width. Neither is described. Fig. 6 might also come from a different data set than the fits.

**Standard practice.** Show fit, model and χ² (P-9).

**Strongest reading.** Al/Au has a much narrower Kα peak than Au and Cu; the two quoted values do not describe the plotted histograms.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, p. 9
- **Would settle it:** Show the fits over Fig. 6 and state model, range and binning.
- **Summary:** The plotted widths are about 1.9 keV (Au) and 0.33 keV (Al/Au), far from the quoted 1.37 and 0.109 keV.

### E-03: Cu line width

**Check.** Pixel measurement of Fig. 6 gives 1.31 ± 0.07 keV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted Cu peak is about 1.3 keV wide.

### E-04: Low-energy shoulder

**Claim (verbatim).** "A shoulder on the low-energy side of the Kα peak is observed in the Al/Au configuration, which may be attributed to a contribution from the Au pad of the Al/Au phonon collector" (§4.2, p. 9)

**Internal evidence.** The shoulder near 5.4 keV is visible. The paper states the hypothesis is under investigation.

**Literature.** None.

**Alternatives.** Position-dependent collection across two Al pads, hits near the pads, direct substrate or chip hits, gain drift during the run.

**Standard practice.** Collimated source on the Au pad (P-7).

**Strongest reading.** A second event population near 5.4 keV exists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, p. 9
- **Would settle it:** Collimated 55Fe on the Au pad, or pulse-shape separation of the shoulder events.
- **Summary:** The shoulder is visible; its origin is untested, as the paper says.

### E-05: 21.5 eV with Al/Au

**Claim (verbatim).** "we achieved a baseline resolution of (21.5±0.3) eV using the Al/Au phonon collector." (Abstract, p. 2; Table 1)

**Internal evidence.** The procedure of [9] superimposes the template on empty baselines and takes the Gaussian σ of the reconstructed amplitudes (C-001), so 21.5 eV is read as σ (FWHM about 51 eV); this paper does not say σ. No baseline histogram or number of baselines is given. The ±0.3 eV (1.4 %) matches what about 2600 baselines would give statistically and omits calibration (single Kα line, linearity to low energy not discussed). The spectra of Fig. 6 use optimal filtering; [9] chose a truncated fit because its noise changed with time. The Fig. 5 templates and noise spectra do not reproduce the ratios between the three resolutions (see Topic 1 of the methods file), and the quoted Al/Au Kα width does not match Fig. 6 (E-02).

**Literature.** C-001.

**Alternatives.** A calibration-scale error from a poorly fitted Kα peak would rescale the value; the peak position in Fig. 6 is near 5.9 keV, so a large rescaling is not indicated.

**Standard practice.** Show the baseline amplitude distribution and state the systematic terms (P-8, P-20).

**Strongest reading.** One Al/Au detector reached a baseline σ of about 22 eV by the cited procedure.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-001
- **Summary:** A standard procedure is cited; the ±0.3 eV is statistical only and the baseline data are not shown.

### E-06: Au and Cu resolutions

**Check.** Consistent between text, table and conclusion. The same caveats as E-05 apply. The Au value is three times the 88-89 eV reached earlier with Au collectors (C-01, C-001), which the paper does not discuss; it matters for F-03. If the Fig. 5 spectra are in eV²/Hz as captioned, they do not reproduce the Au/Cu ratio of these values (methods Topic 1); with the axis unit V²/Hz this cannot be tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reported values from the cited procedure, with statistical uncertainties.

### E-07: Al/Au best of three

**Check.** The statement compares the three assemblies as measured and attributes nothing to material; the differences far exceed the quoted uncertainties. Attribution is judged in F-03 to F-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ordering of the reported values is as stated.

### E-08: Not previously demonstrated

**Claim (verbatim).** "the baseline resolution of ∼22 eV achieved with the Al/Au phonon collector has not been previously demonstrated with any remoTES detector." (§4.2, p. 9-10)

**Internal evidence.** Consistent with the paper's cited earlier best of 89 eV.

**Literature.** [9] 87.8 eV (C-001); [13] 441 eV on NaI (C-006); [14] discusses remoTES without a lower value in the passages searched (C-007). Theses [31], [32], [38] not reached.

**Alternatives.** Unpublished or thesis results.

**Standard practice.** Priority claims rest on the literature search.

**Strongest reading.** No better published remoTES resolution was found.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-001; C-006; C-007
- **Summary:** No lower remoTES value was found in the sources opened or one web search; the theses were not reached.

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06, E-07
- Registry changes made in this phase: none
