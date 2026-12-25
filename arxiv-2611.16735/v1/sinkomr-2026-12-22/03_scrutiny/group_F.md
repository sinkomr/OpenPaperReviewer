# Phase 3, group F: Pinning models and scaling

### F-01: Elastic-wall prediction

**Check.** The source derives H_F = σ sin θ / l0 and H_B = σ / l0 for an infinitely narrow wall [C-001]; the paper reproduces this. The source also shows finite-width corrections that replace l0 by about l0 + w, which the paper does not use; the source finds they do not significantly change the forward/backward ratio.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the source for the narrow-wall limit.

### F-02: Spacing governs the fields

**Check.** A least-squares fit of 74 cooperative constant-b points digitized from Fig. 11 (this review) gives R² = 0.95 for H = C/bx + D with D depending on b, so 1/bx carries most of the variation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Confirmed by an independent fit of the plotted points.

### F-03: Common forward slope

**Check.** The plotted lines have slopes near 3.5 and 3.7 mT·µm; independent refits give 3.49 ± 0.13 and 3.71 ± 0.21 mT·µm (statistical, this review), which agree. The paper quotes no values or uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Slopes agree within the refit uncertainty.

### F-04: Backward/forward slope ratio

**Claim (verbatim).** "the slope obtained for backward propagation (CB ) in the competing arrays is only about 30% larger than for forward propagation (CB /CF = 1.3). This increase is substantially smaller than the factor 1/ sin θ = 2.2 predicted" (III.D.2, p.8)

**Internal evidence.** The lines read from Fig. 11 give about 5.0 and 3.73 mT·µm, ratio 1.34; 1/sin θ = √5 = 2.24. No uncertainty is quoted and the backward points scatter by about ±0.15 mT, but a ratio of 2.2 is far from the data.

**Literature.** The prediction is for a narrow wall. The source reports that finite width softens both fields but does not significantly alter the forward/backward asymmetry [C-001], which strengthens the paper's comparison.

**Alternatives.** None found that brings the elastic ratio near the data.

**Standard practice.** Quote slope uncertainties (P-3).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plotted fits give about 1.34, well below 2.2.

### F-05: Effective wall width

**Claim (verbatim).** "comparison with the experimental slope ratio yields 5 µm / 2 tan θ δDW = 1.3, corresponding to an effective DW width of δDW ≈ 3.8 µm. This value is consistent with the DW widths (including the tails) determined by PEEM" (III.D.2, p.8)

**Internal evidence.** With tan θ = 0.5 and b = 5 µm, δ = b/1.3 = 3.85 µm: arithmetic correct. Suppl. Fig. C gives about 2 µm at Néel-like sections and about 4 µm at antivortices, so 3.8 lies at the upper end. Eq. 6 requires δ < b/(2 tan θ) = b, which holds for b = 5 µm but not for b = 2.5 µm.

**Literature.** Ref. 18 [C-009] was not opened.

**Alternatives.** Any δ between 2 and 4 µm would have been called consistent, corresponding to slope ratios 1.25–2.5.

**Standard practice.** This is one free parameter obtained from one number (P-14).

**Strongest reading.** The slope ratio, read through eq. 6, implies δ near 3.8 µm, within the broad range of observed wall widths; it is not an independent test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: eq. 6; Suppl. Fig. C
- **Would settle it:** Competing b = 2.5 µm arrays, or δ measured independently and used to predict C_B/C_F.
- **Summary:** Arithmetic is right; agreement is loose and not an independent test.

### F-06: Nonzero intercepts

**Claim (verbatim).** "these different Hc vs. 1/bx trends include clear non-zero intercepts D with different magnitudes depending on the triangle size (D is roughly 60% larger for b = 5 µm than for b = 2.5 µm)" (III.D.2, p.8)

**Internal evidence.** Plotted intercepts are about 0.19 and 0.12 mT (ratio 1.6). A free refit gives 0.21 ± 0.03 and 0.12 ± 0.03 mT: nonzero is solid; the ratio is poorly constrained (roughly 1.2–2.5). Both intercepts lie below the free-film coercivity of about 0.5 mT, so the linear form cannot hold to large bx.

**Literature.** —

**Alternatives.** Curvature of H(1/bx) at large spacing.

**Standard practice.** Uncertainties on intercepts (P-3).

**Strongest reading.** As written, with the ratio uncertain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Nonzero and size-dependent intercepts are reproduced by refit.

### F-07: Range and triangle size

**Check.** Cooperative points span about 0.40–1.02 mT for b = 5 µm and 0.48–1.56 mT for b = 2.5 µm, a ratio of 1.7. The gain comes from the smaller bx reached when spacings scale with b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plotted spans differ by about 1.7 times.

### F-08: Rigid-wall model describes the fields

**Claim (verbatim).** "The depinning fields are described by a rigid DW model" (Abstract; IV ("the latter providing a better account of the observed forward/backward asymmetry"))

