# Group A: Instrument, data and detector selection

### A-01: Instrument description

**Check.** The counts (138 + 23 = 161; six arrays of 23 at 145 GHz) are self-consistent and match the commissioning proceedings [C-006] and the sensitivity forecast [C-007], both opened as arXiv copies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006; C-007
- **Summary:** Detector counts agree with the cited commissioning and forecast papers.

### A-02: Sky coverage

**Claim (verbatim).** "daily coverage of approximately 40% of the Northern Hemisphere sky." (Abstract; Sect. 2)

**Internal evidence.** Geometry from the paper: latitude 28.3 deg, elevation 70 deg, full azimuth rotation. Beam centres sweep declinations 8.3–48.3 deg, a fraction (sin 48.3 − sin 8.3)/2 = 0.30 of the full sphere; a focal-plane half-width of order 10 deg raises it to about 0.44 of the full sphere. That is 0.6–0.9 of the Northern Hemisphere.

**Literature.** The commissioning paper states "a wide sky area in the Northern Hemisphere (∼ 40% of the full sky)" [C-006].

**Alternatives.** A different accounting (for example only the Northern-Hemisphere part of a full-sky 40%) would not give 40% of the hemisphere from this geometry either. No declination cut or mask is described.

**Standard practice.** Coverage is normally quoted as a sky fraction f_sky of the full sphere.

**Strongest reading.** Daily coverage is about 40% of the full sky, in the Northern-Hemisphere-visible band.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sect. 1-2 (site latitude, 70 deg elevation); C-006
- **Would settle it:** Replace with the full-sky fraction, or give the mask that yields 40% of the hemisphere.
- **Summary:** The cited commissioning paper and the scan geometry give about 40% of the full sky, not of the Northern Hemisphere.

### A-03: Intrinsic KID linearity

**Check.** Ref. 10 (read as arXiv:1310.1230v2) shows laboratory linearity of resonance frequency shift against optical background temperature [C-005]. The paper correctly separates this from the phase readout.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** The cited NIKA paper shows frequency shift linear in background temperature.

### A-04: Fixed-tone readout needs on-sky calibration

**Check.** Ref. 14 states that for bright signals and large background variations the fixed-tone phase is not linear in frequency shift [C-004]. An operating-point-dependent calibration follows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** Fixed-tone phase is nonlinear in resonance shift for large loading changes, as the cited work describes.

### A-05: Jupiter as point-like reference

**Check.** Disk/beam ratio is about 0.02, so finite-size corrections are of order 10^-4. The predicted antenna temperature, 170.7 K × ln2 × (39"/1806")^2 ≈ 55 mK before the atmosphere, agrees with the quoted 50 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sect. 3
- **Summary:** A ~40 arcsec disk in a 30 arcmin beam is point-like; dilution is computed per epoch.

### A-06: Most stable KIDs

**Claim (verbatim).** "using the most stable subset of twelve KIDs from GroundBIRD array 6 (GB06)." (Abstract)

**Internal evidence.** Sect. 3.1 selects KIDs with a clearly identifiable Jupiter signal in at least three scans; Sect. 5 says "consistently repeatable detections". No stability ranking or threshold is described. GB06 itself is chosen for clean resonance sweeps, asserted without a figure.

**Literature.** None needed.

**Alternatives.** "Most stable" may be meant loosely as "reliably detected"; the text does not say a stability metric was applied.

**Standard practice.** Selection rules should be stated as applied, because a stability cut would make the later stability figure circular (P-9).

**Strongest reading.** Twelve KIDs of GB06 with repeated Jupiter detections were used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sect. 3.1; Sect. 5
- **Would settle it:** State the selection rule and how many of the 23 KIDs fail each criterion.
- **Summary:** The stated selection is by repeated detection, not by stability.

### A-07: Map signal-to-noise

**Check.** The SNR definition is given and Fig. 1 (SNR 17.8, residuals without visible structure) is consistent with the mean and spread. The values for individual maps are not tabulated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sect. 3.1, Fig. 1
- **Summary:** Method is described and the example map is consistent with it.

### A-08: Jupiter brightness temperature

**Check.** Planck LII Table 4 gives 173.6 ± 0.2 ± 0.9 K (thermodynamic) for Jupiter at 143 GHz [C-003]. The Rayleigh-Jeans equivalent at 145 GHz is 170.1 K, 0.4% below 170.7 K. The paper should say which convention and interpolation it used; the effect on R is negligible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** Within 0.4% of the Rayleigh-Jeans equivalent of the Planck 143 GHz value; the conversion is not stated.

### A-09: Spread of relative responses

**Claim (verbatim).** "The residual scatter among detectors (±0.29) reflects intrinsic KID-to-KID variations in gain and optical coupling." (Sect. 3.2; Fig. 2 caption)

**Internal evidence.** From Table 1: median F_k = 1.005, standard deviation 0.289, median absolute deviation 0.185 (0.27 after the 1.4826 scaling). The dashed lines of Fig. 2 sit at 1 ± 0.29.

**Literature.** None needed.

**Alternatives.** A different MAD scale factor would not give exactly 0.29.

**Standard practice.** Name the statistic used.

**Strongest reading.** The twelve relative responses spread by about 0.29 (standard deviation).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 2
- **Would settle it:** Correct the caption or the number.
- **Summary:** The 0.29 is the sample standard deviation; the caption calls it the median absolute deviation.

### A-10: Relative stability over one month

**Claim (verbatim).** "exhibits a relative stability better than 20% over a one-month timescale." (Abstract)

**Internal evidence.** Table 1 ratios of scatter to F_k range from 2.7% to 16.7% (KID 16, 0.07/0.42), median 9.3%, matching Appendix A. Eight epochs over 1–27 February 2024.

**Literature.** None needed.

**Alternatives.** F_k is a ratio to the array median at the same epoch, so any drift common to the array cancels. "Relative" must be read that way; it does not describe absolute stability (A-11).

**Standard practice.** The scatter is a scaled MAD of at most eight values per KID, itself uncertain by tens of percent; acceptable for a bound of 20%.

**Strongest reading.** The relative (flat-field) responses of the 12 selected KIDs are stable to better than 20% over February 2024.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Table 1 gives at most 17% temporal scatter in the relative response F_k.

### A-11: Per-KID responsivity stability

**Claim (verbatim).** "Each selected KID exhibits month-scale responsivity stability better than 20%." (Sect. 3.2)

**Internal evidence.** Table 1 temporal dispersion of ⟨R_k⟩: 22% (KID 16, 2.9/13.2), 21% (KIDs 15 and 5), 20% (KID 9). The statement holds for F_k (A-10) but not for responsivity.

**Literature.** None needed.

**Alternatives.** The sentence may intend "relative responsivity"; the following text on F_k suggests so.

**Standard practice.** Say which quantity is meant.

**Strongest reading.** Each KID’s relative response is stable to better than 20%; absolute responsivity scatters by up to about 22%, as expected while PWV varies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Write "relative response".
- **Summary:** Holds for relative response only; absolute responsivities scatter by up to 22%.

### A-12: Beam stability

**Check.** Eight dates scatter by 1.7%, which changes the diluted Jupiter temperature by about 3%, against a 28% responsivity change. This rules out beam width as the cause of the trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 shows 30.1 ± 0.5 arcmin with no trend; too small to produce a ~30% responsivity change.

## Group A summary

- Verdicts: 8 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-12
- Registry changes made in this phase: none
