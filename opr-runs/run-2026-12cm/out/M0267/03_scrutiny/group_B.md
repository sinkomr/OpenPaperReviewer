# Group B: Lamella structure and symmetry

### B-01: Two regions with different FFTs

**Check.** Figs. 2c,d and S6c,f show the half-order spots in region 1 and not (or far weaker) in region 2; a second region pair in Fig. S3c,d agrees. This establishes that the two regions differ in projected periodicity, not which structure region 2 has.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The half-order reflections marked in Fig. S6 are strong in region 1 and weak or absent in region 2.

### B-02: Dy-Dy bond angle and lattice rotation

**Check.** The alternating pattern of about ±7° is visible in Fig. 2f and S2c and matches ±24 pm antiparallel shifts over a ~0.41 nm spacing (atan(48/410) = 6.7°). The uniform -1.6° offset in region 2 is within what image rotation or shear could give, but the claim here is the region 1 angle and its decay.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The alternating angle and its disappearance are plain in Figs. 2f and S2c.

### B-03: Tetragonality rises across the boundary

**Claim (verbatim).** "the lattice tetragonality is increased from bp/cp ≈ 1.0253 to 1.0362, both of which are larger than the bulk value of 1.0" (Sec. 2.1, p. 6; Fig. 2g)

**Internal evidence.** The measured spacings are 4.09-4.24 Å. The paper's own bulk value is 3.954 Å (Fig. S12e), so the absolute scale is off by 3-7%. Phase 1, which the paper treats as Pnma-like and for which the bulk projection has bp/cp ≈ 1.00, gives 1.025. The step in bp from region 1 to region 2 is visible in the Fig. 2g points despite error bars of about ±0.01 nm, and a global scale or scan anisotropy would act on both regions alike.

**Literature.** Bulk DyScO3 has pseudocubic lengths 3.947 and 3.951 Å [C-001], so bp/cp = 0.999. Drift and scan distortion are known to make STEM lattice parameters unreliable unless corrected [C-005].

**Alternatives.** Scan distortion, drift or magnification anisotropy between the fast and slow scan directions would give this. No scan rotation, orthogonal-scan pair or bulk calibration is reported.

**Standard practice.** P-8: calibrate on a known region (SrTiO3 or thick DyScO3), acquire at two scan rotations, correct drift. (P-2, P-4, P-8)

**Strongest reading.** bp/cp is about 1% larger in region 2 than in region 1 of this image. That relative change holds; the absolute ratios, and both being above the bulk value, do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; paper: Fig. S12e; C-001; C-005
- **Would settle it:** Lattice parameters from orthogonal scan-rotation pairs or 4D-STEM/nanobeam diffraction, referenced to a thick region.
- **Summary:** The relative increase within one image holds; the absolute ratios, and their excess over bulk, carry calibration or distortion errors of a few percent.

### B-04: Bandgaps from EELS

**Claim (verbatim).** "the bandgap of Phase 1, phase boundary, and Phase 2 is Eg = 5.68, 6.09, and 5.87 eV" (Sec. 2.1, p. 7; Fig. 2h)

**Internal evidence.** The text says each value is where the fitted line meets the energy-loss axis. In Fig. 2h the values are where the line meets a horizontal dashed baseline at about 19-29 counts; extending the Phase 1 line to zero counts would give about 3 eV. All three spectra jump from zero to 20-30 counts near 1.5-2 eV, which points to truncated or imperfect zero-loss subtraction. No error bar, energy resolution or fit window is given.

**Literature.** The bulk gap of about 5.7-5.8 eV quoted by the paper agrees with the Phase 1 value.

**Alternatives.** The 0.4 eV spread between regions can come from the choice of baseline and fit window.

**Standard practice.** State background model and fit window; give uncertainties from repeat spectra. (P-2, P-4)

**Strongest reading.** All three regions show an onset in the 5.5-6 eV range above a residual background.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h; paper: Sec. 2.1, p. 7
- **Would settle it:** Refit with a stated background model and repeat spectra to give uncertainties.
- **Summary:** Onsets near 6 eV are plausible, but the fit reference differs from the text and no uncertainty is given.

### B-05: Wide gap preserved

**Check.** The Phase 2 spectrum has an onset of the same kind and energy range as Phase 1. That supports a wide gap in region 2; it does not depend on the label "FE".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Region 2 shows an EELS onset similar to region 1.

### B-06: Mechanical constraint drives the transition

**Claim (verbatim).** "the annihilation of mechanical constraint plays an important role in generating the spontaneous AFE-FE phase transition" (Sec. 2.1, p. 7; Fig. S3)

