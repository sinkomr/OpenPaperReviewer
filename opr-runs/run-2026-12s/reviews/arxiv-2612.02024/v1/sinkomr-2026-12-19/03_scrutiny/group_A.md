# Group A: Samples, optical constants and steady-state optics

### A-01: Two films with distinct standing-wave patterns

**Check.** Fig. 2a shows the 233 nm film's fringes (T maximum near 825 nm); the transient spectra of the 355 nm film (SM Figs. S5–S7) have features near 675 and 845 nm against 620 and 835 nm for the 233 nm film, so the patterns differ. Steady-state spectra and the thickness measurement of the 355 nm film are not shown (P-16, P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two films with different fringe patterns are shown, though the 355 nm steady state is not.

### A-02: Band gap and Urbach energy

**Check.** Table I gives E_g = 1.7185 eV and E_u = 0.05 eV from the CL fit of the ellipsometry data (SM Fig. S1, which shows a good overlay). The CL expression was designed for a-Si:H-type alloys with gaps of 1.3–1.95 eV (C-012 abstract). That these are "commonly reported values" for device-grade a-Si:H is consistent with the reviewer's recollection but no source was opened. Table I carries no uncertainties (P-3); the claim needs none beyond the stated rounding.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values follow from the CL fit and are typical for a-Si:H; no uncertainties or source opened for "commonly reported".

### A-03: Validity of ε_r checked against R and T

**Check.** Fig. 2a overlays the TMM calculation (black) on R, T and A = 1 − R − T over 500–1000 nm; the lines pass through the data except for scatter at 500–560 nm. Agreement of the position and amplitude of the 610 and 820 nm fringes tests ε_r and thickness together. Shown for the 233 nm film only (P-18, P-31).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2a shows the calculated R, T, A overlaying the data for the 233 nm film.

### A-04: "The mobility edge is located 0.04 eV above E_g"

**Claim (verbatim).** "We find that the mobility edge is located 0.04 eV above Eg (Fig. 1(b))." (Sec. III A, p.4)

**Internal evidence.** Table I: E_t − E_g = 1.7624 − 1.7185 = 0.0439 eV, so the number follows. E_t is the energy at which the CL expression switches from the Cody–Lorentz form to the Urbach exponential (Eq. 1d); the paper calls it the mobility edge by definition. No transport measurement, and no uncertainty, supports the identification.

**Literature.** The CL model [41] fits ε₁, ε₂ with "physically meaningful" parameters (C-012 abstract); the abstract does not call the transition energy a mobility edge. Whether the full text does was not checked.

**Alternatives.** E_t is a matching point of an analytical absorption expression; it can shift with the form chosen for the band-edge function and with the Urbach energy. An optical fit does not separate extended from localized states.

**Standard practice.** An optical-model transition energy is not a measured mobility edge; a transport or photoconductivity measurement would be needed (P-31).

**Strongest reading.** The CL fit places a transition between band-like and exponential absorption 0.044 eV above E_g.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** An independent determination of the mobility edge, or a statement that E_t is a fit parameter, with its fit uncertainty.
- **Summary:** E_t is a fitted switching energy of the CL expression, not a measured mobility edge; it is not used in the model.

### A-05: "Absorptance negligible beyond 620 nm"

**Check.** In Fig. 2a (300 dpi crop) the A trace is about 0.2 (± 0.05) at 620 nm, about 0.03 at 650 nm and indistinguishable from zero only beyond about 660 nm. The statement is approximately right for the probe range of interest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Summary:** A is about 0.2 at 620 nm; it is negligible only beyond about 660 nm.

### A-06: Non-uniform photogenerated density

**Check.** Q_abs(z) in Fig. 2d is 6.1×10⁻³ nm⁻¹ at the surface, with maxima near 50, 112, 174 nm and minima near 88, 146 and 204 nm (2.0, 0.9 and 0.33×10⁻³ nm⁻¹; pixel extraction in Phase 7). For Φ = 50 μJ cm⁻² at 520 nm (2.384 eV, 3.82×10⁻¹⁹ J) the photon density is 1.31×10¹⁴ cm⁻²; N₀(0) = 1.31×10¹⁴ × 6.1×10⁻³ nm⁻¹ × 10⁷ nm cm⁻¹ = 8.0×10¹⁸ cm⁻³; a mean absorbed fraction of about 0.6 (A ≈ 0.55–0.6 at 520 nm, Fig. 2a) gives 1.31×10¹⁴ × 0.6/(233×10⁻⁷ cm) = 3.4×10¹⁸ cm⁻³, against the paper's 3.3×10¹⁸; the mean of the digitized Q_abs gives 3.2×10¹⁸ (−4%). TMM with measured optical constants is the standard way to obtain this profile.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** TMM profile with the surface ≈ 6.5× the minimum near 146 nm and ≈ 18× the minimum near 204 nm; recomputed mean N₀ agrees with the stated 3.3×10¹⁸ cm⁻³.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06 (D-01, F-05, F-07), A-02
- Registry changes made in this phase: none
