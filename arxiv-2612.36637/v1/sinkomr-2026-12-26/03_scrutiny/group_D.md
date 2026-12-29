# Group D

### D-01: Model twist angle

**Check.** 4.8 nm would correspond to about 3.9° and a momentum mismatch 10 % smaller (effect in D-02).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Methods p. 19; Fig. 2c
- **Would settle it:** Recompute at the calibrated period.
- **Summary:** 4.41° reproduces the stated 4.3 nm period, which is not the period read from Fig. 2c.

### D-02: Momentum suppression in the flat region

**Claim (verbatim).** "Since the near field of the tip is spatially extended, it has little Fourier weight at this momentum" (Results, p. 5)

**Internal evidence.** ΔK = 4π/(3L). Assume a Gaussian near field exp(−r²/w²) (the paper does not define w); intensity at momentum q scales as exp(−q²w²/2). For L = 4.3 nm, q = 0.974 nm^-1: w = 1, 2, 3, 4.5, 6 nm give 0.62, 0.15, 0.014, 6.7×10^-5, 3.8×10^-8. At w = 4.5 nm, L = 4.8 nm gives 4.5×10^-4 and L = 8.3 nm (Fig. 1c) 0.076. The suppression is therefore exponentially sensitive to w and L. Methods state that w = 4.5 nm "fits Fig. 2f best while keeping the calculated emission of the flat region below the noise of Fig. 2e".

**Literature.** That twist-induced valley mismatch suppresses interlayer emission is established [C-007].

**Alternatives.** A narrower near field (atomic-scale protrusions on tips) would remove the suppression.

**Defence.** A nanocavity field several nanometres wide is physically plausible (a rough estimate of this review, √(tip radius × gap), gives 4 to 7 nm for radii of 20 to 50 nm and a 1 nm gap; no source was opened for it), the Methods (p. 19) state w openly, and the Results offer the mechanism as "a possible explanation". The statement stands with that caveat; the dependence on the fitted width is carried by D-03 and D-04.

**Strongest reading.** If the near field is several nanometres wide, the momentum mismatch strongly suppresses coupling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 5, 19
- **Would settle it:** Measure or calculate the tip near-field width independently and plot intensity against width.
- **Summary:** The valley mismatch is standard, but how little near-field weight exists at that momentum follows from a width fitted to the data.

### D-03: Calculated flat-region intensity below noise

**Claim (verbatim).** "the calculated intensity remains below the experimental noise level, even without quenching by the substrate" (Results, p. 5)

**Internal evidence.** The Results present the sub-noise intensity as an outcome, "even without quenching by the substrate". The Methods show it is imposed: w is chosen "while keeping the calculated emission of the flat region below the noise of Fig. 2e" (P-11).

**Defence.** The Methods disclose the condition, and w is also the best fit to Fig. 2f, so the calculation is a real consistency check: a width exists that satisfies both. The Results and Conclusion do not carry the disclosure.

**Alternatives.** Quenching or a weak tip plasmon would give the same null.

**Strongest reading.** There exists a width for which the model is compatible with both Fig. 2e and 2f.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods p. 19
- **Would settle it:** Fix w independently of Figs. 2e and 2f, then predict the flat-region intensity in counts.
- **Summary:** The flat-region intensity is below noise for the chosen width, but that was a condition for choosing it, so it is not a prediction.

### D-04: Distortions enhance emission by relaxing momentum constraints

**Claim (verbatim).** "Tight-binding calculations suggest that structural distortions can enhance excitonic emission by relaxing momentum constraints" (Abstract; Conclusion, p. 10; Results, p. 5)

**Internal evidence.** Abstract: "can enhance"; conclusion: the calculations "support momentum-dependent optical coupling as an origin of this contrast". The nanobubble is modelled by 0.5 Å extra separation and a random W displacement field with 11 to 22 nm wavelengths, neither measured. The measured bubbles are about 1 nm high (Fig. 2a), twenty times 0.5 Å, though where the separation occurs is unknown. Figure and theory details are in missing material, so the calculation itself could not be checked (P-11).

**Literature.** Momentum mismatch in twisted heterobilayers is established [C-007]; spin-flip and registry selection rules [C-003] add a further registry dependence not discussed for the contrast.

**Alternatives.** Reduced energy transfer to Au where the stack is lifted (distance dependence is steep), a different tip state, or defect emitters in bubbles. The paper lists the first and does not separate it.

**Standard practice.** P-5, P-11: fitted and predicted quantities are not separated in the Results.

