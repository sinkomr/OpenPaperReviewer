# Scrutiny, group C: Magnetic scattering and models

### C-01: Three incommensurate satellites

**Claim (verbatim).** "One of the reflections (labeled q1 in Fig. 7(b)) can be indexed using the q-vector q1 = (0.059, 0.019, 0.5). The other two reflections can be indexed using q2 and q3, which are obtained by threefold rotations of q1 about the c∗ axis." (Sec. 4.2, p. 15)

**Internal evidence.** Fig. 7(b) shows strong q1 and q3 and a much weaker q2 near the indexed positions.

**Literature.** Detailed structure deferred to work in preparation.

**Alternatives.** A multiple-q state and three single-q domains give the same positions; the paper does not claim either.

**Standard practice.** Fitted peak positions with errors would be usual (P-3).

**Strongest reading.** As written, to the precision of the maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(b),(d)
- **Summary:** Three satellites sit at threefold-related offsets; q2 is weak and q has no quoted uncertainty.

### C-02: Cause of unequal intensities

**Claim (verbatim).** "Note that the unequal distribution of the magnetic intensities would be due to the orientations of the Fourier-transformed magnetic moments with respect to the direction of the scattering vector." (Sec. 4.2, p. 15)

**Internal evidence.** No calculation of the three intensities is given. q2 is far weaker than q1 and q3.

**Literature.** None.

**Alternatives.** Unequal q-domain populations are the ordinary cause of unequal threefold satellites in a single crystal; acceptance edge and finite omega range are others. None is addressed.

**Standard practice.** Compare calculated with measured intensities over several zones (P-6).

**Strongest reading.** Orientation factors may contribute.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2; Fig. 7(b)
- **Would settle it:** Satellite intensities at several zone centres, or after thermal cycling through TN.
- **Summary:** Unequal domain populations, resolution and integration range are not excluded.

### C-03: Satellites not coplanar with the origin

**Check.** At L = 1.5 the three in-plane positions form a triangle of non-zero area, so the three vectors are linearly independent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7(a),(b)
- **Summary:** Three non-collinear points at common L = 1.5 cannot share a plane through the origin.

### C-04: Polarization-dependent out-of-plane intensities

**Claim (verbatim).** "We have successfully observed polarization-dependent intensities of out-of-plane incommensurate magnetic reflections" (Abstract)

**Internal evidence.** Integrating the plotted points gives asymmetry about +0.30 (q1) and -0.51 (q3), matching Table 2; both differ from zero by several standard errors.

**Literature.** None needed.

**Alternatives.** A wrong flipper state or time-drift would act with one sign on both peaks; the signs are opposite.

**Standard practice.** Raw and corrected maps for the magnetic peaks would be a useful addition (P-7).

