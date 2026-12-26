# Group D: gap symmetry

### D-01: no zero-bias peak excludes sign-changing nodal gaps

**Claim (verbatim).** "no zero-bias peaks (which excludes nodal symmetries with a change of sign of the order parameter)" (p.9)

**Internal evidence.** The paper's own Fig. 8 computes the order parameter Ω[sinθ − 0.45 cos 2φ], which changes sign (at θ = 0 it is −0.45Ω cos 2φ) and has nodes. Both of its spectra (normal along x and along z, Z = 0.33) have a zero-bias minimum and no zero-bias peak. The inference is therefore contradicted within the paper. For normals along x, y or z, specular reflection leaves sinθ and cos 2φ unchanged, so this form has no sign change between incident and reflected waves there. The authors could reply that tilted interfaces would show a peak; in the review’s calculation (Ω = 2.5 meV, Γ = 0.12 meV, Z = 0.33, 4.37 K; five tilted normals) the zero-bias value stays below the maxima.

**Literature.** A zero-bias peak from Andreev bound states needs a sign change between incident and reflected directions at the interface and is weak at low barrier strength [18, 19] (not opened in this run; the verdict does not rest on them).

**Alternatives.** Not needed.

**Standard practice.** Orientation-resolved spectra, or calculations for all directions (P-18).

**Strongest reading.** Absence of a zero-bias peak disfavours sign changes that the specular reflection at the sampled interfaces would probe at sizeable Z.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8; p.9
- **Would settle it:** the sentence restricted to the orientations and Z for which a peak is predicted.
- **Summary:** The paper's own sign-changing nodal simulation shows no zero-bias peak.

### D-02: isotropic favoured over the nodal scenario

**Claim (verbatim).** "Our Andreev reflection measurements thus clearly favor the isotropic nodeless scenario [1, 5, 9] over the nodal one [13]." (p.9)

**Internal evidence.** Fig. 8 shows one parameter set (Ω = 2.5 meV, Γ = 0.12, Z = 0.33) and two directions, not stated to be fitted. The text grants that this set reproduces the low-voltage data along x, then rejects it for extra width near ±2.5 mV, which the figure does show. The paper states the current direction is unknown (p.2).

**Review test.** PC2 data from the vector paths of Fig. 8, |V| ≤ 2.5 mV, 4.37 K, 3D BTK with Ω, Γ, Z free and the paper's gap form. The code reproduces the paper's s-wave curve (rms 0.0005) and its green and red curves approximately (rms 0.003).

| Interface normal | Ω (meV) | Γ (meV) | Z | rms residual |
|---|---|---|---|---|
| s-wave (2D, Δ = 1.765) | — | 0.428 | 0.356 | 0.0008 |
| nodal, x | 2.32 | 0.11 | 0.34 | 0.0052 |
| nodal, z | 2.06 | 0.01 | 0.33 | 0.0055 |
| nodal, y (φ = 90°) | 1.60 | 0.42 | 0.33 | 0.0016 |

A 3D s-wave fit gives rms 0.0008 (Δ = 1.76, Γ = 0.42, Z = 0.30). The lattice is tetragonal (a = b), but the printed form treats the two in-plane axes differently (gap 0.55Ω along x, 1.45Ω along y), and only x was tried.

Along y the largest residual is 0.004 on a signal of 0.2–0.3, and the data's own left–right asymmetry is 0.0014 rms. Up to 3.5 mV the y fit (0.0096) is close to s-wave (0.0082). The paper's preference holds against x and z, not against the nodal form as such. The authors could reply that PC1 and PC2 give the same gap, which an anisotropic gap would not on different facets; but the facets used are not stated (p.2).

**Literature.** Ref. [13] proposes this form from penetration depth on differently oriented crystals and calls it one plausible choice [C-004]. Refs. [1], [5], [9] support nodeless s-wave [C-001, C-003, C-005].

**Alternatives.** Nodal gap with injection near y or a distribution of directions in a soft contact with many nanocontacts.

**Standard practice.** Fit the competing model with free parameters over all directions (P-17, P-18). The paper itself says stronger evidence needs well-oriented facets (p.10); its conclusions still call the nodal form incompatible.

**Strongest reading.** s-wave fits best and most simply, and the data disfavour the tested nodal form for injection along x or z; they do not decide between s-wave and that form for unknown orientation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, p.2; C-004
- **Would settle it:** spectra on oriented facets (ab and c), each fitted with both gap forms.
- **Summary:** s-wave fits best, but a direction the paper did not test brings the nodal form close to the data.

### D-03: nodal symmetry incompatible because spectra too wide

**Claim (verbatim).** "The recently proposed anisotropic symmetry (with a line node along the z axis) does not appear compatible with our results, as it would lead to wider spectra than those observed." (p.10)

**Internal evidence.** The width argument holds for the two curves shown (x, z). The review's fit (D-02) finds a direction, y, for which the same order parameter is not too wide, with Γ and Z close to the s-wave values. The description is also inconsistent: the introduction says ref. [13] proposes "point nodes", here it is "a line node along the z axis". Ref. [13] says two polar point nodes [C-004]. For the printed formula the zeros are sinθ = 0.45 cos 2φ, curves through the poles, neither a single line along z nor two isolated points (review's calculation).

**Literature.** C-004.

**Alternatives.** As D-02.

**Standard practice.** As D-02.

**Strongest reading.** For injection along x or z, the model with the shown parameters is broader than the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; p.2; C-004
- **Would settle it:** a free-parameter fit of this order parameter for all injection directions, or oriented-facet data.
- **Summary:** Too broad for the two directions tried; incompatibility in general is not shown.

### D-04: no evidence of multiple gaps

**Check.** A single gap fits the low-bias data (C-01) and no second structure is visible in Fig. 2. No two-gap fit is reported, and equal or nearly equal gaps (ref. [5]) would not be resolved. The sentence claims only absence of evidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No second gap feature is visible in the data shown.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
