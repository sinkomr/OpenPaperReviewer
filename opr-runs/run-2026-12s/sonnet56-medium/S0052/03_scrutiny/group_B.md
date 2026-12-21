# Scrutiny: Group B, Reference FMR

### B-01: Single FMR resonance

**Check.** Fig. 2a shows one dominant dip at about 220 Oe; the small dip near 375 Oe is comparable with the point-to-point noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** One dominant dip near 220 Oe; a small feature near 375 Oe is at the noise level.

### B-02: Narrow linewidth, good quality

**Claim (verbatim).** "The relatively narrow linewidth further confirms the good structural and magnetic quality of the sputtered Co film" (p.5)

**Internal evidence.** The text gives no linewidth value although the caption says the fit determines it. Reading Fig. 2a gives a full width at half depth of 115 ± 20 Oe, about half the resonance field.

**Alternatives.** Broad lines can come from inhomogeneity.

**Standard practice.** Quote ΔH and compare with other Co films.

**Strongest reading.** There is one resolvable resonance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** ΔH with uncertainty, at several frequencies.
- **Summary:** No linewidth or comparison is given; the plotted width at half depth is about 115 Oe at 220 Oe resonance field.

### B-03: Lorentzian fit shown

**Claim (verbatim).** "The solid curve corresponds to a Lorentzian fit used to determine the resonance field and linewidth." (Fig. 2 caption)

**Internal evidence.** At 500 dpi Fig. 2a contains markers only. Fit parameters (resonance field, linewidth) are not reported.

**Alternatives.** The curve may be hidden under the markers or lost in export.

**Standard practice.** Show the fit and report its parameters.

**Strongest reading.** A resonance field near 220 Oe is readable from the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** A replotted panel with the fit and parameters.
- **Summary:** Fig. 2a shows only data points; no solid fit curve is drawn in the panel.

### B-04: Kittel fit describes data

**Check.** Recomputing f = 2.8 sqrt(H(H+6.9)) at 220, 450, 630, 820 and 1040 Oe gives 3.50, 5.09, 6.10, 7.04 and 8.05 GHz, matching the points. No uncertainties or spectra for the other four points are shown, and the y axis is mislabelled 'FMR Signal (a. u.)'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** The five plotted points lie on the curve computed with the stated parameters.

### B-05: Effective magnetization

**Claim (verbatim).** "yielding an effective magnetization of 4πM eff = 6900 G [27-30]" (p.5, Fig. 2 caption)

**Internal evidence.** With γ fixed, 6900 G reproduces the plotted points (B-04). No uncertainty is given.

**Literature.** Sputtered Co films have Ms ≈ 1333 emu/cm³ [C-005], so 4πMs ≈ 16.8 kG, and 4πMeff = 6.9 kG would need a large perpendicular anisotropy. [28] concerns NiFe/normal-metal bilayers [C-007]; [30] is a spin Hall review [C-008]; [29] studies an antiferromagnet/quasi-ferromagnet interface [C-009]; [27] concerns Pt-Co alloys by title [C-010].

**Alternatives.** Perpendicular anisotropy, porosity or oxidation could lower 4πMeff; a fixed low γ also shifts the fitted value.

**Standard practice.** Magnetometry of the film.

**Strongest reading.** An empirical fit value of 6900 G describes this film's plotted resonance fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-005; C-007; C-008; C-009
- **Would settle it:** Magnetometry and a fit with γ free, with uncertainties.
- **Summary:** The value makes the curve pass the points, but carries no uncertainty, is low for Co and the cited works do not supply it.

### B-06: Fixed gyromagnetic ratio

**Claim (verbatim).** "the gyromagnetic ratio was fixed at γ = 2.8 GHz/kOe [16]" (p.5)

**Internal evidence.** The value enters the fit as fixed.

**Literature.** Co films give g = 2.14 [C-005], i.e. γ/2π = 2.14 × 1.3996 = 3.0 GHz/kOe. The abstract of [16] concerns YIG [C-006].

**Alternatives.** Using 3.0 changes the fitted 4πMeff.

**Standard practice.** Use a Co value or fit it.

**Strongest reading.** The fit works with this fixed value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; C-005; C-006
- **Would settle it:** A fit with γ free.
- **Summary:** 2.8 GHz/kOe is the free-electron value; Co films give g near 2.14 (about 3.0), and [16] is a YIG study.

### B-07: Uniform mode

**Check.** The plotted field-frequency points follow the uniform-mode Kittel form over 3.5 to 8 GHz, which is the usual basis for this identification.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Five resonance fields follow the in-plane uniform-mode Kittel form.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
