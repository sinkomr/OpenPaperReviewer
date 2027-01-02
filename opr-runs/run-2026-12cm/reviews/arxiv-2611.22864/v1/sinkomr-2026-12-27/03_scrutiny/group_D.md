# Group D

### D-01: Fit of the L scan

**Claim (verbatim).** "The data in Fig. 3(b) are fit to a sum of Gaussians in a bilayer envelope" (§4, p. 5; Eq. 1; Fig. 3(b))

**Internal evidence.** The printed green curve is reproduced by Eq. 1 with Li = 0…6, d/c = 0.0803 and w = 0.797 to within 1 count, confirming the form. Against the plotted error bars it has reduced χ² ≈ 2.4, with data systematically high between L = 3.5 and 3.95 (by about one error bar) and a maximum at L = 2.9 rather than 3.0. Amplitudes are not reported; L = 0 and 6 lie outside the measured range 0.5–5.5.

**Literature.** No outside work needed.

**Alternatives.** Eq. 1 has a free amplitude for every peak, so it can follow any peak ratios and is not a test of a bilayer model. Resolution and Lorentz factors, which vary with L, are not discussed.

**Standard practice.** Report amplitudes and χ² (P-2, P-14).

**Strongest reading.** Eq. 1 is a reasonable descriptive parametrisation of the scan.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), Eq. 1; digitized refit
- **Would settle it:** A table of fitted parameters and χ².
- **Summary:** The curve is as described, but it is a flexible parametrisation with an unreported fit quality.

### D-02: The "isolated bilayer" structure factor

**Claim (verbatim).** "we also plot a crude bilayer structure factor for an isolated bilayer, based on the Bmmb atomic positions" (§4, p. 5; Eq. 2; Fig. 3(b))

**Internal evidence.** Eq. 2 places the atoms' cross-section-weighted mean distance inside one sin². The red curve peaks at L = 2.91, which is sin²(2πL×0.0858); Eq. 2 as printed, with sin²(πL×0.0858), would peak near L = 5.8, so a factor of 2 is missing. The paper calls the curve crude and schematic.

**Literature.** Using the positions of Ref. [7]'s Bmmb CIF [C-001], Sr contributes zero and Fe almost nothing to (1 0 L) and (0 1 L), because they are not displaced; the superlattice intensity comes from oxygen. A structure factor summed over the atoms of one bilayer with those positions differs from the red curve and, fitted to the data with free scales for the two twins, gives reduced χ² ≈ 87. Ref. [7] states that these oxygen positions are not accurately determined, so this tests the published positions, not every possible bilayer.

**Alternatives.** The agreement of the red curve's maximum with the data may come from its construction rather than from the atomic arrangement.

**Standard practice.** A structure factor adds scattering amplitudes b exp(2πiQ·r), so only displaced atoms contribute to superlattice reflections; cross sections and mean positions do not enter this way (P-15).

**Strongest reading.** The red curve is an empirical sin² envelope with a period chosen from an average interatomic spacing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 2, Fig. 3(b); C-001
- **Would settle it:** A calculation of |Σ b exp(2πiQ·r)|² for one bilayer with the displacements used.
- **Summary:** Eq. 2 is not the structure factor of the Bmmb bilayer, and as printed it does not give the plotted curve.

### D-03: Ratios disagree with the Bmmb prediction

**Check.** Recomputed with b = 7.02, 9.54, 5.805 fm and Ref. [7]'s CIF [C-001]: |F|² for L = 1–5 is proportional to 0.4, 8.7, 2.3, 3.4, 0.4 (equal twins; resolution and Lorentz factors ignored). L = 2 is 2.6 to 3.8 times any other peak, whereas the data are strongest at L = 3. This assumes near-equal twins (45:55 in Ref. [7]); an imbalance near 88:12 would match L = 2 to L = 3 but still not the scan (reduced χ² ≈ 39 at the fitted width). Ref. [7] calls the oxygen positions inaccurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproduced by the reviewer's calculation.

### D-04: Not fully captured by the bilayer curve

**Check.** Fig. 3(b) shows the data far below the red curve on both flanks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the figure.

### D-05: Fitted d/c

**Claim (verbatim).** "The effective bilayer spacing d/c in the sin2 in Eq. 1 is 0.0803(6) in our fit" (§4, p. 5)

**Internal evidence.** The printed curve corresponds to d/c = 0.0803, so the value is reproduced. On the digitized data, the best value changes with the set of peaks included: about 0.072 (L = 1–5 or 0–5) to 0.088 (L = 1–6 or 0–6 with a free, implausibly large L = 6 amplitude).

**Literature.** No outside work needed.

