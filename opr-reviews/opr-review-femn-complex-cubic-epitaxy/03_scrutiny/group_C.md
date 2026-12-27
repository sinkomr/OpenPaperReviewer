# Group C: Synchrotron XRD and GIWAXS

Passages re-read: pp. 5–7, Eqs. (1)–(2); Fig. 4 rendered at 110 dpi and the Fig. 4c,d panels at 300 dpi. Positions in Fig. 4c,d were read from the 300 dpi rendering by linear interpolation between axis ticks (estimated reading error ≈ ±0.03 Å⁻¹).

Reference values used below, all computed from a = 8.73 Å: reciprocal-lattice unit 2π/a = 0.7197 Å⁻¹; spacing along [101] or [-101] (unit vector) per index step 0.7197/√2 = 0.509 Å⁻¹; along [121]/√6, 0.294 Å⁻¹; along [1-11]/√3, 0.4155 Å⁻¹.

### C-01: out-of-plane peaks indexed as (h0h)

**Claim (verbatim).** "The diffraction peaks observed in the out-of-plane synchrotron XRD scan of the FeMn film can be indexed as the (101), (202), (303), and (404) reflections, located at 2θ = 11.60°, 23.62°, 35.40°, and 47.86°, respectively [Fig. 4(a)]." (p. 6)

**Internal evidence.** Fig. 4a shows peaks near the four stated angles plus MgO(111). Recomputed with λ = 1.253 Å: d = 6.200, 3.061, 2.061, 1.5445 Å, i.e. n·d = 6.20, 6.12, 6.18, 6.18 Å. Three peaks agree with one period within 0.3 %; the (202) value is 1 % off (it implies a = 8.66 Å against 8.74–8.77 Å for the others). For a = 8.73 Å the expected 2θ are 11.65°, 23.42°, 35.45°, 47.90°, so (202) is 0.20° high while the others are within 0.05° (Q-2). The (101) peak is at the lower edge of the scan and barely above noise in Fig. 4a. The series is a genuine ≈ 6.2 Å superperiod along the growth direction; (101), (202) and (404) cannot come from fcc or bcc Fe–Mn.

**Alternatives.** The strongest peak, (303) at d = 2.061 Å, coincides with the (110) spacing of a body-centred subcell of a/3 ≈ 2.91 Å (d = 2.058 Å) and lies close to where a close-packed (111) or bcc (110) Fe–Mn reflection with d ≈ 2.06–2.10 Å would fall; a minority bcc or fcc fraction could hide under it (P-36). No reference pattern or relative intensities are compared (P-35, P-37).

**Standard practice.** Calibrated 2θ scale and peak positions with uncertainties (P-38).

**Strongest reading.** As stated: four peaks indexable as (h0h), n = 1–4, of a ≈ 6.2 Å periodicity along the normal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: a ≈ 8.73 Å and agreement with STEM

**Claim (verbatim).** "Fitting the four peak positions using an X-ray wavelength of λ = 1.253 Å yields a cubic lattice parameter of a ≈ 8.73 Å, corresponding to an interplanar spacing of d(101) ≈ 6.17 Å, in good agreement with the HAADF-STEM measurements." (p. 6)

**Internal evidence.** Mean of the four single-peak values (8.767, 8.658, 8.743, 8.737 Å) is 8.726 Å, reproducing 8.73 Å; d(101) = 8.73/√2 = 6.173 Å. No uncertainty is given; the single-peak scatter (≈ 0.05 Å standard deviation, driven by (202)) suggests it is not negligible (P-3, P-4). Only one family along the normal is measured, so "cubic a" assumes cubic symmetry; in-plane spacing (strain) is not reported (P-44). No STEM spacing is reported, so "good agreement with the HAADF-STEM measurements" cannot be checked (P-56).

**Strongest reading.** The out-of-plane (101) spacing is ≈ 6.17–6.20 Å, which equals a/√2 for a cubic a ≈ 8.73 Å; agreement with STEM is asserted without a number.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Fig. 4a
- **Would settle it:** a fitted a with uncertainty, an in-plane spacing from an off-specular reflection, and the STEM-measured spacing with its calibration.

### C-03: systematic absences from body centring

**Check.** Eq. (1) is the standard body-centring factor: 1 + (−1)^(h+k+l) is 0 for odd and 2 for even h+k+l. Correct as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Fig. 4c features "closely matching" calculated reflections

**Claim (verbatim).** "In Fig. 4(c), the measured scattering features on the left and right exhibit Qᵥ values near 1.5 Å⁻¹, while the one near the top has a Qᵥ value around 2.5 Å⁻¹, closely matching the corresponding calculated Bragg reflections." (p. 7)

**Internal evidence.** The slice normal is [010] at Qn ≈ −2.06 Å⁻¹; the only reciprocal-lattice layer within ±0.10 Å⁻¹ is k = −3 at −2.159 Å⁻¹, at the edge of the slice. The calculated points then are (0,−3,3) and (3,−3,0) at (Qu, Qv) = (∓1.527, 1.527) and (2,−3,3), (3,−3,2) at (±0.509, 2.545), matching the open circles. Read from the figure, the observed features are at about (−1.67, 1.55), (+1.77, 1.42) and (+0.25, 2.51). Qv agrees within ≈ 0.1 Å⁻¹, as the text says. Qu does not: offsets are −0.14 and +0.24 Å⁻¹ for the side features, and the top feature lies about midway between the two calculated reflections at ±0.509 (0.26 Å⁻¹ from the nearer), half a reciprocal-lattice step. These offsets exceed the 0.10 Å⁻¹ slice half-width; no resolution or uncertainty is given (P-4, P-48). Raw GIWAXS images are not shown (P-10). The side features sit at reflections with all indices divisible by 3, which a body-centred subcell of a/3 also produces; the top feature is the only one in this slice that distinguishes the large cell, and it is the one that does not match.

