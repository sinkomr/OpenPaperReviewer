# Phase 3: Group E, Forward against back scattering

### E-01: Abstract

**Claim (verbatim).** "electrons are located preferentially near the crystal surface, weakly localized holes (characterized by slower spin relaxation) are found mostly away from the surface, and strongly localized holes are somewhere in between" (Abstract)

**Internal evidence.** Recomputed from component heights in Fig. 8 (widths are tied, so height ratios equal area ratios): at 1.616 eV the double ratios are about 1.9, 0.62, 0.32 against 2, 0.6, 0.3 in Table II; at 1.624 eV h2/e ≈ 0.42 against 0.4. The h1 amplitude in the back spectrum at 1.624 eV is too small to read, so 9 and 0.04 carry large unquoted uncertainty. No uncertainties are given. Signs are consistent with e shallower than h2, shallower than h1.

**Alternatives.** (i) In the back spectra the broad zero-frequency component is several times the peaks; a different background shape could move weight, especially for h1. (ii) The crystal is on glass: probe reflected at the rear face sends forward-scattered light into the back channel where the sample is transparent. (iii) Back and forward scattering sample different wavevectors, and identical widths are imposed rather than shown. (iv) Depth-dependent resonance energies (strain, surface fields) would change the weighting at a fixed probe energy. None is tested.

**Standard practice.** Measured α at the probe energies and temperature, a quantitative depth model, and both faces of the crystal (P-4, P-14). Sec. VII itself says 'we can hypothesize'; the abstract and Sec. VIII state it as found.

**Strongest reading.** The relative weights of the three components differ between geometries, more so where absorption is stronger; this is consistent with, and suggests, the stated ordering.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VII, Fig. 8, Table II
- **Would settle it:** Repeat with the crystal flipped and at several thicknesses or energies with measured α; free back-spectrum widths.
- **Summary:** Back/forward area ratios differ between species; the depth ordering depends on an untested model and a fit with a large background.

### E-02: Fig. 8 caption, p. 8

**Claim (verbatim).** "Comparison between SN spectra (black symbols) measured at T = 3.5 K, B = 10 mT in forward-scattering" (Fig. 8 caption, p. 8)

**Internal evidence.** In all four panels of Fig. 8 the electron peak is at 478 ± 8 MHz. In Figs. 4a and 7a, at 10 mT, it is at 373–376 MHz, and g = 2.64 predicts 370 MHz. Calculation: 478 MHz corresponds to 12.9 mT. The hole peaks (75–90 MHz) are shifted likewise. Either the field or the frequency axis is wrong. Back/forward ratios are unaffected if both geometries used the same field, hence Minor; if the frequency axis is off by 1.29, the widths behind Eq. (8) change by that factor.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8; Fig. 4a; Fig. 7a
- **Would settle it:** The field and frequency axis used for Fig. 8.
- **Summary:** Fig. 8 peak positions correspond to about 13 mT, not 10 mT.

### E-03: Sec. VII, p. 8

**Check.** **Literature.** Ref. [40] (abstract) measured thin films at room temperature and found an exponential edge with Urbach energy 15 meV [C-010]. Calculation: exp(13 meV/15 meV) = 2.4 across 1.611–1.624 eV; a factor of 100 needs an Urbach energy of about 2.8 meV. A steep edge in an orthorhombic crystal at 4 K near the exciton could give a large ratio, but this source does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010
- **Would settle it:** Transmission of this crystal at the probe energies at 3.5 K.
- **Summary:** Ref. [40] is a room-temperature thin-film spectrum whose Urbach slope implies only a factor of about 2.4 over 13 meV.

### E-04: Sec. VIII, p. 9

**Claim (verbatim).** "The small variation of the linewidth between the two geometries gives an upper bound for diffusion coefficients, D < 0.5 × 10−3 cm2 /s, confirming that carriers are not mobile" (Sec. VIII, p. 9)

**Internal evidence.** Eq. (8) is dimensionally and numerically right: with n = 2.7, E = 1.62 eV, q = 4πn/λ = 4.4×10⁵ cm⁻¹ and Dq²/π = 31 MHz. The linewidth differences from free-γ fits ('few tens of MHz') are not shown, and Fig. 8 is drawn with widths tied. The derived diffusion length sqrt(D T2*) is 13–24 nm, about 2–3 localization lengths (text says 1–2). See also E-02.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VII, Eq. (8)
- **Would settle it:** The free-width fit values for both geometries.
- **Summary:** The free-width fits behind the bound are not shown.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
