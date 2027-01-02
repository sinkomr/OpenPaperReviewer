# Phase 3: Group C, Quantum oscillations

### C-01: Oscillations across angle

**Claim (verbatim).** "Both films exhibit clear SdH oscillations in the longitudinal resistivity over a wide angular range" (Results p. 7; Fig. 3a-b)

**Internal evidence.** Fig. 3b shows repeated features below about 12 T at all angles. In Fig. 3a features are weak, visible mainly in the low-field inset for θ = 0°; the derivative is shown for one orientation only. The text calls the ST oscillations relatively weak and broad.

**Literature.** 3D oscillations of SrTiO3 would also persist with angle [C-001].

**Alternatives.** Background curvature from linear magnetoresistance can mimic broad features.

**Standard practice.** Derivative or background-subtracted curves at every angle (P-5).

**Strongest reading.** Both samples show some oscillatory structure; it is clear in the 40 nm sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-d
- **Would settle it:** Oscillatory parts and spectra at all angles for both films.
- **Summary:** Oscillatory structure is clear for the 40 nm sample; for the 4 nm sample the main panel shows only weak features and no extracted angle series.

### C-02: Three-dimensional character

**Claim (verbatim).** "The persistence of SdH oscillations across multiple field orientations indicates that the corresponding Fermi surfaces possess substantial three-dimensional rather than two-dimensional character" (Results p. 7)

**Internal evidence.** No F(θ) is extracted. For the 40 nm sample, persistence of features with similar positions to θ = 0° indicates a non-2D source. For the ST sample, see the size estimate in B-06: a pocket of this kF in 4 nm would be quantized, so the source of in-plane features is probably not that film.

**Literature.** A 2D gas gives F ∝ 1/cos(tilt from normal); 3D SrTiO3 gives weak angle dependence [C-001].

**Alternatives.** 3D conduction in the substrate.

**Standard practice.** F(θ) with uncertainties (P-2).

**Strongest reading.** Whatever produces the features in the 40 nm sample is not strictly two-dimensional.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-b
- **Would settle it:** Frequency against angle with error bars.
- **Summary:** No frequency-versus-angle analysis is shown, and in-plane oscillations of a 3D pocket are geometrically implausible in the 4 nm film.

### C-03: ST effective mass

**Claim (verbatim).** "The fitting yields effective masses (m*) and Dingle temperatures (τq); the m* ≈ 0.70 m0 and τq ≈ 3.0 ± 0.3 K for the ST-CaNbO3 film" (Results p. 8; Fig. 3c)

**Internal evidence.** The paper says the temperature dependence of the ST film cannot give m*. In a single 0.4 K field sweep the LK amplitude is R_T R_D with R_T = X/sinh X, X = 14.69 m*T/(m0 B), R_D = exp(-14.69 m* T_D/(m0 B)). For m* = 0.70, X = 4.1 T/B, so R_T varies little. Recomputed over 1/B = 0.033-0.33 T⁻¹ with the overall amplitude free, the damping of (0.70 m0, 3.0 K) is reproduced to within about 4% by (0.35, 6.1 K), 9% by (1.4, 1.4 K) and 11% by (1.8, 1.0 K). The fit shows one dip and one bump. Also the symbol τq is used for a Dingle temperature in K; the µq values do follow from these T_D (1.0×10³ cm²/Vs recomputed).

**Literature.** Dilute SrTiO3 has m* ≈ 1.8 m0 [C-002], inside the range the fit cannot exclude to within about 11%.

**Alternatives.** Any (m*, T_D) pair along the degeneracy.

**Standard practice.** Mass from the temperature dependence (P-11).

**Strongest reading.** The product m*·T_D ≈ 2 K·m0 is roughly what the field envelope constrains, if the LK model applies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c; paper: p. 8
- **Would settle it:** Temperature dependence of the ST oscillation amplitude, or a thicker strained sample with measurable amplitude.
- **Summary:** At one temperature the mass and Dingle temperature are degenerate, so the ST mass is not determined.

### C-04: RO effective mass

**Check.** The LK curve follows Δρ in Fig. 3d, and the amplitude decay of -d2ρ/dB2 is of the order expected for these values. The mass rests on Fig. S4, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Fig. S4 with raw temperature-dependent traces.
- **Summary:** The field fit describes Fig. 3d, but the temperature fits that fix the mass are not available.

### C-05: Fan-diagram intercepts

**Claim (verbatim).** "The resulting Landau fan diagrams (Figure S5) exhibit clear linear behavior with the intercept of the Landau fan diagram (φB/2 + ) to be 0.28 for the ST-CaNbO3 film and 0.57 for the RO-CaNbO3 film." (Results p. 8)

**Internal evidence.** Digitizing the -d2ρ/dB2 minima of Fig. 3c-d (±0.005 T⁻¹) and using N = F/B + γ with the paper's F. ST (F = 4.41 T): 1/B = 0.229, 0.476, 0.676 for N = 2, 3, 4 give γ = 0.99, 0.90, 1.02 (mean 0.97; free fit F = 4.46 T, γ = 0.95). RO (11.53 T): 1/B = 0.109, 0.195, 0.278, 0.366 for N = 2-5 give γ = 0.74, 0.75, 0.79, 0.78 (mean 0.77; free fit F = 11.7 T, γ = 0.73). Reading uncertainty in γ is about 0.02 (ST) and 0.06 (RO). Integer offsets cannot reconcile them. A second digitization in Phase 7 gave 0.98 and 0.81. The N = 5 label in Fig. 3c has no minimum: the trace ends while still falling.

