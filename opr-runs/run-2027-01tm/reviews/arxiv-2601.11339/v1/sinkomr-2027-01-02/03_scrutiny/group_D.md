# Scrutiny, group D: Pump-probe ARPES and surface state

### D-01: Topological surface state observed

**Claim (verbatim).** "Moreover, an unoccupied topological surface state with a Dirac point located at 290 meV above EF has been observed." (Abstract)

**Internal evidence.** Figs. 3(c,d) show a sharp crossing at k = 0 near 0.29 eV along two directions. No photon-energy dependence (surface versus bulk) and no spin resolution (helical texture) is reported, and no calculated surface state is overlaid. The calculation that should identify it differs from it in energy and shape (E-05).

**Literature.** Surface states are usually verified by the absence of k_z dispersion, and topological origin by spin polarization and the count of Fermi-level crossings [C-011].

**Alternatives.** A Rashba-split state crossing at Gamma, which occurs in GeTe-based materials, or a surface resonance, would also give an X at k = 0. Neither is excluded by a measurement here.

**Standard practice.** Photon-energy dependence and spin-resolved ARPES (P-3, P-4).

**Strongest reading.** An unoccupied Dirac-like crossing at Gamma, consistent with the surface state expected for a strong topological insulator.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(c-e); C-011
- **Would settle it:** Spin-resolved and photon-energy-dependent trARPES of the crossing.
- **Summary:** An X-shaped unoccupied dispersion is clearly seen; its surface and topological character rest on comparison with calculation, not on a measurement.

### D-02: Dirac-point energy

**Claim (verbatim).** "The Dirac point locates at about 290 meV above EF." (p. 4, Fig. 3(c-e))

**Internal evidence.** Read from Figs. 3(c,d) enlarged: crossing at 0.29 +- 0.02 eV. The value is given as "about".

**Literature.** None needed.

**Alternatives.** A pump-induced shift (surface photovoltage or heating) could move the level relative to equilibrium E_F; no spectra at other delays or unpumped reference are shown. The occupied band maxima sit near -0.1 eV in Fig. 3(a), while intensity in the pumped panels reaches about 0 eV, which the saturated colour scale prevents resolving.

**Standard practice.** Delay dependence and a fitted Dirac-point energy with uncertainty (P-12).

**Strongest reading.** A crossing at about 0.29 eV above E_F under the stated pump-probe conditions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), 3(d)
- **Summary:** The crossing in both cuts sits near 0.29-0.30 eV.

### D-03: Surface state spans the bulk gap

**Claim (verbatim).** "ARPES intensity plots measured at zero time-delay presented in Figs. 3(c-d) show that a TSS crossing the bulk band gap appears near Γ point" (p. 4)

**Internal evidence.** No bulk valence-band maximum or conduction-band minimum is marked in Figs. 3(c,d). The text places the bulk conduction band above 0.4 eV and the bulk valence band near E_F, which would leave a window of roughly 0.4 eV, against a calculated gap of about 50 meV (p. 4). The paper does not discuss this. The projected bulk gap at Gamma in Fig. 4(b) is also only about 50 meV, so projection onto the surface does not widen it.

**Literature.** None cited.

**Alternatives.** The window without bulk intensity may be a projected gap, or the bulk bands may be suppressed by matrix elements at 7.2 eV.

**Standard practice.** Bulk band edges located by photon-energy dependence or a projected-bulk overlay (P-10).

**Strongest reading.** The crossing lies in a region of low intensity between states near E_F and states above 0.4 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), 3(d), Fig. 4(a)
- **Would settle it:** Overlay of the k_z-projected bulk bands on Figs. 3(c,d), with measured band edges.
- **Summary:** The edges of the bulk gap are never identified in the data, and the apparent structure does not match a 50 meV gap.

### D-04: Dirac velocities

**Claim (verbatim).** "The band structure below EF shows linear dispersion, and the Dirac velocity is estimated to be about 1.34 eV Å−1 for Γ̄ − M̄ direction and 1.83 eV Å−1 for Γ̄ − K̄ direction." (p. 4, Fig. 3(c-d))

**Internal evidence.** No extracted peak positions, fit range or uncertainty is shown. Pixel measurement of the dashed guide lines (2100-px enlargement of the panels: 274 px per 0.2 1/Angstrom, 1032 px per eV; slope uncertainty about +-0.05) gives left/right slopes of 1.32/1.75 eV Angstrom in Fig. 3(c) and 2.13/1.97 in Fig. 3(d). Only one of the four (1.32 against 1.34) agrees with the quoted value for its direction within that uncertainty; neither Gamma-K line gives 1.83. The two sides of Gamma-M differ by 0.43, nearly the 0.49 quoted difference between directions. The dispersion described is "below EF"; the lines are below the Dirac point and above E_F. Both cuts are labelled k_y, although Fig. 3(e) takes k_x along Gamma-M, so Gamma-M cannot also be the k_y axis.

**Literature.** None cited.

**Alternatives.** Sample tilt or momentum-origin offset, curvature of the band and choice of fit window can each change the slopes at this level.

**Standard practice.** MDC peak fits with a stated window and errors, both sides of Gamma (P-13).

**Strongest reading.** Slopes of order 1.3-2 eV Angstrom below the Dirac point.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), 3(d), p. 4
- **Would settle it:** MDC fits on both branches of both cuts, with uncertainties and calibrated momentum axes.
- **Summary:** No fit or uncertainty is given, and the drawn lines have slopes of about 1.32 and 1.75 (Gamma-M) and 2.13 and 1.97 (Gamma-K) eV Angstrom.

### D-05: Anisotropic Dirac dispersion

**Claim (verbatim).** "The TSS and Dirac point at 290 meV above EF with anisotropic dispersion and 3-fold symmetric contours are observed via time-resolved ARPES." (Summary, p. 4)

