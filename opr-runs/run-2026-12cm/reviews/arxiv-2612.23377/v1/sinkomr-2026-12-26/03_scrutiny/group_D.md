# Group D

### D-01: peaks not strongly elongated

**Check.** Peaks in Fig. 2 show slight diagonal elongation only; diagonal/cross widths of 1.2 for n = 4–6 (Fig. 4(b)) agree qualitatively with inhomogeneity no larger than the homogeneous width. 'Small' is relative: see D-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4(b); C-002
- **Summary:** Qualitatively consistent with moderate inhomogeneity.

### D-02: homogeneous linewidths determined

**Claim (verbatim).** "We determine the homogeneous linewidths" (abstract; p. 4; Fig. 4(b))

**Internal evidence.** Lorentzian fits to cross-diagonal amplitude cuts (Fig. 4(a)) give about 0.35, 0.27, 0.21, 0.14 meV. The fits follow the data well at n = 4, 5; n = 7 has a peak of 0.1 to 0.15 on noise of about 0.03, and large error bars. The cut coordinate, baseline, window functions and meaning of the error bars are not stated.

**Literature.** Siemens et al. derive the diagonal and cross-diagonal slice shapes for arbitrary inhomogeneity (abstract) [C-002]; the paper fits plain Lorentzians. Independent low-power absorption widths are about 0.30, 0.15, 0.09, 0.055 meV (read from Fig. 2b of [C-001], about ±15%), so the values here are 1.2, 1.8, 2.3 and 2.5 times larger.

**Alternatives.** (i) Excitation-induced broadening at 2.5 mW, which the paper acknowledges (p. 4) and which is part of the homogeneous width under these conditions; (ii) the finite 50 ps window: by this review's calculation a 0.055 meV line would appear about 0.083 meV wide, but a 0.14 meV line is essentially unaffected, so this is at most about a third of the excess over literature at n = 7 and a tenth at n = 6; (iii) line shape and inhomogeneity: with a diagonal/cross ratio of 1.2 a Lorentzian response gives a cross cut about 1.26 times the homogeneous width, and the model's line shape differs again (D-06).

**Standard practice.** Power dependence and lineshapes valid at intermediate inhomogeneity are expected (P-9, P-11).

**Strongest reading.** Effective cross-diagonal widths under these excitation conditions, with a line-shape uncertainty of some tens of percent; the paper's excitation caveat (p. 4) covers that they need not be low-intensity widths, but not the line shape.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001; C-002
- **Would settle it:** Cross-diagonal widths against power, and simultaneous fits of both slices with the Siemens expressions.
- **Summary:** The fitted widths depend on an untested line-shape assumption and apply to these excitation conditions.

### D-03: widths fall slower than n^-3

**Check.** The plotted widths fall as about n^(−1.6), against the n^(−3) line in Fig. 4(b), which agrees with the low-power absorption law of [C-001]. The statement is as the data show (P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); C-001
- **Summary:** The measured exponent is clearly shallower than 3.

### D-04: ratio of widths

**Check.** Recomputed from values read from Fig. 4(b) and (c): 0.42/0.346 = 1.20, 0.33/0.266 = 1.23, 0.26/0.206 = 1.24, 0.25/0.138 = 1.85. The paper's statement that the ratio 'stays rather constant around 1.2, except for n = 7' holds (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** The ratios recompute.

### D-05: inhomogeneity from strain

**Claim (verbatim).** "We attribute the inhomogeneous broadening to residual strain in the sample as suggested by the redshifted resonance energies." (p. 4)

**Internal evidence.** Rests only on the redshift (B-03).

**Literature.** No source is offered.

**Alternatives.** Impurity and charged-defect fields, spatial variation of carrier density across the Gaussian spot, or laser-induced heating gradients would all broaden the diagonal. Excitation-dependence is acknowledged in the next sentence of the paper.

**Standard practice.** A spatial map or power series (P-4).

**Strongest reading.** Strain is a possible source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Widths at several spots and powers.
- **Summary:** No measurement ties the diagonal excess to strain.

### D-06: coherence times 4 to 9 ps

**Claim (verbatim).** "the corresponding coherence times T2 = 2h̄/Γhom that range from approximately 4 to 9 ps from n = 4 to n = 7." (p. 4; abstract)