**Internal evidence.** Fig. S3 and its caption show a boundary between the uniform part and the thinner side of a lamella. No thickness, strain or bending is quantified for the comparison, and the main text says the FE phase "can hardly be generated" in flat specimens without numbers.

**Literature.** No cited work establishes this for DyScO3.

**Alternatives.** Differences in thickness, FIB damage, bending (the bend contours and irregular moiré in region 2 of Fig. 2b), mistilt and surface charge all change with the geometry.

**Standard practice.** A series of lamellae with measured thickness, curvature and tilt, with and without one-sided support. (P-3, P-7)

**Strongest reading.** Region 2 was seen in a wedge-shaped, thinner part of a lamella.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, p. 7; paper: Fig. S3
- **Would settle it:** Lamellae of equal thickness with and without lateral constraint, several each.
- **Summary:** One qualitative comparison of two differently shaped lamellae does not isolate mechanical constraint.

### B-07: Asymmetric Dy shifts in region 1

**Claim (verbatim).** "Dy atoms undergo asymmetric shifts along the bp axis, with δyDy-U ≈ 20.3 pm and δyDy-D ≈ −28.9 pm" (Sec. 2.1, p. 8; Fig. 3a-d)

**Internal evidence.** In Fig. 3d all five column pairs give the asymmetry. The mean offset is about -4 pm in y and -7.6 pm in z, with plotted error bars of about 5-10 pm. Bulk is ±24.0 pm. Both legend entries of Fig. 3d read δy; one should be δz. The displacement map in Fig. 3b has many irregular arrows. Fig. S4 simulates only perfect Pnma, on zone axis.

**Literature.** Small beam or specimen tilts shift apparent column positions; the effect is documented for ABF and is weaker but present for HAADF [C-004].

**Alternatives.** A uniform shift of one cation sublattice against another is what mistilt produces. Scan distortion can add to it. Neither is tested.

**Standard practice.** P-9: estimate tilt from the diffraction pattern, simulate tilted Pnma, repeat on several regions and thicknesses, including a thick reference that should give ±24 pm symmetric. (P-2, P-7, P-9)

**Strongest reading.** In this image the two antiparallel Dy shifts differ by about 9 pm in magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-004
- **Would settle it:** The same analysis on a thick reference area of the same lamella, with measured tilt.
- **Summary:** The offset appears in one image; a constant Dy-Sc offset from tilt or distortion is not excluded.

### B-08: Ferrielectric phase near 30 nm

**Claim (verbatim).** "as the bulk sample is thinned down to t ≈ 30 nm (Figure S5), the DyScO3 exhibits a FiE feature by breaking the inversion symmetry" (Sec. 2.1, p. 8)

**Internal evidence.** Fig. S5 gives one EELS thickness map (Phase 1 26.7 nm, Phase 2 25.0 nm). There is no thicker area showing symmetric shifts, so "thinned down to" is not demonstrated.

**Literature.** The earlier work cited by the paper puts the onset at a much smaller thickness [C-003].

**Alternatives.** Mistilt, FIB-damaged or charged surfaces, and flexoelectric response of a bent foil would each give a small polar offset.

**Standard practice.** Thickness series on one wedge with a symmetric thick reference. (P-3, P-7, P-9)

**Strongest reading.** One region about 27 nm thick shows an apparent small Dy offset and an SHG signal (measured on another lamella).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. S5; C-003
- **Would settle it:** Displacement maps at several measured thicknesses in one tilt-corrected wedge.
- **Summary:** No thickness series shows the feature appearing on thinning, and the asymmetry could be an imaging or surface effect.

### B-09: SHG shows a nonpolar-to-polar transition

**Claim (verbatim).** "The SHG signal indicates the occurrence of a nonpolar-to-polar transition (Figure 3e)" (Sec. 2.1, p. 8; Fig. 3e-g)

**Internal evidence.** Fig. 3e shows more signal from the lamella than from its surroundings, on a relative scale. No bulk crystal or thick lamella is measured, so no transition with thickness is observed. No excitation-power dependence, emission spectrum, or point-group fit function is given.

**Literature.** Not checked against a cited source; ref. 25 concerns PbZrO3 and electron microscopy.

**Alternatives.** Surface SHG (allowed at any interface), FIB-induced damage or charge at surfaces, strain gradients in a bent foil, and two-photon luminescence passing the detector.

**Standard practice.** P-12: quadratic power law, spectrum at 400 nm, same measurement on the thick crystal, tensor fit. (P-3, P-12)

