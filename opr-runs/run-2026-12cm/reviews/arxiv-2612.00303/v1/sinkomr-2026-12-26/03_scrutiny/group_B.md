# Phase 3: Group B, room-temperature spectra

### B-01: Broad structured emission

**Check.** Fig. 2 shows averaged spectra of all four compounds from about 2.0 to 4.5 eV (about 275-620 nm, the "over 350 nm" of p. 4 to reading accuracy) with visible maxima and shoulders. The observation of a structured band is direct; which parts come from the sample is taken up under B-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The spectra show it.

### B-02: At least six components in the In compounds

**Claim (verbatim).** "We performed curve fitting using Lorentzian peaks and revealed at least 6 deconvoluted peaks in CuInP2S6 … and AgInP2S6" (p. 4, Fig. 2a-b)

**Internal evidence.** Fig. 2a-b shows six Lorentzians summing to the data. The envelope of AgInP2S6 has about three visible features, so several components are not resolved in the data. No constraints, baseline, residuals or goodness of fit are given; fitted energies are in the missing Tables S1-S2.

**Literature.** None needed.

**Alternatives.** Fewer broader components, Gaussian or Voigt shapes, or a baseline term could describe the same envelope; nothing excludes them. Without a Jacobian correction the positions and areas also depend on the axis (P-17).

**Standard practice.** P-18: model comparison with residuals.

**Strongest reading.** A six-Lorentzian model fits each spectrum; the data do not show that six emitting transitions exist.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-b; p. 3
- **Would settle it:** Fits with varied component number and line shape, with residuals; low-temperature or time-resolved spectra that separate the components.
- **Summary:** The number of components is a fit choice.

### B-03: Peak counts in the Sc compounds

**Check.** Counting the component curves at 400 dpi: Fig. 2d (AgScP2S6) has eight (2.02, 2.14, 2.20, 2.43, 2.59, 2.72, 2.95, 3.75 eV) and Fig. 2c (CuScP2S6) seven (2.27, 2.50, 2.70, 2.99, 3.17, 3.58, 3.96 eV). The text gives the two counts the other way round.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2c-d, p. 4
- **Would settle it:** Exchange the two numbers.
- **Summary:** The counts are swapped relative to Fig. 2.

### B-04: Spot-to-spot reproducibility

**Check.** The evidence is Fig. S2 and Tables S1-S2, which were not supplied and are not among the arXiv files.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** The supplementary information.
- **Summary:** Supplementary material is missing.

### B-05: Peaks at 2.6-2.9 eV as band-edge emission

**Claim (verbatim).** "several peaks corresponding to band edge emission (between 2.6 and 2.9 eV)" (Abstract; p. 4; Conclusions)

**Internal evidence.** The envelope maxima of the Sc compounds lie at 2.69 and 2.60 eV, at the measured gaps (Fig. 2c-d). In the In compounds the maxima are at about 2.9-3.0 eV, above the gaps of 2.66-2.82 eV drawn in the figure, and the fitted P3 of CuInP2S6 is at 2.94 eV. The text calls the assignment of P2 and P3 tentative; the abstract and conclusions do not.

**Literature.** Ref. 30 (preprint) reports CuInP2S6 emission near 2.07 eV under 532 nm two-photon excitation, assigned to defects [C-004]. Ref. 38, cited for a 2.8 eV peak, could not be read.

**Alternatives.** Defect or self-trapped emission, or a broad continuum of thermalizing carriers, could occupy the same range; Yan et al. report self-trapped exciton emission at 500-700 nm (1.8-2.5 eV) in Cu-deficient CuInP2S6 [C-007]. The abstract of ref. 44 reports defect-assisted PL from AgInP2S6 under 800 nm excitation [C-016]. No excitation-energy, lifetime or PL-excitation measurement separates these.

**Standard practice.** P-9. Band-edge assignment is usually tied to an absorption edge or exciton feature measured reliably (see A-03), with temperature tracking of the gap.

**Strongest reading.** Emission is observed in the region of the estimated gaps, and in the Sc compounds its maximum coincides with them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Fig. 2; p. 4; C-007; C-016
- **Would settle it:** Low-temperature PL with near-edge excitation, together with PL excitation and absorption on the same crystals.
- **Summary:** Emission near the gap is shown; its band-edge origin is tentative, as the text itself says once.

