# Phase 3, Group B: Simulated test performance

Passages re-read: Sec. 3.1 (pp. 7–8); Figs 5 and 6 (embedded images extracted at native resolution, 1600 × 500 and 1200 × 1027 px, and page 8 rendered at 300 dpi); Sec. 2.2 sampling scheme (p. 4); Sec. 2.5 split (p. 5).

### B-01: SOFC weight-fraction test metrics

**Claim (verbatim).** "The model recorded coefficients of determination (R2 ) of 0.963 for LSM, 0.968 for YSZ, and 0.895 for NiO, with corresponding root-mean-square errors (RMSE) of 9.9%, 6.2%, and 7.4%, respectively." (Sec. 3.1, p. 7; Fig. 5)

**Internal evidence.** Fig. 5 prints the same values; its first panel is titled "LCO" although the caption and text say LSM. Recomputation (calculation): with R² = 1 − MSE/Var(y), the target variance implied is Var = RMSE²/(1 − R²). LSM: 0.099²/0.037 = 0.265; YSZ: 0.062²/0.032 = 0.120; NiO: 0.074²/0.105 = 0.052. A weight fraction lies in [0, 1], so its variance cannot exceed 0.25 (reached only if half the targets are 0 and half 1). The LSM pair is therefore impossible under that definition: with RMSE ≥ 0.0985 (rounding), R² ≤ 1 − 0.0985²/0.25 = 0.961, below the stated 0.963 (≥ 0.9625 after rounding). The YSZ and NiO pairs are possible. No uncertainty is given on any metric (P-3); the test set is 2,000 patterns (Sec. 2.5).

**Literature.** Not applicable; the bound is arithmetic.

**Alternatives.** R² may have been computed as the squared Pearson correlation, which has no such bound; or the RMSE and R² may come from different subsets or runs. Either would make the pair consistent and would leave the visual result in Fig. 5 unchanged.

**Standard practice.** Metrics defined, consistent with each other and with the plotted scatter (P-15, P-17, P-23).

**Strongest reading.** On 2,000 held-out simulated patterns run on hardware, predictions track targets closely for all three phases (Fig. 5); YSZ R² 0.968, RMSE 6.2 wt.% and NiO R² 0.895, RMSE 7.4 wt.% are internally consistent; the LSM pair needs correcting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, p. 8; Sec. 3.1, p. 7
- **Would settle it:** the definitions of R² and RMSE used, and the LSM values recomputed from the test predictions.
- **Summary:** YSZ and NiO metrics are consistent; R² 0.963 with RMSE 9.9 % is impossible for a [0,1] target.

### B-02: uniform R² 0.943 and RMSE 0.1 % for battery scale factors

**Claim (verbatim).** "Across all four distinct constituent phases (LCO, graphite, Al, and Cu), the hardware-calibrated model achieved a uniform R2 value of 0.943 and an RMSE of 0.1%." (Sec. 3.1, p. 7; Fig. 6)

**Internal evidence.** All four panels of Fig. 6 carry the identical label "R2=0.943, RMSE=0.1%", but the scatters differ plainly: Cu hugs the diagonal; graphite has many points 0.2–0.6 from it; Al predictions saturate along a band at ≈ 0.82 for targets 0.7–1.0 and many Al targets of 0.2–0.6 are predicted near 0. Two checks on the digitised image (calculation, with the stated test-set size N = 2,000): counting connected point blobs more than 0.2 from the diagonal gives ≈ 56 (LCO), ≈ 230 (graphite), ≈ 77 (Al), ≈ 12 (Cu); each blob is at least one point, so RMSE ≥ √(n × 0.2²/2000) ≥ 0.033, 0.068, 0.039 and 0.015 respectively, whatever the remaining points do. An RMSE of 0.1 % (0.001) on a 0–1 scale is excluded by a factor of 15–70. The pixel-weighted RMS residuals, 0.07 (Cu) to 0.21 (graphite), also differ threefold between panels, so no single RMSE or R² can describe all four.

**Literature.** Not applicable.

**Alternatives.** "0.1" may be an RMSE of 0.1 in normalised units mislabelled as a percentage, and one aggregate value may have been printed on every panel. That reading is compatible with the magnitudes, but still not with the claim of a uniform value across phases.

**Standard practice.** Per-panel metrics computed per panel and matching the plotted scatter (P-19, P-23).

