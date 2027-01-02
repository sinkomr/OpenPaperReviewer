# 03 Scrutiny, group D: Double dichroism

### D-01: Double difference isolates the helicity-odd response

**Claim (verbatim).** "This doubly differential observable removes the equilibrium dichroism and other pump-helicity-independent contributions, isolating the helicity-odd response." (p. 8; p. 12)

**Internal evidence.** The algebra removes terms identical in both runs. The runs are separate, and the static dichroism saturates the colour scale below the Dirac energy, so a small shift in k, energy or normalisation between them leaves a residue of the static signal that looks helicity-odd. The zero crossings of the lower lobes differ by about 0.01 Å⁻¹ between Fig. 2b and 2c. Re-centring each map in k on its own crossing does not remove the difference, so a rigid k shift is not the whole of it; energy, intensity and other changes are unbounded.

**Literature.** Kim et al. use the same construction and test it against time delay and fluence [C-002].

**Alternatives.** Residual static dichroism; drift; space-charge shift.

**Standard practice.** The same subtraction at negative delay, which should be zero (P-3, P-11).

**Strongest reading.** The double difference removes equilibrium terms to the extent that the two acquisitions are identical.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; C-002
- **Would settle it:** The double difference at negative delay on the same scale as Fig. 3a.
- **Summary:** True for ideal identical acquisitions; the equilibrium dichroism is large and no stability check is shown.

### D-02: Double dichroism is positive just above the Dirac energy

**Claim (verbatim).** "the measured DD signal is positive above the Dirac energy" (p. 12, Fig. 3a-c)

**Internal evidence.** Fig. 2c minus 2b is positive near k_y = 0 at −0.42 to −0.35 eV, agreeing in sign with Fig. 3a. Fig. 3a is exactly zero above about −0.1 eV although Fig. 2 has signal and noise up to +0.5 eV, and it is mirror-symmetric in k_y to within rounding. The paper describes no mask or symmetrization.

**Literature.** None needed.

**Alternatives.** As for C-02.

**Standard practice.** Describe the processing and show the unprocessed difference (P-5).

**Strongest reading.** The σ−−σ+ difference is positive near k_y = 0 just above the Dirac energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; Fig. 3a
- **Would settle it:** The unprocessed difference map with uncertainties.
- **Summary:** Positive near −0.4 eV in both figures; its size above the noise is not given.

### D-03: Double dichroism reverses sign across the Dirac energy

**Claim (verbatim).** "extract a double- dichroism that reverses sign across the Dirac point" (p. 5; abstract; Fig. 3a-b)

**Internal evidence.** Fig. 3 is stated to be the difference of Fig. 2b and 2c. I recovered values from the images embedded in the PDF by matching each pixel to the colour bar. At |k_y| < 0.03 Å⁻¹, σ−−σ+ from Fig. 2 against Fig. 3a (both on ±1 scales): −0.42 to −0.35 eV, +0.89 against +0.67; −0.58 to −0.50 eV, +0.48 against −0.31; −0.73 to −0.66 eV, +0.42 against −1.0. At −0.58 to −0.50 eV, about three quarters of the pixel pairs within |k_y| < 0.03 are unsaturated, and every unsaturated pixel there is positive. Saturation therefore does not explain the window. The sign also holds when each map is re-centred in k on its own zero crossing, or one is shifted by ±0.1 eV. Below −0.6 eV saturation hides much of Fig. 2. The other sign convention, σ+−σ−, would contradict the upper lobe instead. As a check of the method, the calculated maps 2e,f give the reversal that Fig. 3d shows. Fig. 3a is also exactly mirror-symmetric, smooth and zero away from a central column, unlike any difference of the Fig. 2 maps; no processing is described. p. 10 itself says the light-induced feature has one sign across the Dirac energy (C-05).

**Literature.** The sign change is what Floquet theory predicts [C-001]; that is not evidence that it was measured.

**Alternatives.** Unlabelled, possibly different colour scales in 2b and 2c (a ratio above 3 would be needed); an undisclosed step, such as a different normalisation or background subtraction, between Fig. 2 and Fig. 3; figures made from different data versions.

