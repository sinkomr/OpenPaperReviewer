# Group A: Growth and composition (XPS)

### A-01: Flux conditions

**Check.** Internal: recipe statement; the flux calibration is not described. Nothing shown contradicts it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.1
- **Summary:** Recipe as stated.

### A-02: Compositional plateau and step at 400 °C

**Check.** Internal: read from the 300 dpi panel (±0.1), 'Original' B/As rises from about 1.7 near 265 °C to about 2.4 at 360 °C and 2.1 at 385 °C, then 2.9 at 412 °C. The step at 400 °C is visible; 'relatively flat' hides a rise of roughly 30% within the window, which the text calls a small slope. Alternatives: the step could reflect a change of surface morphology (Fig. S2) affecting XPS quantification; nothing excludes this. Standard practice (P-2, P-16): sensitivity factors, calibration and what the error bars are go unstated; one film per temperature appears to be shown (P-6).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Would settle it:** State the calibration and error-bar definition, and repeat growths at a few temperatures.
- **Summary:** Step at 400 °C is seen; the window has a clear slope rather than a flat plateau.

### A-03: Optimal window and near stoichiometry

**Claim (verbatim).** "X-ray photoelectron spectroscopy reveals an optimal growth temperature window of 250–400 ◦ C to maintain near stoichiometry and suppress severe arsenic loss." (Abstract)

**Internal evidence.** Fig. 1a shows that films grown below about 400 °C are less boron-rich than films grown above it. They are not near stoichiometry: 'Original' B/As is about 1.7–2.4 (As atomic fraction 29–37%), and 'Oxide Removed' is about 1.25–2.15, with the films grown at 300–360 °C, the recipe analysed, near 1.75–2.15. Independently, the EELS plateau of Fig. 3c (B ≈ 52, As ≈ 31, arbitrary units that sum to about 100 with C and Ga) gives B/As ≈ 1.7 if read as atomic fractions (an assumption; the paper does not say).

**Literature.** The loss of As at higher temperature is attributed to cited work [18]; its abstract reports best layer quality near 750 °C and boron-rich material [C-001], so it does not set a 400 °C limit.

**Paper's own caveat.** p.3 says the films have less As than the single crystals, partly from measurement artefacts; the abstract still says near stoichiometry.

**Alternatives.** Calibration against a single crystal (ratio 1.1–1.2 in Fig. S3) cannot turn a ratio near 2 into 1. Sputter-induced As loss is examined under A-06.

**Standard practice.** P-2 and P-16: no sensitivity factors, calibration procedure or uncertainty budget.

**Strongest reading.** Below about 400 °C the XPS B/As ratio is markedly lower (about 1.25–2.4) than above it (about 2.5–4.3).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1a; paper: Fig. 3c
- **Would settle it:** Quantitative composition by RBS/NRA or ToF-ERDA on a film from the window.
- **Summary:** As loss is lower below 400 °C, but B/As there is about 1.25–2.4, mostly near 2, not near 1.

### A-04: Approach to 1:1 at 250 °C

**Check.** No point is at 250 °C. The points near 265–272 °C read about 1.25, 1.45 and 1.7 after oxide removal and 1.7–1.85 before. One low point beside two much higher ones at the same temperature does not establish an approach to 1:1; the fitted line at 250 °C is about 1.8.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Would settle it:** Replicate films at 250–270 °C.
- **Summary:** Points near 270 °C scatter from 1.25 to 1.7; the fit gives about 1.8 at 250 °C.

### A-05: Ratio after oxide removal

**Claim (verbatim).** "When this boron oxide is removed by argon sputtering and peak fitting, the relative ratio decreases to ∼ 1.2." (p.3)

**Internal evidence.** The sentence follows the description of the films. Fig. 1a 'Oxide Removed' values are about 1.25–2.15 below 400 °C, with only one point near 1.25; the analysed 300–360 °C films are 1.75–2.15, and Fig. 3c gives about 1.7. The value 1.2 equals the ratio quoted for the single crystal after etching (Fig. S3b). The Fig. 1a caption's statement that the ratio approaches ideal stoichiometry after sputtering is not borne out for these films either. The paper does not say which film, if any, gave 1.2.

