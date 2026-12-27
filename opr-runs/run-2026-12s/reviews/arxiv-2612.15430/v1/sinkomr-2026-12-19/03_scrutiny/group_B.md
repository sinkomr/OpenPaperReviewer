# Group B: SQUID magnetometry of the oriented ensemble

Values below read from Fig. 2 come from the panels enlarged at 300 to 400 dpi.

### B-01: Earlier work established a c-axis easy axis

**Check.** Ref. 36's abstract reports oriented-crystal magnetization measurements that "reveal strong uniaxial anisotropy, where the easy axis is aligned with the crystallographic c axis" for (NMe4)2[Fe2L3] with L the dichlorodihydroxybenzoquinone ligand [C-001]. That is the same compound and the same conclusion. Only the abstract was read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The abstract of ref. 36 reports the same easy axis for the same compound.

### B-02: A few tens of crystals aligned with sheets parallel to the substrate

**Claim (verbatim).** "we aligned several tens of FeCA single crystals (each with lateral dimensions exceeding 100 μm) on a 3 mm × 3 mm sapphire substrate with their 2D sheets parallel to the substrate." (p. 3)

**Internal evidence.** The photograph is Fig. S5 (not supplied). The paper does not quantify the alignment. Fig. 2c shows a remanent moment at θ = 90° of about 0.0020 emu (±0.0004) against about 0.0060 emu (±0.0003) at θ = 0°, a ratio of about one third. For a perfectly aligned ensemble of uniaxial crystals, an in-plane field loop should show little remanence.

**Literature.** For a small sample on a substrate, the alignment and centring need to be reported because they shape the rotation signal [C-009].

**Alternatives.** Misalignment of individual crystals (tilt, rotation), the PPC layer, or the sample not being fully flat. The rotation axis is not stated.

**Standard practice.** Report the alignment spread and the rotation axis (P-25).

**Strongest reading.** The crystals were laid flat on the substrate with their layers roughly parallel to it; the residual in-plane remanence indicates an alignment spread that is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c (remanence at 90°)
- **Would settle it:** the alignment spread (rocking-curve or optical measurement) of the assembly, and Fig. S5.
- **Summary:** The assembly is oriented roughly; the in-plane remanence shows an alignment spread that is not given.

### B-03: Pronounced easy-axis anisotropy in the oriented ensemble

**Claim (verbatim).** "Superconducting quantum interference device (SQUID) magnetometry of an ensemble of oriented crystals reveals pronounced easy-axis magnetic anisotropy" (Abstract)

**Internal evidence.** Three independent features agree. (i) The 15 kOe angle scan at 2 K (Fig. 2a,b) is 180°-periodic with its maximum at 0° and ±180° (H ∥ c) of about 0.0066 emu and minimum at ±90° of about 0.0042 emu. (ii) The 2 K loop for H ∥ c is square, with remanence about 0.9 of the moment at 15 kOe, while the in-plane loop is slanted and not saturated at 15 kOe (Fig. 2c). (iii) The ZFC moment is largest for H ∥ c at all three fields (Fig. 2d–f), by a factor of about 4 to 5 over H ∥ ab at 10 and 100 Oe and about 3 at 1000 Oe, even though the demagnetizing field of a platelet would favour the in-plane direction. The 15 kOe ratio of 1.5 is small only because the in-plane magnetization is far from saturation there; it is not a measure of the anisotropy constants, which the paper leaves to ref. 36.

**Literature.** Ref. 36 reports the same easy axis in oriented crystals of the same compound [C-001].

**Alternatives.** (a) Shape anisotropy of platelet crystals would favour the in-plane direction, the opposite of what is found. (b) The diamagnetic sapphire and PPC background: my estimate for a 3 × 3 × 0.5 mm sapphire plate (thickness assumed, not stated) is |M| ≈ 3.6×10⁻⁷ emu/(g·Oe) × 0.018 g × 15 000 Oe ≈ 1×10⁻⁴ emu, about 2 % of the signal, and nearly isotropic, so it cannot make a 50 % angular modulation. (c) Alignment spread (B-02) would lower the apparent anisotropy, not create it.

**Standard practice.** Background subtraction and normalisation to the sample mass are expected for a small sample on a substrate (P-24) and are not described. For the question of the easy axis, they are optional because the effect is large.

**Strongest reading.** The crystallographic c axis is the easy axis of the oriented ensemble at 2 K, as established earlier for the same compound; the 2 K in-plane loop is unsaturated at 15 kOe.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a–c; C-001
- **Summary:** Angle scan, loops and ZFC curves all show c as the easy axis; the effect is far above any background.

### B-04: Angle dependence dominated by the twofold term

**Check.** Fig. 2a,b is 180°-periodic with a clear dominant cos 2θ term; the fitted amplitude A2 = 0.0011 emu is six times |A4| = 0.00018 emu. The fit is a plain harmonic expansion. Checks of the fit values: M0 + A2 + A4 = 0.0057 + 0.0011 − 0.00018 = 0.00662 emu, matching the stated M(H ∥ c).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The dominance of the twofold term is visible in the data and in the quoted fit values.

### B-05: The fourfold term improves the fit

**Claim (verbatim).** "Although small, the fourfold component improves the fit (Figure 2a,b) and may reflect a higher-order angular response or nonideal magnetization processes." (p. 3)

**Internal evidence.** Fig. 2a (2θ only) and Fig. 2b (2θ + 4θ) show red curves that are barely distinguishable at the plotted scale. No fit statistic (χ², residuals, parameter uncertainties, information criterion) is given. In both panels the data have deeper and narrower minima at ±90° (about 0.0042 emu) than the fit (about 0.0044 emu) and flatter shoulders near the maxima. The quoted A4/A2 = −0.16.

