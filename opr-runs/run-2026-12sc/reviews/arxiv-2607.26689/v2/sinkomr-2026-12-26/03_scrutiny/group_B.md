# Phase 3: Group B, Dependence on tip bias

### B-01: Sign of the modulation

**Claim (verbatim).** "We observe a reduction of the switching current for negative Vtip , while we observe an enhancement for positive Vtip ." (p. 4; Fig. 2a-e)

**Internal evidence.** Maps, centre sweeps (Fig. S2) and J2 data all show it; the 0 V maps are flat (map standard deviation about 7 nA, read from colours); the sign reverses on the hole side (Figs S3c, S4i).

**Literature.** Consistent with local gating as used in SGM [C-001].

**Alternatives.** Heating or crosstalk would not reverse with carrier type; the hole-side data exclude them as the main cause.

**Standard practice.** Controls are adequate (P-4).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 2, S2, S3c, S4
- **Summary:** Seen in two junctions, two methods, with hole-side reversal and a flat 0 V map.

### B-02: Size of modulation

**Claim (verbatim).** "Thanks to large switching currents and a geometry that is particularly suitable for SGM investigation, we obtain a large tip-induced modulation of hundreds of nA." (p. 2; repeated p. 6)

**Internal evidence.** J1 map extremes 74 to 437 nA (363 nA); J1 centre 123 to 405 nA (282 nA); J2 97 to 525 nA (428 nA).

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** None changes the order of magnitude.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 2f, S2b, S4h
- **Summary:** Peak-to-peak 280-430 nA across the three datasets.

### B-03: Modulation localized over junction

**Claim (verbatim).** "In each map, the maximum modulation is observed when the tip is located over the junction, and decreases when the tip is moved away." (p. 5)

**Internal evidence.** The non-zero-bias maps have a localized extremum inside the dashed outline; the 0 V map has none.

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** Outlines offset from the true junction by a few hundred nm (drift during cooldown is "a few µm", p. 8).

**Standard practice.** Topographic registration is standard (P-15).

**Strongest reading.** A localized response near the nominal junction position.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-e; p. 2, p. 8
- **Would settle it:** Topography or a registration procedure for the outlines.
- **Summary:** The response is localized; registry of the outlines to the device is undocumented.

### B-04: Tip efficiency from maps

**Claim (verbatim).** "We obtain the tip modulation efficiency from a linear fit to Isw (Vtip ) (blue dashed line in Fig. 2f) as βtip,n = 18.8 ± 0.8 nA/V" (p. 5; Fig. 2f)

**Internal evidence.** The fit to the blue points reproduces 18.9 nA/V. The points are the largest-change pixel of each map (checked against pixel colours at ±5 V: 185 and 380 nA). Such a selection among noisy pixels pushes negative-bias values down and positive-bias values up. The 0 V map scatters by about 7.7 nA and its largest pixel is about 27 nA above its mean (colour digitization). A bias of b on each side raises the slope by 0.133 b; b = 15 nA gives 2 nA/V. The fixed-centre sweep, free of selection, gives 14.1 ± 0.3 (Fig. S2b). The quoted ±0.8 is a fit error only.

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** Spatial asymmetry (the explanation in S2.2) accounts for part: map pixels near the centre at ±5 V (196, 360 nA) lie inside the extremes (185, 380). It does not remove the selection effect.

**Standard practice.** The selection rule, its bias and both values would be reported (P-2, P-3).

**Strongest reading.** A tip efficiency at d = 100 nm of 14 nA/V at the junction centre, up to about 19 nA/V for the largest pixel.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-f, Fig. S2b, p. 9
- **Would settle it:** Fit a smooth spatial profile to each map and quote its extremum, or repeat the sweep at the extremum position.
- **Summary:** 18.8 is a largest-pixel value; the fixed-position sweep gives 14.1 ± 0.3.

### B-05: Ratio to back gate

**Claim (verbatim).** "equal to 16 ± 1% of the modulation induced by the back-gate voltage βBG,n in the electron doping regime. In other terms, applying a tip bias Vtip = ±10 V has the effect of applying a back-gate voltage of ±1.6 V" (p. 5)

**Internal evidence.** The arithmetic is right (15.9%, 1.59 V). But at VBG = -3 V Fig. 1d gives Isw ≈ 420 nA while the tip data give 281-283 nA at Vtip = 0 (Figs 2c, 2f, S2b). The gate slope was therefore not shown to apply to the state of the device during the scans. With the centre value 14.1 the ratio is 12%.

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** Charge offset, temperature or cooldown differences between the gate sweep and the scans; the paper states none.

**Standard practice.** Gate calibration in the same session and thermal cycle (P-8).

