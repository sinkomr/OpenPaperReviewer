# Phase 3: Group B: Measured spectra and bands

### B-01: Spectral homogeneity

**Claim (verbatim).** "It is noted that the spectra on the ordered area of Surface#1 are homogeneous." (Sec. III.2; App. C; Fig. 8(d))

**Internal evidence.** Fig. 8(d) gives maps at 23, 0 and -12 mV. They are noisy; M3 shows atomic-column contrast, so dI/dV varies within the unit cell. The topograph above them has a bar labelled 10 nm in which about 3.8 column periods fit, i.e. 2.6 nm per period against 0.76 nm elsewhere; the label or bar is wrong by a factor of about 3.4.

**Literature.** None needed.

**Alternatives.** Map noise could hide moderate variation of the shoulder.

**Standard practice.** Spectra along a line or grid with a measured spread would be normal.

**Strongest reading.** No large patchiness on major protrusions is visible at three biases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(d)
- **Would settle it:** Grid spectroscopy with the spread of feature positions; corrected scale bar.
- **Summary:** dI/dV maps at three biases show periodic contrast but no quantified spread; the topograph scale bar is wrong.

### B-02: Site-dependent shoulders

**Check.** Surface#1 has a shoulder near -1 mV; α and β have maxima near -7 mV; γ only weak structure. The differences between sites are visible. One curve per site is shown and 'just below 0' is loose for the -7 mV features.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Summary:** Fig. 4(a) shows structure below zero bias that differs between the four sites.

### B-03: Widths by site

**Claim (verbatim).** "it is noticeable that the central peak is the most prominent with the narrowest width at the position α (see Fig. 4(a)). The peak width is further narrower for Surface#1 than that for Surface#2." (Sec. III.2)

**Internal evidence.** α has a clear maximum, β a weak one, γ almost none. No Surface#2 fit or width is given, and Surface#1's shoulder sits on a different background.

**Literature.** None.

**Alternatives.** Tip changes between sites or preparations could alter prominence.

**Standard practice.** Widths from one fit model applied to all four curves.

**Strongest reading.** The α spectrum has the most distinct peak of the three Surface#2 curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** The same decomposition applied to α, β, γ with widths.
- **Summary:** Visible by eye for α; no widths are fitted for any Surface#2 spectrum.

### B-04: 80 K acquisition conditions

**Claim (verbatim).** "The modulation frequency was 719 Hz, and the amplitude was 1 mV at 5 K and 20 mV at 80 K." (Sec. II)

**Internal evidence.** The 80 K curve in Fig. 4(a) has a minimum near -3 mV that is sharper than expected. Its slope is -0.063/mV over -7 to -3 mV and +0.074/mV over -3 to +1 mV (vector coordinates of the PDF). For a single kink smoothed by the stated 80 K and 20 mV broadening to do that, its total slope change would have to be about 1.4/mV, against about 0.24/mV visible across the curve; with wider fit windows the excess falls to about two (17 mV windows), and it assumes a single kink. A test that assumes no shape, fitting the curve with any non-negative density of states smoothed by the 80 K kernels, depends on the vertical offset of the curve, which is not stated (Methods, Topic 2). If the plotted zero is the true zero, the minimum cannot be reproduced. If the curve sits on a subtracted baseline, as the shallow dip of the 80 K spectrum in Fig. 4(b) suggests, the misfit near the minimum is about as large as the other wiggles of the curve.

**Literature.** Thermal broadening of dI/dV by the derivative of the Fermi function is textbook physics (derivation in 05_methods.md).

**Alternatives.** A recording colder than 80 K, a smaller modulation, or a mislabelled curve would give a sharp minimum; so would noise on a correctly labelled curve.

**Standard practice.** Stating temperature, modulation and vertical offset per curve.

**Strongest reading.** A broad dip with a minimum near -3 mV. Whether its sharpest part is compatible with the stated conditions cannot be decided from the plotted curve.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Fig. 4(b), Sec. II
- **Would settle it:** The raw 80 K data with its true zero, recorded temperature and modulation amplitude.
- **Summary:** The 80 K minimum looks sharper than the stated broadening suggests, but the unstated offset of the curve prevents a decision.

### B-05: Reproducibility

**Check.** The curves overlap to within about 0.05 arb. units, with a shoulder difference of about 0.5 mV. This shows repeatability at one site with one tip within one session, which is what the text uses it for.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8(c)
- **Summary:** Two 15 nA spectra bracketing part of the series overlap closely.

### B-06: Height change

**Claim (verbatim).** "the tip-surface distance was decreased by 0.08 nm by increasing the tunneling current It" (Sec. III.2)

**Internal evidence.** From I ∝ exp(-2κz), Δz = ln 3/(2κ). κ[Å^-1] = 0.512 √φ[eV]. A barrier of 4.5 eV gives 0.05 nm; 0.08 nm needs φ ≈ 1.8 eV.

**Literature.** None cited.

**Alternatives.** A direct z-piezo readout could give 0.08 nm; then the barrier is low, which near contact is possible.

**Standard practice.** State how Δz was obtained.

**Strongest reading.** The distance was reduced by some tenths of an ångström.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.2
- **Would settle it:** The recorded z(I) curve.
- **Summary:** No z measurement or barrier is given; the value implies a low barrier of about 1.8 eV.

### B-07: ARPES bands

**Claim (verbatim).** "of the sample prepared by a method similar to that of Surface#1 also exhibits the 4f and 5d bands as in Fig. 5." (Sec. III.2; Fig. 5)

**Internal evidence.** A steep band is visible; flat 4f features near 0.02-0.05 eV are faint and carried by guide lines. The axis is labelled nm^-1: a 0.4 eV change over about 0.1 nm^-1 would mean ħv ≈ 4 eV nm, v ≈ 6×10^6 m/s, implausible for a d band.

**Literature.** Ref. [34] plots the same bands in Å^-1, with features near 0.2-0.4 Å^-1 [C-001]. It identifies the steep band as a two-dimensional surface (S) state, not the bulk 5d band.

**Alternatives.** Sample differs from Surface#1 in temperature (1100 vs 1200 °C) and has no STM characterisation.

**Standard practice.** Correct units; same preparation.

**Strongest reading.** A similarly prepared surface shows the steep band and weak 4f-like intensity seen earlier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-001
- **Would settle it:** Corrected axis; ARPES on the 1200 °C surface.
- **Summary:** Dispersive intensity is visible, but the momentum unit is wrong by 10 and the sample was annealed at 1100 °C.

### B-08: Peak at -0.5 V

**Check.** The Surface#1 curve in Fig. 10 peaks at about -0.52 ± 0.03 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 10
- **Summary:** Fig. 10 shows a clear peak near -0.52 V.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