**Literature.** Refs. 43, 44 are cited for angular responses of other systems; not opened.

**Alternatives.** The residual has the shape of a narrow cusp at the minima, which a cos 4θ term cannot capture; with isolated outlying points present, a modest numerical improvement can come from the outliers or the fit weighting.

**Standard practice.** Report a fit statistic with and without the extra term (P-11, P-21).

**Strongest reading.** A twofold term describes the angular dependence to within a few per cent of the modulation; a fourfold term improves the fit by an amount the paper does not quantify.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** χ² or AIC with and without the 4θ term, and a plot of the residuals.
- **Summary:** No statistic is shown, and the two fits look the same in the figure.

### B-06: The fit discrepancy is an ensemble effect

**Claim (verbatim).** "the observed fitting discrepancy is likely a manifestation of this ensemble effect and does not reflect an intrinsic deviation of the sample." (p. 3)

**Internal evidence.** Asserted. No test: no comparison of the discrepancy with the alignment spread (B-02) or with a model that averages single-crystal responses over a distribution of orientations. The cusp-like minima are what a distribution of tilts would be expected to broaden, not sharpen; the paper does not examine this.

**Alternatives.** Misaligned crystals, sample centring, domain processes (the paper names them for the outliers), or an intrinsic deviation from a cos 2θ law near the hard axis, which is expected when the field is not strong enough to saturate the in-plane magnetization.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b (no test)
- **Would settle it:** a Stoner–Wohlfarth or ensemble-average model calculation of M(θ) at 15 kOe with the measured loop parameters.
- **Summary:** An explanation is asserted with no test, and the residual's shape is not what simple averaging would give.

### B-07: M(H ∥ c) ≈ 0.0066 emu, M(H ∥ ab) ≈ 0.0044 emu, ratio ≈ 1.5

**Check.** Recomputed from the fit values: M0 + A2 + A4 = 0.0057 + 0.0011 − 0.00018 = 0.00662 emu; M0 − A2 + A4 = 0.0057 − 0.0011 − 0.00018 = 0.00442 emu; ratio = 0.00662/0.00442 = 1.50. The raw data give about 0.0066 and 0.0042 emu (ratio about 1.6, reading ±0.0001). The values are consistent. No uncertainties are given; the numbers refer to 15 kOe, where the in-plane magnetization is not saturated (Fig. 2c), and they are not normalised to mass.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ratio follows from the quoted fit values and agrees with the raw data to about 5 %.

### B-08: Square c-axis loop with large remanence

**Check.** In Fig. 2c, the θ = 0° loop has remanence about 0.0060 emu against about 0.0067 emu at 15 kOe (ratio 0.9) and switches within about 1 kOe near ±5.5 kOe. This matches the sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 2c.

### B-09: HC ≈ 5500 Oe at all three angles

**Check.** The zero-moment crossings of all three loops in Fig. 2c lie near ±5.5 kOe (±0.2 kOe) for θ = 0°, 45° and 90°. The value is therefore read correctly. A coercive field that does not change with the field angle is not what coherent rotation would give; for a hard-axis loop the coercive field of a coherent-rotation model would be near zero. The paper does not comment, and the in-plane loop's remanence (B-02) cannot by itself produce a switch at the same field, because the c-axis component of an in-plane field is small. Whatever mechanism sets it, this common value is the SQUID coercive field that RMCD and SNVM results (Group C, D) are to be compared with (E-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three loops cross zero near ±5.5 kOe in Fig. 2c; why it is angle-independent is left open.

### B-10: ZFC maxima at 31.7 K, 30.5 K and 15–22 K

**Check.** Fig. 2d,e show maxima near 30 K at 10 and 100 Oe; Fig. 2f shows maxima near 15 K (θ = 0°) to 20 K (θ = 90°). These agree with the text to my reading uncertainty (±2 K). The values themselves are in Table S1, not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plots agree with the quoted values; Table S1 was not available.

### B-11: A rapid decrease near 52 K, defined as Tord

**Claim (verbatim).** "A separate, more rapid decrease in magnetic moment occurs at approximately 52 K, which corresponds to the minimum in dM/dT and is defined as a characteristic temperature Tord" (p. 3)

**Internal evidence.** At 10 and 100 Oe (Fig. 2d,e) a shoulder at about 50 K precedes a drop to near zero by about 60 K, consistent with 52 K. In Fig. 2f (1000 Oe) no distinct step near 50 K is visible, only a smooth tail; the steepest descent of the moment is at lower temperature. dM/dT is not plotted, and the field and orientation of the quoted 52 K are not given (Table S1 not supplied).

**Literature.** None needed.

**Alternatives.** The shoulder is a field-dependent ZFC feature (the usual blocking and domain-depinning behaviour), not necessarily an intrinsic transition.

**Standard practice.** Show the derivative and state the field and orientation for a temperature defined from it (P-9, P-26).

**Strongest reading.** At low fields the ZFC moment drops steeply between about 45 and 60 K, with a dM/dT minimum near 52 K; at 1 kOe that feature is not present as a distinct step.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d–f
- **Would settle it:** dM/dT plotted for every field and orientation, with Table S1.
- **Summary:** The 52 K feature is visible at low field only, and its field and orientation are not stated.

### B-12: Peak shift with field ascribed to domain motion

**Check.** Hedged ("may be related to"), with no test. A ZFC maximum that moves to lower temperature at higher field is the common behaviour of thermally activated unblocking and domain-wall depinning; the stated mechanism is a loose version of it, and no data are offered that separate it from others.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 (no test)
- **Would settle it:** FC curves and the field dependence of the ZFC peak compared with an activation model.
- **Summary:** A hedged explanation with no test.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-09, B-11
- Registry changes made in this phase: none