**Internal evidence.** T2 = 2ħ/Γhom recomputes: 1.3164 meV ps / 0.346 meV = 3.8 ps, and 9.5 ps at n = 7 (bars 6.8–12.3 ps). The formula holds when the fitted width is the FWHM, in emission energy, of a Lorentzian amplitude cut of a homogeneously broadened line (2γ, with T2 = ħ/γ).

**Literature.** Low-power absorption widths [C-001] correspond to 2ħ/Γ ≈ 4.4, 9, 15 and 24 ps.

**Alternatives.** The paper's model predicts a different line shape: the emission axis carries a squared pole. Without inhomogeneity, Eq. (1) with Γ4 = 0.25 meV gives a cross-diagonal FWHM of 1.41 γ, but then the two cuts are equally wide, unlike the data. With Gaussian inhomogeneity added so that diagonal/cross = 1.2, Eq. (1) gives a cross FWHM of about 1.68 γ for n = 4 and 5, so T2 would be about 0.85 of the quoted value. A simple Lorentzian response with the same ratio gives 2.5 γ, so T2 about 1.26 times the quoted value; at n = 7 (ratio 1.85) the Lorentzian factor is about 1.5.

**Standard practice.** The line-shape model behind the conversion should be stated and its effect carried into the uncertainty (P-2, P-11).

**Strongest reading.** Dephasing times of a few picoseconds under these excitation conditions, with a line-shape systematic of about 0.85 to 1.25 times the quoted values for n = 4 and 5 and larger possible at n = 7. The error bars shown (a few percent at n = 4) do not include it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4; Eq. (1)
- **Would settle it:** A time-domain fit of the FWM decay, or a fit with the model's own line shape.
- **Summary:** The conversion to T2 depends on an unstated and untested line-shape model.

### D-07: inhomogeneous broadening about 20%

**Claim (verbatim).** "the two-dimensional spectra … reveal only small inhomogeneous broadening of about 20% despite the sample thickness of 8 µm." (Summary; abstract)

**Internal evidence.** What is measured is that diagonal cuts are 1.20 to 1.24 times wider than cross-diagonal cuts for n = 4–6, and 1.85 times for n = 7. The p. 4 text and Fig. 4 caption say this, with the n = 7 exception in the text; the Summary turns it into 'inhomogeneous broadening of about 20%'. The paper calls the diagonal width Γinhom.

**Literature.** A diagonal width is the total width along that direction, not the width of the inhomogeneous distribution; [45] treats the two slices jointly for arbitrary inhomogeneity (abstract) [C-002]. With no inhomogeneity the two slices are equally wide.

**Alternatives.** This review convolved the two slice shapes with a Gaussian distribution: a ratio of 1.2 corresponds to an inhomogeneous FWHM of about 0.86 times the homogeneous linewidth for a Lorentzian response, and about 0.6 times for the model's line shape. It is not 0.2.

**Standard practice.** State the distribution width from a joint fit (P-11).

**Strongest reading.** For n = 4–6 inhomogeneity widens the diagonal cut by about 20% relative to the cross cut; the inhomogeneous width itself is comparable to, somewhat below, the homogeneous one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-002
- **Would settle it:** A joint fit of both slices returning the Gaussian width with uncertainty.
- **Summary:** A 20% width excess is not 20% inhomogeneous broadening, and n = 7 departs.

### D-08: excitation-induced broadening

**Claim (verbatim).** "suggesting additional dephasing mechanisms potentially arising from excitation-induced broadening at the high intensities applied here." (p. 4)

**Internal evidence.** Hedged as 'potentially'. No power dependence is shown.

**Literature.** Widths exceed low-power absorption widths by 1.2 to 2.5 times [C-001], so some additional broadening is indicated.

**Alternatives.** The finite scan window contributes a small part at n = 6 and 7 (D-02) and is not mentioned; temperature and free carriers also broaden.

**Standard practice.** A power series (P-9).

**Strongest reading.** Additional broadening relative to low-power work is present; its cause is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-001
- **Would settle it:** Widths against excitation power.
- **Summary:** Extra width is real relative to literature; excitation is one untested cause.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
