# Group C: Energy resolution

### C-01: Resolution 2.1 to 2.5 eV in Fig. 5

**Claim (verbatim).** "with a fitted energy resolution of approximately 2.1 to 2.5 eV FWHM for the datasets in Figure 5" (p. 8)

**Internal evidence.** The six labels are 2.14, 2.56, 2.29, 2.35, 2.54 and 2.44 eV. Two exceed 2.5 eV.

**Literature.** Not applicable.

**Alternatives.** Rounding.

**Standard practice.** Quote the range shown.

**Strongest reading.** As written: the range is given as "approximately", and the two labels above 2.5 eV exceed it by 0.04 and 0.06 eV. The exact span is 2.14 to 2.56 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Panel labels run from 2.14 to 2.56 eV, within the stated approximate range to rounding.

### C-02: χ² confirms the fit model

**Claim (verbatim).** "χ2ν ranges from 0.74 to 1.69, confirming that the common-width, equally-spaced multi-Gaussian description accurately reproduces the data within the adopted Poisson counting uncertainties." (p. 8)

**Internal evidence.** Degrees of freedom are not given. The µ = 1.06 panel has of order 80 bins. For χ²/ν = 1.69, the upper-tail probability is about 4 × 10⁻³ at ν = 40 and about 10⁻⁴ at ν = 80 (Wilson-Hilferty approximation). The other panels are nearer 1.

**Literature.** Not applicable.

**Alternatives.** A tail or unequal widths at low photon number; an underestimated count error.

**Standard practice.** Give ν and residuals of the spectral fit (P-14).

**Strongest reading.** The model describes the spectra closely; for at least one dataset the departures exceed Poisson counting noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, p. 7
- **Would settle it:** ν and binned residuals per fit.
- **Summary:** χ²/ν of 1.69 is not consistent with counting noise alone for plausible ν.

### C-03: Degradation visible from the panel values

**Claim (verbatim).** "The degradation in energy resolution at higher photon numbers is visible from the ΔEFWHM values reported in the panel labels" (p. 8)

**Internal evidence.** In order of µ: 2.14 (1.06), 2.56 (4.91), 2.29 (11.55), 2.35 (40.11), 2.54 (96.21), 2.44 (101.80). The sequence is not monotonic; µ = 4.91 is the worst. The quoted uncertainties (0.01 to 0.04 eV) are much smaller than the 0.1 to 0.4 eV jumps, so something other than µ varies between acquisitions.

**Literature.** Jaeckel et al. report 1.8 eV baseline degrading to about 2.6 eV at 400 eV on another detector [C-001], so degradation itself is plausible.

**Alternatives.** Acquisition-to-acquisition changes of bias, noise or drift; differences between the AOM and direct-modulation paths.

**Standard practice.** Fit width against photon number within and across datasets (P-14).

**Strongest reading.** The lowest-µ dataset has the best resolution; no trend with µ is established by these six values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, p. 7
- **Would settle it:** Peak width against photon number, with repeated acquisitions.
- **Summary:** The six resolutions do not increase monotonically with photon number.

### C-04: Extra noise from stray laser light

**Claim (verbatim).** "possibly caused by extra noise from laser light incident on parts of the chip near the aligned pixel." (p. 8)

**Internal evidence.** Fig. 8a shows light on two neighbouring pixels, so light does land nearby; no measurement links it to noise.

**Literature.** Jaeckel et al. propose gain variations or extra noise from laser power on the whole chip [C-001], also without settling it. [23] was not opened.

**Alternatives.** Gain drift, template mismatch, photon-energy spread from fiber luminescence [C-002], absorption losses.

**Standard practice.** Width against delivered power at fixed absorbed number.

**Strongest reading.** A candidate mechanism, stated as such.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3, p. 8
- **Would settle it:** Baseline noise recorded with light on neighbours but not on the pixel.
- **Summary:** A hedged mechanism with no test in the paper.

### C-05: In line with expected resolution

**Claim (verbatim).** "which is in line with the expected energy resolution of the TES array." (p. 8)

**Internal evidence.** The expectation is 1.6 to 2.1 eV at 6 keV (p. 3, no citation). The measured 2.14 to 2.56 eV at or below 400 eV lies above that range, although a calorimeter's low-energy resolution is normally no worse than its keV resolution. The zero-photon width, the direct baseline measure, is excluded and not reported.

**Literature.** D'Andrea et al. report 2.53 eV at 5.9 keV on a related 32×32 array [C-005].

**Alternatives.** Stray light or setup noise (C-04).

**Standard practice.** Quote the baseline resolution with and without the light source.

**Strongest reading.** Resolution is comparable to, and somewhat worse than, the stated expectation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 5
- **Would settle it:** The zero-photon peak width and a dark baseline resolution.
- **Summary:** All six values exceed the top of the stated expected range.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
