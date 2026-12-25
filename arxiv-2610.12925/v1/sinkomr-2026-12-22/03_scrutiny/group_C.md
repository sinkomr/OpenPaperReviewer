# Phase 3: Group C, ARPES

### C-01: Sixfold multisheet Fermi surface

**Check.** The maps in Fig. 3a show several streaks in a roughly sixfold pattern. Intensity is uneven between equivalent directions, as matrix elements allow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The maps show a star-like multi-sheet pattern.

### C-02: Bulk origin

**Check.** Fig. 3d,e change markedly with photon energy, including the deep band. That supports dispersive bulk states; no wavevectors or velocities are extracted, so 'systematic' is shown only qualitatively, and matrix elements also change with energy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e
- **Summary:** Spectra change strongly between 100 and 160 eV, as bulk bands do.

### C-03: Band extremum at -0.5 eV

**Claim (verbatim).** "the second-derivative spectrum unambiguously resolves a local band extremum at E − EF ≈ −0.5 eV [green horizontal arrow in Fig. 3(b)], where the band flattens horizontally with a vanishing in-plane group velocity" (Sec. 3, Fig. 3b)

**Assessment.** Read at 300 dpi, the arrow in Fig. 3b is at about -0.67 ± 0.05 eV, not -0.5 eV. In the second-derivative image the alpha and beta branches run down and fade near -0.5 to -0.6 eV; no flat segment or turnaround can be traced, and no EDC or MDC peak positions are given. Second derivatives of noisy data with unstated smoothing can create or lose such features (P-11). The data show dispersive bands, not a located saddle.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** EDC/MDC fits tracing E(k) through the point in two orthogonal directions at the photon energy that reaches the calculated kz.
- **Summary:** No flat extremum is visible; the arrow sits near -0.67 eV in a noisy region.

### C-04: Direction contrast

**Claim (verbatim).** "the corresponding band branches disperse steeply and monotonically through this identical binding-energy window [green arrow in Fig. 3(c)] without forming an energy turnaround or dispersion plateau" (Sec. 3, Fig. 3c)

**Assessment.** Both cuts show branches dispersing through -0.5 eV; the arrows sit at different energies in b and c. No dispersions are extracted, so the contrast used to identify a saddle is not demonstrated. A saddle also needs opposite curvature in the two directions, which two cuts through Gamma do not test at a point 0.5 Å-1 away.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** Extracted E(k) for cuts through the candidate point, parallel and perpendicular to Gamma-K.
- **Summary:** The two cuts are not distinguishable in the way claimed without extracted dispersions.

### C-05: Persistence across photon energy

**Claim (verbatim).** "this valence-band extremum persists robustly across the entire excitation window (hν = 100–160 eV)" (Sec. 3, Fig. 3d)

**Assessment.** The panels of Fig. 3d differ strongly, and none shows a marked or traceable extremum at -0.5 eV. Persistence over all kz would also conflict with assigning the feature to a saddle specifically at kz = π/c.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Extracted extremum energy and momentum against photon energy with uncertainties.
- **Summary:** Fig. 3d changes strongly with photon energy and no extremum is marked or traced.

### C-06: Contour reconfiguration

**Claim (verbatim).** "the central pocket expands while the outer lobes pinch off and detach, transitioning from an interconnected hexagonal geometry at EF into isolated, star-like petals at deeper binding energies" (Sec. 3, Fig. 3a)

**Assessment.** From -0.2 to -1.0 eV the maps keep the same star of streaks with changing contrast; no closed contour that opens or detaches can be followed, and no contour extraction is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Contours extracted from MDC fits at closely spaced energies across -0.5 eV.
- **Summary:** The plotted maps show the same streak pattern at all energies, without a visible pinch-off.

### C-07: Quasi-2D sheets at EF

**Claim (verbatim).** "The Fermi surface exhibits an orbital-dependent crossover from quasi-two-dimensional cylindrical sheets to a corrugated three-dimensional structure along kz." (Abstract; Sec. 3, Fig. 3f)

