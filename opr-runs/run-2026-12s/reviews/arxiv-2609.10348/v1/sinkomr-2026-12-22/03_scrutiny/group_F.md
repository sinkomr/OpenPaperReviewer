# Group F: Supplement: temperature dependence and initial response

### F-01: Amplitudes near Tc

**Check.** Fig. S3(a): the 3.40 THz amplitude falls about ninefold by 140 K, but the 3.46 THz amplitude is 3.5 × 10^-5 at 140 K against 6.9 at 4.8 K, about half, and is the largest of the three modes there. The trend stated, a decrease towards Tc, holds for both. "Barely observable at 140 K" holds for the 3.40 THz amplitude, and for the 3.46 THz oscillation as seen in the FFT power (Fig. S2a), because its damping reaches 3.8 ps^-1 (Fig. S3b); it does not hold for its fitted amplitude A (P-6).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Figs. S2(a), S3(a,b)
- **Would settle it:** The fit covariance of amplitude and damping at 140 K.
- **Summary:** Both amplitudes fall, but the 3.46 THz fitted amplitude at 140 K is still half its 4.8 K value.

### F-02: Frequencies against Raman

**Check.** Trends agree: the soft mode falls and the other two move little. Absolute values differ: at low temperature about 3.46 against 3.60 THz (AM), 3.40 against 3.47 (ZFP1), 6.13 against 6.24 (A1g), and the two 3.4 THz modes cross near 50 K here and near 80 K in the plotted Raman data. Ref. 30 itself was not opened [C-014].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S3(c,d)
- **Would settle it:** Uncertainties of the Raman values, or a calibration of the delay axis.
- **Summary:** Trends agree; absolute frequencies differ by 0.07–0.15 THz.

### F-03: XPM explains peak-time differences

**Claim (verbatim).** "the peak-time difference does not indicate a wavelength-dependent difference in the rise time of the carrier response, but instead originates from the XPM contribution superimposed on the carrier response." (SM II, Fig. S4)

**Internal evidence.** Fig. S4(c) at t = 0 changes sign near each pulse centre, as cross-phase modulation would. But the pulse-to-pulse differences at 250 and 500 fs (several 10^-4, comparable to the signal) are far beyond the overlap of 35 fs pulses, and the fits begin at 350 fs.

**Literature.** Kirby et al. [C-009] describe cross-phase modulation as an artefact at temporal overlap, near 0.1 ps.

**Alternatives.** Probe spectral filtering of phonon and carrier signals, pump-photon-energy dependence, or chirp could cause the longer-lived differences.

**Standard practice.** A substrate or above-Tc reference measurement and a chirp characterization would isolate the artefact (P-11).

**Strongest reading.** XPM contributes near time zero and can shift the apparent peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S4(c); C-009
- **Would settle it:** Cross-correlation and XPM reference at each pulse spectrum.
- **Summary:** XPM near time zero is supported; differences lasting to 500 fs are not explained.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