**Internal evidence.** The anisotropy rests on the two velocities of D-04, whose left-right spread is comparable to the difference. Both drawn Gamma-K lines (2.13, 1.97) are steeper than both Gamma-M lines (1.32, 1.75), and the contours below the node are not circular, so the paper does offer a hint of direction dependence away from the node; the lines are guides with no stated fit, and the contour intensity carries the matrix-element effects the paper itself invokes (p. 4). The 3-fold appearance of the contours is judged in D-10.

**Literature.** For a surface with C3 symmetry the linear Dirac Hamiltonian is H = v(kx sigma_y - ky sigma_x), with equal velocities in x and y; anisotropy enters only through higher-order warping terms [C-001]. Symmetry argument: E^2 = k^T M k with M unchanged by a 120 degree rotation forces M proportional to the identity.

**Alternatives.** Warping or band curvature over the 0.1-0.25 eV below the node could give direction-dependent average slopes at finite k; that would not be an anisotropic Dirac velocity. A momentum-scale or alignment error could also give it.

**Standard practice.** Velocities extrapolated to the node, or a warping-model fit (P-13).

**Strongest reading.** Contour shape and slopes may differ with direction away from the node; not shown quantitatively.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c-e); C-001
- **Would settle it:** Constant-energy contour radii versus azimuth close to the Dirac point, fitted with a warping model.
- **Summary:** Guide lines and contours hint at anisotropy away from the node, but no fit establishes it; a velocity anisotropy at the node is symmetry-forbidden.

### D-06: Velocity difference in contours

**Claim (verbatim).** "The distinction in Dirac velocity can also be observed in the constant energy contour plot." (p. 4, Fig. 3(e))

**Internal evidence.** The contours near the Dirac point are broad blobs or near-circles; below it, intensity is strongly modulated. No radius versus azimuth is given.

**Literature.** None.

**Alternatives.** Matrix-element intensity variation can mimic a radius difference.

**Standard practice.** Radii from MDC fits (P-13).

**Strongest reading.** Contours change shape with energy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e)
- **Would settle it:** Radius-versus-azimuth plot.
- **Summary:** No contour radii along the two directions are extracted, and the maps do not show the difference by eye.

### D-07: Why no linear upper cone

**Claim (verbatim).** "The linear dispersion above Dirac point was not clearly observed in present experiment. It could be attributed to the fact that the linear dispersion above Dirac point exist in small energy range" (p. 4)

**Internal evidence.** The upper branch in Figs. 3(c,d) is well resolved and curves upward to beyond 0.4 eV. In Fig. 4(b) the upper branch reaches a maximum about 40 meV above the node, falls, then rises again, and stays within about 40 meV of the node out to about 0.3 1/Angstrom (taking Gamma-M = 2 pi/(sqrt(3) a) = 0.85 1/Angstrom). The measured branch is about 0.15 eV above the node already at 0.15 1/Angstrom. The small dip alone could be lost in the linewidth; a difference of this size is not explained by the 10 meV resolution.

**Literature.** A preprint finds that the ordered structure gives a W-shaped surface state and fails to reproduce its ARPES, while intermixed structures agree better [C-002].

**Alternatives.** Cation disorder, or an error in the ordered-structure calculation; pump-induced broadening.

**Standard practice.** Overlay of calculation on data (P-10).

**Strongest reading.** The upper branch near the node is curved rather than linear.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c-d), Fig. 4(b)
- **Would settle it:** Surface-state calculation with measured occupancies, overlaid on the data.
- **Summary:** The measured upper branch climbs far faster than the calculated one, which stays nearly flat; limited energy resolution does not explain this.

### D-08: Bulk conduction band above 0.4 eV

**Claim (verbatim).** "A bulk conduction band with higher binding energy can be seen in the energy range E − EF > 0.4 eV near Γ" (p. 4, Fig. 3(c-d))

**Internal evidence.** A weak pocket of intensity at k = 0 near 0.47 eV is visible. No photon-energy dependence is shown.

**Literature.** None.

**Alternatives.** Fig. 4(b) has a second surface-state crossing about 0.12 eV above the first; the measured feature, about 0.18 eV above the Dirac point, could be that state.

**Standard practice.** Photon-energy dependence (P-3).

**Strongest reading.** Additional unoccupied states exist near Gamma above 0.4 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c-d), Fig. 4(b)
- **Would settle it:** Photon-energy dependence or orbital-resolved slab calculation.
- **Summary:** A feature near 0.47 eV is visible, but nothing shows it is bulk, and "higher binding energy" is the wrong sense for states above E_F.

### D-09: Hexagonal contours below the node

**Claim (verbatim).** "The CECs below Dirac point show hexagonal symmetry and the spectral weight distribution can be attribute to matrix element effect" (p. 4, Fig. 3(e))

**Internal evidence.** At +190 meV two separated arcs with four clear corners appear; the sides near k_y = 0 are nearly absent.

**Literature.** Hexagonal warping is expected for such surfaces [C-001].

**Alternatives.** Bulk states near E_F could contribute at these energies.

**Standard practice.** Symmetrized or multi-geometry maps (P-2).

**Strongest reading.** Contours consistent with, but not demonstrating, sixfold shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e)
- **Would settle it:** Maps at a second light polarization or azimuth.
- **Summary:** The 190 meV map shows corner-like features consistent with a warped contour, but the full sixfold shape is not seen.

### D-10: Threefold contours at and above the node

**Check.** The description matches the intensity in Fig. 3(e); it is a statement about photoemission weight, which matrix elements can shape, not about the band contour alone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e)
- **Summary:** The maps show a triangular blob at 290 meV and near-circles with three-fold intensity modulation above.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