**Strongest reading.** Scale factors are recovered roughly for LCO and Cu; graphite and Al are recovered much less well, with a ceiling on Al predictions. The quoted numbers are not those of the plotted data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, p. 8; Sec. 3.1, p. 7
- **Would settle it:** per-phase R² and RMSE recomputed from the 2,000 test predictions.
- **Summary:** Identical R²/RMSE on four visibly different scatters; RMSE of 0.1 % is excluded by the plotted outliers.

### B-03: features preserve subtle signatures despite hardware noise

**Claim (verbatim).** "These results confirm that the 18-dimensional QNN feature vector reliably preserves subtle compositional diffraction signatures despite physical backend decoherence, shot noise, and gate infidelities during hardware execution on the IBM quantum processor." (Sec. 3.1, p. 7)

**Internal evidence.** The weight-fraction tower sees only the 18 hardware features (A-10), so Fig. 5 does show that hardware features carry enough information for R² ≈ 0.9–0.97 on simulated mixtures. What is not shown: how much the hardware degraded the features (no comparison with the same heads on noiseless or simulated-noise features, which the pre-training stage already produced); and "subtle" signatures, since targets near 0 wt.% scatter to ≈ 10–20 wt.% predicted in all three panels of Fig. 5. One synthetic test on one backend; no repeat.

**Literature.** None cited.

**Alternatives.** The heads, retrained on hardware features, may simply absorb systematic hardware distortion; that is what the retraining is for (Sec. 2.5), and it would give the same Fig. 5 whether or not the features are "reliable" in any other sense.

**Standard practice.** Report test metrics for simulated and hardware features side by side (P-6, P-26).

**Strongest reading.** Hardware-measured features suffice, after head retraining, for weight fractions with R² 0.90–0.97 on simulated mixtures; trace-level ("subtle") signatures are not shown to be preserved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. 2.5
- **Would settle it:** test metrics for the same heads on noiseless, simulated-noise and hardware features, including a trace-phase subset.
- **Summary:** Hardware features suffice after retraining; preservation of subtle signals and the cost of noise are not measured.

### B-04: scale factors maintain exceptional linear fidelity

**Claim (verbatim).** "Scale factor predictions, which rely on concatenating the global pattern maximum with the extracted quantum feature set, similarly maintained exceptional linear fidelity across the synthetic lithium-ion battery validation set (Figure 6)." (Sec. 3.1, p. 7)

**Internal evidence.** As read for B-02: LCO and Cu follow the diagonal with modest scatter; graphite scatters widely (pixel-weighted RMS residual ≈ 0.21, ≥ 230 points off by more than 0.2); Al shows a saturation band at ≈ 0.82 and a cluster of large targets predicted near zero. "Exceptional" fits LCO and Cu at best. The text calls this the "validation set" and the caption the "test set".

**Literature.** Not applicable.

**Alternatives.** None needed: the figure is the evidence.

**Standard practice.** As B-02.

**Strongest reading.** Linear tracking for LCO and Cu; degraded tracking for graphite; non-linear (capped) response for Al.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, p. 8
- **Would settle it:** per-phase metrics and an explanation of the Al ceiling near 0.82.
- **Summary:** Holds for LCO and Cu; graphite scatters widely and Al predictions saturate near 0.82.

### B-05: the circuit encodes essential structural features

**Claim (verbatim).** "This confirms that the parameterised quantum circuit successfully encodes essential structural spectral features into low-dimensional observable space" (Sec. 3.1, p. 7)

**Internal evidence.** For scale factors the head also receives the pattern maximum, which fixes absolute intensity; the 18 features carry relative intensities (they are invariant to the overall scale of the pattern, A-11). No ablation separates the two inputs. For weight fractions (B-01) the features alone suffice, which supports "encodes" in the sense that the needed information survives. Whether any 18-dimensional fixed map would do as well is untested.

**Literature.** Bowles et al. [C-001] find, for small QML tasks, that classical baselines outperform common QML models and removing entanglement often does not hurt: the reason such a control is expected.

**Alternatives.** The information may be carried by the pattern maximum and the classical head for scale factors.

**Standard practice.** Ablation of the pattern maximum and of the circuit (P-8, P-24).

**Strongest reading.** The 18 circuit features plus the pattern maximum suffice for the heads to recover scale factors to the extent shown in Fig. 6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Fig. 3; C-001
- **Would settle it:** scale-factor metrics with the pattern maximum alone, the features alone, and both.
- **Summary:** Information sufficient for the heads survives; the circuit's own role versus the pattern maximum is not separated.

## Group B summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04
- Registry changes made in this phase: none
