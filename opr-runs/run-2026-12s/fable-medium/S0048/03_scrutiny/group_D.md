# Group D: Photoluminescence and electron-phonon coupling

The paper has no methods paragraph for photoluminescence: the excitation wavelength and power, the detector, and whether a bulk crystal or a flake was measured are not stated (P-8).

### D-01: PL bands and sub-peaks on cooling

**Check.** Fig. 5e (300 K) is fitted with two broad Gaussians; Fig. 5c (120 K) and 5b (40 K) show shoulders and resolved sub-peaks; the stack in Fig. S11 shows the structure emerging gradually on cooling, weak at 170 K, clear by 90 K and sharp at 4-30 K, where narrow lines appear at about 905, 909 and 913 nm. The description matches the figures. "Significantly enhanced below 150K" is qualitative; Fig. S11 has spectra at 120 and 170 K and none between.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. 5 and S11 show two broad bands at 300 K and progressively resolved sub-structure on cooling.

### D-02: Sudden enhancement of the Huang-Rhys factor

**Claim (verbatim).** "Figure 5(f) shows a sudden enhancement in Huang-Rhys factor S." (Sec. 5, p. 15)

**Internal evidence.** Fig. 5f plots S at 14 temperatures: 0.72-0.88 from 40 to 140 K and 0.23-0.38 from 170 to 300 K. The step lies between 140 and 170 K, with no point between; the label T* is on the 140 K point. S is defined as the intensity ratio I(0-1)/I(0-0) of two fitted Gaussians (p. 10). Three things limit what the plotted quantity means. (i) Above about 170 K the spectrum is one broad asymmetric band fitted with two Gaussians of about 60-90 nm width (Fig. 5e); nothing identifies these as a zero-phonon line and its first replica, which at lower temperature are about 20 nm apart. The step in S coincides with the temperature range where the spectra stop showing resolved structure (Fig. S11: 120 K against 170 K), that is, where the fitting model must change. (ii) Below 140 K, S is flat within its scatter (0.72-0.88) while the paper says the vibronic structure is "significantly enhanced"; the ratio therefore does not track the visible change. (iii) No uncertainties from the decomposition are given (P-3); the error bars drawn are smaller than the point-to-point scatter of 0.1.

**Literature.** The Franck-Condon relation is standard; the review cited for it describes the Huang-Rhys factor as the coupling strength for "absorption and emission involving localized defect or impurity centers" [C-008]. For CrPS4, [31] reports that the "excitonic emission bifurcates into fluorescence and phosphorescence depending on thickness, temperature, and defect density" [C-003], and the paper itself notes that fluorescence dominates above 130 K (p. 2). The full text of [31] is more specific: on cooling to 100 K "the broad PL band (denoted as F) at 1.13 eV almost disappeared, and a multi-peak band (denoted as P) emerged at ~1.3 eV", and a silicon detector records only a truncated part of the fluorescence band. The two fitted bands at high temperature may then belong to a different electronic transition from the low-temperature progression.

**Alternatives.** A change of the emitting state near 130-170 K; thermal broadening that merges the replicas so that a two-Gaussian fit redistributes intensity; a change of fit model. None is excluded (P-10, P-26).

**Standard practice.** One fitting model at all temperatures, with the zero-phonon energy and phonon energy constrained, and S from the whole progression.

**Strongest reading.** The ratio of the two leading fitted components changes from about 0.3 to about 0.8 between 170 and 140 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, c, e, f; Fig. S11; p. 2; p. 10; C-003
- **Would settle it:** Fits of every spectrum with one constrained Franck-Condon model (fixed phonon energy, common width law), with uncertainties, and time-resolved PL to identify the emitting state on each side of 150 K.
- **Summary:** A step in the fitted intensity ratio between 170 and 140 K is plotted, but above it the two components are not an identified zero-phonon line and replica, and a change of emitting state is not excluded.

### D-03: Vibronic progression shows stronger electron-phonon coupling around T*

**Claim (verbatim).** "The setting of vibrionic progression in photoluminescence spectra suggests the strengthening of electron-phonon coupling around T*." (Abstract, p. 1)

**Internal evidence.** Two observations are offered: the sub-structure that becomes visible on cooling (D-01) and the step in S (D-02). For the first, a progression becoming visible is what narrowing of each line with falling temperature produces at constant coupling strength: replicas 29 meV apart cannot be resolved once the lines are broader than that, and Fig. S11 shows a gradual sharpening from 170 K to 4 K, with the most abrupt change near and below TN, not a step at 120 K. Visibility of a progression is therefore not a measure of coupling strength. For the second, see D-02: the quantity plotted is not a Huang-Rhys factor on the high-temperature side in any demonstrated sense. In the Franck-Condon picture a larger S moves weight from the zero-phonon line into the replicas; between 140 K and 40 K, where the progression is resolved and S could be measured properly, S does not change beyond its scatter (0.72-0.88).

