# Group E: Luminescence

### E-01: Strong NBE, weak deep band

**Claim (verbatim).** "GaN grown under these latter conditions exhibits strong near-band-edge emission, accompanied by only weak deep-level luminescence at room temperature." (Abstract)

**Internal evidence.** In the grey spectrum of Fig. 6(a) the band-edge peak rises well above the deep band near 2.2 eV. Spectra are offset, in arbitrary units, so "strong" holds relative to the same spectrum.

**Literature.** Not needed.

**Alternatives.** The NBE/deep ratio depends on excitation; one stated condition (3 kV, 0.4 nA) is used.

**Standard practice.** An intensity reference would be needed for an absolute statement (P-11).

**Strongest reading.** The layer's RT CL is dominated by band-edge emission.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)
- **Summary:** The plotted spectrum is band-edge dominated.

### E-02: Low point-defect density

**Check.** A high NBE/deep ratio is consistent with fewer radiative deep centres than in the platelet samples; it does not count defects, especially non-radiative ones. No internal efficiency or concentration measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)
- **Would settle it:** Power-dependent or time-resolved luminescence, or SIMS.
- **Summary:** A spectral ratio gives a relative indication for radiative deep centres only.

### E-03: Cause of broadening

**Claim (verbatim).** "This broadening is likely caused by a higher excitation density in CL compared to PL" (p. 8)

**Internal evidence.** Fig. 6(b) gives 100 against 67 meV; neither excitation density is stated.

**Literature.** [56] is cited for higher excitation density in CL than PL; the preprint of it uses CL for imaging and contains no such comparison [C-006]. [58] does support doping broadening (47→78 meV) [C-001], although the grey sample is nominally undoped.

**Alternatives.** Strain inhomogeneity and doping, both named; also reabsorption and different phonon-replica weight.

**Strongest reading.** The layer's line is broader than the reference; causes are not separated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b); C-006
- **Would settle it:** Excitation-dependent CL and PL on the same sample.
- **Summary:** The named leading cause has no data and its citation does not address it.

### E-04: No NBE at 925 °C

**Check.** The red spectrum is flat from 320 to about 450 nm with deep bands near 525 and 615 nm, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(a)
- **Summary:** Clearly shown.

### E-05: C and V_N formation conditions

**Claim (verbatim).** "The formation of CN and VN defects is generally favored under Ga-rich conditions and at relatively low growth temperatures" (p. 8)

**Internal evidence.** Citation only.

**Literature.** [60] finds carbon decreasing with NH₃ flow [C-004], supporting the C part under Ga-rich conditions, with carbon nearly constant above 975 °C. [61] does not support the carbon part [C-005]: its abstract reports high carbon at high V/III, but its SIMS values are 2.4×10¹⁶ cm⁻³ at the uniformly low V/III ratio, rising and then falling across the other samples, and its authors attribute the carbon variation mainly to crystal quality. It does mention V_N under insufficient NH₃. The attribution of yellow emission to C_N is from [59] [C-003].

**Strongest reading.** V_N is favoured by NH₃-poor growth; the carbon trend rests on [60] alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-004; C-005
- **Would settle it:** State that the carbon trend is system dependent, or measure C by SIMS.
- **Summary:** Only one of the two cited sources supports the carbon trend; the other attributes its carbon variation to crystal quality.

### E-06: Si complexes and quenching

**Claim (verbatim).** "Si-related defect complexes likely contribute to the near-band edge quenching and to the observed deep-level luminescence." (p. 8)

**Internal evidence.** At 985 °C the NBE/deep-band ratio is about 4× lower with SiH₄ (read from Fig. 6a), so there is some support. The claim concerns the 925 °C sample, which has no undoped counterpart and differs in gas and temperature.

**Literature.** [62] finds yellow luminescence induced by Si doping [C-002]; [58] reports band-edge intensity rising monotonically with Si up to 7×10¹⁸ cm⁻³ [C-001], contrary to Si quenching it in that range.

**Alternatives.** Low growth temperature (non-radiative centres, carbon).

**Strongest reading.** Si may add to deep emission; quenching at 925 °C is not attributable to Si from these data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); C-001; C-002
- **Would settle it:** Grow the 925 °C recipe without SiH₄.
- **Summary:** No undoped 925 °C control, and the cited Si study shows band-edge emission rising with Si.

### E-07: NBE near 3.35 eV in undoped sample

**Claim (verbatim).** "a broad near-band edge emission band around 3.35 eV." (p. 9)

**Internal evidence.** The green (undoped) spectrum in Fig. 6(a) peaks at about 360 nm = 3.44 eV (±0.02 eV; 1239.84/360.1, pixel reading at 600 dpi). The blue (doped) one peaks at about 376 nm = 3.30 eV. The paper's own free-exciton reference is 3.401 eV. The stated 3.35 eV is about midway between the two and matches neither maximum as plotted.

**Alternatives.** A mislabelled or offset curve, or a shoulder taken as the peak: the green curve has a shoulder near 375 nm. The text does not say a shoulder is meant. An emission above the free exciton would itself need explaining.

**Reply from the paper.** "Around" may describe the centre of a broad, asymmetric band: the green band has a long low-energy side, its half-maximum points (no background subtraction, about 353 and 380 nm) have a midpoint near 3.39 eV, and 3.35 eV lies inside the band. The maximum is still about 0.09 eV higher, and elsewhere the paper quotes band positions at the maximum.

**Strongest reading.** Both samples have broad near-band emission with different maxima.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)
- **Would settle it:** Report fitted peak energies and check the wavelength calibration of that spectrum.
- **Summary:** The undoped spectrum peaks near 3.44 eV, not 3.35 eV.

### E-08: Si broadening

**Check.** By half-height reading without background subtraction the undoped band is about 30 nm wide; the doped band is visibly broader, though its width is poorly defined because its long-wavelength side stays near half height into the background (60 nm or more). Doping broadening is known [C-001]. The peak shift between the two (E-07) is not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); C-001
- **Summary:** The undoped band is visibly narrower.

### E-09: Defect band in the undoped sample

**Check.** The green spectrum of Fig. 6(a) has a broad deep band with its maximum near 2.2 to 2.3 eV, as stated. Split from E-07 in Phase 7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(a)
- **Summary:** The deep band is clearly present in the undoped spectrum.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04
- Registry changes made in this phase: none