**Strongest reading.** As written; the out-of-plane offset is small (A-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7(f),(g); Table 2
- **Summary:** Opposite-sign contrast at q1 and q3 is well above the error bars.

### C-05: Measured asymmetries

**Claim (verbatim).** "The asymmetry of the line profiles, defined as (I++ − I+−)/(I++ + I+−), was calculated from the integrated intensities, and the results are summarized in Table 2." (Sec. 4.2, p. 19; Table 2)

**Internal evidence.** Values 0.30±0.04 and -0.49±0.10 are reproduced from the plotted points.

**Literature.** None.

**Alternatives.** Pp±0.06 alone changes the scale by about ±7% (±0.02, ±0.03); if Fig. 4(c) were right (Pp near 0.98) the values would be about 0.26 and -0.43.

**Standard practice.** Combined statistical and calibration uncertainty (P-3).

**Strongest reading.** Signs are robust; magnitudes carry an extra systematic of order 10%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; Sec. 4.1
- **Would settle it:** An error budget for Table 2 including Pp, Pa and background.
- **Summary:** Errors look statistical only; the calibration uncertainty in Pp is not shown to be included.

### C-06: c-axis model rejected

**Check.** Recomputed with M_perp and a vertical polarization: -1.00 (q1), -0.99 (q3); inconsistent with +0.30.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2
- **Summary:** Recomputed values are -1.00 and -0.99.

### C-07: Axes in the scattering plane

**Claim (verbatim).** "the spin-flip scattering arises from the Fourier-transformed magnetization components in the xy plane, which contains the a and c axes" (Sec. 4.2, p. 19)

**Internal evidence.** x is along -H (a*) and y along c (Fig. 7(a)). a* is perpendicular to b and c, so a* and direct a differ by 30 deg; the direct a axis therefore has a vertical component of a/2.

**Literature.** Elementary crystallography.

**Alternatives.** A different meaning of 'a' (a*) would make the sentence right but conflicts with phi being measured from the direct a axis.

**Standard practice.** State axes consistently (P-10).

**Strongest reading.** The xy plane contains a* and c. The Table 2 values are reproduced (within 0.02) with the direct a axis in its correct place, so the calculation appears unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1 (hexagonal setting, (H,0,L) horizontal)
- **Would settle it:** Correct the sentence or define the axes.
- **Summary:** In the hexagonal setting the (H0L) plane holds a* and c, and the direct a axis is 30 deg out of it.

### C-08: Fitted oblique moment direction

**Claim (verbatim).** "A least-squares analysis was performed to determine θ and ϕ, yielding θ = 49.5◦ and ϕ = 108.5◦." (Sec. 4.2, p. 19)

**Internal evidence.** Recomputing (hexagonal axes, q3 moment rotated by -120 deg from q1, P vertical) gives 0.28 and -0.48 at the quoted angles, confirming the model. The same calculation over 0 <= theta <= 90 deg, 0 <= phi < 360 deg finds four exact solutions for (0.30, -0.49): (theta, phi) = (50, 109), (70, 181), (56, 318), (40, 201) deg. Within chi^2 < 2.3 theta spans about 37-86 deg.

**Literature.** Detailed analysis deferred to unpublished work. Neither the Abstract nor Sec. 5 states the angles, and no conclusion is drawn from their values (Sec. 4.2, p. 19), so a caveat on uniqueness leaves the paper's conclusions standing.

**Alternatives.** Besides the other three solutions: a helical or cycloidal (complex) Fourier moment, site-dependent moments, or a different relation between the q1 and q3 moments. None is tested.

**Standard practice.** A moment fit needs more independent reflections than parameters, uncertainties and a degeneracy check (P-14).

**Strongest reading.** The data exclude a purely c-axis collinear model; (49.5, 108.5) is one compatible direction, not a determination.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2; Sec. 4.2
- **Would settle it:** Asymmetries at further magnetic reflections, or with other polarization directions, with the full solution set and uncertainties reported.
- **Summary:** Two asymmetries fix two angles with no redundancy, and at least four directions fit equally well.

### C-09: Polarization analysis in 3D demonstrated

**Claim (verbatim).** "These results demonstrate that the combination of a 3He-NSF and a 2D detector enables polarization analysis of magnetic reflections distributed in three-dimensional reciprocal space." (Sec. 4.2, p. 19)

**Internal evidence.** Two satellites, one with K = +0.08, one with K = -0.02, were analysed.

**Literature.** None.

**Alternatives.** None beyond A-01.

**Standard practice.** Wider vertical coverage would strengthen it (optional).

**Strongest reading.** As written for reflections within the acceptance and near the plane.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Table 2
- **Summary:** Analysis at two satellites with different out-of-plane offsets is shown.

### C-10: Effective for complex magnetic structures

**Claim (verbatim).** "demonstrating the effectiveness of the present method for analyzing complex magnetic structures" (Abstract)

**Internal evidence.** Asymmetries at two satellites reject one model; the fitted alternative is not unique (C-08) and the structure is deferred.

**Literature.** None.

**Alternatives.** The authors could reply that the claim is about analysing, not solving, a structure, and that the full analysis is deferred (p. 19); the abstract's wording is still wider than rejection of one model. The same conclusion about non-c moments could follow from a two-reflection point-detector measurement with a tilted sample.

**Standard practice.** Structure analysis normally uses many reflections (P-14, P-8).

**Strongest reading.** The method measures polarization asymmetries of incommensurate satellites near the horizontal plane that can discriminate between simple moment models.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2; Table 2
- **Would settle it:** A structure solution, or unique constraint, from data taken with this set-up.
- **Summary:** Measurement of spin-state contrast is shown; a structure analysis is not.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-08
- Registry changes made in this phase: none