**Defence.** The wording is hedged ("suggest", "can enhance", "a possible explanation", p. 5) and the paper says other factors may act too (p. 9). The calculated spectra that would show the enhancement are still not supplied, and the Conclusion goes further ("support ... as an origin").

**Strongest reading.** For a near-field width of a few nanometres and the assumed distortion, the model gives stronger tip coupling in distorted than in ordered regions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Conclusion; Methods p. 19
- **Would settle it:** A test that separates momentum relaxation from substrate decoupling, such as emission against spacer thickness or bubble height at fixed distortion, with w fixed independently.
- **Summary:** The model shows a possible mechanism under a fitted near-field width and an assumed distortion field; it does not test that this causes the observed contrast.

### D-05: Relative line intensities

**Check.** Not judged. Fitting two strengths to Fig. 2f limits what agreement could show.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; supplement
- **Would settle it:** Supply the comparison and state what is fitted.
- **Summary:** The calculated spectra are not supplied, and the line strengths are fitted to the same data.

### D-06: Spin-singlet and spin-flip assignment

**Claim (verbatim).** "The lower-energy feature is assigned to spin-conserving recombination of the lowest interlayer exciton, X0 , and the higher-energy feature to spin-flip recombination" (Results, p. 5)

**Internal evidence.** The paper calls this a possible interpretation. Splitting: 1.362 − 1.335 = 27 meV; kT at 9 K is 0.78 meV, so thermal population of the upper state is about e^-35 and hot emission is required. The orange spectrum of Fig. 2f shows 1.363 eV with no 1.335 eV line, which the paper does not discuss.

**Literature.** Yu et al. [C-003] support a bright spin-flip interlayer exciton with registry-dependent polarisation, not this assignment.

**Alternatives.** Two localized sites or traps with different energies; phonon or defect lines.

**Strongest reading.** A spin-flip partner is one candidate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; C-003
- **Would settle it:** Magnetic-field splitting or polarisation of the two lines.
- **Summary:** The two-line pattern is not shown to be a spin pair: the calculated splitting is too small and one spectrum has only the upper line.

### D-07: Small K-state weight at the tip

**Check.** Zhang et al. [C-006] and López et al. [C-004] state that states at K are poorly detected. The factor of about 1000 is in missing material and was not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-006
- **Summary:** Weak STS sensitivity to large-momentum K states is established, supporting Γ dominance.

### D-08: Model reproduces the onset shift

**Check.** The paper states that the larger measured shift includes a shoulder the model lacks, so agreement holds only for a 1–2 % threshold.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; supplement
- **Would settle it:** Supply calculated and measured spectra with one criterion.
- **Summary:** The calculated spectra are not supplied, and the onset criterion differs from the measured one.

### D-09: Flat-region exciton energy close to the bubble value

**Claim (verbatim).** "the interlayer exciton in the flat region is located only slightly below that in the nanobubble and has a similar binding energy" (Results, p. 9)

**Internal evidence.** The calculation leaves the K-valley band edges largely unchanged when the layers are separated (p. 7), which supports a small relative shift. The absolute position is an input: Methods put the lowest conduction state at K at the measured conduction onset of each region and set "the gap at K to the emission energy plus the calculated exciton binding energy of about 0.1 eV". No emission was measured in the flat area, and the energy used there is not stated. The claim is used to argue that the flat-region exciton is not simply below the detected range.

The flat-region STS gap is 1.31 eV. If, as the paper argues for the STS gap on p. 8, it exceeds the gap at K there, the exciton lies below about 1.21 eV (1.31 minus 0.1), at the lower end of Fig. 2e. If instead the K gap is the measured bubble emission energy plus 0.1 eV (about 1.36 to 1.46 eV), it exceeds the apparent gap, which would put the Γ valence state above K in the flat region; holes could then relax to Γ and the lowest exciton would be momentum-indirect. The paper discusses neither case. This reading uses the quoted onsets, with their uncertainties, and ignores the small Q to K conduction offset.

**Alternatives.** The flat-region exciton emits below 1.2 eV; holes relax to Γ.

**Strongest reading.** In the model, separating the layers moves the K-valley states little; where the flat-region exciton actually lies is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results pp. 7, 9; Methods pp. 19, 20; Fig. 2e; Fig. 3d
- **Would settle it:** State the flat-region input values and the calculated Γ and K positions, or measure flat-area emission with a detector reaching below 1.2 eV.
- **Summary:** The model supports a small relative shift of K states, but the absolute flat-region exciton energy is an unstated input that no measurement fixes.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
