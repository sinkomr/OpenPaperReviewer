# Group E: Growth model

### E-01: Longitudinal invariance

**Check.** Sections change over tens of micrometres, far longer than the unit cell and width; stack calculations support the reduction. Evidence: Figs. 2, 3. Checklist: P-12.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Sup. 13.5
- **Summary:** Sections change over tens of micrometres, far longer than the unit cell and width; stack calculations support the reduction.

### E-02: Soft shear and curved growth front

**Claim (verbatim).** "the soft shear accommodates this length mismatch by curving the growth front of the filament, rather than by introducing longitudinal tension and compression" (p. 10)

**Internal evidence.** The text states it as a requirement ('requires that the longitudinal shear ... is a relatively soft'). Sup. 12 takes the full deficiency as accumulated, a stated limiting case. Front height f = L Omega^2 r^2/2: at L = 1 mm, r = 0.4 um, about 0.24 nm (at 0.1 deg/um); 1.5 nm at 6 mm.

**Literature.** Meiri and Efrati [C-004] show in model quasi-1D systems that soft shear can restore a length-dependent response; they do not measure any modulus of this material.

**Alternatives.** Frustration may instead saturate over a short length, as [C-004] states for stiff shear.

**Standard practice.** The premise needs a modulus ratio or an observed front. Checklist: P-14, P-4.

**Strongest reading.** If shear is soft enough, a length-dependent term can arise in the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9-10; Sup. Sec. 12; C-004
- **Would settle it:** Measure or estimate the longitudinal shear modulus of the hydrated composite.
- **Summary:** No measurement of a soft shear or a curved front; predicted front heights are about a nanometre.

### E-03: Opposing shape preferences

**Claim (verbatim).** "the elastic energy associated with the transverse response, ET , favors a triangular domain (Fig. 5b), while the elastic energy associated with the longitudinal shear, EL , favors a hexagonal one" (p. 10; Fig. 5b,c; Sup. 13)

**Internal evidence.** Using Table 2 (k = 0.05): c(0) = 1.262e-2, c(1) = 0.818 c(0), c-hat(0) = 4.17e-3, c-hat(1) = 5.00e-3, w = (Omega L)^2. L = 0 ratio 1.22; L = 4 mm (w = 48.7) ratio 0.85, as in Fig. 5b,c.

**Literature.** None.

**Alternatives.** Result depends on the assumed source (D-06).

**Standard practice.** Numerics documented in detail. Checklist: P-14.

**Strongest reading.** Holds as a statement about this model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sup. Sec. 13; Table 2
- **Summary:** Within the model, recomputed: E(hex)/E(tri) is 1.22 at L = 0 and 0.85 at 4 mm from the tabulated coefficients.

### E-04: Millimetre length scale

**Claim (verbatim).** "using the measured twist rate, the predicted typical length for habit change is on the order of a millimeter, which is comparable to the length of the studied filaments" (p. 11)

**Internal evidence.** Sup. 13: the figures present k_diag/k_NN = 0.05, 'for which' the transition completes over about a millimetre; the stiffness is stated to be unmeasured, the presentation 'not a fit', and four values are analysed. At 0.01 completion is 3.84 mm (model kinematics), and L scales as sqrt(k_NN/k_diag)/(Omega |A|). At 0.12 deg/um the presented case keeps the triangle for 0.2 mm and reaches the hexagon at 1.3 mm. p. 6 and Schoeppler et al. [C-002] give at most 850 um before branching; Sup. 13.3.1 says the imaged spicule is about 1 mm. The mismatch is a factor of at most 1.6, within 'order of a millimeter'. The threshold k* about 0.07 keeps the model length near 1 mm or above.

**Literature.** [C-002] for shaft length.

**Alternatives.** Any mechanism with an adjustable rate constant can be placed at this scale. The length also scales with the uncalibrated tilt amplitude |A|.

**Standard practice.** An independent stiffness value is needed for a prediction. Checklist: P-14, P-15.

**Strongest reading.** For stiffness ratios below the threshold the model's length scale is of order millimetres.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sup. 13.3.1, 13.4, Table 2; p. 6; C-002
- **Would settle it:** Fix k_diag from independent data, then compare the transition position in several spicules of different length.
- **Summary:** Order of magnitude holds within the model, but rests on an unmeasured stiffness and uncalibrated amplitude; 1.3 mm completion exceeds the 850 um shaft maximum.

### E-05: Robustness

**Claim (verbatim).** "This morphogenetic mechanism is robust across a plausible range of mechanical stiffness ratios and tilt–stretch coupling coefficients (Supplementary Section 13.4)" (p. 11)

**Internal evidence.** Table 2 shows the triangle lost at 0.1; two sign variants were run only for the flat term. Rate changes several-fold across stiffness.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** State the bounds in the main text. Checklist: P-5.

**Strongest reading.** The sequence survives in the stiffness window below 0.07.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sup. 13.4, Table 2
- **Would settle it:** State the window in the main text.
- **Summary:** Holds for k_diag/k_NN below about 0.07 and the variants tried; above it no triangular initial state exists.

### E-06: Predicted sequence

**Claim (verbatim).** "the model predicts that the filament cross-section starts as a triangle and remains as such up to a certain length, after which it gradually morphs into a regular hexagon, while the preferred area diminishes" (p. 11; Fig. 5e,f)

**Internal evidence.** Fig. 5e,f show it; the completion is a jump in s* (0.17), which 'gradually' glosses.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Adequate as a model statement. Checklist: P-15.

**Strongest reading.** The model produces triangle, then hexagon, with shrinking area.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e,f
- **Summary:** The plotted model trajectory shows this sequence.

### E-07: Model reproduces observed transition and diameter change

**Claim (verbatim).** "reproducing the experimentally observed transition from a triangular to a hexagonal cross section and the accompanying change in filament diameter" (Conclusions)

**Internal evidence.** Supplement: model descent from s = 0.8 takes 0.7 mm against about 50 um observed; area ratio at s = 0.8 predicted 2.4, measured 1.4-1.6. Fig. 5: A falls from 2.09 to 0.48 um2 (4.4 times) by completion, against 0.8 to 0.6 um2 observed (1.33 times, p. 6, taken here as triangular to hexagonal); A(0) is 2.5 times the polygon completion of the anchor section, with no observed section near 2 um2. The supplement's own ratios agree roughly up to s about 0.65 (1.35 against 1.50 at s 0.6) and notes no exact triangle in the BCDI stretch. The main text reports none of these mismatches.

**Literature.** None.

**Alternatives.** Other causes of habit change (growth-rate anisotropy, chemistry) give the same qualitative sequence.

**Standard practice.** Conclusions should carry the supplement's caveats (P-7). Checklist: P-7, P-15.

**Strongest reading.** The model gives the observed order of shapes, a taper, and area ratios near the hexagonal end; it does not reproduce the transition width or the area of the triangular state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sup. 13.3.1; Sup. Fig. 27; p. 6; Fig. 5f
- **Would settle it:** Plot measured s(z) and A(z) against the model on one length axis in the main text.
- **Summary:** Order of shapes and direction of taper agree; transition width is off more than tenfold and triangular-state areas disagree.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-07
- Registry changes made in this phase: none
