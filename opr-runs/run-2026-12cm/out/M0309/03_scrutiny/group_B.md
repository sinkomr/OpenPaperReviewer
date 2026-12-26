# Phase 3: Group B, Phonon energies and linewidths

### B-01: Dispersion agreement

**Check.** Fig. 2a shows the points on or near calculated branches up to about 12 meV at both temperatures; mode assignment is dense but the agreement is visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Measured energies follow the calculated branches.

### B-02: No softening

**Check.** Circles and triangles overlap within symbol size at most q in Fig. 2a. The claim is bounded by an uncertainty that is not quantified in the main text; Fig. S52 was not available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** The two temperatures overlap in Fig. 2a; the detailed comparison is in unsupplied SI.

### B-03: 297 K widths vs DFT

**Check.** Pixel-weighted medians of Fig. 2b are about 0.5 meV (IXS) and 0.2 meV (DFT), a rough estimate; point-by-point scatter is about two decades.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Median values agree within a factor of about three.

### B-04: Three orders at 17 K

**Claim (verbatim).** "the linewidth difference between IXS and DFT is about 3 orders of magnitude at 17 K (Fig. 2(c))" (Sec. III, p. 4)

**Internal evidence.** Pixel-weighted medians of Fig. 2c give log10(IXS/DFT) = 1.9 overall and 1.6-2.0 by segment (estimate, about +/- 0.5). Some q reach three to four orders, others less than one.

**Literature.** Not a literature statement.

**Alternatives.** The ratio is set by where the fit floor of the data lies as much as by physics (see B-06).

**Standard practice.** Quote a median and range (P-15).

**Strongest reading.** At 17 K fitted widths typically exceed the phonon-phonon calculation by about two orders of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** A table of Gamma_IXS and Gamma_DFT per mode.
- **Summary:** The typical ratio is nearer two orders, with a wide spread.

### B-05: Anharmonicity dominates at 297 K

**Claim (verbatim).** "at 297K, phonon anharmonic scattering dominates the total scattering rate" (Sec. III, p. 4)

**Internal evidence.** The median calculated width is roughly 40% of the median measured width (estimate). The paper also reports large |g|^2 at 297 K, which needs a substantial residual.

**Literature.** Not tested.

**Alternatives.** Resolution residue in the measured width.

**Standard practice.** Give Gamma, Gamma_ph and the difference per mode, including negative differences (P-4).

**Strongest reading.** Anharmonic scattering is a large part of the 297 K width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Per-mode Gamma, Gamma_ph and Gamma_EPC with uncertainties.
- **Summary:** The calculated anharmonic part is comparable to the measured width, not clearly dominant.

### B-06: EPC dominates at 17 K

**Claim (verbatim).** "whereas at 17K, EPC contribution dominates" (Sec. III, p. 4)

**Internal evidence.** Gamma_EPC is defined as whatever remains after subtracting the calculated phonon-phonon width, which at 17 K is nearly zero. No isotope, defect or boundary term, resolution residue or background is subtracted. Fitted 17 K widths extend down to about 0.003 meV, about 1/500 of a 1.5 meV resolution.

**Literature.** A resolution of 1.3-1.7 meV is reported for APS 30-ID [C-002]. Qin et al. remove a momentum-independent background width, which they attribute to surface roughness and instrumental broadening, before assigning the rest to EPC [C-006].

**Alternatives.** Imperfect resolution deconvolution, finite momentum resolution on dispersive branches, mosaic spread, defects, isotopes, fit noise. None is tested. An electronic contribution can be real; ref. [35] indicates that electrons limit phonon mean free paths at cryogenic temperatures [C-003].

**Standard practice.** A control mode or temperature where EPC should be negligible, and a background term (P-6, P-19). Needed.

**Strongest reading.** 17 K widths of order 1 meV, where resolvable, are not explained by three-phonon scattering.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-002; C-006
- **Would settle it:** Resolution-convolved refits with upper limits, and a reference measurement with negligible EPC.
- **Summary:** The excess over the phonon-phonon calculation is assigned to EPC without excluding other widths.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