**Internal evidence.** The form H = C/bx + D of eqs. 5 and 6 fits the data (F-02). The backward/forward slope ratio of about 1.34 is far from the elastic 2.24 (F-04), and the rigid form accommodates it with δ near 3.8 µm, inside the 2–4 µm seen by PEEM (III.D.2; Suppl. Fig. C). It does not predict the values: σ0, δ and the σ′ terms are set from the same data (F-05). Forward fields alone would not discriminate: a form without intercept, H = C/(bx + w), fits them nearly as well (this review's refit: R² 0.925 against 0.934 for b = 2.5 µm, 0.929 against 0.935 for b = 5 µm, with w about 0.4 and 3 µm). The backward expression is outside its stated validity for b = 2.5 µm, where no backward data are used.

**Literature.** For elastic walls of finite width the source reports a softening of both fields with no significant change of the asymmetry [C-001], so finite width does not rescue the elastic model's ratio.

**Alternatives.** Models other than the two compared could give a ratio near 1.3; none was identified.

**Standard practice.** A model test predicts at least one quantity not used to fix its parameters (P-14); this is optional for the descriptive claim made.

**Strongest reading.** As written, as a description with fitted parameters; it is not an independent test of the rigid-wall picture.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: eqs. 4–6, III.D.2, Fig. 11; Suppl. Fig. C; C-001
- **Summary:** Fits the data and accommodates the asymmetry the elastic form misses; parameters are fitted, not predicted.

### F-09: Empirical scaling law

**Claim (verbatim).** "an empirical scaling law incorporating both inter-hole spacing and array periodicity" (Abstract; III.D.2, p.9 (Hc bx = 3.89+0.01pbx, R2 = 0.75))

**Internal evidence.** Refitting the digitized cooperative points (this review) reproduces the law: C = 3.89 ± 0.09 mT·µm, E = 0.0108 ± 0.0007 mT/µm, R² = 0.76. Replacing p·bx by bx alone gives R² = 0.76 as well (0.727 against 0.745 if residuals are taken in log H·bx); a b-dependent intercept without p gives 0.82. Adding the E-array points gives 0.73 (with p) and 0.72 (without). So the periodicity term adds at most about 0.02 in R². Since p = bx + b, the law H = C/bx + E(bx + b) has a minimum near bx = 19 µm and rises beyond it, against the trend the paper reports; this lies beyond the largest fitted bx (about 17 µm) and the rise is only about 0.01 mT by 25 µm, so it limits extrapolation and is not counted against the fit. The quoted E has one digit; the caption calls the curves linear fits in log-log scale, but they are linear in H·bx versus p·bx.

**Literature.** —

**Alternatives.** An intercept depending on b explains the data better, and a constant intercept about as well. The authors could reply that the law is offered only as an empirical guide; the claim as written still names periodicity as an ingredient, which the data do not require.

**Standard practice.** Compare the form with and without the new variable and give coefficient uncertainties (P-3, P-13).

**Strongest reading.** H·bx rises linearly with bx or p·bx about equally well; the law is a usable interpolation below about 20 µm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 11; III.D.2
- **Would settle it:** Publish the point table and compare fits with and without p. Since p = bx + b, p can differ at fixed bx only through b, so use arrays with matched bx and three or more values of b.
- **Summary:** The fit reproduces but is barely better than the same form without periodicity.

### F-10: Periodicity influences depinning

**Claim (verbatim).** "the depinning field is also influenced by the array periodicity, which affects the internal V–AV structure of the cross-tie DW" (IV, pp.9–10)

**Internal evidence.** p = bx + b, so at fixed b it is not independent of bx, and across b it is confounded with triangle size. The fit with p is barely better than without it (F-09). At matched bx the b = 5 and 2.5 µm fields differ (F-06), which the authors could read as an effect of p = bx + b, but the same difference can come from triangle size. III.D.2 says only "suggesting a possible connection"; IV states the influence as fact. No image series links the V–AV structure to a measured field.

**Literature.** Simulations show that free cross-tie walls have a preferred period with minimum energy [C-004], which makes the idea plausible; it does not test these arrays.

**Alternatives.** Triangle size itself (tip-to-base length, finite wall width) produces the b-dependent offset.

**Standard practice.** Separate p from b; because p = bx + b, p cannot be varied with both fixed (P-6). Not marked headline: the title and abstract depend on the scaling law (F-09), not on this causal reading of it.

**Strongest reading.** A plausible hypothesis, not shown by these data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 11; III.D.2; C-004
- **Would settle it:** Arrays with matched bx and three or more b to test for a term linear in p, with micromagnetics to separate the period from triangle size.
- **Summary:** No analysis separates periodicity from spacing and triangle size.

### F-11: Cross-ratchet suppression

**Claim (verbatim).** "the relatively rigid cross-tie structure of the DWs observed in XMCD-PEEM, which also suppresses cross-ratchet effects at large hole separations" (IV, pp.9–10)

**Internal evidence.** No result in the body addresses cross-ratchet (kink) propagation or its suppression.

**Literature.** Crossed ratchets arise from kink motion in elastic walls [C-002]; their absence here was not tested with a suitable field protocol.

**Alternatives.** Crossed ratchets are normally seen under minor-loop cycling, which is not reported.

**Standard practice.** Conclusions need a matching result (P-10).

**Strongest reading.** No backward kink-mediated motion is reported under major loops.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: IV; C-002
- **Would settle it:** Minor-loop protocol at large bx.
- **Summary:** Appears only in the conclusions, with no data.

## Group F summary

- Verdicts: 7 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
