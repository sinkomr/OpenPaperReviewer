# Phase 3: Group C, Polarised neutron reflectometry

### C-01: Spin asymmetry stable to 250 °C

**Check.** The as-grown fit follows the data through 200 °C within errors, and 250 °C looks similar at low Q.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The as-grown fit follows the data through 200 °C within errors, and 250 °C looks similar at low Q.

### C-02: Magnetic profile changed

**Claim (verbatim).** "due to the SA changing in shape we can deduce the magnetic profile must have changed due to annealing." (Sec. 3.2, p. 3)

**Internal evidence.** Spin asymmetry differs beyond errors at low Q peaks (0.03 and 0.045 Å⁻¹). SA depends on the nuclear profile as well as the magnetic one.

**Literature.** Standard reflectometry.

**Alternatives.** Nuclear changes (oxidation, intermixing), suggested by the XRR peak (B-06).

**Standard practice.** R+ and R- are not shown, so the separation cannot be checked.

**Strongest reading.** The depth profile changed at 350 °C, at least magnetically given the Ms increase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** Compare R+ and R- (not only SA) against models with fixed and free nuclear profiles.
- **Summary:** The data show the sample profile changed; spin asymmetry alone does not say whether the change is magnetic only.

### C-03: Top-layer magnetism lost

**Claim (verbatim).** "correspond to the loss of magnetism in the top CoB layer and is hence independent of any breakdown of the Bi2 Se3 ." (Sec. 3.2, p. 4)

**Internal evidence.** Fig. 3(b) peak heights (±0.1, axis units): top layer 0.55 at 20 °C against 1.8 for the middle layers, about 0.1 at 350 °C. The link between the Q ≈ 0.09 Å⁻¹ trough and the top layer is stated, not demonstrated by a sensitivity test; the fit has combined χ² = 6.8.

**Literature.** No outside source.

**Alternatives.** Other profile changes (for example in the bottom layer or in roughness) could produce a similar high-Q feature.

**Standard practice.** Model-comparison is the usual demonstration (P-8).

**Strongest reading.** Within the fitted model, the top layer has lost most of its remaining moment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Fit uncertainties for the top and bottom layer moments, with alternative models.
- **Summary:** The fitted top layer falls to near zero, from a value already about 30 % of the middle layers; independence from the Bi2Se3 is argued from position only.

### C-04: Oxidation

**Claim (verbatim).** "This is instead attributed to oxidation due to the rough vacuum used and is easily avoided either by annealing under a cleaner vacuum" (Sec. 3.2, p. 4)

**Internal evidence.** The nuclear profile was held common to both states, so the fit cannot register an oxide forming on annealing. The remedy is untested.

**Literature.** No outside source.

**Alternatives.** Intermixing of the top CoB with the Ru cap, or growth-related weakness of the top layer (already low as grown).

**Standard practice.** A mechanism with a proposed cure needs a test of the cure (P-6).

**Strongest reading.** Oxidation is a reasonable hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2; Sec. S1.2
- **Would settle it:** Anneal in UHV or inert gas, or XPS depth profile after annealing.
- **Summary:** No chemical probe, no fitted nuclear change and no anneal in cleaner vacuum is shown.

### C-05: Interface sharpening

**Claim (verbatim).** "can be attributed to a sharpening of the magnetic interface in the magnetic slab model with the modelled magnetic interfacial roughness, σM collapsing from 5.0 to 0.1 Å." (Sec. 3.2, p. 4)

**Internal evidence.** At Q > 0.1 Å⁻¹ the 350 °C error bars in Fig. 3(a) span roughly ±0.3 to ±1 in SA. The paper itself says sub-ångström values are unphysical. The 20 °C magnetic profile dips to about -0.3 between layers, a negative moment in Pt/Ru that is not discussed and suggests the roughness parametrisation is strained.

**Literature.** Reporting advice for Bayesian reflectometry asks for priors and posteriors [C-011].

**Alternatives.** Correlation of σM with layer moments and thickness, compensation for a nuclear change that was not allowed (B-06), or a parameter running to its bound.

**Standard practice.** Priors, posteriors and goodness of fit per data set are expected (P-8).

