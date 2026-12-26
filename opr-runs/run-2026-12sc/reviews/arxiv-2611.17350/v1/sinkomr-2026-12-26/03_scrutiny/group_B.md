# Phase 3: Group B

### B-01: Resolution and resolving power

**Claim (verbatim).** "We achieve ∆E of 34 meV - 61 meV, with resolving power (R = E/∆E) of 24 - 43, in a band spanning 1550 nm - 471 nm." (Abstract; Figs. 5, 6)

**Internal evidence.** Fig. 5: 34.0 ± 0.4, 33.8 ± 0.3, 36.1 ± 0.4, 61.2 ± 1.0 meV at 0.80, 1.17, 1.55, 2.63 eV. E/∆E = 23.5, 34.6, 42.9, 43.0, matching R = 24, 34, 43, 43 of Fig. 6. Figs. 4 and 5 agree at 1550 nm within uncertainty (34.3 and 34.0). The quoted errors are fit errors only.

**Literature.** Not needed.

**Alternatives.** Calibration from the photon-number peaks fixes the energy scale, so a gain error cannot change R much. The odd zero-photon widths (C-01) concern the interpretation, not these measured peak widths.

**Standard practice.** P-2, P-4: no run-to-run scatter; calibration function, bias at 471-1064 nm and event selection not stated.

**Strongest reading.** TES MC has the stated FWHM for single photons at the four wavelengths, under optimized bias.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6
- **Summary:** Peak widths and ratios agree across figures and text.

### B-02: Resolution of TES M and S

**Check.** Table I and text give 40 ± 0.7 and 54 ± 0.8 meV. No histograms are shown for either device, and each value is for one device (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** Values reported consistently; underlying histograms not shown.

### B-03: Photon number capacity

**Check.** Fig. 3a shows separated peaks up to five photons (4.0 eV) and Fig. 3b distinct pulse families.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Shown directly in Fig. 3.

### B-04: Miscount fraction

**Claim (verbatim).** "The fraction of pulses at risk of being ‘miscounted’ (i.e. binned into a histogram peak corresponding to the wrong photon number) is less than 1/1000." (Fig. 3 caption)

**Internal evidence.** Peaks are 800 meV apart with FWHM ≤ 56 meV, so Gaussian overlap is negligible. Fig. 3a also shows isolated bins of 2-3 counts between peaks (near 0.13, 0.7, 1.25, 1.5, 2.3, 2.6 eV), of order 30 events in 10,000; single counts are invisible on the log axis. Some lie near a peak and would be binned correctly.

**Literature.** Not needed.

**Alternatives.** Pile-up or delayed events, substrate or lead hits, and non-Gaussian tails would put counts between peaks.

**Standard practice.** P-4: binning thresholds and selection cuts are not stated, and the fraction is not counted.

**Strongest reading.** Gaussian-fit overlap between neighbouring peaks is far below 1/1000.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** A count of events outside each peak window, with the thresholds.
- **Summary:** Gaussian overlap is small; counted outliers are not quantified.

### B-05: Bias-point penalty

**Claim (verbatim).** "The resolution difference between Figs. 3 & 4 demonstrates that if the detector is biased low in the transition to achieve the full dynamic range of the device, we degrade the resolution by ∼ 6 meV" (Sec. III B, p. 4)

**Internal evidence.** 1-photon FWHM is 41.1 meV in Fig. 3 and 34.3 meV in Fig. 4, a difference of 6.8 meV. The bias of Fig. 3 is not stated, and the two runs also differ in photon flux.

**Literature.** Not needed.

**Alternatives.** Pile-up or drift at higher flux, or a different calibration fit over six peaks instead of three.

**Standard practice.** P-4, P-6 depart: the bias variable is not isolated.

**Strongest reading.** The two runs differ by about 7 meV at one photon.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** Both runs at stated bias points with equal flux.
- **Summary:** Difference is measured; its attribution to bias is not isolated.

### B-06: Saturation as cause of broadening

**Claim (verbatim).** "The broader FWHM of the 471 nm peak (and to a lesser extent the 800 nm peak) and apparent R saturation in Fig. 6 is due to the photon energy exceeding the linear regime of the TES." (Sec. III B, p. 4)

**Internal evidence.** E_max = C Tc (1+β)/α: with Table I at 13% Rn it is 1.34 eV; the paper's 1.11 eV is for 26% Rn. 2.63 eV is well above either. Yet 1.55 eV, also above, gives 36 meV against 34 meV at 0.80 eV. The paper's own Eq. 1 has a J E term that grows with photon energy: with an interpolation parameter of 0.88 and a 65 meV² thermal variance it predicts about 33, 37, 41 and 51 meV at 0.8, 1.17, 1.55 and 2.63 eV, so phonon noise would also broaden the 471 nm peak (measured 34, 34, 36, 61).

**Literature.** Not needed.

**Alternatives.** Energy-proportional phonon noise; position dependence; calibration extrapolation. Nonlinearity is plausible but not separated.

**Standard practice.** No pulse-shape or saturation analysis is shown.

**Strongest reading.** Saturation is a likely contributor at 2.63 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B, Eq. 1
- **Would settle it:** Resolution against energy at fixed bias on a device with larger E_max.
- **Summary:** Saturation likely contributes; other energy-dependent terms are not excluded.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
