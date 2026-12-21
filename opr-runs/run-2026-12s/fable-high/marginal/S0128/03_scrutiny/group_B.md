# Group B: Lock-in thermography of the Ettingshausen effect

### B-01: LIT gives a precise, isothermal S_xy

**Claim (verbatim).** "it enables the precise quantification of Sxy in isothermal condition, whereas the direct Nernst measurement for the bulk samples inevitably includes the parasitic contribution by the off-diagonal thermal conduction40 due to the anisotropic thermal conductivity41 or the thermal Hall effect42,43" (pp. 3–4)

**Internal evidence.** Fig. 3 shows the method working: H-odd amplitude and phase images, the frequency dependence and its fit. What the paper does not give is the step from A_odd^0Hz/j to S_xy. The text says "see Methods", and the Methods stop at Eqs. (3)–(6). A reconstruction with the relation used in the cited earlier work, Π = κΔT/(j_c L) with ΔT = 2A and j_c the sinusoidal amplitude (4/π times the square-wave amplitude) [C-003], gives S_xy = π κ A/(2 j t T) = π × 4.2 W m⁻¹ K⁻¹ × 4.4×10⁻⁹ K m² A⁻¹ / (2 × 1×10⁻³ m × 335 K) = 0.87×10⁻⁷ V K⁻¹, against −0.93×10⁻⁷ V K⁻¹ plotted at 335 K (Fig. 4a). The agreement suggests this is what was done, with a nominal 1 mm thickness, but other combinations of factors cannot be ruled out from the paper.

**Literature.** The technique and its conversion are established in refs. 10 and 13, which were read [C-002], [C-003]. In ref. 10 the heat-equation model is "an isolated bulk ferromagnet", justified "because the samples used for the LIT measurements are thermally isolated" [C-002]. Here the bars are glued to sapphire on a Cu stage; whether ΔT = 2A still holds depends on the thermal contact at the bottom face, and the paper does not say.

**Alternatives.** Not applicable to a method claim.

**Standard practice.** State the conversion, the dimensions used, the boundary conditions of the fit and an uncertainty budget (P-2, P-8, P-22). The quantity is proportional to κ_xx, to the bar width and to the calibration of the camera, none of which carries a stated uncertainty. "Precise" is therefore not shown, though nothing indicates it is wrong.

**Strongest reading.** LIT yields an H-odd Ettingshausen signal free of Joule heating and of the thermal-Hall artefacts of a direct measurement; its absolute scale rests on an unstated conversion with unstated uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Methods pp. 8–9; Fig. 3; C-002; C-003
- **Would settle it:** The conversion formula, the measured dimensions of each bar, the boundary conditions of the heat-diffusion fit and an uncertainty budget for S_xy.
- **Summary:** The method is established and visibly works, but the conversion from amplitude to S_xy and its uncertainty are not given, so precision is asserted, not shown.

### B-02: Clear and homogeneous H-odd signals

