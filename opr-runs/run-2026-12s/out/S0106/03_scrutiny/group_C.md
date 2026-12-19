# Group C: Validation on synthetic data

### C-01: R² and RMSE on the synthetic SOFC test set

**Claim (verbatim).** "The model recorded coefficients of determination (R2 ) of 0.963 for LSM, 0.968 for YSZ, and 0.895 for NiO, with corresponding root-mean-square errors (RMSE) of 9.9%, 6.2%, and 7.4%, respectively." (Sec. 3.1, p. 7; Fig. 5)

**Internal evidence.** The numbers printed in the text and in Fig. 5 agree with each other. Two problems. (1) The first Fig. 5 panel is titled "LCO", a phase the SOFC does not contain; the text says LSM. (2) For one test set, R² = 1 − SSres/SStot and RMSE = √(SSres/n) give the standard deviation of the targets as SD = RMSE/√(1 − R²). For LSM that is 9.9/√0.037 = 51.5 wt.% (50.9–52.1 over the rounding of both inputs). A variable confined to 0–100 wt.% cannot have a standard deviation above 50 (the maximum, reached with half the values at 0 and half at 100). So the LSM pair cannot both describe the same 2,000 points under that definition. For YSZ the implied SD is 34.7 and for NiO 22.8 wt.%. The NiO value looks low for the spread plotted in Fig. 5, which fills 0–100 with clusters at both ends; that is a visual impression and I did not compute it. A likely explanation is that R² is the squared correlation coefficient or that RMSE was computed on another quantity; the paper does not say.

**Literature.** None needed for the arithmetic. For scale, an RMSE of 6–10 wt.% is much larger than the few-percent precision usually quoted for diffraction phase analysis, but I did not open a source stating that figure, so it is recollection and carries no weight in the verdict.

**Alternatives.** The test set contains 15 % single-phase patterns (p. 4), whose points sit at 0 and 100 in Fig. 5, which raises R² relative to mixtures alone.

**Standard practice.** Define R² and RMSE, give the target distribution, and report errors in the units of the quantity (P-17, P-15, P-23).

**Strongest reading.** On 2,000 held-out synthetic SOFC patterns, the hardware-feature model reproduces the target weight fractions with RMSE of about 6–10 wt.% (as printed), with the R² values mutually inconsistent with the RMSE for LSM.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1 p. 7; Fig. 5
- **Would settle it:** the per-phase definition of R² and RMSE and the test-set target distribution
- **Summary:** text and figure agree; for LSM, R² = 0.963 with RMSE 9.9 wt.% implies a target SD above 50 wt.%, impossible

### C-02: Uniform R² = 0.943 and RMSE = 0.1 % for the battery scale factors

**Claim (verbatim).** "Across all four distinct constituent phases (LCO, graphite, Al, and Cu), the hardware-calibrated model achieved a uniform R2 value of 0.943 and an RMSE of 0.1%." (Sec. 3.1, p. 7; Fig. 6)

**Internal evidence.** All four panels of Fig. 6 print "R2=0.943, RMSE=0.1%". The scatter in the panels is plainly different: Cu is tightest (about ±0.05 on a 0–1 axis), graphite is widest with many points more than 0.2 off the diagonal, and Al saturates near 0.82 for targets of 0.7–1.0. Four phases with these different scatters cannot share one R² to three digits. Second, the RMSE cannot be 0.1 %. Using RMSE = √((1 − R²)·Var), with the targets spread over 0–1 (Var ≤ 0.25, and 0.083 if uniform), R² = 0.943 gives RMSE ≤ √(0.057 × 0.25) = 0.119 and ≈ 0.069 for a uniform spread (calculation). An RMSE of 0.001 would need a target standard deviation of 0.001/√0.057 = 0.0042, which the figure does not show. If the unit is the 0–1 scale then "0.1 %" is off by a factor of about 70; if some other normalisation was used it is not defined. The simplest reading is that one pooled value was printed on every panel, but the paper does not say so; that is a guess.

**Literature.** None needed.

**Alternatives.** A pooled R² over all phases with per-phase panels would explain the equal R². It would not explain the RMSE.

**Standard practice.** Per-phase metrics, with definitions and units (P-17, P-19, P-23).

**Strongest reading.** The scale-factor predictions correlate with the targets (overall R² of about 0.94 if the printed value is a pooled one), with phase-dependent scatter and a typical error of order 0.07 of the normalised scale; per-phase values are not given.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; Sec. 3.1 p. 7
- **Would settle it:** per-phase R² and RMSE in stated units, and the definition of "normalised effective scale factor"
- **Summary:** identical R² and an RMSE of 0.1 % on a 0–1 scale cannot match Fig. 6's visibly different, much larger scatter

### C-03: "Exceptional linear fidelity" of scale-factor predictions

**Claim (verbatim).** "Scale factor predictions, which rely on concatenating the global pattern maximum with the extracted quantum feature set, similarly maintained exceptional linear fidelity across the synthetic lithium-ion battery validation set (Figure 6)." (Sec. 3.1, p. 7)

**Internal evidence.** Fig. 6 shows tight agreement for Cu and LCO, wide scatter for graphite (many points 0.2–0.5 off the diagonal) and Al, and a plateau in the Al and graphite predictions near 0.8–0.9 for the highest targets. "Exceptional" does not describe graphite or Al. The scale-factor tower also receives the classical pattern maximum (B-02); a high correlation of the output with an intensity scale is therefore not evidence about the quantum features. The R² and RMSE printed in the figure are themselves unreliable (C-02).