**Literature.** No outside source bears directly on this; none is relied on.

**Alternatives.** The sentence could refer to the one film near 272 °C (about 1.25); the text does not say so and that film is not the one analysed.

**Standard practice.** P-9.

**Strongest reading.** One film near 270 °C reached about 1.25 after oxide removal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; paper: Fig. S3b
- **Would settle it:** Give the sample and spectrum behind 1.2.
- **Summary:** Fig. 1a shows about 1.75–2.15 for the analysed growth range.

### A-06: Excess B from preferential sputtering

**Claim (verbatim).** "This excess boron can potentially be attributed to the preferential sputtering of arsenic compared to boron" (p.3)

**Internal evidence.** The paper's own reference crystal changes only from 1.1 to 1.2 on a 10 s etch (Fig. S3), about 9%. The films need an excess of roughly 70–115% (B/As 1.7–2.15). The unsputtered film values are higher still (they include oxide). If Fig. 1a is already calibrated to the crystal, the crystal's own bias is removed as well. The sentence is hedged, and it is aimed at an excess of about 0.2 (the quoted 1.2), which the etched crystal would match; it fails for the plotted ratios, that is, through A-05.

**Literature.** No outside source bears directly on this; none is relied on.

**Paper's own caveat.** p.3 offers amorphous boron as an alternative (A-07), so the excess is not presented as settled.

**Alternatives.** A truly boron-rich film (amorphous B or a subarsenide) explains it without sputtering; see A-07.

**Standard practice.** P-4, P-16.

**Strongest reading.** Preferential sputtering may add about 0.1 to the ratio.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Fig. S3; paper: Fig. 1a
- **Would settle it:** Sputter-depth series on film and crystal under identical conditions, or a sputter-free composition measurement.
- **Summary:** Sputtering shifts the reference crystal by about 9%, far short of the excess plotted for the analysed films.

### A-07: Amorphous boron as alternative

**Check.** A hedged possibility, consistent with Fig. 1a, the low HAADF intensity and the lack of film lattice fringes (Fig. S5). The cited sources concern boron carbide and boron nitride and were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; paper: Fig. S5
- **Summary:** Plausible and consistent with the paper's images.

### A-08: No arsenic oxide

**Check.** The As 3d envelope is fitted by one spin-orbit doublet (area ratio about 3:2) with no component near 44–46 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Single doublet fits the data.

### A-09: Surface boron oxide

**Check.** A second component near 192.5 eV is clearly resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** Oxide component clearly resolved.

### A-10: B 1s cannot distinguish compound from element

**Check.** Consistent with the fit label 'Elem B'. It means XPS here gives composition and cannot show that B and As form c-BAs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** Stated limitation: XPS does not identify the phase.

### A-11: No Ga in XPS survey

**Check.** No Ga 3d or 3p feature is visible. With a ~16 nm overlayer and Al Kα, this is what complete coverage gives. The survey shown stops at 200 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** No Ga peaks; substrate is covered.

### A-12: Coherent layer

**Check.** Absence of substrate signal shows coverage. It cannot show coherence (lattice registry), and a 15.5% mismatched film that the paper describes on p.5 as relaxed, tilted by 18° and nanocrystalline is not coherent in the epitaxial sense.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4-5
- **Would settle it:** Delete 'coherent'.
- **Summary:** Coverage is shown; coherence conflicts with the paper's own structural account.

### A-13: Ga 3d depth

**Check.** Kinetic energies with Al Kα are about 1468 eV (Ga 3d) and 1445 eV (As 3d), a 1.6% difference, so the escape depths are practically equal. 'Greater' is formally true and adds no evidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p.3
- **Would settle it:** State that the two depths are nearly equal.
- **Summary:** The depth difference is about 1%.

## Group A summary

- Verdicts: 6 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