**Strongest reading.** The thinned lamella gives a polarization-dependent nonlinear signal above its surroundings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e-g; paper: Sec. 5, p. 17
- **Would settle it:** SHG on thick and thinned parts of one crystal under identical conditions with power law and spectrum.
- **Summary:** One lamella with no reference, power law or spectrum cannot show bulk inversion breaking, let alone a transition.

### B-10: Two-lobe pattern as asymmetry

**Claim (verbatim).** "the two-lobe distribution (maxima near ~90° and ~270°) reveals an asymmetric feature of the crystal along this viewing direction" (Sec. 2.1, p. 8; Fig. 3f)

**Internal evidence.** Calculation: rotating the polarization by 180° flips the sign of the field E; the second-order polarization goes as E² and the detected intensity is unchanged, so I(φ) = I(φ + 180°) is automatic. The two lobes show only that the response is anisotropic in the plane.

**Literature.** Elementary property of second-harmonic generation; no source needed for the parity argument.

**Alternatives.** Any in-plane anisotropy, including from surfaces, gives two lobes.

**Standard practice.** Fit a stated tensor and compare point groups. (P-12)

**Strongest reading.** The SHG response is anisotropic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Would settle it:** A tensor fit that discriminates candidate point groups.
- **Summary:** At normal incidence the intensity repeats every 180° for any crystal, so two lobes say nothing about a polar sense.

### B-11: Collective polar Dy shifts in region 2

**Claim (verbatim).** "atomic-resolution HAADF image clearly reveals collective polar shifts of Dy atoms relative to Sc atoms along the diagonal direction of the projected pseudocubic unit cells" (Sec. 2.1, p. 8; Fig. 3h-j)

**Internal evidence.** The arrows in Fig. 3i are uniform and diagonal, with a stated magnitude of about 38 pm. Region 2 of Fig. 2b has bend contours and irregular moiré, so local tilt varies. Fig. S3 shows another boundary of the same kind (FFTs and bond pattern) but no displacement map; no tilt measurement is given.

**Literature.** Tilt displaces apparent column positions [C-004].

**Alternatives.** A specimen mistilt (which differs across a bent thin foil) gives a uniform sublattice offset. Its expected size was not simulated.

**Standard practice.** P-9: map tilt by nanobeam diffraction; simulate; show that the offset direction does not follow tilt. (P-7, P-9)

**Strongest reading.** Dy and Sc column centres in the imaged area of region 2 are offset uniformly along a diagonal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3i; paper: Fig. 2b; C-004
- **Would settle it:** Displacements in several domains or lamellae with independently measured tilt, or switching them in situ.
- **Summary:** Uniform diagonal offsets are seen in one image; that they are ferroelectric shifts rather than tilt effects is not shown.

### B-12: Region 2 is R3c-like

**Claim (verbatim).** "the structural and polarization features allow us to assign Phase 2 as an R3c-like phase" (Sec. 2.1, p. 9)

**Internal evidence.** Evidence: loss of half-order spots, diagonal Dy offsets, bp ≈ cp and an interaxial angle of about 87.4°. No measurement of the angle is shown. The image lattice parameters are not reliable at the percent level (B-03). No rhombohedral a-a-a- oxygen tilt signature is shown, and only one zone axis is used. The simulated R3c pattern (Fig. S6e) lacks the half-order spots, as would many structures without antiparallel Dy shifts.

**Literature.** Bulk Pbnm DyScO3 has a pseudocubic angle of 87.19° between the two axes perpendicular to the in-phase axis [C-001]; the other two angles are 90°. The reported 87.4° therefore matches the bulk orthorhombic distortion seen down the in-phase axis, far from a near-cubic rhombohedral cell.

**Alternatives.** Hypothesis: region 2 is Pnma/Pbnm with its in-phase axis along the beam (a different orientation domain, or a FIB or stress-induced reorientation). In that projection the two Dy layers overlap, the column centres do not zigzag and half-order contrast is weak. This reading does not by itself explain the diagonal Dy-Sc offset, which would need tilt (B-11). Other options: monoclinic or cubic-like damaged material.

**Standard practice.** Diffraction or imaging down at least a second zone axis, oxygen tilt pattern from ABF/iDPC, and simulations of the alternative Pnma orientation. (P-4, P-5, P-9)

**Strongest reading.** Region 2 lacks the region 1 antiparallel Dy pattern in this projection; its space group is undetermined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, pp. 8-9; paper: Fig. S6; C-001; C-004
- **Would settle it:** Tilt-series nanobeam or precession electron diffraction of region 2 to fix its space group and orientation.
- **Summary:** One projection, no sign of the R3c octahedral tilts, and an axis angle that matches bulk orthorhombic DyScO3.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-11, B-12
- Registry changes made in this phase: none
