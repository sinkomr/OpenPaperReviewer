# Group C

### C-01: Anisotropic transient reflectivity

**Check.** Fig. 3a: plateaus of about 73 and 98 µV for the two polarizations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly shown.

### C-02: Carrier effective mass explains the ΔR anisotropy

**Claim (verbatim).** "The one that is parallel to the FP exhibits a smaller change in reflectivity than the perpendicular one, because of the effective mass difference of carriers along the two axes." (Fig. 3 caption)

**Internal evidence.** Asserted in the Fig. 3 caption with no estimate, and in tension with the main-text statement that carriers' direct optical response is negligible (A-04). Fig. 3a also shows the perpendicular trace still rising to about 3 ps while the parallel one is flat after 0.4 ps.

**Literature.** No source is cited.

**Alternatives.** Lattice (order-parameter) change; band filling; heating.

**Standard practice.** An effective-mass or Drude estimate at the probe wavelength (P-10).

**Strongest reading.** The two polarizations respond differently; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 caption, Fig. 3a
- **Would settle it:** A quantitative carrier-response estimate, or a probe-wavelength dependence.
- **Summary:** The attribution is asserted without an estimate; no conclusion rests on it, and the carrier question is judged under A-04.

### C-03: No in-plane rotation

**Check.** At 0.58 mJ/cm2 the residual anisotropy is too small to fix its axis from the figure. In Fig. 3b the extrema of R and ΔR at 0.30 mJ/cm2 stay at the crystal axes; the Fig. 3c plots keep the axes within reading accuracy. Only these fluences are shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown at the displayed fluences.

### C-04: Polar plots contract then expand

**Check.** The plots are normalized. The radius along c-perp stays fixed while the radius along c-parallel grows and then shrinks (Fig. 3c), so what changes is the anisotropy; "first contract then expand" reads the wrong way along c-parallel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Show unnormalized R or reword.
- **Summary:** The anisotropy falls then rises; the wording does not match the normalized plots.

### C-05: Refractive indices from Fresnel fits

**Claim (verbatim).** "The time-dependent ordinary and extraordinary refractive indices, no and ne , are extracted from the polar plots of R by means of numerical fittings to Fresnel equations" (Fig. 3 caption)

**Internal evidence.** The procedure is in Note 3, not supplied. No static indices, probe wavelength or incidence model for the 26 nm excited layer are given. A simple normal-incidence estimate from Fig. 3b, Δn = A (n^2-1)/4 with n = 2.36 assumed, gives 0.027 unpumped and 0.012 at 0.30 mJ/cm2, where Fig. 3d plots 0.0070 (factor 1.7). The estimate would match only for n about 1.9.

**Literature.** No source.

**Alternatives.** A thin-layer (depth-profile) model can change the result.

**Standard practice.** State the model and inputs (P-3, P-5).

**Strongest reading.** Indices were fitted by an unstated procedure.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 caption, Figs. 3b, 3d
- **Would settle it:** Note 3 with the static indices, probe wavelength, and layer model.
- **Summary:** The fit is not described and a simple estimate from Fig. 3b does not reproduce the plotted value.

### C-06: Valley at 0.56 in Δn

**Claim (verbatim).** "It is clear in (d) that a threshold-like feature at 0.56 ± 0.04 mJ/cm2 is observable" (Fig. 3 caption)

**Internal evidence.** Fig. 3d has a clear minimum. The lowest point is at 0.6 mJ/cm2, inside 0.56 ± 0.04 at its edge; a three-point parabola gives about 0.62, as does the guide line. No fit is described. The offset is within the 0.1 mJ/cm2 spacing and leaves the minimum standing.

**Literature.** None.

**Alternatives.** As B-02.

**Standard practice.** A fit with uncertainty (P-2). The single 'typical error bar' has no definition and no sample count (P-8).

**Strongest reading.** Δn(5 ps) has a minimum near 0.6 ± 0.05 mJ/cm2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** The fit that gives 0.56.
- **Summary:** A minimum is shown near 0.6 mJ/cm2; the quoted 0.56 ± 0.04 reaches the lowest point but not the fitted 0.62.

### C-07: Excellent agreement of the two thresholds

**Claim (verbatim).** "The threshold observed is in excellent agreement with the 0.56 ± 0.04 mJ/cm2 threshold revealed by ultrafast polarimetry." (p. 4)

**Internal evidence.** The minima are 0.40 to 0.50 mJ/cm2 in Fig. 2b (0.46 at 5 ps, the delay used in Fig. 3d) and about 0.62 in Fig. 3d. The difference of about 0.16 mJ/cm2 is larger than the ±0.04 quoted and the 0.1 mJ/cm2 point spacing.

**Literature.** None.

**Alternatives.** Fluence calibration differing between the two set-ups.

**Standard practice.** A common fit to both data sets.

**Strongest reading.** Both show a valley at sub-mJ fluence, within about 40% of each other.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3d
- **Would settle it:** Tabulated data and a common fitting procedure.
- **Summary:** The plotted minima differ by about 0.16 mJ/cm2.

### C-08: Near-zero index difference, nearly circular plot

**Claim (verbatim).** "At the threshold fluence, the difference in refractive index is close to zero, therefore, as shown in Fig. 3c, a polar plot around this threshold fluence is a nearly perfect circle." (p. 4)

**Internal evidence.** Fig. 3d falls to 0.0018, about 10% of its 0.05 mJ/cm2 value. The Fig. 3c plot at 0.58 mJ/cm2, fitted here with a cos 2θ term, has A = 0.5 to 0.6%, about 27% of that at 0.05 mJ/cm2 (2.1%), and visibly unequal axes. The two panels do not scale together (ratios 1.2 mJ/cm2: 0.49 versus 0.35; 2.5 mJ/cm2: 0.88 versus 0.72).

**Literature.** None.

**Alternatives.** Fitting choices in Note 3; unexcited crystal below the pumped layer, which would leave a residual anisotropy even if the surface were isotropic.

**Standard practice.** As C-05.

**Strongest reading.** The anisotropy is strongly reduced, to about a quarter in the polar data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 3d
- **Would settle it:** Unnormalized polar data with fits.
- **Summary:** Strongly reduced, but the raw polar plot keeps about a quarter of its low-fluence anisotropy.

### C-09: In-plane polarization almost vanishes

**Claim (verbatim).** "This optical isotropy observed in BTO single crystals indicates that the in-plane FP almost vanishes" (p. 4)

**Internal evidence.** Rests on C-08 and A-04. The reflectometry shows a large reduction: Δn falls to about 10% (Fig. 3d) and the raw polar anisotropy to about a quarter (Fig. 3c); a surface-layer suppression would leave such a residue, because the probe also sees unexcited crystal. But the polarimetry at the same fluences changes several times less than that reflectivity change implies (B-04), and attribution to polarization depends on A-04.

**Literature.** [26] finds a change of a few percent in polarization at higher fluence in a film [C-001].

**Alternatives.** Carrier anisotropy opposing the static term; domains.

**Standard practice.** Order-parameter probe (P-6, P-10).

**Strongest reading.** The reflected anisotropy is strongly reduced near 0.6 mJ/cm2; how much of the polarization is lost is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3b, 3c
- **Would settle it:** SHG or diffraction across the valley.
- **Summary:** The reflectometry shows a strong reduction of anisotropy, but the polarimetry disagrees in size and carriers are not excluded.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-06, C-08
- Registry changes made in this phase: none