**Strongest reading.** The 350 °C data prefer, within this model, a narrower magnetic profile; its value is not established. The paper itself warns about the absolute value (Sec. 3.2, p. 4), and neither the abstract nor Sec. 4 uses the sharpening (Minor).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b); Sec. S1.2; C-011
- **Would settle it:** Posterior distributions and priors for σM, and a fit with free nuclear profiles; show whether σM = 0.1 Å is at a bound.
- **Summary:** It rests on data with very large errors above 0.1 Å⁻¹, a fit with χ² ≈ 6.8 and a shared nuclear profile, and no posterior or bounds are given.

### C-06: Bottom layer gains moment

**Claim (verbatim).** "the bottom layer can be seen to increase in magnetisation showing resilience against any Se diffusion." (Sec. 3.2, p. 4, Fig. 3(b))

**Internal evidence.** Peak height is not moment when widths change: the middle-layer heights rise by about 1.86 while the stack total rises by only 1.21-1.31. The bottom-to-middle ratio goes from about 0.67 to 0.60, so the bottom layer is weaker than the middle ones before and after.

**Literature.** The cited diffusion-barrier works were read at abstract level only [C-003], [C-012], [C-013].

**Alternatives.** Recovery of an initially weak layer by CoB or interface rearrangement, alongside some Se ingress.

**Standard practice.** Per-layer integrals with errors (P-8).

**Strongest reading.** The bottom layer remains ferromagnetic after 350 °C and did not lose moment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Integrated moment per layer with posterior uncertainties at both states.
- **Summary:** Its peak rises from about 1.2 to 2.0, yet stays near 60-67 % of the middle layers; no integrated moment or uncertainty is given.

### C-07: PNR and SQUID agree

**Claim (verbatim).** "Both SQUID-VSM and PNR agree on a 21 ± 3% increase to Ms as averaged over the entire stack" (Sec. 3.2, p. 4)

**Internal evidence.** Plotted PNR values: 590 ± 70 and 730 ± 65 emu/cc, ratio 1.24; uncorrelated errors give ±0.18 (correlation in a co-fit could reduce this). SQUID ratios are 1.16-1.22 and the text quotes 20 ± 5 % for SQUID alone.

**Literature.** No outside source needed.

**Alternatives.** Not applicable.

**Standard practice.** A goodness of fit of 6.8 means parameter errors are probably underestimated (P-8).

**Strongest reading.** SQUID and PNR both show Ms up by about 20 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b); Sec. 3.1
- **Would settle it:** State how 21 ± 3 % was computed, including correlation between the two fitted states.
- **Summary:** Both show an increase of roughly 20 %, but the ±3 % is not supported by the plotted errors or by SQUID’s own ±5 %.

### C-08: Increase without top layer

**Claim (verbatim).** "In disregarding the oxidised upper layer in the slab model fit, this rises to a total 31 ± 4% increase in Ms ." (Sec. 3.2, p. 4)

**Internal evidence.** Neither the per-layer moments nor the normalising thickness for this figure is stated, so it cannot be recomputed. The ±4 % comes from the same fit as C-07.

**Literature.** No outside source.

**Alternatives.** Not applicable.

**Standard practice.** Derived values need inputs (P-5).

**Strongest reading.** Excluding the weakened top layer raises the fitted fractional increase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2; Sec. S1.2
- **Would settle it:** Give the per-layer integrals and the thickness used for normalisation.
- **Summary:** A larger increase without the top layer is expected from the model; the quoted precision and the oxidation label are not supported.

### C-09: Conversion constant

**Claim (verbatim).** "α = 2.32 Å−2 T−1 is a conversion factor [40]." (Sec. 3.2, p. 4)

**Internal evidence.** Review calculation: neutron magnetic scattering length 2.695 fm per µB gives ρM = 2.9e-9 Å⁻² per emu/cm³, or 2.31e-6 Å⁻² per tesla of µ0M. The SLD axis in Fig. 3(b) also needs the 10⁻⁶.

**Literature.** No source needed.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The constant is right apart from the exponent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 3.2; Fig. 3(b)
- **Would settle it:** Print α = 2.32 × 10⁻⁶ Å⁻² T⁻¹.
- **Summary:** The value is 2.3 × 10⁻⁶ Å⁻² T⁻¹; the power of ten is missing.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-05, C-06
- Registry changes made in this phase: none
