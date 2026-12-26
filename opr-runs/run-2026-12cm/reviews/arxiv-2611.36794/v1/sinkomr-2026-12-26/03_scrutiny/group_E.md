# Group E: correlations

### E-01: persistence correlates with close-packed or enclosing motifs

**Claim (verbatim).** "correlates with the emergence of close-packed large-particle motifs or binary alloy structures in which large-particle cages tightly enclose small microspheres" (abstract)

**Internal evidence.** Fig. 8: ρ = 0.69 for HexL and 0.50 for S1, against −0.76 for ε̃m itself. T1, T2, T3, H1 and HexS are near zero. The number of state points, p-values and the handling of floor values (D-01) are not given. Motif fractions are at most about 0.07 (Fig. 5). The motif census is shown only at ε̃m = 1, while the correlation is said to use all state points.

HexL is at its lowest at ãS = 0.50 (Fig. 5), where persistence is highest, so HexL does not explain the size-ratio maximum.

**Literature.** The motif set follows Fayen et al. [C-002], which treats hard disks at infinite pressure; it does not bear on dynamics.

**Alternatives.** ε̃m lowers both the motif counts (clusters break up) and τ̃char, which alone would give positive ρ for any motif common in clusters. Composition is a second shared driver.

**Defence.** The authors could reply that Fig. 5 and Fig. 7 at ε̃m = 1 hold the field fixed. Phase 7 estimated HexL fractions from the colours of Fig. 5 (approximate): over the 21 state points ρ(HexL, τ̃char) is about +0.69, so the pooled sign does not come from field strength alone. Within each composition it is about −0.3 to −0.45, so HexL does not follow persistence as size ratio changes; the positive value comes from differences between compositions. S1 rises with persistence only through the 0.50 point.

**Standard practice.** Correlations within each ε̃m, or partial correlations, with n and intervals (P-14, P-18).

**Strongest reading.** Pooled over conditions, HexL and S1 fractions rise with τ̃char.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 8
- **Would settle it:** ρ for each motif at fixed ε̃m and composition.
- **Summary:** A pooled association; at fixed composition hexagonal order does not track persistence.

### E-02: T1 among the correlated motifs

**Claim (verbatim).** "(HEXL, S1, and T1), the cluster persistence time correlated with the fraction of microspheres contributing to those motifs." (p. 28)

**Internal evidence.** Fig. 8 gives ρ(p(T1), τ̃char) of about 0.06, and p. 22 calls the T1 correlation weak and statistically insignificant. The conclusion says the opposite for T1.

**Literature.** None needed.

**Alternatives.** A within-composition or fixed-ε̃m correlation might exist for T1; none is shown.

**Standard practice.** Conclusions should match the reported statistics (P-9).

**Defence.** The paper's results text (p. 22) reports the T1 correlation correctly and the abstract does not name T1, so striking T1 from this sentence corrects it without changing what E-01 allows for HexL and S1.

Not treated as headline: the abstract depends on E-01, which does not name T1; this is the conclusions' longer restatement.

**Strongest reading.** HexL and S1 correlate in the pooled data (E-01); T1 does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8, p. 22
- **Would settle it:** removing T1 from the sentence, or showing the analysis in which it correlates.
- **Summary:** The paper's own ρ for T1 is about zero.

### E-03: remaining motifs all below 0.16

**Check.** Fig. 8 shows T2 at about −0.17, slightly above the stated bound, and H2 at about +0.24, not mentioned in the text. No p-values are shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** a table of ρ, n and p.
- **Summary:** One value slightly over the bound; one motif omitted.

### E-04: anticorrelation with ORC across the dataset

**Claim (verbatim).** "characteristic persistence times strongly anticorrelate with Ollivier-Ricci curvature of force-weighted cluster graphs across the simulated dataset." (abstract)

**Internal evidence.** Only three numbers are given (ρ = −0.89, −0.78, −0.76, p. 23): no scatter plot, no n, no ORC values at ε̃m above 1 as means. They cannot be recomputed. They can be tested at ε̃m = 1, where both quantities are plotted (Figs. 6, 7, S14). This review digitized them for 21 state points (seven ratios, three compositions). Result: ρ(total ORC, τ̃char) = +0.27; without the 0.50 points, +0.71. For L-particle ORC, +0.44 and +0.74. At all seven ratios, L3S1 has both higher ORC and longer τ̃char than L1S3 (for example at 0.50: 0.30 and 515 against 0.16 and 52). Across size ratios within one composition the sign is negative for L3S1 (−0.93), mostly because of the 0.50 point, and weak for L1S3 (−0.14).

**Literature.** Reference 37 reports a correlation at ãS = 0.5 according to this paper; its abstract gives no value [C-003].

**Alternatives.** Raising ε̃m shortens τ̃char and changes the force graph (more positive-curvature edges in the insets of Figs. S2-S8). A pooled ρ then mostly reflects ε̃m, itself correlated at −0.76.

**Standard practice.** Show the scatter and test at fixed control parameters (P-14, P-18).

**Defence.** The abstract says "across the simulated dataset" and p. 23 says "pooled over all simulated conditions", so the pooled statement stands if the three values are right. The abstract and p. 5 also present curvature as a topological predictor of dynamics, which the fixed-field comparison does not bear out; the claim survives only as a pooled association.

**Strongest reading.** Pooled over ε̃m, composition and ratio, τ̃char and ORC are negatively rank-correlated; at ε̃m = 1 they are not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7, S14; p. 23
- **Would settle it:** the scatter of τ̃char against ORC, coloured by ε̃m, with within-ε̃m ρ.
- **Summary:** The strong negative value is not found at fixed field strength 1.

### E-05: curvature as a predictor

**Claim (verbatim).** "modifications to d-SALR colloidal monolayers that increase their local curvature tend to produce states with faster cluster exchange kinetics and less persistent clusters." (p. 23)

**Internal evidence.** Changing composition from L1S3 to L3S1 at fixed ãS and ε̃m = 1 raises total ORC at every ratio (Fig. 6) and lengthens τ̃char at every ratio (Figs. 7, S14). That is a modification that raises curvature and slows exchange, the opposite of the claim. Ratios of τ̃char reach more than a factor of 10, far above reading error.

**Literature.** None needed.

**Alternatives.** The claim may hold for changes in ε̃m and for the change to ãS = 0.50.

**Standard practice.** A predictor should be tested on each kind of change separately (P-18).

**Defence.** "Tend to" admits exceptions, the pooled ρ is negative (p. 23), and moving to ãS = 0.50 lowers curvature and lengthens τ̃char (Figs. 6, 7). So the claim is not contradicted as a whole; it fails for changes of composition at fixed field. The phase 3 verdict (Contradicted) was lowered in Phase 7.

**Strongest reading.** Pooled over the dataset, and for the change to ãS = 0.50, higher curvature goes with faster exchange; composition changes show the reverse.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7, S14
- **Would settle it:** out-of-sample prediction of τ̃char from ORC at fixed ε̃m.
- **Summary:** Holds pooled; composition changes show the opposite sign at all seven ratios.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