**Standard practice.** State every step from the Fig. 2 arrays to Fig. 3 (P-5, P-6, P-9).

**Strongest reading.** The helicity difference is positive near the Dirac energy. A reversal below it is not shown by the data of Fig. 2.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; Fig. 3a; p. 10
- **Would settle it:** The numerical arrays behind Figs. 2b, 2c and 3a with the processing script.
- **Summary:** The difference of the plotted Fig. 2b and 2c keeps its sign below the Dirac energy, where Fig. 3a is negative.

### D-04: The EDC confirms the reversal

**Claim (verbatim).** "The corresponding energy distribution curve (EDC), extracted at the Dirac momentum (Fig. 3c), further confirms this sign reversal of DD across the Dirac energy." (p. 12, Fig. 3c)

**Internal evidence.** Fig. 3c is the column of Fig. 3a at k_D and inherits whatever produced that array (D-03). It is not a second measurement. The double-Gaussian fit has no uncertainties, and how k_D was fixed is not said.

**Literature.** None needed.

**Alternatives.** As for D-03.

**Standard practice.** An EDC from the unprocessed helicity maps with error bars (P-10).

**Strongest reading.** The plotted Fig. 3c agrees with the plotted Fig. 3a.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Fig. 3a,c
- **Would settle it:** EDCs of each helicity map from the counts, with uncertainties.
- **Summary:** The EDC is a cut through the same processed array, so it adds no independent support.

### D-05: Quantitative agreement with ab initio theory

**Claim (verbatim).** "extract a double- dichroism that reverses sign across the Dirac point, in quantitative agreement with ab initio calculations." (p. 5; p. 12; Fig. 3)

**Internal evidence.** Read from Fig. 3c and 3f: positive maximum +0.30±0.02 at −0.38±0.03 eV (measured), +0.42±0.02 at −0.40±0.02 eV (calculated); negative minimum −1.0 at −0.85±0.05 eV (measured), −1.0 at −0.62±0.02 eV (calculated). The lower lobe is displaced by about 0.23 eV and is much broader. The calculated map follows the bands, with features at |k_y| ≈ 0.1-0.25 Å⁻¹ and above 0 eV; the measured map is a central column extending to −1.5 eV. No goodness of fit, scale factor or metric is given. The correlation quoted in Fig. S7 compares two calculations, not data with theory. Both rows are normalised separately, so amplitudes are not compared.

**Literature.** None needed.

**Alternatives.** Resolution broadening could widen features but is not applied or stated, and would not move the lower minimum by this amount without a model showing it.

**Standard practice.** Convolve theory with the resolution and compare amplitudes in the same units (P-9, P-12).

**Strongest reading.** In the plotted figures, both measured and calculated double dichroism are positive just above and negative below the Dirac energy near k = 0. The measured negative sign is itself disputed in D-03.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c,f
- **Would settle it:** A resolution-convolved calculation overlaid on the data in absolute asymmetry units with a residual.
- **Summary:** Only the signs near k = 0 in the plotted maps agree; shapes, peak energies and widths differ.

### D-06: No large trivial gap in the samples

**Claim (verbatim).** "Neither behavior is observed in our experimental data, suggesting that our samples do not lie in the regime of such a large trivial gap." (Supplementary Information, p. 38, Fig. S5)

**Internal evidence.** The argument uses the absence of a region of vanishing signal in the measured double dichroism. The measured map has a broad, processed column with none of the calculated structure (D-05), so its failure to show a narrow vanishing region does not bound the gap. Near the Dirac energy Fig. 3a does pass through zero. One sample is named; 'our samples' is not explained.

**Literature.** About 0.26 eV has been reported for monolayer graphene on SiC(0001) [C-003], close to the 240 meV case the paper argues against; it is debated.

**Alternatives.** A large substrate gap with a dichroism from another origin.

**Standard practice.** Measure the gap directly on this sample (P-16).

**Strongest reading.** The paper's data do not determine the equilibrium gap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; Fig. 3; C-003
- **Would settle it:** A direct equilibrium gap measurement on this sample.
- **Summary:** The data cannot resolve the difference, and the literature gap for this substrate is as large as the excluded case.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
