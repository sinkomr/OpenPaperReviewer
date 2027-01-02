# 03 Scrutiny, group C: Pump-driven circular dichroism

### C-01: Linear pump leaves the dichroism unchanged

**Check.** Reading the colour values of Fig. 2a near k_y = 0 between −0.5 and −0.35 eV gives a mean of about −0.1 on a ±1 scale, against about −0.6 for σ+. No noise estimate or colour-scale values are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2a shows no clear extra feature near the Dirac energy.

### C-02: Circular pump adds a helicity-dependent feature near the Dirac point

**Claim (verbatim).** "circularly polarized pumping induces an additional dichroic contribution near the Dirac point, whose sign reverses with the pump helicity" (p. 9, Fig. 2b,c)

**Internal evidence.** The difference is real in the plotted maps. Reading Fig. 2's embedded images against the colour bar, for |k_y| < 0.03 Å⁻¹ at −0.42 to −0.35 eV, gives σ+ = −0.55, σ− = +0.34 (arbitrary ±1 scale). Fig. 2a (s pump) is near zero there. No count rates, noise estimate, repeat or scan order is given, and colour bars carry no numbers. The zero crossing of the saturated lower lobes sits about 0.01 Å⁻¹ apart between the σ+ and σ− maps (reading uncertainty about the same), so a momentum drift between runs is not excluded. A rigid k shift alone does not explain the difference: it remains (+0.96 at −0.42 to −0.35 eV) when each map is re-centred on its own crossing. No negative-delay map is shown, although the measurement is described as time-resolved.

**Literature.** Independent work finds time-resolved, delay-dependent double dichroism on another material [C-002] and a delay-dependent circular-drive gap in graphene [C-004]; both show the signal vanishing away from overlap. Neither is evidence about this data set.

**Alternatives.** Run-to-run drift of k, energy or intensity; pump-induced space charge or multiphoton electrons (the pump produces enough photoemission to image in PEEM); interference with laser-assisted photoemission, which depends on pump polarization [C-005]. The s-pump map argues against a helicity-independent heating cause but not against these helicity-dependent or drift causes.

**Standard practice.** Negative delay, delay trace, repeated and interleaved helicities, error bars (P-3, P-10, P-11).

**Strongest reading.** In one data set, the σ+ and σ− maps differ in sign close to the Dirac energy near k_y = 0, and an s-polarized pump shows no such feature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; Fig. S2; C-002
- **Would settle it:** Alternating-helicity acquisitions with negative-delay references, showing the feature only at overlap with a stated uncertainty.
- **Summary:** The two maps differ near the Dirac energy, but nothing shows the difference is pump-induced and reproducible.

### C-03: No helicity dependence at 1.6 mJ/cm2

**Claim (verbatim).** "Measurements at a lower pump fluence of 1.6 mJ/cm2 (Fig. S2) reveal no obvious helicity-dependent dichroic feature near the Dirac point, consistent with the reduced strength of the light-induced mass under weaker driving." (p. 9, Fig. S2)

**Internal evidence.** Fig. S2 shows no clear difference. The fluence ratio is 0.46, so a signal linear in the Floquet mass would fall to about half, not vanish. With no noise estimate a null at half amplitude does not distinguish a field-squared effect from any other that weakens with fluence, space charge included.

**Literature.** Theory expects the dichroism to grow with field, roughly linearly once heating is included [C-001].

**Alternatives.** Any pump-induced artefact also shrinks at low fluence.

**Standard practice.** Several fluences with amplitudes and uncertainties (P-13).

**Strongest reading.** No helicity-dependent feature is discernible at 1.6 mJ/cm².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; C-001
- **Would settle it:** The feature amplitude with error bars at three or more fluences.
- **Summary:** The null is shown, but without noise levels it is not a scaling test.

### C-04: Matrix elements redistribute spectral weight

**Check.** Fig. S3a and b differ strongly in the upper-to-lower cone intensity ratio.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown by the p- and s-polarized maps.

### C-05: Light-induced feature has a single sign

**Claim (verbatim).** "the light-induced dichroic contributions do not exhibit a direct sign reversal across the Dirac energy. Instead, they appear as a single-sign feature: positive (red) for σ − pumping and negative (blue) for σ + pumping." (pp. 9-10, Fig. 2b,c)

**Internal evidence.** At −0.42 to −0.35 eV the plotted σ+ is negative and σ− positive. σ−−σ+ keeps one sign down to about −0.6 eV, also when each map is re-centred on its own zero crossing, so the helicity-odd part shows no reversal, as the sentence says. Below about −0.45 eV the total σ− is negative, but the sentence concerns the light-induced part, and the s-pump map is itself negative at −0.55 eV. Relative to the s-pump map, σ+ stays negative; σ− is positive at −0.42 to −0.35 and −0.58 to −0.50 eV but negative between, with no noise estimate. The paper then says opposite signs 'will, however, become evident in the DD'; a difference of two maps cannot acquire a sign change they do not contain (D-03).

**Literature.** Not a literature question.

**Alternatives.** Below about −0.6 eV the lobes are saturated, so values there cannot be read.

**Standard practice.** Line cuts of each helicity map with uncertainties (P-9).

**Strongest reading.** The helicity difference keeps one sign down to about −0.6 eV. Per helicity, the single sign is clear just above about −0.45 eV and is not uniform for σ− below it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-c; p. 10
- **Would settle it:** Unsaturated EDCs at k_D for each pump helicity.
- **Summary:** The helicity difference keeps one sign; per helicity the single sign is not uniform lower down, with no noise estimate.

### C-06: Calculations reproduce the measured dichroism for all pumps

**Claim (verbatim).** "Our calculations capture this asymmetry (see Methods) and reproduce the measured CDAD for all three pump polarizations (Fig. 2d–f)." (p. 10, Fig. 2)

**Internal evidence.** The equilibrium-like lobes agree. In the calculated maps the difference f−e near k_y = 0 is +0.28 at −0.42 to −0.35 eV and −0.19 at −0.58 to −0.50 eV: it reverses. The same reading of the measured maps gives +0.89 and +0.48: it does not reverse. Relative to the s-pump panels, calculated σ+ also changes sign between these windows (−0.15, +0.16), while measured σ+ stays negative. The calculated maps therefore have the sign change of Fig. 3d and not the single sign the sentence says they capture. The calculation also has weaker extra features near the arrows than the measurement.

**Literature.** Not a literature question.

**Alternatives.** Unlabelled colour scales could differ between panels; a factor above 3 between b and c would be needed to change the measured sign at −0.55 eV.

**Standard practice.** Quantitative cuts of measured and calculated maps on one scale (P-9, P-14).

**Strongest reading.** The calculations reproduce the overall dichroism pattern and a small helicity-dependent change near the Dirac energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c,e,f
- **Would settle it:** EDCs of σ−−σ+ from measured and calculated CDAD, overlaid.
- **Summary:** Large lobes agree; the helicity difference below the Dirac energy has the opposite sign in the calculated maps.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