**Literature.** None needed.

**Alternatives.** The pattern maximum alone is strongly correlated with the strongest phase's scale; the classical input could carry much of the fidelity (not tested).

**Standard practice.** An ablation of the classical input would show what the quantum features add (P-27).

**Strongest reading.** Scale-factor predictions follow the targets, closely for Cu and LCO and loosely for graphite and Al.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Sec. 2.1 p. 3
- **Would settle it:** the same test with the pattern maximum as the only input
- **Summary:** Cu and LCO follow the diagonal closely; graphite and Al scatter widely and Al saturates, so "exceptional" is too strong

### C-04: The 18-feature vector "reliably preserves subtle compositional diffraction signatures despite physical backend decoherence"

**Claim (verbatim).** "These results confirm that the 18-dimensional QNN feature vector reliably preserves subtle compositional diffraction signatures despite physical backend decoherence, shot noise, and gate infidelities during hardware execution on the IBM quantum processor." (Sec. 3.1, p. 7)

**Internal evidence.** The only evidence is Fig. 5 (C-01): synthetic test patterns, RMSE of about 6–10 wt.%. There is no result that separates the hardware-noise effect from anything else: no noiseless simulation of the same circuit, no comparison of hardware features before and after the heads were retrained, no classical 18-number compression, no feature-level error bars. The heads were retrained on the hardware's own features (Sec. 2.5), so the heads absorb systematic distortions; that shows the features still carry information, not that decoherence leaves them intact. "Subtle" is not tested: no weak-peak or low-fraction analysis; Fig. 5 shows large errors at low weight fractions.

**Literature.** Bowles et al. (C-009, full text) find that out-of-the-box classical models outperform quantum classifiers on small tasks and that removing entanglement often does as well, which is why a classical baseline is the standard control. The loading cost (B-03, C-010) bears on how much of the measured signal is noise.

**Alternatives.** (i) Any 18-dimensional compression of the 64 bins (for example 18 principal components) would feed the same heads; (ii) the dominant peaks alone carry most of the weight-fraction information; (iii) the circuit acts as an almost random feature map and the heads do the work. None is excluded.

**Standard practice.** Compare the hardware pipeline with the noiseless simulation of the same circuit and with a classical equivalent on the same split (P-27, P-6, P-8, P-28). None is shown.

**Strongest reading.** An 18-feature vector measured on IBM hardware (2016 pooled shots) with retrained classical heads predicts SOFC weight fractions on held-out synthetic patterns with RMSE of about 6–10 wt.%. It is not shown that the features lose little because of noise or that the signatures preserved are subtle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. 2.5 p. 6; C-009; C-010
- **Would settle it:** the same split with (a) a noiseless statevector simulation of the circuit, (b) 18 PCA components, (c) an MLP on the 64 bins
- **Summary:** the features support 6–10 wt.% RMSE on synthetic data; no noiseless or classical comparison shows they are preserved "reliably" or "despite" noise

### C-05: The circuit "successfully encodes essential structural spectral features"

**Claim (verbatim).** "This confirms that the parameterised quantum circuit successfully encodes essential structural spectral features into low-dimensional observable space" (Sec. 3.1, p. 7)

**Internal evidence.** The statement follows a description of Fig. 6, where scatter is wide for graphite and Al (C-03). That figure is a weak basis for it, because the scale-factor tower also takes the pattern maximum (B-02). The weight-fraction tower, however, receives only the 18 features (Sec. 2.1, p. 2), and the circuit is frozen before the heads are fitted (Sec. 2.5, p. 6), so Fig. 5 (RMSE about 6–10 wt.% on held-out synthetic patterns) and the weight-fraction maps (Figs. 7–8) do show that the measured features carry enough information to regress composition. That is the narrower statement the paper's data establish. What is not shown is that the features are "essential", or better than any other 18-number summary of the pattern: no ablation, no analysis of what the 18 features respond to, and no comparison with other 18-dimensional representations is provided.

**Literature.** C-009: classical baselines routinely match or beat small quantum models.

**Alternatives.** (i) The heads fit the data from almost any informative 18-number summary; (ii) the pattern maximum drives the scale factors (B-02); (iii) the 64-bin L2-normalised pattern is itself low-dimensional.

**Standard practice.** An ablation against a classical feature extractor of equal size (P-27, P-8).

**Strongest reading.** The 18 measured features carry enough information for the weight-fraction heads to reach about 6–10 wt.% RMSE on held-out synthetic patterns (Fig. 5); the scale-factor result of Fig. 6 also uses a classical input. That the features are "essential", or that the circuit does better than another 18-dimensional summary, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Fig. 6; Sec. 2.1 pp. 2–3; Sec. 2.5 p. 6; C-009
- **Would settle it:** replace the circuit by an 18-dimensional classical projection and refit the heads on the same data
- **Summary:** the features carry enough information for weight-fraction regression (Fig. 5); no comparison shows they are essential or better than a classical 18-number summary

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04, C-05
- Registry changes made in this phase: none
- Phase 7: C-05 re-judged from Unsupported to Partially Supported (see `07_verification.md`, section 5)