**Alternatives.** d/c is strongly correlated with the amplitudes of the outermost peaks.

**Standard practice.** Quote the model dependence with the statistical error (P-3).

**Strongest reading.** d/c is 0.0803 for one choice of fit; the data fix it only to about ±0.008.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** digitized refit of Fig. 3(b)
- **Would settle it:** A fit with amplitudes constrained by a structural model.
- **Summary:** The uncertainty 0.0006 omits a model dependence an order of magnitude larger.

### D-06: Minor fine-tuning of the bilayer structure

**Claim (verbatim).** "… the effective d/c calculated from the published structure in Eq. 2 is 0.0858, suggesting that the structure within a bilayer could likely still use some minor fine-tuning." (§4, p. 5)

**Internal evidence.** The inference compares 0.0803 with 0.0858. In the reviewer's fits, holding d/c = 0.0858 in Eq. 1 with seven peaks describes the data no worse (reduced χ² 2.3) than the printed curve (2.4), although only with an implausibly large L = 6 amplitude.

**Literature.** Ref. [7] says the oxygen positions could not be accurately determined [C-001].

**Alternatives.** The larger disagreement is in the peak ratios: for near-equal twins the predicted L = 2 to L = 3 ratio is about 3.8, while the fitted data give about 0.5. That is not a minor adjustment. A strong twin imbalance would change the ratio, but the paper reports none.

**Standard practice.** Refine oxygen displacements against the intensities (P-15).

**Strongest reading.** The published atomic positions do not reproduce the neutron L dependence and need revision of unknown size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4; C-001; digitized refit
- **Would settle it:** A structural refinement of the superlattice intensities.
- **Summary:** The two d/c values do not establish the size of the needed correction, which the ratios suggest is not minor.

### D-07: Bilayer description better than Bmmb Bragg intensities

**Claim (verbatim).** "The L-dependence of the peak intensity is better described by the structure factor of an isolated bilayer than by the Bragg intensities expected from the Bmmb crystal structure." (§5, p. 5; §4, p. 5)

**Internal evidence.** No Bmmb Bragg-intensity curve is shown. The curves shown are Eq. 2 and Eq. 1 (free amplitude for each peak). §4 says the ratios follow neither the Bmmb prediction nor, fully, the bilayer curve.

**Literature.** With Ref. [7]'s positions [C-001] and the peak width of the paper's own fit, the reviewer's reduced χ² values are: near-equal twins (Ref. [7] gives 45:55 for its x-ray crystal), Bmmb Bragg peaks about 160–190, one bilayer from the same positions about 87, the red curve 76 as drawn (22 rescaled). So for near-equal twins the bilayer forms are closer to the data. With the Bragg width also freed, Bragg peaks reach about 94–102, at twice the measured width. With the twin ratio free (best about 88:12) Bragg peaks give about 39, better than the computed bilayer. Eq. 1 gives 2.4.

**Alternatives.** The neutron crystal's twin populations are not reported, and the ranking depends on them. The oxygen positions used are poorly determined [C-001]; a model with other displacements could change both numbers. Resolution and Lorentz factors were not modelled by the reviewer.

**Standard practice.** Compare like with like: both models from one set of atomic positions, same number of free parameters (P-8, P-15).

**Strongest reading.** For near-equal twins, an isolated-bilayer form misses the data by less than the published Bmmb Bragg intensities do; neither describes the scan.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), §5; C-001; digitized refit
- **Would settle it:** Fits of a correctly computed bilayer structure factor and of Bragg intensities with refined displacements and a measured twin ratio.
- **Summary:** Holds as a relative ranking for near-equal twins only; neither model describes the scan, and no Bragg curve is shown.

### D-08: What the envelope implies about frustration

**Claim (verbatim).** "That this L scan is better described by an approximate bilayer structure factor … reinforces the conclusion that the structural order is strongly frustrated and has an extremely short correlation length along c." (§4, p. 5)

**Internal evidence.** The argument is that the scan is better described by the approximate envelope than by the Bragg intensities.

**Literature.** Ref. [7] attributes short c-axis correlation to frustration on the basis of widths [C-001].

**Alternatives.** A wrong set of oxygen positions would make both models fail, whatever the stacking, and the ranking of the two depends on the unreported twin populations (claim D-07). Short correlation is shown by the widths (claim C-03), not by the envelope.

**Standard practice.** Base correlation statements on widths (P-8).

**Strongest reading.** Short c-axis correlation is established by the peak widths.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4
- **Would settle it:** The like-for-like comparison of D-07 with a model that fits.
- **Summary:** The envelope comparison does not add evidence for short correlation; the widths already carry it.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-07
- Registry changes made in this phase: none
