# Phase 3: Group C, spin-wave and resonance measurements

### C-01: Magnon modes observed

**Check.** Fig. 6 shows two field-dependent branches for all three films, which supports DE and first PSSW. In Fig. 4 the signal-to-noise is low, the applied field is not stated, and the PSSW2 labels sit at the noise level (P-13). Popadiuk et al. [C-001] report DE and PSSW modes in Co2FeGe/MgO.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 6; C-001
- **Would settle it:** Longer-averaged spectra with fitted peaks and stated field.
- **Summary:** DE and first PSSW are seen; a second PSSW in Fig. 4 is not distinguishable from noise.

### C-02: Field-dependence spectra (Fig. 5)

**Claim (verbatim).** "Magnetic-field dependence of the BLS magnon spectra for S1 measured at wavevector q≈0." (Fig. 5)

**Internal evidence.** Fig. 5 labels S1 spectra 890, 1260, 1666 and 2024 Oe; peak pairs read (±0.2 GHz) at (6.5, 11.6), (8.8, 13.2), (10.8, 15.0), (12.2, 16.4) GHz. Fig. 6a, also S1, has (6.6, 11.7) at ≈520 Oe, (8.9, 13.3) at ≈870, (10.8, 14.9) at ≈1265 and (12.5, 16.4) at ≈1625 Oe. Each Fig. 5 pair matches the Fig. 6a pair one field step lower. At the labelled field the two figures differ by about 2 GHz, far above the stated 0.07 GHz.

**Literature.** Eq. (1) with Table 2 (Meff 840, γ/2π 2.86 MHz/Oe) gives 9.1 GHz at 890 Oe, agreeing with Fig. 6a and VNA-FMR, not with the 6.5 GHz peak under that label.

**Alternatives.** A second dataset at different conditions would not be expected to reproduce four Fig. 6a pairs at shifted fields. Nothing in the paper explains the offset.

**Standard practice.** Spectra and fitted-frequency plots of one sample should give the same frequency at the same field (P-11, P-13).

**Strongest reading.** The spectra show two field-dependent magnetic branches in S1; their field labels and Fig. 6a cannot both be right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; Fig. 6a
- **Would settle it:** Restate the fields of each Fig. 5 spectrum and confirm the Fig. 6a abscissa from the logs.
- **Summary:** Fig. 5 peak frequencies match Fig. 6a at fields about 370-400 Oe lower than the Fig. 5 labels.

### C-03: DE/PSSW field fits

**Check.** Fig. 6 shows both branches fitted. For q≈0 the DE mode reduces to the uniform Kittel mode, so Eq. (1) is appropriate. Recomputing Eq. (1) with Table 2 reproduces the plotted DE points. The abscissa conflicts with Fig. 5 labels (C-02), and the fit values agree independently with VNA-FMR.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Table 2
- **Summary:** Standard fit that reproduces the plotted points.

### C-04: BLS and FMR agree

**Check.** Differences are 7, 9 and 7 emu/cm3 in Meff (under 1.2%) against uncertainties of 29-59, and ≤0.01 MHz/Oe in γ/2π. Both probe q≈0 here, so the 'different wavevector regimes' remark is not borne out by Fig. 6, but the agreement itself holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2
- **Summary:** Values agree well within stated errors.

### C-05: Gyromagnetic ratio and spin-orbit

**Check.** g×1.3996 MHz/Oe = 2.855 MHz/Oe for g=2.04. A g close to 2 indicates a small orbital moment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2
- **Summary:** Conversion and interpretation are standard.

### C-06: PSSW in VNA-FMR

**Check.** The uniform mode is clear. Under the red PSSW fit lines no absorption is visible in the maps as printed (cropped at 400 dpi), so the second line cannot be checked. BLS frequencies and similar Aex make a PSSW plausible.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Show S21 line cuts at fixed field with the PSSW dip, or a background-divided map without overlaid lines.
- **Summary:** The second resonance is not visible in the published maps.

### C-07: S2 linewidth

**Check.** Visibly broader in Fig. 3b. No linewidth values are extracted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Evident in the maps.

### C-08: Exchange stiffness

**Check.** Aex has no uncertainty. From Fig. 6a's zero-field PSSW intercept (≈9.1 GHz), Eq. (3) with A=9.56e-7 reproduces it for h=50 nm (9.14 GHz) but not for the 47 nm measured by XRR (9.8 GHz). Since A scales as h², using 47 nm gives A about 12% lower (8.45e-7). S2 has no measured thickness. Popadiuk et al. [C-001] find 6.6e-7 erg/cm for room-temperature-grown Co2FeGe/MgO.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; Eq. (3); C-001
- **Would settle it:** State h used per sample and propagate its uncertainty into Aex.
- **Summary:** Aex appears to use the nominal thickness and carries no uncertainty; about 12% lower with the XRR thickness.

### C-09: Exchange lengths

**Claim (verbatim).** "lex is estimated to be approximately 4.2 nm, 4.6 nm, and 4.7 nm for samples S1, S2, and S3, respectively." (Sec. 3.3)

**Internal evidence.** lex = sqrt(Aex/(2π Ms²)) with BLS Aex and SQUID Ms: S1 sqrt(9.56e-7 erg/cm / (2π × 840² erg/cm³)) = 4.64 nm; S2 sqrt(8.49e-7/(2π×810²)) = 4.54 nm; S3 sqrt(8.17e-7/(2π×870²)) = 4.14 nm. VNA Aex gives 4.63 (S1) and 4.41 nm (S3).

**Literature.** The formula is the one Vovk et al. 2021 [C-002] attribute to Abo et al. [C-004]. Their values for unbuffered films were 4.6 and 4.2 nm.

**Alternatives.** Using Meff in place of Ms does not give the quoted numbers either (S3 stays near 4.1 nm).

**Standard practice.** Derived numbers should follow from the tabulated inputs (P-12).

**Strongest reading.** Exchange lengths are about 4-5 nm, typical of soft ferromagnets; the sample-to-sample trend stated is reversed for S1 and S3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.3 formula; Table 2
- **Would settle it:** Recompute lex and correct the text.
- **Summary:** The paper's formula and Table 2 give 4.6, 4.5 and 4.1 nm, not 4.2, 4.6, 4.7.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-08
- Registry changes made in this phase: none