### B-06: Emission from states at 3.1-3.5 eV

**Claim (verbatim).** "as well as PL emission from high energy (3.1 – 3.5 eV) … states" (Abstract; Conclusions)

**Internal evidence.** Signal extends to 4.5 eV and beyond in all spectra (Figs. 2, 4b); at 4.5 eV AgInP2S6 is still near a quarter of its maximum. The shapes differ among compounds, and in CuInP2S6 the high-energy part grows strongly on cooling (Fig. 4b), so it is not one fixed instrumental background. No blank, substrate or window spectrum is shown, no spectral-response correction is described, and every spectrum keeps a floor of about 100 counts at 4.8 eV (Fig. 4b), close to the 4.99 eV excitation. Order of magnitude (derivation): emission from unrelaxed states competes with intraband relaxation, typically 0.1-1 ps, against radiative times of order 1 ns or longer, a ratio of 1e-4 to 1e-3 relative to relaxed emission. The fitted areas of P4-P6 (estimated from height times width in Fig. 2a) about equal those of P2+P3, a ratio near 1. These are typical time scales from general knowledge, not measurements on these crystals.

**Literature.** No opened source reports comparable above-gap emission in these compounds.

**Alternatives.** Laser plasma lines or stray light; luminescence of optics, window, silicon mount or adsorbed layers; surface oxide or P-S decomposition products under 5 eV pulses; photodamage. None is excluded by a measurement.

**Standard practice.** P-5, P-8, P-17. An exceptional claim of this kind normally includes blank spectra, a response-corrected axis, a check of spectra before and after exposure, and excitation-energy or time-resolved data.

**Strongest reading.** Structured signal above the gap, differing between compounds and temperatures, is recorded; its origin in radiative transitions from high-lying states of the crystal is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 4b; p. 3
- **Would settle it:** The same acquisition on a bare mount and a wide-gap reference, repeated spectra to test damage, and time-resolved PL of the 3.5 eV component.
- **Summary:** The signal is recorded, but the controls that would place its origin in high-lying crystal states are absent.

### B-07: Excited-state origin of P4-P6

**Claim (verbatim).** "The higher energy peaks (P4, P5 and P6 in Figure 2a) can be attributed to excited state PL emission from the highest energy levels populated by the photoexcited electrons … lower probability compared to the band edge emission, which explains their lower intensities" (pp. 4-5, Fig. 3)

**Internal evidence.** The only support is Fig. 3, a schematic whose arrows are labelled "possible transitions". The stated logic, low probability and therefore low intensity, does not match the figure: the P4-P6 areas together are comparable to P2+P3. Fig. 3 gives P4 and P5 the same initial level although they are 0.3 eV apart, and no level energies are given.

**Literature.** No opened source supports hot luminescence of this strength here.

**Alternatives.** As for B-06.

**Standard practice.** P-8: lifetimes or excitation-energy dependence.

**Strongest reading.** A possible level scheme that could be tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 3
- **Would settle it:** Time-resolved PL showing sub-picosecond to picosecond decay of the high-energy components, and calculated level energies.
- **Summary:** A schematic is the only evidence, and the intensity argument does not fit the fitted areas.

### B-08: Sc compounds narrower and more intense

**Check.** Estimated envelope half-widths from Fig. 2 are about 0.8 eV (CuScP2S6) against about 1.2 eV (CuInP2S6) and more for AgInP2S6, so "narrower" holds qualitatively. Intensities are in arbitrary units with no common normalisation, so "higher intensity" cannot be read from the figure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Intensities in counts under identical conditions.
- **Summary:** Narrower main bands are visible; intensity comparison is not shown.

### B-09: Sc maxima at the gap

**Check.** Envelope maxima 2.69 and 2.60 eV against gap lines 2.70 and 2.63 eV (±0.02) agree as drawn. The Stokes-shift reading inherits the uncertainty of the gaps (A-03).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: Fig. 1d, Fig. 2c-d
- **Would settle it:** Gaps from a reliable absorption measurement.
- **Summary:** The coincidence holds; the Stokes-shift meaning depends on uncertain gaps.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-08
- Registry changes made in this phase: none
