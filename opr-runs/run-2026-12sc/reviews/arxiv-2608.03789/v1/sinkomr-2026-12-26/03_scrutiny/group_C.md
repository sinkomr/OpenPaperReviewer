# Phase 3: group C, Beam characterisation

### C-01: channel selection

**Check.** Selection rules are stated (P-17) and Fig. 9 shows 71-77 separable points from 198 to 296 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Criteria and counts are stated and Fig. 9 shows the channels.

### C-02: beam size

**Check.** From the embedded image: 4.4-9.8 arcsec. The text says 10 observations, the caption "a dozen"; error bars are undefined; the four maps shown (220.9-280.4 GHz) print widths of 9.0-10.65 arcsec, above the values plotted at those frequencies (major about 8-9, minor about 6-7), and are stated to be smoothed with a 1.88 arcsec Gaussian.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fitted widths in Fig. 9 lie between about 4.4 and 9.8 arcsec.

### C-03: beam follows λ/D

**Claim (verbatim).** "The beams follow the λ/D trend." (Fig. 9 caption, p.11; Sec. 4.1)

**Internal evidence.** Points extracted from the embedded Fig. 9 image (colour segmentation, about ±0.1 arcsec): weighted-equally power-law fits give ν^(-0.34±0.07) for the major and ν^(-0.32±0.10) for the minor axis (fit errors only). From 198 to 296 GHz λ/D falls by a factor 0.67; the fitted widths fall by 0.87-0.88. The paper also says "the beam width follows the λ/D relationship" for the maps.

**Literature.** Diffraction scaling is textbook optics.

**Alternatives.** A frequency-independent blur (pointing jitter between coadded observations, the 1.88 arcsec smoothing if applied before fitting, pixel size, surface error or defocus) added in quadrature would flatten the trend; frequency-dependent illumination of the dish would too. The paper tests none.

**Standard practice.** Fit a diffraction term plus a constant blur, unsmoothed (P-25). (P-11, P-14, P-25)

**Strongest reading.** The beam narrows with increasing frequency, more weakly than λ/D.

**Phase 7.** Severity lowered from Major. The widths themselves are plotted (Fig. 9) and summarised (Sec. 4.1, p.10: 5–10″), the Fig. 9 caption states broadening beyond the diffraction limit, and the abstract and Sec. 5 draw nothing from the λ/D scaling. Correcting the sentence leaves every conclusion standing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Would settle it:** Widths from unsmoothed single-observation fits against frequency, with a fitted exponent.
- **Summary:** Width falls with frequency, but as about ν^-0.33, not ν^-1.

### C-04: diffraction limit and coupling

**Claim (verbatim).** "our measurements are close to this value, suggesting reasonably good optical coupling." (Sec. 4.1, p.10)

**Internal evidence.** The dashed line is labelled 1.22 λ/D. For a uniform circular aperture (2J1(x)/x)² = 0.5 at x = 1.616, so FWHM = 1.029 λ/D. At 230 GHz, λ/D = 5.38 arcsec: FWHM limit 5.5 arcsec, line 6.6 arcsec. Measured about 6.6 (minor) and 8.6 (major) median, so 1.2 and 1.55 times the limit, and about 1.8 times in beam area.

**Literature.** Derivation; no source needed.

**Alternatives.** A wide beam can come from under-illumination, surface errors, defocus or blur; width alone does not measure coupling efficiency. Section 5 of the paper itself lists suboptimal coupling.

**Standard practice.** An aperture efficiency from a planet measurement would be the coupling test. (P-11, P-25)

**Strongest reading.** The beam is wider than diffraction by about 20-55%.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.1, p.10
- **Would settle it:** Aperture efficiency from Neptune or Uranus.
- **Summary:** 1.22 λ/D is the first-null radius, not a FWHM; measured widths are about 1.2 and 1.55 times the uniform-aperture FWHM.

### C-05: sidelobes

**Check.** Fig. 9 left shows weak features at about the 0.1 colour level below the main lobe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Faint features of about 0.1 appear below the main beam in the four maps.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
