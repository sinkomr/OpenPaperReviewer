# Group B: Texture inputs and homogenization models

### B-01: Texture evolution and fibre description

**Internal evidence.** Fig. 3 shows EBSD maps and Euler sections φ2 = 0°, 45°, 90° of the XRD-based ODFs on one colour scale (0 to 16 mrd). For RX the γ-fibre band at φ2 = 45° is strong. The FH sections are almost uniformly dark (low intensity, read ≲ 3 mrd), with faint features that could belong to α- and γ-fibres. The "clear evolution" is shown (morphology: pancake against equiaxed; texture intensity); the statement that the FH texture is "dominated by the γ-fibre, with weaker contributions from the α-fibre" cannot be read from these sections.

**Literature.** Cited [31], [3] (not opened, metadata only for [31]); that 70 %-rolled low-carbon steels show α- and γ-fibres is textbook, and RX with a strong γ-fibre is the usual IF-steel result.

**Alternatives.** None needed for a description.

**Standard practice.** Fibre plots (intensity along α- and γ-fibre) or pole figures, with the intensity range adapted to each state (P-18).

**Strongest reading.** RX has a strong γ-fibre texture and the microstructure changes from elongated to equiaxed; the FH texture is weak in the sections shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Fibre-intensity plots for the FH and RX ODFs.
- **Summary:** The RX γ-fibre and the morphology change are visible; the FH fibre composition is not readable from Fig. 3 on a shared scale.

### B-02: XRD ODFs chosen because they agreed better with the experiment

**Internal evidence.** Asserted on p. 5; no EBSD-based prediction, no difference between the two inputs and no ODF resolution is shown. The reasons offered (finer angular discretisation, larger grain population) are plausible. But an input was chosen from two options by its agreement with the quantity it is then used to predict, and the conclusion states that the experiments "were predicted well by models based on the measured crystallographic texture".

**Literature.** None cited.

**Alternatives.** The better agreement could come from a coincidence of the small differences between two noisy inputs (the whole test is at 0.3–0.5 %).

**Standard practice.** State the selection rule in advance, or show both predictions; C-STATISTICS item 3 (P-22), C-CONTROLS item 2 (P-7).

**Strongest reading.** The paper reports that XRD-based ODFs gave the better agreement of the two options tried; the size of the difference is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1 p. 5
- **Would settle it:** The Hill and FE predictions from the EBSD-based ODFs, in the same plot as Fig. 7.
- **Summary:** Selection of the input by agreement with the outcome is stated; the rejected predictions are not shown, so the size of the selection effect is unknown.

### B-03: Alloying neglected in the stiffness tensor

**Internal evidence.** Table 1 lists 0.32 wt % solutes (Mn 0.15, Ti 0.08, Al 0.047, Cr 0.027, Ni 0.012) and 0.07 wt % unlisted. Single-crystal constants are those of "pure cubic BCC iron" from Dever [13] (C-002; abstract opened: it reports the three independent constants of α-iron, 25–900 °C; the constants themselves were not read). No estimate of the effect of solutes, of the temperature of the constants, or of the scatter between published single-crystal data is given. For f ∝ √(C/ρ), a 1 % error in the effective C is a 0.5 % error in f. The test the paper makes (FE band 0.7 % wide, RX offset 0.3 %, FH recovery shift 0.8 %) is at the same level, so this uncertainty bears on how strongly "within the bounds" can be read. Density is corrected for alloying (7.856 against 7.874 g/cm³, −0.23 %), which acts on f by +0.11 %; the elastic effect of the same solutes is not.

**Literature.** [13] abstract only.

**Alternatives.** The agreement of RX (0.3 % above Hill) shows the combined error of this chain is at most a few tenths of a percent for that texture, which is a useful empirical bound; it is not a propagated uncertainty.

**Standard practice.** A stated uncertainty of the model input and its propagation to the prediction (P-3, P-4, P-26).