**Assessment.** Judged: the existence of quasi-two-dimensional cylindrical Fermi sheets (kz dispersion at depth is C-08). The paper's own calculation gives different Fermi surfaces at kz = 0 and π/c (Fig. 4c,d), states that bands crossing EF shift by 0.14-0.60 eV between these planes, and later attributes the AMR to corrugated open orbits along kz. The measured 0 eV map in Fig. 3f shows arcs that follow the constant-photon-energy boundary of the sampled region, not sheets running parallel to kz. Along Γ–A a band crosses EF (Fig. 4b,g). The central contour has a similar size in Fig. 4c and 4d, so one sheet may disperse weakly, but no sheet is traced against kz. No orbital-resolved analysis of an 'orbital-dependent' crossover is shown. Absence of visible modulation at EF can come from kz broadening (0.2 Å-1 against a zone period 0.52 Å-1).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, Fig. 4c,d, Sec. 3
- **Would settle it:** MDC peak positions of each Fermi crossing against kz, with intensity normalized per photon energy.
- **Summary:** The paper's calculations give a strongly kz-dependent Fermi surface, and the 0 eV map shows no cylinders.

### C-08: kz modulation at depth

**Check.** The -0.5 and -0.7 eV panels show intensity maxima near kz 5.45 and 6.0 Å-1, close to 2π/c = 0.52 Å-1. Only about two periods are seen, and the modulation is of intensity, not an extracted band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Summary:** Intensity modulations spaced about 0.5 Å-1 appear at -0.5 eV.

### C-09: Inner potential

**Claim (verbatim).** "with an experimentally determined inner potential V0 ≃ 5 eV" (Sec. 3)

**Assessment.** No periodicity fit or high-symmetry assignment that fixes V0 is shown, and no uncertainty is given (P-15). Assignments of 100 eV to kz = 0 and 160 eV to π/c depend on it. With V0 = 5 eV and a 4.5 eV work function (my assumption) 130 eV gives kz ≈ 11.3 (2π/c), neither plane.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3
- **Would settle it:** Show the fit of kz periodicity that fixes V0, with its uncertainty.
- **Summary:** No determination of V0 is shown.

### C-10: Apex shift reproduced

**Claim (verbatim).** "The calculated valence-band apex shifts from −0.28 eV at Γ down to −0.97 eV at A, accurately reproducing the experimentally resolved energy downshift and avoided-crossing gap" (Sec. 3, Figs. 3d,e, 4g)

**Assessment.** No measured apex energy or gap size is quoted, and calculation is not overlaid on data. Features in the 100 and 160 eV panels change in shape and by amounts not obviously equal to 0.7 eV. Qualitative downshift of a deep feature is visible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d, 3e, 4g
- **Would settle it:** Measured apex and gap values with uncertainties, overlaid on the calculated bands.
- **Summary:** No measured apex energies or gap are extracted or overlaid.

### C-11: Hexagon-to-star agreement

**Claim (verbatim).** "the calculated constant-energy Fermi surface sections reproduce the observed topological crossover from an interconnected hexagon at kz = 0 to isolated, star-like petals at kz = π/c" (Sec. 3, Figs. 4c,d, 3a)

**Assessment.** Fig. 4c,d are Fermi-energy sections at two kz values. Fig. 3a, cited as the matching observation, is a binding-energy series at a single photon energy (130 eV). These are different variables, so the comparison does not test the calculation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d caption; Fig. 3a caption
- **Would settle it:** Measured Fermi surface maps at 100 and 160 eV beside Fig. 4c,d.
- **Summary:** Calculation varies kz at EF; the measurement compared with it varies energy at one photon energy, so agreement is not tested.

### C-12: Broadened spectral function

**Claim (verbatim).** "the kz-broadened bulk spectral function [Fig. 4(f)] displays diffuse, widened bands that faithfully reproduce the experimental intensity distribution" (Sec. 3, Fig. 4f)

**Assessment.** Fig. 4f is not placed against data on common axes; the resemblance is a broad diffuse region. The broadening itself is a reasonable procedure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f, Fig. 3b
- **Would settle it:** Overlay or side-by-side on identical axes.
- **Summary:** No side-by-side or quantitative comparison is shown.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 8 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06
- Registry changes made in this phase: none