**Alternatives.** Sample misalignment or refraction corrections; in-plane rotational variants (F-01) contributing features at other positions; a different in-plane lattice parameter. None is examined.

**Strongest reading.** In Fig. 4c the Qv coordinates agree with the cI58 reflections; the Qu coordinates differ by 0.14–0.26 Å⁻¹, and the one superstructure-specific feature cannot be assigned to a single calculated reflection.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Fig. 4 caption
- **Would settle it:** the raw reciprocal-space maps with indexed reflections, centroid uncertainties and instrument resolution, and a fit of the sample orientation matrix.

### C-05: Fig. 4d features in "good agreement"

**Claim (verbatim).** "Similarly, several scattering features in the differently oriented reciprocal-space slice shown in Fig. 4(d) exhibit good agreement with the calculated reflection positions." (p. 7)

**Internal evidence.** Slice normal [1-11] at Qn ≈ +2.40 Å⁻¹; the nearest layer, h − k + l = 6, is at 2.493 Å⁻¹ (again at the slice edge). Calculated points: (3,−3,0), (0,−3,3) at (±1.527, −0.881); (4,−1,1), (1,−1,4) at (±1.527, +0.881); (3,0,3) at (0, +1.763); (1,−4,1) at (0, −1.763). Observed: a cluster of three at (1.55–1.66, −0.44 to −0.72), one at (−1.78, −0.79), one at (+0.20, −1.74). The cluster is 0.16–0.44 Å⁻¹ from (3,−3,0); the left feature 0.26 Å⁻¹ from (0,−3,3); the bottom one 0.20 Å⁻¹ from (1,−4,1). Three observed features where one reflection is expected is not explained. As in C-04, the side reflections have all indices divisible by 3 (shared with an a/3 subcell); only (1,−4,1) is superstructure-specific. Four of six calculated reflections (all those with Qv > 0) have no observed counterpart, attributed in the caption to limited angular range.

**Alternatives.** Rotational variants, misorientation, a second phase; none tested.

**Strongest reading.** Observed features lie within ≈ 0.2–0.45 Å⁻¹ of calculated reflections in the lower half of the slice; one of them is superstructure-specific.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; Fig. 4 caption
- **Would settle it:** as for C-04: raw maps, indexed reflections, uncertainties and an orientation-matrix fit.

### C-06: large-unit-cell periodicity

**Claim (verbatim).** "The agreement between the measured diffraction patterns and the calculated reflections establishes a consistent picture of both the large-unit-cell periodicity" (p. 7)

**Internal evidence.** Along the growth direction, the (101), (202), (404) peaks establish a ≈ 6.2 Å periodicity, three times a bcc-type (110) spacing (C-01). In-plane, the superstructure-specific GIWAXS features are offset from calculated positions by 0.2–0.26 Å⁻¹ (C-04, C-05), and both slices are centred about 0.1 Å⁻¹ (≈ 4 %) from the nearest reciprocal-lattice layer for a = 8.73 Å, which would be expected if the features themselves lie off the layers. The three-dimensional cubic cell with a = 8.73 Å is therefore consistent with the out-of-plane data but not cleanly demonstrated in-plane.

**Strongest reading.** A large-period superstructure (≈ 6.2 Å along [101]) is established; that it is a cubic cell with a = 8.73 Å in all directions is plausible but not shown to within the stated agreement.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04, C-05
- **Basis:** paper: Fig. 4a,c,d
- **Would settle it:** off-specular reflections measured with a diffractometer (e.g. {330}, {411}, {332} families) giving in-plane and out-of-plane spacings.

### C-07: diffraction establishes the "intricate multisite atomic arrangement"

**Claim (verbatim).** "... and the intricate multisite atomic arrangement, providing strong support for the assignment of the complex cubic cI58 structure to the FeMn films." (p. 7)

**Internal evidence.** Only peak and centroid positions are compared. By the paper's own Eqs. (1)–(2), positions are set by the lattice (body-centred cubic, a); the 29-atom arrangement enters only through B_hkl, i.e. intensities. No intensities, no structure-factor comparison and no refinement are shown (P-37, P-39). The diffraction data therefore cannot speak to the multisite arrangement. The one diffraction feature that relies on cI58 specifically (a nonzero (101) with h+k+l even) is weak and at the edge of the scan.

**Alternatives.** Any body-centred structure with a ≈ 8.7 Å would give the same positions.

**Strongest reading.** Diffraction is consistent with a body-centred lattice of a ≈ 8.7 Å (C-06); the atomic arrangement rests on STEM (B-04).

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (1)–(2), p. 6; Fig. 4
- **Would settle it:** integrated intensities of several reflection families compared with |F_hkl|² calculated for cI58 and for alternatives, or a refinement.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06, C-07 (F-02)
- Registry changes made in this phase: none