**A reading that recovers the numbers.** If the indices are put on the *maxima* of -d2ρ/dB2 that follow the labelled minima, ST gives 0.57 (maxima at 0.291, 0.568, 0.795 T⁻¹) and RO 0.27-0.35, mean 0.30 (0.150, 0.235, 0.317): the text's two values with the films exchanged. The caption says "extrema"; the text and the labels' positions say minima. This is an inference, not something the paper states.

**Literature.** With minima of ρ indexed as integers, the model of Wang et al. [C-005] (peaks integer, phase -1/8 or -5/8 for electrons) translates to about 0.375/0.875 (electron, non-trivial/trivial) and 0.625/0.125 (hole); this translation is the review's own.

**Alternatives.** The exchange-and-maxima reading above; or Fig. S5 may use other data, another angle or another background. None is stated.

**Standard practice.** Show the indexed points and fit with uncertainty (P-12).

**Strongest reading.** The plotted minima are periodic in 1/B with the quoted frequencies.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c-d; C-005
- **Would settle it:** Fig. S5 with the tabulated minima positions, angle and fitting procedure, reconciled with Fig. 3c-d.
- **Summary:** The plotted minima give intercepts near 0.97 and 0.77, not 0.28 and 0.57; the latter resemble maxima-indexed values with the films exchanged.

### C-06: Berry phase

**Claim (verbatim).** "These nonzero intercepts are consistent with finite Berry-phase contributions associated with nontrivial electronic states." (Abstract; Results p. 8)

**Internal evidence.** No expected intercept for trivial or non-trivial states is given. In the intercept φB/2π + δ, δ = ±1/8 in 3D, so trivial carriers already give nonzero values. The plotted extrema do not fix the phase either: the field-dependent envelope moves derivative extrema away from those of the oscillation. Simulating -d2ρ/dB2 with the paper's own m*, T_D and F (3D LK, zero phase), its minima give an apparent intercept of 0.86-0.90 (ST) and 0.57-0.63 (RO) where undamped cosine minima would give 0.5.

**Literature.** Wang et al. [C-005] show the phase can be -1/8 or -5/8 depending on the Fermi energy even in a Dirac semimetal, and that index assignment matters.

**Alternatives.** Zeeman splitting, multiple frequencies, quantum-limit indices (N = 2-5 with F = 4.4 T lies at B < 4.4 T) and background subtraction shift intercepts.

**Standard practice.** Convention, uncertainty, comparison with both cases (P-12).

**Strongest reading.** An intercept was extracted from three or four minima; it does not discriminate.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3c-d; C-005
- **Would settle it:** Intercepts with uncertainties from oscillations spanning more periods, checked by a multi-temperature LK fit with free phase.
- **Summary:** Trivial carriers also give nonzero intercepts, damping shifts derivative extrema, no uncertainty or expected values are given, and the plotted minima disagree with the quoted values.

### C-07: SdH densities

**Check.** S = 2πeF/ħ gives 4.21×10⁻⁴ and 1.10×10⁻³ Å⁻²; kF³/3π² gives 5.24×10¹⁶ and 2.21×10¹⁷ cm⁻³. The spherical single-pocket assumption is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7-8
- **Summary:** The values recompute for a single spin-degenerate spherical pocket.

### C-08: Reproducibility

**Claim (verbatim).** "Consistent and reproducible results were obtained across multiple samples and measurement platforms." (Methods p. 13)

**Internal evidence.** Fig. 2c gives RO ρ ≈ 0.0127 µΩ·cm at 2.2 K; Fig. 3b (inset and dotted line, 400 mK) gives ≈0.05 µΩ·cm. ST is ≈0.019 against ≈0.016-0.02. Resistivity does not rise fourfold between 2.2 K and 0.4 K in ordinary metals. No sample count is given.

**Literature.** -

**Alternatives.** A different piece or cooldown, a change of contact configuration, or an error of scale.

**Standard practice.** State which sample each figure shows and show replicates (P-9).

**Strongest reading.** The ST value agrees between the two set-ups.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; paper: Fig. 3b
- **Would settle it:** A statement of which samples are in Figs. 2c and 3b and replicate data.
- **Summary:** No replicate is shown, and the two figures that show the RO zero-field resistivity differ by about a factor of four.

### C-09: Match of frequencies

**Claim (verbatim).** "The close correspondence between the measured oscillation frequencies and the calculated small Fermi pockets supports a connection between the observed quantum oscillations and electronic states near the predicted symmetry-protected band degeneracies." (Results p. 10)

**Internal evidence.** ST: no small orbit at the nominal Fermi level; a +220 meV shift gives 4.37 T. With m* = 0.7 m0 the frequency changes by about m*/(ħe) ≈ 6 T per meV, while the measured pocket has E_F = ħeF/m* ≈ 0.7 meV, so a free shift over hundreds of meV can produce almost any small frequency. RO: 10.2 vs 11.53 T (12%), shift not stated, pocket not shown in Fig. 4d.

**Literature.** Dilute SrTiO3 gives frequencies of the same order [C-002].

**Alternatives.** Accidental match; substrate pocket.

**Standard practice.** Independent justification of the shift; predicted F(θ) and masses against data (P-14).

**Strongest reading.** The calculation contains small pockets near band degeneracies at some chemical potential.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: p. 9-10; paper: Fig. 4
- **Would settle it:** Calculated F(θ) and cyclotron masses at a chemical potential fixed independently (e.g. by ARPES), compared with measurement.
- **Summary:** One match was obtained by choosing the chemical potential, and neither is tested by angle dependence.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-06, C-09
- Registry changes made in this phase: none