**Strongest reading.** The tip acts at roughly 10-20% of the back-gate efficiency. No conclusion on p. 6-7 uses the ratio, so this calls for a wider uncertainty and a caveat, not a change of conclusions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Fig. 2f, Fig. S2b
- **Would settle it:** An Isw(VBG) sweep taken in the same session as the maps, with the tip retracted.
- **Summary:** Gate and tip slopes come from datasets whose baselines differ by about 140 nA.

### B-06: J2 consistent

**Check.** J2 gives 22.9 and -2.8 nA/V against 18.8 and -3.2 for J1: same signs and scale. Ratios recompute to 30% and 26%. In Fig. S4h the 0 V point equals the largest pixel of map e (400 nA; map mean about 379), unlike the map average used for J1; this does not change the conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4, Table S1
- **Summary:** J2 reproduces sign, size and hole-side reversal.

### B-07: J2 disorder explanation

**Claim (verbatim).** "The back-gate supercurrent modulation efficiency values are instead lower than for junction J1, reflecting a larger degree of disorder that can be inferred from the wider resistance CNP peak" (p. 12)

**Internal evidence.** Peak widths are not extracted or converted to residual density. J2 differs in L (800 against 600 nm) and W (4 against 3 µm).

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** A longer junction has lower Ic and gate slope without extra disorder.

**Standard practice.** A residual-density estimate for both junctions.

**Strongest reading.** J2 has a lower gate efficiency; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs S3a, S4a; p. 2
- **Would settle it:** Residual carrier density from log G against log n for both junctions.
- **Summary:** J2 is also longer and wider; peak widths are not quantified.

### B-08: Why the centre sweep is smaller

**Claim (verbatim).** "Positioning the tip at the junction center thus results in a smaller critical current modulation, for both Vtip > 0 V and Vtip < 0 V." (p. 9, S2.2)

**Internal evidence.** Centre values are smaller at both signs. The maxima are largest-pixel values (see B-04), which exceed local values even on a uniform map.

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** Selection bias; drift between datasets (D-05).

**Standard practice.** Compare the same position in both datasets.

**Strongest reading.** Part of the difference is positional.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. S2b
- **Would settle it:** Extract the centre pixel from each map and compare with Fig. S2b.
- **Summary:** Asymmetry explains part; largest-pixel selection is not considered.

### B-09: Left-right asymmetry seen

**Check.** Weighted centroids of the strongest response, digitized here, are x ≈ 1.66, 1.76 µm at -10, -5 V and 1.38, 1.37 µm at +5, +10 V against a nominal centre of 1.65 µm. The ±10 V maps reach the ends of the colour bar, so those two values are less certain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b,e
- **Summary:** Visible; colour-digitized centroids shift with sign.

### B-10: Cause of the asymmetry

**Claim (verbatim).** "This asymmetry likely arises from a non-uniform electrostatic potential landscape in the junction, and highlights the capability of SGM to access information on spatial variations across a superconducting device." (p. 6; repeated p. 7)

**Internal evidence.** The strongest response moves to opposite sides for opposite Vtip. If the tip adds ±Δn and Isw responds linearly (as the paper assumes, p. 6), a static inhomogeneity changes the local sensitivity and favours the same side for both signs. A sign-dependent side needs a nonlinearity or something else; neither is modelled. The simulation includes random disorder but its maps (Fig. 2g,h) show no such asymmetry.

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** Drift of the scanner or of the device baseline between maps (baselines differ between datasets, D-05); hysteretic charging of hBN; tip asymmetry; nonlinearity near local minima of density. None is excluded.

**Standard practice.** Repeat maps with reversed order and scan direction (P-5).

**Strongest reading.** The maps are asymmetric; the cause is not identified. A static inhomogeneity combined with the curvature of Isw(VBG) (Fig. 1d) could put the two signs on opposite sides, so the paper's explanation is possible but untested. The paper calls the modulation "slightly asymmetric" and the cause "likely" (p. 7), and its main conclusions do not rest on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p. 2, p. 8
- **Would settle it:** Repeated maps at ±10 V in alternating order with forward and backward scans, and maps at a second back-gate voltage.
- **Summary:** A static potential with linear response would favour the same side for both signs; no test is made.

### B-11: Conductance follows Isw

**Check.** The normal-branch conductance maps change in the same sense as Isw, an independent quantity from the same sweeps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** Visible in Fig. S1a-e.

### B-12: Hole-side ratio

**Check.** 3.2/17 = 18.8%, propagated error 2.8 points; agrees with 16 ± 1% within about one standard error. The negative-bias points in Fig. S3c flatten, so the linear slope is approximate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Summary:** Ratio and error recompute.

## Group B summary

- Verdicts: 6 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04
- Registry changes made in this phase: asymmetry split into observation (B-09) and interpretation (B-10)