**Strongest reading.** Neglecting 0.3–0.4 wt % solutes is reasonable, but the resulting model uncertainty (probably a few tenths of a percent in f, reviewer's estimate from f ∝ √C) was not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1 p. 8, Table 1; C-002
- **Would settle it:** Propagate a stated spread of single-crystal constants (and solute effect) into f_ZGV and show it next to the FE band.
- **Summary:** Neglect is plausible and the RX agreement bounds the combined input error loosely; no uncertainty is propagated to the 0.3–0.8 % comparisons.

### B-04: FE bounds 0.7 % wide against 5 % for Voigt–Reuss

**Internal evidence.** Recomputed from Fig. 7 (read ±0.003): FH Voigt ≈ 2.857–2.862 and Reuss ≈ 2.713–2.722 give (2.86 − 2.72)/2.79 ≈ 5.0 %; RX Voigt ≈ 2.9, Reuss ≈ 2.757–2.773 give ≈ 5.0 %. FE band: FH at 90° 2.8085 − 2.788 = 0.0205 on 2.80 → 0.73 %; RX at 90° 2.859 − 2.842 = 0.017 on 2.85 → 0.6 %, at 0° (2.846 − 2.827)/2.836 = 0.67 %. The numbers agree with the text. Phase 7 re-read Fig. 7 at native image resolution (13 angles per panel, pixel positions against the tick marks): FE band 0.74–0.75 % (FH) and 0.62–0.63 % (RX); Voigt–Reuss 5.0–5.1 % (FH) and 4.7–4.85 % (RX); the figures above are within the reading error. The narrowing relative to Voigt–Reuss is the known property of the KUBC/SUBC bounds for a finite statistical volume element [C-009, abstract not opened]. The bounds are for an RVE of 2000 grains with an extrapolated mesh; their width depends on RVE size, which was not varied (P-28).

**Literature.** Concept as cited [11], [8] (metadata only).

**Alternatives.** None; this is a calculation.

**Standard practice.** Report RVE-size dependence (P-28); the paper reports one size.

**Strongest reading.** For this RVE size and this extrapolation, the FE band is ≈ 0.7 % and the Voigt–Reuss band ≈ 5 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7, Fig. 9, Fig. 10
- **Summary:** Widths recomputed from Fig. 7 give 0.6–0.75 % (FE) and 4.7–5.1 % (Voigt–Reuss), as stated.

### B-05: Extrapolation to infinite mesh and its validation

**Internal evidence.** Fig. 8 (read ±0.001): six levels of RCL 0.4–1.3 fall on straight lines; at α = 0° KUBC changes from 2.850 to 2.8455 (−0.16 %) and SUBC from 2.836 to 2.8275 (−0.30 %) when going from RCL 1.3 to 0. The extrapolation shifts the whole band down by ≈ 0.2–0.3 %, about the size of the experiment–Hill offset in RX. The text admits it is no proof of convergence, then argues that agreement with the experiment "supports the extrapolated predictions"; using the experiment to validate a numerical step is circular, because the experiment is what the numerics are then compared with. The direction is as expected for displacement-based elements (both bounds fall with refinement). With quadratic elements the observed linear dependence on RCL is empirical, not first-order theory, and grain-boundary discontinuities reduce the order; the extrapolation could be checked with a second-order fit or one finer mesh.

**Literature.** Richardson-type extrapolation [37] (C-008, metadata only).

**Alternatives.** A different order of extrapolation changes the bands by less than the 0.2–0.3 % shown, so the conclusions about bounds survive; the test against the experiment at the 0.3 % level does not.

**Standard practice.** Code and solution verification by observed order of convergence, independent of the experiment (P-27).

**Strongest reading.** The mesh dependence is small and regular over the range tested, and the extrapolated values are reasonable estimates to ≈ 0.1–0.2 %, as the paper itself says without a rigorous proof.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; Sec. 3.1.2 p. 8
- **Would settle it:** One finer mesh or a second-order fit showing the RCL = 0 values move by less than 0.1 %.
- **Summary:** Mesh dependence is regular and small; validating the extrapolation by agreement with the experiment is circular, though the paper states the limitation.

### B-06: Static models are sufficient

**Check.** The ZGV wavelength is of the order of 3–4 mm (k·h ≈ 1.7 for an isotropic steel plate with h ≈ 1 mm, by my calculation, so λ = 2πh/1.7 ≈ 3.7 mm) and RX grains are some tens of micrometres (Fig. 3, 100 µm bar), a ratio near 100, so dispersion from grain scattering is expected to be tiny; a static effective tensor is standard. The cited reason ("good agreement with experiments") is weaker than this length-scale argument, and the two together suffice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Wavelength ≈ 3–4 mm against grains of tens of micrometres justifies a static effective tensor; agreement with the data is consistent with it.

### B-07: Small, unvalidated influence of grain elongation in the FE model

**Check.** Fig. 10: stretch 3 against stretch 1 changes SUBC by ≈ +0.003 to +0.007 MHz mm and KUBC by ≈ 0 to +0.003 (0.1–0.25 %), a small difference, consistent with the claim. Sec. 4.2 states the effect "may therefore be smaller than the width of the present numerical bounds" and that a numerical anisotropy from the elongated mesh could not be excluded. The conclusion states both limits. The claim as written (indicated by the model; too small to validate) is a fair summary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stretch-3 against stretch-1 shifts the bands by 0.1–0.25 % (Fig. 10); the paper states it is unvalidated and may be a mesh artefact.

### B-08: Experimental angular variation is closer to the unstretched model

**Check.** Fig. 10 (read): peak-to-trough modulation of the recovered-FH experiment ≈ 0.012 MHz mm; stretch-1 SUBC/KUBC ≈ 0.0115/0.011; stretch-3 SUBC/KUBC ≈ 0.0145/0.014. By amplitude the data are closer to stretch 1. The absolute level of the data sits near the stretch-3 SUBC curve and the Hill curve, so "closer" holds for the angular variation only, as stated. The difference is of the order of the experimental scatter (≈ 0.003).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Modulation 0.012 against 0.011 (stretch 1) and 0.0145 (stretch 3) MHz mm, differences near the scatter.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04, B-05
- Registry changes made in this phase: none
