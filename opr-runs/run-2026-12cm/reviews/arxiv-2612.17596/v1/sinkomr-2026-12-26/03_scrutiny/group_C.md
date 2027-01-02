# Phase 3: Group C, Twist angle

### C-01: Delocalized-to-localized transition

**Claim (verbatim).** "and a twist-induced transition from delocalized to localized photonic modes." (Abstract)

**Internal evidence.** Fig. 3D shows stripes, Fig. 3H,L show arrays of spots repeating across tens of micrometres. That is a change from stripe to two-dimensionally modulated modes. A periodic spot array spread over the whole field is not a localised mode. No localisation measure (participation ratio, decay length, size against aperture) is given.

**Literature.** Two one-dimensional gratings with non-parallel wavevectors G1, G2 give a cavity length h1(G1·r) + h2(G2·r), which is exactly periodic on the lattice dual to (G1, G2) at every non-zero angle. All ideal eigenmodes are then Bloch waves. Wang et al. obtained localisation with incommensurate two-dimensional sublattices and contrast it with periodic systems whose modes are delocalised [C-001].

The real-space maps are plotted at about 2.01-2.05 eV and the momentum-space surfaces at 2.04-2.12 eV, while the lowest bands in Fig. 3B,F,J are at 1.92-1.95 eV; the text does not say which states the maps show.

**Alternatives.** 'Localized' could mean only that the field concentrates within each cell, as around a flat band; that is modulation of extended states, and the abstract contrasts it with 'delocalized'. Disorder, finite illumination or a finite aperture could localise modes; none is tested. Field maxima inside each unit cell are ordinary periodic modulation, which also occurs at 90°.

**Standard practice.** A localisation claim needs a size measure against system size and excitation (P-15).

**Strongest reading.** Twisting changes the mode pattern from stripes to a two-dimensional array, with reduced bandwidth possible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.3, p.7, Fig. 3D,H,L; C-001
- **Would settle it:** Mode participation ratio against illuminated area, or a disorder-resolved analysis showing states confined to one cell.
- **Summary:** Pattern becomes two-dimensional, but the potential stays periodic, so a localisation transition is not shown.

### C-02: Aligned lattices: 1D behaviour

**Check.** Aligned gratings are invariant along x, so no x gap is expected; Fig. 3B shows a ky gap and Fig. 3D stripes. The kx behaviour is shown only as an isosurface.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.7, Fig. 3B,D
- **Summary:** Follows from symmetry and is consistent with the data.

### C-03: 45 degrees: gaps in both directions

**Claim (verbatim).** "the 45-degree twist angle induces moiré-mediated inter-band coupling, manifesting as additional bandgaps and reconstructed dispersion features along both principal momentum directions" (p.7, Fig. 3F,H)

**Internal evidence.** Fig. 3F shows extra branches and broader features than Fig. 3B; Fig. 3H shows a segmented momentum-space isosurface. Gaps are not marked or quantified in either direction, and Fig. 3G shows many crossings that Fig. 3F does not resolve.

**Literature.** No outside source needed.

**Alternatives.** Isosurface breaks can come from intensity variation crossing the threshold; the threshold is not stated.

**Standard practice.** Two-dimensional momentum cuts with gap positions marked (P-6).

**Strongest reading.** The 45° spectrum is reconstructed relative to 0°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7, Fig. 3F-H
- **Would settle it:** kx and ky energy-momentum cuts at 45° with marked gaps.
- **Summary:** Reconstruction is visible; individual gaps are not quantified.

### C-04: Isotropic gaps at 90 degrees

**Claim (verbatim).** "and isotropic gap opening at 90°." (Fig. 3 caption)

**Internal evidence.** The lattices are 85 and 170 nm deep, so the two directions of the 90° structure have first-harmonic amplitudes differing by about 2. Equal (isotropic) gaps are not expected, and no gap widths along x and y are given.

**Literature.** No outside source needed.

**Alternatives.** Visual similarity of an isosurface in kx and ky does not test isotropy.

**Standard practice.** Quote both gap widths (P-9, P-8).

**Strongest reading.** Gaps or band reconstruction appear along both directions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3, p.5, Fig. 3 caption
- **Would settle it:** Fitted gap widths along kx and ky at 90°.
- **Summary:** Unequal depths argue against isotropy; no numbers given.

### C-05: Simulation fidelity shows control

**Claim (verbatim).** "the reasonably well quantitative agreement between experiment and theory unambiguously reflects the high degree of control of our system." (p.6, Fig. 3)

