# Group D: STM and STS before and after air exposure

Passages re-read: Sec. III (p. 4), Sec. IV.v (p. 8), Fig. 9 (cropped at 300 dpi). The paper contains no STM topograph.

### D-01: RMS roughness 27.23 nm → 12.52 nm

**Claim (verbatim).** "A clear decrease in RMS roughness was observed from 27.23 nm when freshly exfoliated to 12.52 nm after exposure" (Sec. IV.v, p. 8; abstract: "The STM analysis shows a clear change in surface roughness")

**Internal evidence.** No STM image appears in the paper (Figs. 1–9 are photographs, XRD, SAED, TEM, EDS, XPS and I–V curves). Scan size, number of images, levelling and the roughness procedure are not given. The values carry four significant figures and no uncertainty. As an order-of-magnitude check, 27 nm RMS is about 40 TiTe2 layers (c ≈ 0.65 nm [C-001]). A freshly cleaved van der Waals terrace in STM is normally flat to a fraction of a layer (judgement from general practice, not verified here). So unless the scan spans many steps or a wrinkled flake, the value is unusually large.

**Literature.** None cited.

**Alternatives.** Roughness depends on scan size and on how many steps and folds the frame contains. Two different areas give different values without any change of the surface. The paper says nothing to exclude this.

**Standard practice.** Show the topographs, with scan size, the same area or several areas, and roughness with its spread (P-1, P-2, P-3, P-20).

**Strongest reading.** The paper reports two roughness values. No STM data are shown from which a reader could check them.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. IV.v, p. 8; paper: Figs. 1–9 (no STM image)
- **Would settle it:** the STM topographs (fresh and exposed) with scan sizes and the roughness analysis
- **Summary:** The abstract's STM roughness result rests on two numbers with no image, scan size or uncertainty anywhere in the paper.

### D-02: Roughness change indicates an adlayer

**Claim (verbatim).** "indicating an adlayer/s formation at the crystal surface." (Sec. IV.v, p. 8; abstract)

**Internal evidence.** The inference rests on D-01, which has no data shown. A decrease in roughness does not by itself identify an overlayer. Independently, XPS (C-09, C-10, C-13) shows that the air-exposed surface carries oxidised Ti and Te, which is evidence for a chemically altered surface layer.

**Alternatives.** Different scan areas; smoothing by adsorbates; tip changes.

**Strongest reading.** An oxidised surface layer forms on air exposure (XPS). That STM roughness shows it is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Sec. IV.v, p. 8; paper: Fig. 8
- **Would settle it:** STM of the same area before and after exposure, with step heights compared with the TiTe2 layer height
- **Summary:** An oxidised surface layer is supported by XPS, not by the unshown STM roughness.

### D-03: Fresh surface metallic, "flat band conditions"

**Claim (verbatim).** "bulk TiTe2 single crystals exhibit a metallic density of states behavior with flat band conditions, when freshly exfoliated" (Sec. IV.v, p. 8)

**Internal evidence.** Fig. 9(a) is linear from −25 to +23 mV, slope ≈ 3.2 pA/mV (junction resistance ≈ 0.31 GΩ). That is consistent with a finite density of states at E_F, as expected for semimetallic TiTe2 [C-001]. A ±25 mV window at 298 K (kBT = 25.7 meV) cannot show DOS structure. No dI/dV is shown, so "density of states" and "flat band conditions" are not measured. The sample is "bulk … single crystals" here but "mono to few-layer material" in Sec. III (p. 4).

**Strongest reading.** At one location, the fresh surface gives an ohmic tunnelling I–V over ±25 mV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(a); paper: Sec. III, p. 4; C-001
- **Would settle it:** dI/dV over ±0.5 V or more, averaged over locations
- **Summary:** A linear I–V over ±25 mV is shown; DOS and band conditions are not measured.

### D-04: Metal-to-semiconductor transition at the surface

**Claim (verbatim).** "We examine the local density of States (LDOS) … before and after exposure using Scanning Tunneling Microscopy/Spectroscopy (STM/STS) and find a metal-to-semiconductor transition at the surface." (Abstract; Sec. IV.v, p. 8)

**Internal evidence.** The evidence is one I–V curve per state (Fig. 9). The exposed curve (b) shows |I| below the line width (≲ 0.01–0.02 nA) between ≈ −9 and +7 mV, and rises to ≈ 1 nA at ±22 mV. Four quantitative checks follow.
(i) Set point. The stated set point (1 nA at 1.1 V, i.e. 1.1 GΩ, p. 4) does not match the curves. An ohmic 1.1 GΩ junction gives 20 pA at 22 mV, but (a) shows 80 pA. In (b), 1 nA is already reached at 22 mV (≈ 22 MΩ). The actual set points are not given, so the absolute currents of (a) and (b) cannot be compared.
(ii) Plotting scale. On (b)'s ±1 nA axis, a residual conductance equal to (a)'s (3.2 pA/mV) would give ≤ 22 pA at 7 mV, about one line width. The plot therefore does not exclude a remaining linear conductance.
(iii) Thermal resolution, derived from the Fermi function: −∂f/∂E has FWHM 3.53 kBT = 90.5 meV at 298 K. The whole ±22 mV window is narrower than this. Sharp current onsets at ±8 mV cannot reflect band edges of the sample at this temperature.
(iv) Fine structure. Steps at ≈ 3–4 mV intervals appear in both (a) and (b), which points to an instrumental or junction origin rather than the sample's DOS.
No dI/dV, no spatial average, and no count of curves or locations are given ("repeated several times", p. 4). A semiconductor is not demonstrated by a ±22 mV I–V.

