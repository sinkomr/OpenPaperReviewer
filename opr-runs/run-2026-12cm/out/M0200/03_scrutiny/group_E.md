# Group E: symmetry analysis and calculation

### E-01: nodal criterion

**Check.** If the tip is s-wave and I_c(g r) = χ_g I_c(r), then at a fixed point g r = r one has I_c(r) = χ_g I_c(r), so χ_g = −1 forces I_c(r) = 0. This is correct; fixed points must be at the same height above the surface.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Elementary and correct.

### E-02: which operations protect nodal lines

**Claim (verbatim).** "Any one of these symmetries leads to the nodal lines" (Sec. IV; the sets listed are 2C4, 2C2″, 2S4, 2σd for B1g, and 2C4, 2C2′, 2S4, 2σv for B2g)

**Internal evidence.** By the criterion of E-01, nodes lie at fixed points. C4 (rotation about z) fixes only the z axis. S4 fixes a single point. The in-plane C2 rotation axes fix a line only in the plane z = 0; they map a tip at height z to −z, and none of this is a symmetry of a cleaved surface probed from above. Only the two vertical mirrors fix vertical planes, and those give the nodal lines. So it is not true that any one of the four sets gives nodal lines, and the following sentence, that the nodes survive unless all four are broken, is also wrong: breaking the mirrors removes the protection whatever happens to the others.

**Literature.** Ref. [18] states the sign change under π/2 rotation and zeros along Cu–Cu directions [C-001], consistent with mirror protection.

**Alternatives.** Reading "any one of these" as "any of the σ operations" gives the correct statement.

**Standard practice.** State the surface point group (C4v).

**Strongest reading.** The vertical mirrors with character −1 protect the nodal lines; the conclusions about where the lines lie stand.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, eq. for I_c(g r) and the listed operations
- **Would settle it:** Restating the protection in terms of the surface mirrors.
- **Summary:** C4 and S4 fix no line and in-plane C2 none at the tip height; only the mirrors protect nodal lines.

### E-03: no protected nodes for A1g

**Check.** All characters are +1, so the criterion forces no zeros. Accidental zeros remain possible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the criterion.

### E-04: three distinct Bi2212 patterns

**Check.** Fig. 5(f)–(h) show the diagonal nodes (B1g), the grid (B2g) and a uniform map (A1g), as symmetry requires for the first two [C-001]. Model parameters are in the unsupplied SM. All maps are at z/a = 4.0, about 15 Å for a ≈ 3.8 Å, against about 5 Å in Ref. [18]; the zeros do not depend on height, the contrast does (P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(f)–(h); C-001
- **Summary:** The nodal geometries are symmetry-dictated.

### E-05: nodeless d-wave calculation

**Check.** Fig. 5(i) shows nodal lines through the Fe sites and maxima at bond midpoints, as symmetry requires for a state odd under those mirrors. The model is in the unsupplied SM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(i)
- **Summary:** Pattern follows from symmetry.

### E-06: calculations consistent with observations

**Claim (verbatim).** "These results are consistent with our experimental observations in relative systems." (Sec. IV)

**Internal evidence.** For Bi2212 and the Li compound the nodes agree (Fig. 5(f), (i) against Figs. 2, 3). For bulk FeSe, Fig. 5(j) has the right ordering (maximum at Se-up, minimum at Se-down) but a colour scale of 0.98–1: |I_c| varies by 2 %, so I_c² by about 4 %. Measured I_max (∝ I_c², Eq. 2) is 0.42 pA at Se-up and 0.12 pA at Se-down (Fig. 4d): ratio 3.5, or |I_c| ratio √3.5 ≈ 1.9. The calculation gives about 2 % of an observed change of about 90 %.

**Literature.** Not applicable.

**Alternatives.** The gap between them could come from the large tip height (z/a = 4), Se orbitals missing from the Wannier basis, nematicity, or setpoint and topography; none is examined. That z = 4a smooths the contrast is a hypothesis: computing Fig. 5(j) against z would test it.

**Standard practice.** Compare the same quantity (I_c²) with matched contrast (P-13).

**The paper's own caveat.** Sec. V says that without protected nodes the quantitative spatial distribution "depends sensitively on microscopic details of the theoretical model". The FeSe conclusion rests on the absence of protected nodes (Sec. IV), not on the size of the contrast in Fig. 5(j).

**Strongest reading.** The calculations reproduce the nodal geometry for the two nodal cases and, for FeSe, only the absence of nodes and the site ordering.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(j) colour scale; Fig. 4(d); Eq. 2
- **Would settle it:** FeSe maps of I_c² against tip height and orbital basis reaching the measured contrast.
- **Summary:** The FeSe calculation gives a 2 % modulation where the data show a factor of about 1.9 in |I_c|.

### E-07: two mirrors at the Fe–Fe midpoint

**Claim (verbatim).** "Such anisotropy is consistent with the local symmetry of these sites, which preserve two mirror symmetries" (Sec. IV)

**Internal evidence.** True for O sites of an ideal CuO2 plane. Not for an Fe–Fe bond midpoint of a cleaved FeSe layer (Fig. 3a): with Fe at (0,0) and (1,0), the Se above the bond at (½,½) is up and below at (½,−½) is down. The mirror y → −y would exchange an upper with a lower Se, so it is not a surface symmetry. Only the mirror x → 1−x remains. The paper's own map labels (Fig. 5j) show this up/down checkerboard.

**Literature.** Not needed.

**Alternatives.** The statement holds in a model that ignores Se.

**Standard practice.** P-12.

**Strongest reading.** Neither site type has fourfold symmetry, so anisotropy is allowed; midpoints have one mirror.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), Fig. 5(j) site labels
- **Would settle it:** Correcting the site symmetry.
- **Summary:** A surface Fe–Fe midpoint has one mirror, not two; the conclusion that anisotropy is allowed is unaffected.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-04, E-05, E-06
- Registry changes made in this phase: none