**Literature.** The temperature-dependent branching between fluorescence and phosphorescence reported in [31] [C-003] (full text: the multi-peak phosphorescence band replaces the fluorescence band on cooling to about 100 K, and is "negligible above 150 K") is an established ordinary explanation for a change in the PL band shape near 130-170 K in this material. The paper cites that work for the assignment and does not use it to test its own interpretation.

**Alternatives.** Thermal broadening; change of emitting state; reabsorption or Fano interference near the zero-phonon line, which the paper mentions through its citation of [55]. Nothing in the paper excludes them (P-7).

**Standard practice.** P-26; lifetime measurements; S from the full progression at temperatures where it is resolved.

**Strongest reading.** Below about 150 K the PL shows resolved sub-structure with a spacing of roughly 29 meV, and the fitted intensity ratio of the two leading components is larger below 140 K than above 170 K. The hedged word "suggests" is noted; the abstract's fifth sentence and the conclusion then treat the enhancement as a result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Fig. S11; p. 10; C-003
- **Would settle it:** S(T) from a constrained fit restricted to the range where the zero-phonon line is resolved, together with PL lifetimes across 100-200 K.
- **Summary:** Sub-structure appears on cooling and a fitted ratio steps between 170 and 140 K; thermal broadening and a change of emitting state are not excluded, so stronger coupling is not shown.

### D-04: The 29 meV spacing identifies the B4 mode

**Claim (verbatim).** "The energy spacing between the zero-phonon line and its subsequent replicas is ~29 meV, confirming that the octahedral shear vibrational mode (B4 Raman mode) primarily mediates this vibronic progression." (Sec. 6, p. 16)

**Internal evidence.** 29 meV × 8.0655 cm⁻¹/meV = 234 cm⁻¹, which equals the frequency of B4 (231 cm⁻¹ at 300 K in Table S1, 233.5 cm⁻¹ at low temperature in Fig. 2d). The conversion is right. The spacing carries no uncertainty (P-3). Read from the fitted components in Fig. 5c (120 K), successive spacings are about 29, 29, 27 and 24 meV; in Fig. 5b (40 K) they are about 32, 36 and 30 meV (± 4 meV from the ± 2 nm reading). A value of 29 ± 3 meV spans 210-258 cm⁻¹, which also contains A4 (215.3 cm⁻¹) and B5 (255 cm⁻¹). The discussion then writes the displacement as ΔQ = √6 m Δr, "where ∆𝑟 is the change in the Cr-S effective bond length" (p. 15), which is the coordinate of a symmetric breathing motion of six equivalent bonds, while B4 is listed as "Cr-S octahedra shearing" with B symmetry. A Franck-Condon progression in a displaced-oscillator picture, as drawn in Fig. 5d, is carried by a coordinate along which the equilibrium position shifts, which for a non-degenerate state is a totally symmetric one; the paper does not say how a B-symmetry shear mode would do this.

**Literature.** [31] reports an average spacing of about 32 meV for the same progression and associates it with a different mode, B7 at 256.6 cm⁻¹ [C-003] (full text).

**Alternatives.** A4 or B5; a mixture of modes giving an average spacing, which the unequal spacings suggest.

**Standard practice.** Spacing with uncertainty from a constrained fit, compared with all Raman modes within it.

**Strongest reading.** The mean spacing of the sub-peaks, about 29 meV at 120 K, is close to the B4 frequency and within a few meV of two other modes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, c; Table S1; Sec. 5 (p. 15); C-003
- **Would settle it:** The spacing with its uncertainty from a single constrained fit at several temperatures, and a symmetry argument or calculation for the coupling of B4 to the ²E → ⁴A₂ transition.
- **Summary:** 29 meV does equal the B4 frequency, but the spacing has no uncertainty, varies from 24 to 36 meV between components, and A4 and B5 lie within 3 meV.

### D-05: Earlier absorption work showed a similar enhancement of S

**Claim (verbatim).** "Earlier optical absorption studies showed a similar enhancement of S around T* [30]." (Sec. 5, p. 15)

**Internal evidence.** Asserted by citation. In the introduction the same reference is described differently, as showing "a change in the slope" of the temperature dependence of the absorption edge around 120-140 K (p. 2).

**Literature.** Only the abstract of [30] was read [C-006]. It describes optical properties "determined using photoconduction, absorption, photoreflectance, and photoacoustic spectroscopy" and does not mention a Huang-Rhys factor; an abstract would not be expected to. The full text was not reached.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Cannot be stated without the source.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 5 (p. 15); Sec. 1 (p. 2); C-006
- **Would settle it:** The passage of [30] that reports S against temperature.
- **Summary:** The cited paper's full text was not reached; its abstract does not mention a Huang-Rhys factor.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03 (F-01, F-02)
- Registry changes made in this phase: none
