# Scrutiny, group B: Angle and temperature dependence

### B-01: NMR for all y-z orientations

**Claim (verbatim).** "the NMR persists for all field orientations, albeit with varying strength." (Sec. 2.2, p.8)

**Internal evidence.** Fig. 3a (±10 T) shows a downward background at every θ; at 88.4° it is about 2%. The next paragraph reports that it vanishes for B along x, so "all field orientations" means the y-z plane. Nothing above 10 T is shown for tilted fields in this geometry.

**Literature.** Negative longitudinal MR in Te has been reported and attributed to the chiral anomaly [C-004].

**Alternatives.** For B along z (parallel to current): chiral anomaly, current jetting. Neither is tested.

**Standard practice.** Contact-geometry checks for longitudinal negative MR (P-11).

**Strongest reading.** Small negative MR persists in the y-z plane up to 10 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: Fig. 3b
- **Would settle it:** Several voltage-probe configurations and high-field data with B parallel to current.
- **Summary:** True for the y-z plane within ±10 T, where the in-plane effect is about 2%; it is not true of all orientations (B along x).

### B-02: No NMR for B along x

**Check.** At φ = 88.4° Fig. 3b shows a weak positive MR and Fig. 5d gives C ≈ −0.1 Ω/T². The claim holds for the ±10 T range shown. That x is the direction of a field E is a separate claim (C-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. 5d
- **Summary:** Near φ = 90° the resistance rises slightly with field and the fitted curvature is about zero.

### B-03: Dependence on (E×B)²

**Claim (verbatim).** "The combined results from these two rotation scans compellingly support that the parabolic magnetoresistance term is proportional to the square of the cross product between E and B" (Sec. 2.2, p.8)

**Internal evidence.** With E along x, |E×B|² = E²B² for every θ in the y-z plane, so the law as stated here predicts no θ dependence, while Fig. 5c falls from 2.7 to 0.5 Ω/T². The paper's model does weight the components anisotropically (γz ≠ γ⊥, Eqs. 5 and 7), but that ratio is fitted to these same data, so the y-z scan does not test it. In the y-x plane a cos²φ law is what any effect driven by the field normal to the film gives. No measurement changes E.

**Literature.** Negative MR for B parallel to current in Te has been attributed to the chiral anomaly [C-004].

**Alternatives.** An orbital effect of the normal field B cos(angle) (interaction correction, quantum Hall) explains the y-x scan. A separate longitudinal contribution for B along z (chiral anomaly, current jetting) explains the residual at θ = 90°. Neither is excluded.

**Standard practice.** Test a cross-product law by varying each vector, or at least by showing that the normal-component law fails (P-4, P-6).

**Strongest reading.** The fitted curvature follows roughly cos² of the angle from the film normal, with a remainder for B along the current.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Fig. 5c,d; C-004
- **Would settle it:** Control of the transverse field (asymmetric gating or strain) showing C ∝ E², and a fit against B cos(angle) alone.
- **Summary:** E is never varied, and the y-z data do not follow |E×B|², which is constant in that plane.

### B-04: No Zeeman splitting under tilt

**Claim (verbatim).** "suggesting an ultra small g -factor in the Te conduction band [28] and confirming the absence of ordinary Zeeman splitting under tilted magnetic fields." (Sec. 2.2, p.9-10)

**Internal evidence.** Oscillation positions line up against B cos θ up to 75°. Amplitudes and fine structure were not analyzed and no bound on g is given.

**Literature.** Ref. [28] discusses the conduction-band level sequence [C-001].

**Alternatives.** A g factor too small to move features within linewidth.

**Standard practice.** Quote an upper bound on g (P-2).

**Strongest reading.** The tilt dependence of the oscillations is consistent with small Zeeman splitting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-001
- **Would settle it:** An upper bound on g from the tilt data.
- **Summary:** Fig. 3c supports a small spin splitting relative to the cyclotron gap; it does not show it is absent.

### B-05: NMR vanishes near 54 K

**Check.** Figs. 3d and S3 show the negative MR shrinking with temperature and absent, or replaced by positive MR, at 54 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; paper: Fig. S3
- **Summary:** Shown for four gate settings including a second device.

### B-06: Temperature dependence confirms quantum geometry

**Claim (verbatim).** "confirms the quantum geometric origin of the GNMR, as the geometric interband contribution (dominant at low T) is overshadowed by the thermal intraband one." (Sec. 2.2, p.10)

**Internal evidence.** No calculation of either contribution against T is given, and τg is stated to be temperature independent (p.10).

**Literature.** The interaction correction to the conductivity is temperature dependent and yields parabolic negative MR [C-002, C-003].

**Alternatives.** Interaction correction (falls as ln T grows toward zero), thermal damping of quantum oscillations, loss of the quantum Hall state.

**Standard practice.** A discriminating prediction for the T dependence (P-4, P-6).

**Strongest reading.** The effect is a low-temperature effect.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.2; C-002
- **Would settle it:** Extract δσ(T) from the curvature and compare with ln T and with a stated geometric prediction.
- **Summary:** Suppression with temperature is common to interaction corrections and quantum oscillations and does not identify quantum geometry.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