**Alternatives.** A tunnel barrier formed by an insulating adlayer between tip and substrate (double-barrier junction), which suppresses zero-bias current non-linearly. Coulomb-blockade-like steps, which need small capacitances to survive 298 K. A tip change between measurements. Nothing in the paper excludes any of these.

**Literature.** STS of TiTe2 resolving tens-of-meV features is done at 4.2 K [C-001]. Normalised conductance is standard for comparing spectra taken at different set points [C-009, record only].

**Standard practice.** P-25, P-26, P-20, P-22: set points, averaging, dI/dV over a wide bias range, temperature resolution.

**Strongest reading.** At one location after air exposure, the tunnelling I–V becomes strongly non-linear, with current suppressed within about ±8 mV, where the fresh surface gave a linear I–V. It reverts after re-cleaving (asserted, D-07). This shows a change in the tunnel junction, consistent with an insulating surface layer. It does not show a semiconducting surface.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9(a,b); paper: Sec. III, p. 4 (set point, 298 K); C-001
- **Would settle it:** dI/dV and normalised conductance over ±0.5–1 V at stated set points, averaged over many locations, ideally at low temperature
- **Summary:** One I–V pair over ±22 mV at 298 K shows a changed, non-linear junction, not a semiconducting surface.

### D-05: Band gap ≈ 8.22 meV

**Claim (verbatim).** "The semiconducting phase shows a small bandgap of around 8.22 meV." (Sec. IV.v, p. 8)

**Internal evidence.** How the value was extracted is not stated. The zero-current region in Fig. 9(b) is ≈ 16 ± 2 mV wide (−9 to +7 mV), so 8.22 meV matches neither the full width nor an obvious half-width. Calculation: kBT at 298 K is 25.7 meV, so 8.22 meV = 0.32 kBT. Thermal broadening alone smears any gap edge over ≈ 90 meV FWHM (D-04 (iii)). A gap this small could not produce a sharp zero-current plateau at 298 K, and could not be resolved to three significant figures. The value lies beyond the resolution limit of the measurement, and the paper does not address this (P-15, P-12).

**Alternatives.** As D-04: junction barrier, blockade, current-amplifier floor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9(b); paper: Sec. III, p. 4 (298 K)
- **Would settle it:** low-temperature (≤ 5 K) dI/dV with stated modulation, and the extraction procedure
- **Summary:** An 8.22 meV gap (0.32 kBT) cannot be resolved at 298 K, where thermal broadening is ≈90 meV.

### D-06: n-type in vacuum, p-type after exposure

**Check.** A ±22 mV I–V of a metal (a) cannot have a carrier type. Curve (b) is nearly symmetric (−1.0 nA at −21.5 mV, +0.95 nA at +22 mV), and no Fermi-level position relative to band edges is measured. Nothing in Fig. 9 bears on n- or p-type.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9(a,b)
- **Would settle it:** wide-bias dI/dV locating band edges relative to E_F
- **Summary:** Nothing in a near-symmetric ±22 mV I–V indicates carrier type.

### D-07: Re-exfoliation restores metallic behaviour

**Check.** Asserted; no curve after re-exfoliation is shown and the number of cycles is not given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.v, p. 8; paper: Fig. 9
- **Would settle it:** the I–V/dI/dV after re-exfoliation, for each cycle
- **Summary:** The reversal is described but no data are shown.

### D-08: Change only at the surface; bulk crystallinity preserved

**Check.** This rests on D-07 (no data). STS probes electronic structure, not crystallinity. No XRD or other bulk measurement after air exposure is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Sec. IV.v, p. 8
- **Would settle it:** XRD after prolonged air exposure, with the re-cleave STS data
- **Summary:** It rests on unshown re-cleave data, and STS does not probe crystallinity.

### D-09: Highly chemically sensitive to –OH, H2O, O2

**Check.** XPS shows oxidation within the exposure used (C-09, C-13), and photographs show darkening (A-05), so air sensitivity is supported. Which species are responsible is not tested: no controlled exposure to O2, H2O or other gases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: Fig. 1(a)
- **Would settle it:** separate dosing with dry O2 and with H2O vapour
- **Summary:** Air sensitivity is shown; the responsible species are not identified.

### D-10: Adlayers decrease conductivity, giving a semiconducting DOS

**Check.** The set points of the two curves differ and are unstated (D-04 (i)), so conductivities cannot be compared. Taken at face value, (b) has a lower junction resistance at 22 mV (≈ 22 MΩ) than (a) (≈ 0.3 GΩ). The mechanism is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(a,b)
- **Would settle it:** spectra at a common set point, or normalised conductance
- **Summary:** With unstated, different set points, Fig. 9 cannot show a conductivity decrease.

### D-11: Reconstruction prevents atomic resolution

**Check.** Asserted. No image of either surface is shown, and the fresh surface is not shown at atomic resolution either, so the comparison cannot be made.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.v, p. 8
- **Would settle it:** atomically resolved images of the fresh surface and the exposed surface under the same conditions
- **Summary:** No STM image of either surface is shown.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (E-12, E-16), D-05 (E-12), D-02 (E-07, E-14)
- Registry changes made in this phase: D-05 re-marked as not headline (registry updated)
