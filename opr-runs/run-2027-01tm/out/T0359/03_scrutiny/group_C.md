# Group C: Isotropy

### C-01: Isotropy of the velocity

**Claim (verbatim).** "This finding provides strong evidence for the isotropy of the Dirac fermions in LaAlSi." (p. 6)

**Internal evidence.** Comparing the plotted points at equal field, each Voigt set differs from B∥[001] by at most 1.3 meV on average (about 1%) for each of T0, T1, T2; scatter is 0.4 to 4 meV. My free fits give v = 4.73, 4.75, 4.66 and 4.70 ×10^5 m/s for [001], [010], [100], [110] (the last two over ≤12 T).

**Literature.** Ref. 14 found its 7.96 T oscillation frequency almost angle independent [C-001], consistent with an isotropic light pocket.

**Alternatives.** Several symmetry-related anisotropic valleys could blur into broad peaks; linewidths of tens of meV limit this test to modest anisotropy. A strongly two-dimensional state is excluded by the Voigt data.

**Standard practice.** Field rotation with several directions was done, which is a strong design (P-5). Uncertainties are missing (C-04).

**Strongest reading.** Transition energies, and hence the effective velocity, are direction independent to the percent level.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 3b, Table 1
- **Summary:** Peak energies in the four geometries agree to about 1%, which bounds velocity anisotropy at the percent level.

### C-02: Table 1 masses

**Claim (verbatim).** "Table I summarizes the fitted Fermi velocities and corresponding Dirac mass for each cyclotron plane." (p. 7; Table 1)

**Internal evidence.** p. 6: "With fixed Δ, we obtain the fitted Fermi velocity". All four rows satisfy m_D·v² = 0.4805 ± 0.0001 (units m0×10^10 m²/s²). My fits with Δ free give 29.6–31.0 meV in all four geometries, so the mass isotropy itself holds within about 1.5 meV.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Fit Δ in each geometry or say it is fixed in the table (P-2).

**Strongest reading.** The data are compatible with one Δ for all directions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Table 1
- **Would settle it:** Δ fitted per geometry with uncertainties.
- **Summary:** The masses are not independent fits: Δ is fixed, so m_D = Δ/v² only restates the velocities.

### C-03: Isotropy of topology, velocity and mass

**Claim (verbatim).** "We demonstrate that the isotropy of the topological nature, Fermi velocity, and Dirac mass is preserved across the three-dimensional crystal structure" (p. 9–10; Abstract)

**Internal evidence.** Velocity: C-01. Mass: fixed in the Voigt fits (C-02) but compatible with the data. "Topological": the evidence is a gapped Dirac dispersion with γ = 0 read from the same index labels; no inverted band, surface state, chiral level or calculation of an invariant is shown.

**Literature.** A massive Dirac dispersion also describes trivial narrow-gap semiconductors; the zero index shift follows from the model [C-007] and does not separate inverted from trivial gaps.

**Alternatives.** A trivial gapped Dirac-like band gives the same spectra.

**Standard practice.** Band calculation or an inversion signature for a topological statement (P-5).

**Strongest reading.** Effective velocity and gap are the same for the four field directions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, Figs. 2–3
- **Would settle it:** A band calculation identifying the gap and its invariant.
- **Summary:** Velocity and mass are isotropic at the percent level; no measurement addresses the "topological nature" in any direction.

### C-04: Velocity along each axis

**Claim (verbatim).** "Then, the Fermi velocity along each axis is further calculated and exhibited in Table II." (p. 7; Table 2)

**Internal evidence.** From Table 1, v_x = 4.778, v_y = 4.709, v_z = 4.756 reproduce. Space group I4_1md makes B∥[100] and [010] equivalent for the summed response, yet Table 1 gives 4.733 and 4.767 (different magnets and detectors).

**Literature.** Not applicable.

**Alternatives.** Field or temperature differences between the two set-ups; peak-position error.

**Standard practice.** Quote uncertainties (P-2).

**Strongest reading.** All three velocities are about 4.75×10^5 m/s to within a few percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables 1, 2
- **Would settle it:** Both in-plane directions on one instrument, with uncertainties.
- **Summary:** v_x and v_y differ by 1.5% although tetragonal symmetry makes B∥a and B∥b equivalent, showing an unquoted systematic of at least that size.

### C-05: Isotropy factor 0.997

**Claim (verbatim).** "LaAlSi stands out with a notably high factor of 0.997." (p. 8; Fig. 4)

**Internal evidence.** v∥ = sqrt(v_x v_y) = 4.743, v⊥ = 4.756: I = 1 − 0.013/4.743 = 0.997, reproducing the number. The [100]/[010] mismatch (C-04) implies an uncertainty on I of order 0.01–0.02.

**Literature.** See C-06.

**Alternatives.** Not applicable.

**Standard practice.** Quote I with uncertainty (P-2).

**Strongest reading.** I is about 0.97 or higher.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables 1, 2
- **Would settle it:** Uncertainties on the velocities.
- **Summary:** The factor is high, but its third digit is not resolved: the in-plane values alone differ by 1.5%.

### C-06: Other materials below 0.7

**Claim (verbatim).** "While other materials exhibit isotropy factors below 0.7" (p. 8; Fig. 4)

**Internal evidence.** The sentence continues "LaAlSi stands out with a notably high factor of 0.997." "Other materials" are those the paper compiles "To the best of our knowledge"; all are plotted below 0.7 in Fig. 4, which lists Cd3As2 twice (about 0.43 and 0.25).

**Literature.** Akrap et al. report, from magneto-reflectivity, v⊥/v∥ ≈ 0.9 for a cone in Cd3As2 [C-003], i.e. I ≈ 0.9 by the paper's definition. They identify it as a massless Kane cone, not a symmetry-protected Dirac cone, and say the underlying energy difference is comparable with the experimental accuracy. The other Fig. 4 entries were not checked.

**Alternatives.** The paper may count only Dirac and Weyl cones, which would exclude the Kane cone.

**Standard practice.** A survey claim should mention conflicting reports (P-5).

**Strongest reading.** Among the literature values plotted, all are below 0.7.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-003
- **Would settle it:** Adding the Cd3As2 magneto-optical result to Fig. 4, or stating why it is excluded.
- **Summary:** True of the values compiled; an uncited magneto-optical study reports about 0.9 for a Kane-type cone in Cd3As2. LaAlSi remains the highest.

### C-07: [110] direction

**Check.** The quoted words match p. 7. Angle-dependent transitions with B rotated from the a axis to 45° revealed in-plane anisotropy in TaAs [C-008]. The test is useful for warped or off-axis pockets; for a single tetragonal ellipsoid it adds nothing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a(iv); C-008
- **Summary:** A [110] field can expose in-plane fourfold anisotropy that [100] and [010] cannot; TaAs shows such a case.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
