# Group E: Comparison with the dipole model

### E-01: angular dependence of the rotation rate

**Check.** Fig. 3c shows the mean rate near zero at alpha = 0 and pi/2 and largest near pi/4, following sin(2 alpha) as Eq. S11 requires. The quartile band is wide but the trend of the means is clear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** means follow the sin 2α form.

### E-02: fitted field strength

**Claim (verbatim).** "Fitting this prediction to the experimental data with the field strength as the only free parameter gives H = 0.74 kA m−1" (p. 4)

**Internal evidence.** Eq. S11 with H = 0.74 kA/m, r = 1.27 um and chi = 0.8825 has amplitude 0.685 aN m (re-derived from Eq. S3; methods Topic 1). The plotted fit peaks at 0.27 +/- 0.01 aN m (0.31 rad/s on the left axis; the two axes agree with Eq. S7). The curve and data therefore correspond to H = 0.74 x sqrt(0.27/0.685) = 0.46 kA/m, or about 0.49 kA/m if the lower prefactor that the other model figures imply is used.

**Literature.** Not a cited claim.

**Alternatives.** Adding each sphere's own rotational drag raises the inferred H only to about 0.53 kA/m; mutual induction changes torques by of order 10 %. Neither gives 0.74. The error could be in the plotted curve and axes instead of the number; either way the three do not agree.

**Standard practice.** Fitted value with uncertainty, consistent with the plotted curve (P-3, P-5).

**Strongest reading.** The rate follows sin(2 alpha) with an amplitude that, under the paper's Eqs. S7 and S11, implies about 0.46 kA/m.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Eqs. S3, S7, S11
- **Would settle it:** the fitting script and its numerical inputs.
- **Summary:** the plotted fit is 2.5 times smaller than Eq. S11 at the quoted H.

### E-03: agreement with the meter reading

**Claim (verbatim).** "in reasonable agreement with the independently measured value of 0.88 kA m−1 ." (p. 4)

**Internal evidence.** If the fit value is 0.46-0.49 kA/m (E-02), the ratio to 0.88 is 0.52-0.56, a factor of about 3.5 in torque. Even 0.74 against 0.88 is a 16 % difference in H, 29 % in torque, and neither value has an uncertainty. Whether 0.88 kA/m is an amplitude or rms under rotation is not stated.

**Literature.** Not a cited claim.

**Alternatives.** A susceptibility lower than 0.8825, friction, or omitted drag could close a gap; none is measured.

**Standard practice.** Independent chi and field uncertainty (P-5, P-6).

**Strongest reading.** Model and data agree in order of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, S1.B.6, Eq. S11
- **Blocked by:** E-02
- **Would settle it:** corrected fit, measured chi, and field amplitude in the rotating configuration.
- **Summary:** the data imply about half the measured field.

### E-04: fastest shape change

**Check.** Fig. 3d has its largest magnitude, about 0.57 rad/s, in the bins at 90 and 99 degrees, which matches the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** read directly from Fig. 3d.

### E-05: similar shapes of the two force curves

**Claim (verbatim).** "Comparing both panels, the shape of the curves are similar, but the magnitude of the forces are different." (p. 5)

**Internal evidence.** Data (Fig. 3e) are a bell: about 0 at 60 degrees, 0.07 pN at 90, 0 at 120. The model curve (Fig. 3f) starts at about 0.91 pN at 60 degrees, peaks near 70 and falls to 0 at 120. They differ in shape as well as by a factor of about 12 at 90 degrees.

**Literature.** Not a cited claim.

**Alternatives.** A bin average that includes resting states pulls the end bins of the data toward zero. The review's own projection of the model (E-07) is bell shaped, which would make the shapes similar for a different curve from the one shown.

**Standard practice.** Overlay on one normalized axis with the same data selection (P-4).

**Strongest reading.** Both vanish at 120 degrees. The paper's own potential (Eq. S3), differentiated along the constraint as the data side (Eq. S18) is at 90 degrees, gives a bell-shaped curve, so after replotting Fig. 3f the sentence on p. 5 would stand: the finding is a figure correction, not a lost conclusion. The model error itself is E-07 and the unexplained magnitude is E-06.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e, 3f
- **Would settle it:** replotting the model with the tangent projection (E-07).
- **Summary:** the plotted curves do not have similar shapes.

### E-06: friction explains the magnitude

**Claim (verbatim).** "We attribute this difference to the interparticle friction that is present in experiments but not taken into account in the dipole-based model." (p. 5)

**Internal evidence.** No measurement or estimate of friction is given. Part of the gap comes from the model curve itself: the tangent projection is 0.47 pN at 90 degrees, not 0.94 (E-07). About a factor of 7 remains.

**Literature.** None cited.

**Alternatives.** A smaller effective field (E-02: factor about 2.5 in force), extra drag from sphere rotation, averaging over events with delayed onsets, and friction.

**Standard practice.** A test that varies friction or field (P-9).

**Strongest reading.** Friction is a candidate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 3c-f
- **Would settle it:** force against field strength, with chi x H fixed by an independent measurement.
- **Summary:** no evidence selects friction over other causes.

### E-07: the dipole-model force for a shape change

**Claim (verbatim).** "For the dipole-based model, we can find the force acting on particle i as F⃗i = (∂V2×2 /∂li )êr" (S2.E)

**Internal evidence.** Eq. S19 applies this along a fixed mode with all four radial displacements equal. With fixed bonds, particle pair 1-3 moves as r sin(theta/2) dtheta and pair 2-4 as r cos(theta/2) dtheta, so the mode is tangent only at 90 degrees. There, with c = (x3 - x1)/4r, the force on particle 1 is (1/4r) dV/dc, half the 1/(2r) in Eq. S19. The tangent force F = |dV/dtheta|/(sqrt(2) r), at 0.74 kA/m, is 0.24, 0.47 and 0.27 pN at 60, 90 and 110 degrees, against 1.02, 0.94 and 0.45 from Eq. S19 (methods Topic 2).

**Literature.** Constrained-coordinate mechanics.

**Alternatives.** A different normalization of the generalized coordinate would rescale both, but the data side (Eq. S18) equals the tangent drag at 90 degrees, so the two sides must use the same one.

**Standard practice.** Project on the constraint tangent (P-13).

**Strongest reading.** Eq. S19 is the model force to within the factor 2 only as an order of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. S3, S18, S19, Fig. S3c
- **Would settle it:** recomputing Fig. 3f from dV/dtheta.
- **Summary:** Fig. 3f is twice too large at 90 degrees and has the wrong shape.

### E-08: experiments mapped to a point-dipole model

**Claim (verbatim).** "We elucidate the switching dynamics using a stepwise rotation field, and map the experimentally observed reorientations and shape-switching to a point-dipole model." (Abstract)

**Internal evidence.** What holds: the stepped field produces both paths (D-02), and the rotation rate follows the sin(2 alpha) form (E-01). What does not: the rotation amplitude (E-02), and the shape-change force in shape and size (E-05, E-07).

**Literature.** Not a cited claim.

**Alternatives.** Not applicable.

**Standard practice.** One parameter set reproducing both channels with uncertainties (P-3, P-5).

**Strongest reading.** A point-dipole model accounts qualitatively for which motions occur and for the angular form of the torque.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c-f, Eqs. S11, S19
- **Would settle it:** corrected model curves fitted jointly to Figs. 3c and 3e.
- **Summary:** qualitative mapping holds; quantitative mapping does not as shown.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
