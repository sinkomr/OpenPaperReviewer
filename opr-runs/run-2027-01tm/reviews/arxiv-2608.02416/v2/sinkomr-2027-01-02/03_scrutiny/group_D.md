# Group D: dichroic ARPES

Measurements below were made on the images embedded in the PDF and on a 600 dpi render of p. 5. Map values are (red − blue)/255 in the colour image, a proxy for the plotted dichroism, since no colour bar is given.

### D-01: modulations that move toward A

**Claim (verbatim).** "we observe abrupt modulations of the photoemission intensity at the expected in-plane momentum values that move concentrically towards the A point as a function of increasing binding energy" (p. 4)

**Internal evidence.** Fig. 5c–e are dominated by a smooth left–right background that reaches ±0.4 to ±0.6 near |kx| = 0.4 Å⁻¹. At −2.0 eV (panel e) there is an inner region of reversed sign inside |kx| ≈ 0.2 Å⁻¹ (mean about 0.1). Panels c and d show no comparable reversal; their inner structure is at the level of the pixel noise (about 0.05). A concentric motion with energy cannot be followed through the three panels. The maps are antisymmetric under kx → −kx (pixel correlation −0.998 to −0.999 between each map and its mirror), so the left–right sign change at kx = 0 is built in. No colour bar, raw intensity maps, resolution or sample count is given.

**Literature.** Figgemeier et al., the method followed, define LD = I(kx) − I(−kx) [C-004]; that definition produces this antisymmetry. The paper's own definition is in the missing supplement.

**Alternatives.** Dispersing bands with smooth matrix-element asymmetry give energy-dependent contours in such a difference map with no nodal line; not excluded.

**Standard practice.** P-5, P-8, P-9, P-10: not met.

**Strongest reading.** The difference map has energy-dependent structure, with an inner sign reversal at −2.0 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c–e
- **Would settle it:** raw I(kx) maps over a fine energy series with momentum cuts and error bars.
- **Summary:** Energy-dependent structure exists, but no abrupt features or concentric motion at expected momenta are demonstrated.

### D-02: six triangles match NL1

**Claim (verbatim).** "the observation of six warped triangles, at which the LD exhibits a clear sign reversal, remarkably matches the positions of NL1." (p. 4)

**Internal evidence.** (1) Position. In Fig. 2b the loops on the kx axis span |kx| ≈ 0.29–0.36 Å⁻¹ and the other four are centred near (0.16, 0.29) Å⁻¹, a radius of about 0.33 Å⁻¹. In Fig. 5d the dotted triangles on the kx direction span |kx| ≈ 0.13–0.21 Å⁻¹ and the others are centred near |kx| = 0.08 Å⁻¹, a radius of about 0.16–0.17 Å⁻¹ from the pattern centre. That is about half the calculated value, far outside the reading uncertainty of 0.01 Å⁻¹. The pattern is also centred at ky ≈ +0.035 Å⁻¹ instead of 0. (2) Signal. The mean map value inside the six dotted triangles is between −0.03 and +0.04, no larger than the pixel noise (about 0.03–0.05) and well inside the scatter of equal-sized patches placed at random within |kx| < 0.2 Å⁻¹ (standard deviation about 0.06–0.09). The visible features are the dotted lines drawn on the map. (3) Left–right pairs have opposite signs necessarily (D-01).

**Literature.** Figgemeier et al. show a reversal at a line node against photoemission calculations [C-004]; no such calculation is shown here.

**Alternatives.** Noise; a smooth matrix-element background. Neither is excluded.

**Standard practice.** P-6, P-7, P-10: not met.

**Strongest reading.** None: no triangular sign structure is resolved, and the overlay is not at the calculated positions.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2b against Fig. 5d
- **Would settle it:** the calculated loops overlaid at their Fig. 2 momenta on maps whose noise is quantified, with a matrix-element calculation.
- **Summary:** The overlay is at about half the calculated momentum and encloses no signal above noise.

### D-03: experimental signature of the nodal line

**Claim (verbatim).** "Using linear dichroism in angle-resolved photoemission spectroscopy, we show a signature of the nodal line at the border of the Brillouin zone." (Abstract)

**Internal evidence.** Rests on D-01 and D-02. The conclusions go further ("was observed experimentally") although p. 4 declines to call the features nodal lines. No band crossing is resolved in Fig. 5b, there is no photon-energy (kz) dependence, and the energies need a shift that is not given (D-06).

**Literature.** [C-004] used photon-energy dependence and calculations to tie a dichroism reversal to a line node.

**Alternatives.** As in D-01 and D-02.

**Standard practice.** P-4, P-5, P-12, P-13: not met.

**Strongest reading.** ARPES data were taken near the A plane and show energy-dependent dichroic structure.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5, p. 4; Fig. 2b
- **Would settle it:** resolved crossing bands at the Fig. 2 momenta and energies, followed in kz.
- **Summary:** Nothing shown identifies a nodal line.

### D-04: domains and sixfold symmetry

**Claim (verbatim).** "These experimental data were obtained on multidomain samples with no preferential Néel vector orientation, suggesting preserved 6-fold symmetry of the observed features." (p. 4)

**Internal evidence.** No domain measurement. The maps show a twofold, left–right pattern; sixfold symmetry is not demonstrated. The overlay is not centred on ky = 0.

**Literature.** None.

**Alternatives.** An unequal domain population; not tested.

**Standard practice.** P-11.

**Strongest reading.** Averaging over three equal domain orientations would restore sixfold symmetry of the band energies; the light geometry still breaks it in intensity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, p. 4
- **Would settle it:** a symmetry analysis of unsymmetrised maps.
- **Summary:** Sixfold symmetry is asserted, not shown.

### D-05: hidden orbital polarization

**Claim (verbatim).** "a plausible explanation of why we observe these features is locally broken inversion symmetry and sensitivity to local (hidden) orbital polarization" (p. 4)

**Internal evidence.** It explains a sign structure that is not established (D-02). No orbital-momentum calculation is shown.

**Literature.** Refs. [90], [91] were not opened.

**Alternatives.** With one light polarization and a kx-difference, experimental-geometry matrix elements give a sign change without any orbital polarization.

**Standard practice.** P-6.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 4
- **Would settle it:** a one-step photoemission calculation with and without the orbital texture.
- **Summary:** Proposed without calculation for an unestablished feature.

### D-06: agreement after revising EF

**Claim (verbatim).** "Despite the corresponding shift of the EB values, the agreement with bulk calculations remains unaffected." (p. 4)

**Internal evidence.** The calculated loops are at −1.50 to −1.72 eV (Fig. 2b); the overlay is drawn at −2.25 eV. That is an offset of 0.5–0.75 eV, larger than or at the top of "a few hundred meV". The shift and the calibration are only in the missing supplement. The loops disperse by 0.22 eV but are drawn whole on one cut with ±0.02 eV window.

**Literature.** None opened. The paper cites its refs. [31], [92] for the earlier EF; the comparison itself cannot be checked.

**Alternatives.** A shift chosen to bring data and calculation together; not excluded.

**Standard practice.** P-3, P-4, P-7.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Figs. 2b, 5d
- **Would settle it:** the EF calibration and the energy offset used, fixed independently of the overlay.
- **Summary:** The energy mapping between calculation and data is not given.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