**Check.** Fig. 3c,d shows uniform A_odd over the a = 0 and a = 0.2 bars with φ_odd near 0° and 180°, reversing with the current direction as an Ettingshausen signal must. The a = 0.4 bar shows a weak signal with the phase of a = 0 at the lowest temperature only, and a = 0.6 shows none; edge artefacts are confined to the bar boundaries and to bright patches outside the averaging rectangles (P-9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Summary:** The images show uniform field-odd amplitude and current-reversing phase on the a = 0 and 0.2 bars, as an Ettingshausen signal requires.

### B-03: A_odd falls to zero above T_C

**Check.** Fig. 3g: for a = 0 (T_C = 480 K) the signal is 2.6 at 480 K, 1.2 at 498 K and within its error bar of zero from about 534 K; for a = 0.2 (450 K) it is 2.4 at 447 K, 0.85 at 465 K and within error of zero from about 503 K; for a = 0.4 (385 K) it is 0.65 at 386 K and about 0.15 from 400 K (units 10⁻⁹ K m² A⁻¹). The signal does reach zero above each T_C, some tens of kelvin above it (P-17). The same data carry C-01, which stresses the part just above T_C.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,g
- **Summary:** The steady-state amplitude of each ferromagnetic sample falls to zero within error some tens of kelvin above its Curie temperature.

### B-04: Negative sign of S_xy

**Claim (verbatim).** "the sign of Sxy for the Mn1-aCraSb samples with a = 0, 0.2, 0.4 is found to be negative" (p. 4)

**Internal evidence.** Fig. 3d shows φ_odd ≈ 0° for a = 0 and 0.4 (current up) and ≈ 180° for a = 0.2 (current down), so the three samples share one sign. The sign itself is assigned "In comparison with the φodd signals characterized by the same LIT method for the other ferromagnetic systems"; the paper shows no reference sample in the same frame and does not state the convention that links phase, field direction and the sign in Eq. (1).

**Literature.** Refs. 10 and 13 do connect the phase to the direction of the temperature change and so to the sign [C-002], [C-003], so the route is a normal one.

**Alternatives.** A sign error in an absolute convention would not change any temperature dependence. What matters for the paper is the sign of S_xy relative to that of S_II, which comes from a different instrument and geometry; that is taken up in C-06.

**Standard practice.** A reference ferromagnet of known sign measured in the same run, or the convention written out (P-22).

**Strongest reading.** The three samples have the same sign of S_xy, and it is negative if the phase convention of the earlier LIT work carries over unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 3d; C-002; C-003
- **Would settle it:** A reference sample of known Nernst sign in the same frame, and the sign convention for Eq. (1) written out.
- **Summary:** A common sign for the three samples is shown; that it is negative rests on an unstated convention carried over from earlier work.

### B-05: Extrapolation to the steady state

**Check.** Fig. 3e shows A_odd at 1, 2, 4, 5 and 10 Hz with fitted curves that pass through the points within their error bars and reach about 3.2, 2.25 and 0.62 mK at 0 Hz, 5–10 % above the 1 Hz values; Fig. 3f shows the small phase lag expected. The procedure follows the cited earlier work [C-002]. Two things are not stated: the boundary conditions and material parameters of the fit, and whether the frequency dependence was measured at every temperature or the room-temperature correction was applied throughout (P-8, P-22). Since the extrapolation changes the 1 Hz value by only about 10 %, neither affects a conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; C-002
- **Summary:** The fitted heat-diffusion curves follow the measured frequency dependence and the steady-state values lie about 10 % above the 1 Hz data.

### B-06: Temperature dependence of A_odd^0Hz/j

**Claim (verbatim).** "shows finite values from room temperature to TC and gradually decreases to zero above 500 K. The sample with a = 0.6 shows almost zero values over the entire T range." (p. 5)

**Internal evidence.** The second sentence matches Fig. 3g: a = 0.6 lies at 0–0.2×10⁻⁹ K m² A⁻¹ within its error bars. The first matches a = 0 only. For a = 0.2 the signal is within error of zero by about 485–503 K, and for a = 0.4 it is near zero from about 400 K, 100 K below the temperature stated (P-17).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Text that matches the figure for each sample named.

**Strongest reading.** Each ferromagnetic sample shows a finite signal up to its T_C and none well above it; "above 500 K" describes a = 0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3g
- **Would settle it:** Rewording to "above TC of each sample", as on p. 4.
- **Summary:** The description fits a = 0 and a = 0.6; for a = 0.2 and 0.4 the signal vanishes well below 500 K. No conclusion depends on the wording.

### B-07: Ordinary Nernst contribution negligible

**Claim (verbatim).** "These results suggest that SONE is negligibly small compared with SANE for the Mn1-aCraSb samples, which is consistent with the previous reports on (Mn,Cr)Sb thin films44,45." (p. 5)

**Internal evidence.** An ordinary, Lorentz-force term is linear in H and has no reason to vanish above T_C. The a = 0.6 bar, paramagnetic over the whole range, gives 0–0.2×10⁻⁹ K m² A⁻¹ against 4.4×10⁻⁹ for a = 0, and the a = 0 and 0.2 signals fall to zero within error bars of ±0.3–0.5 at high temperature (Fig. 3g). That bounds an ordinary term at 0.33 T to roughly a tenth of the low-temperature signal (P-6). The a = 0.6 bar is a different composition, so the bound for a = 0 comes mainly from its own high-temperature points.

**Literature.** The abstracts of refs. 44 and 45 [C-009], [C-012] describe anomalous Nernst and Hall effects in Cr-doped MnSb films and say nothing about the size of the ordinary Nernst term; the stated consistency could not be confirmed at abstract level.

**Alternatives.** None that changes the conclusion: a hidden ordinary term would have to cancel above 530 K.

**Standard practice.** A field sweep would separate a term linear in H directly; it is not shown, and for this bound it is optional.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g; C-009; C-012
- **Summary:** The null signal of the paramagnetic sample and the vanishing high-temperature signals bound a field-linear ordinary term to about a tenth of the signal.

### B-08: Sample temperature from the infrared image

**Claim (verbatim).** "which allows us to precisely determine the sample temperature during the LIT measurements through topography images (Fig. 3b)" (Methods, p. 8)

**Internal evidence.** The calibration is described: the infrared intensity through the ink and the CaF2 window is compared with a reference thermometer "under the same condition". No uncertainty is given, and Figs. 3g and 4 carry no horizontal error bars (P-3, P-5). Reading the surface directly is the right choice here, since the four bars sit 9–15 K apart at one stage setting (first points of Fig. 3g at about 335, 344, 348 and 350 K).

**Literature.** The same calibration is described in ref. 13 [C-003]; no accuracy is quoted there either.

**Alternatives.** The question is not whether the camera is precise but whether its scale agrees with the four other thermometers whose data are combined with it point by point: the magnetometer oven (T_C and M_s), the home-made thermocouple pack (ρ_AHE above 400 K), the ZEM-3 (S_xx, ρ_xx) and the laser-flash and DSC systems (κ_xx). Near T_C the quantities change steeply: for a = 0, μ0M_s falls from about 0.165 T at 470 K to zero at 480 K, and S_xy from −0.61 (459 K) to −0.50 (480 K) to −0.23 (498 K) ×10⁻⁷ V K⁻¹. A mismatch of 10 K, about 2 % of the absolute temperature, would move the single point that forms the a = 0 peak from T_C to a temperature where the sample is still ordered. Nothing in the paper excludes a mismatch of that size (P-27).

**Standard practice.** A stated temperature uncertainty per instrument and a cross-check at a known transition, for instance T_C detected in each setup.

**Strongest reading.** The surface temperature of each bar is measured directly with a calibrated camera; its agreement with the other temperature scales to better than about 10 K is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods pp. 8–9; Figs. 3g, 4a; Extended Data Fig. 2c
- **Would settle it:** T_C located in each setup by a feature of its own signal (the kink in S_xx or ρ_xx, the κ_xx anomaly, the loss of the Hall intercept, the LIT signal against field), with the offsets between the scales reported.
- **Summary:** The calibration is described, but no temperature uncertainty or cross-check between five instruments is given, and a 10 K mismatch would relocate the point that makes the peak.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05 and B-08 (C-01, C-04, C-05); B-04 (C-06); B-07 (the assumption S_xy ≈ S_ANE)
- Registry changes made in this phase: none