**Internal evidence.** Simulation and experiment share qualitative shapes, but lowest bands differ by about 50-60 meV (read ±10 meV): 1.92 vs 1.87 eV at 0°, 1.95 vs 1.89 at 45°, 1.94 vs 1.885 at 90°. At 45° several simulated branches are not resolved in the data. An offset of this size is large compared with gaps of a few tens of meV.

**Literature.** No outside source needed.

**Alternatives.** Shape agreement follows from the known lattice period and would survive length errors of tens of nm.

**Standard practice.** State residuals and fitted length per panel (P-20).

**Strongest reading.** The simulations reproduce the overall band topology qualitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6-7, Fig. 3
- **Would settle it:** Simulations with fitted cavity length and a residual table.
- **Summary:** Qualitative agreement only; offsets are tens of meV.

### C-06: Offsets come from drift

**Claim (verbatim).** "small thermal and mechanical drifts in mirror separation during the measurements caused the systematic energy shift between experiment and simulation." (p.7)

**Internal evidence.** The offset is attributed to drift, but no drift measurement or fitted length is shown. In Fig. 3 it has the same sign (experiment higher) in all three panels.

**Literature.** No outside source needed.

**Alternatives.** A systematic error in the nominal length or DBR thickness model gives the same one-sided offset; random drift would not prefer one sign.

**Standard practice.** Fit the length per spectrum or record a drift trace (P-18, P-20).

**Strongest reading.** A cavity-length mismatch explains the offset; its cause is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7
- **Would settle it:** A drift trace at fixed setpoints.
- **Summary:** Drift is asserted; a calibration offset fits as well.

### C-07: Planar-mirror control

**Claim (verbatim).** "In the absence of the top periodic lattice, all moiré-induced spectral features disappear and the dispersion reverts to that of an unperturbed single photonic lattice" (p.7, Fig. S6)

**Internal evidence.** Fig. S6 was not supplied. Fig. 1C is a related control (one lattice against a planar mirror) and shows a plain one-dimensional band structure.

**Standard practice.** The control is the right design (P-4).

**Strongest reading.** Fig. 1C is consistent with the statement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7
- **Would settle it:** Fig. S6.
- **Summary:** Evidence is in unavailable supplement.

### C-08: Effective mass values

**Claim (verbatim).** "Twisting to θ = 45° gives rise to additional moiré bands and significantly flattens the lowest band, increasing the effective mass almost twofold to (11.30 ± 0.70) × 10−6 m0." (p.8)

**Internal evidence.** Fit data, direction and method are in Fig. S7 and Text 2.3, not supplied. Ratio 11.30/6.32 = 1.79. A check with a weak-lattice plane-wave model (depth ratio 2:1, mass along x) gives m90 ≥ m45 for every strength (m45/m0 = 1.10 and m90/m0 = 1.18 at V/E_r = 0.15), since at 90° the deeper grating lies fully along x. The reported order is 45° > 90°. The direction used at 45° and 90° is not stated, so this is a flag, not a contradiction. Model: H = |k+q|²·E_r + 2V_t cos(G1·r) + 2V_b cos(G2·r), V_t = V_b/2, E_r = ħ²G²/2m = 60 meV, plane waves |n1|,|n2| ≤ 7, curvature of the lowest band along x at k=0.

**Literature.** No outside source needed.

**Alternatives.** Different cavity length, longitudinal mode, fit window or momentum direction between angles would change the fitted mass.

**Standard practice.** Show fitted bands, ranges, directions and cavity length (P-19).

**Strongest reading.** Three fitted curvatures differ.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.8
- **Would settle it:** Fig. S7 with fit ranges, direction, and cavity length at each angle.
- **Summary:** Values rest on unavailable data; their ordering is unexpected.

### C-09: Mass tunable in situ

**Claim (verbatim).** "The effective mass can thus be tuned in situ on a single device, without fabricating separate samples." (p.8)

**Internal evidence.** The statement rests on C-08. The changes (factor 1.5-1.8) are attributed to twist, with no control for cavity length at each angle. See the ordering note under C-08.

**Literature.** No outside source needed.

**Alternatives.** Length or detuning changes on repositioning; fit-window choice.

**Standard practice.** Mass against θ at fixed fitted length (P-19, P-5).

**Strongest reading.** Curvature can differ between settings.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: p.8, p.10
- **Would settle it:** Mass at several angles with fitted length held fixed, and return to 0° reproducing 6.3e-6 m0.
- **Summary:** Attribution to twist cannot be checked without the supplement.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: C-08
- Registry changes made in this phase: none
