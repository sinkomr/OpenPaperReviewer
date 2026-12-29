# Group B: Zero-field second harmonic

### B-01: SHG from the film, not mica

**Check.** The film spectrum peaks at 5 arb. u. near 1.37 THz; mica stays at 0.4 to 0.7 across the band (Fig. 2b). The substrate control answers the obvious alternative of source harmonics leaking through the filters (P-5).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 1.38 THz peak is about ten times the mica level.

### B-02: No change with ellipticity

**Check.** Read from Fig. 2c: 2f about 0.066 linear and 0.055 elliptical (ratio 0.83); 1f ratio 0.85; 3f ratio 0.15. Relative to the fundamental, 2f is unchanged to a few per cent. Only two polarization states were measured and no uncertainty is drawn.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 2f peak moves far less than the 3f peak.

### B-03: THG ellipticity dependence

**Check.** 0.49/0.075 ≈ 6.5 from the panel, which is 'approximately five' to the precision of a two-point comparison. [C-006] reports efficient control of third-harmonic yield by ellipticity in the same material family.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peak ratio about 6.5 and the cited work reports strong ellipticity control of THG.

### B-04: Sublinear intensity scaling

**Check.** Refitting the deposited eight points [C-009] with their standard deviations (not the tripled bars plotted): k = 2.3 ± 0.3; a linear law gives χ² = 112 for 6 degrees of freedom. The best power law still has χ² ≈ 21 for 5 degrees of freedom, driven by two points near intensity 0.37 that differ (0.82 and 0.56), so the exact exponent is less secure than the sublinearity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A linear law is rejected by the deposited values.

### B-05: Error bars of Fig. 2d

**Claim (verbatim).** "Error bars represent the standard deviation." (Fig. 2 caption, p.3)

**Checks.** The script figure_2_thz_shg.py in the deposit [C-009] sets the plotted error to 3 × the stored spread (and, for the zero-intensity point, to the mica noise level). The bar at the highest intensity in the figure, about ±0.33, is three times 0.11. The conclusion on sublinearity is unaffected. Checklist: P-11.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d caption; C-009
- **Would settle it:** A corrected caption or bars.
- **Summary:** The deposited plotting script draws three times the stored standard deviation.

### B-06: Surface SHG excluded by scaling

**Claim (verbatim).** "This unusual dependence deviates significantly from the linear scaling expected for surface SHG, which becomes allowed when inversion symmetry is broken at the surface." (p.3)

**Checks.** The data exclude a perturbative surface χ(2), which scales linearly. A surface term driven by hot carriers need not: the third harmonic in the same film is itself non-perturbative [C-002]. The rotation data (B-10) give the better argument. Checklist: P-6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** A rotation or two-sided measurement separating surface from bulk-gradient terms.
- **Summary:** Sublinearity excludes a perturbative χ(2) only.

### B-07: THG isotropic

**Check.** Deposited third-harmonic amplitudes [C-009] range from 0.066 to 0.083; phases scatter by some tens of degrees with no step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Deposited amplitudes stay within about ±12%.

### B-08: Two phase regions

**Claim (verbatim).** "the SHG phase exhibits two distinct angular regions, 195◦–315◦ and 315◦–195◦, separated by step-like phase changes" (p.3, Fig. 2f)

**Checks.** The second-harmonic phase jumps by well over 100° at two angles while the third-harmonic phase does not. The stated 234° ± 13° is a circular difference of 126°, which is 54° from reversal and 126° from in phase, as the text says. Checklist: P-16.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Summary:** The step is far larger than the point-to-point scatter.

### B-09: Interface field explains the asymmetry

**Claim (verbatim).** "a built-in electric field can arise at the interface between mica and Cd3As2 due to the difference in their work functions. Such an interface field could break inversion symmetry and contribute to the SHG response." (p.3)

**Checks.** The text invokes a contribution 'that does not depend on the sample orientation'. An interface field is along z and is attached to the sample. For an isotropic interface with such a field, the in-plane second-order polarization from a normally incident in-plane field vanishes (no χ_xxx, χ_xyy). A part that does not rotate must be fixed in the laboratory frame (beam shape, position of the rotation axis, detection), none of which is tested. The angular decomposition of the deposited complex amplitudes [C-009] puts 24% of the power in the constant term, so the part to be explained is large. The paper offers this only as a possible example (p.3, 'may indicate', 'could') and does not use it in the Conclusion, so no conclusion depends on it. Checklist: P-16.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3
- **Would settle it:** Rotation with the beam fixed on the rotation axis, and a reversed-film measurement.
- **Summary:** A field normal to the film gives no orientation-independent in-plane 2ω current at normal incidence.

### B-10: No dominant surface threefold SHG

**Claim (verbatim).** "Our data indicate that, even if such a contribution is present, it does not dominate the SHG response" (p.3-4)

**Checks.** Angular decomposition of the deposited amplitudes and phases [C-009]: the ±3 harmonics carry about 2% of the power. The pseudocubic description is in [C-005]; [40] was not opened and the verdict does not rest on it. Checklist: P-6, P-16.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,f; C-009; C-005
- **Summary:** No threefold pattern is visible.

## Group B summary

- Verdicts: 7 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04, B-08
- Registry changes made in this phase: none
