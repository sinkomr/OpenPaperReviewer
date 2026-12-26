# Group B: Magnetoconductance and fitting

### B-01: sign change with VG in x = 0, 0.01

**Check.** Fig. 2a,b go from positive to negative magnetoconductance as VG rises, the usual crossover from weak localization to antilocalization seen in SrTiO3 gases [C-005], [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in the data and matches established behaviour.

### B-02: x = 0.02, 0.03 positive at all VG

**Check.** Fig. 2c,d: all traces end above zero at 7 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2c,d.

### B-03: fits agree well

**Claim (verbatim).** "The fitted curves based on Eq.(B1) (dashed blue lines) show good agreement with the magnetoconductance data." (Fig. 2 caption)

**Internal evidence.** Most dashed curves overlie the data. The most negative traces of Fig. 2a and 2b do not: the data and fit cross and differ in shape, by up to about 0.1 G0 (2a: about −1.04 against −0.97 at 7 T).

**Literature.** Not needed.

**Alternatives.** At these voltages µ is near 100 cm²/Vs and the elastic field ħ/(2e l²) is about 2 T, so fitting to 7 T leaves the diffusive range of the formula; a second band or cubic Rashba term would also spoil the fit.

**Standard practice.** Stated fit range and residuals (P-2, P-17).

**Strongest reading.** Agreement is good except for the highest-VG traces of x = 0 and 0.01.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** Residuals and fit range, with a fit restricted to B below the elastic field.
- **Summary:** Visible misfit on the most negative traces.

### B-04: fit to the Maekawa-Fukuyama formula

**Claim (verbatim).** "The spin-orbit relaxation time τSO was extracted by fitting the normalized magnetoconductance … to the Maekawa-Fukuyama formula [18, 27] in the diffusive regime" (App. B)

**Internal evidence.** Eq. (B1) as printed has ψ(1/2 − Bφ/B), and the term −[(Bφ+BSO)/Be] without a logarithm. As B → 0, ψ(1/2 + z/B) → ln(z/B), and Δσ(0) = 0 requires ψ(1/2 + Bφ/B) and −ln[(Bφ+BSO)/Be]. With the printed minus sign ψ(1/2 − Bφ/B) passes through poles as B varies, which the data and fits do not show.

**Literature.** Hurand et al. [C-006], Eq. (1), the paper's ref. [18], prints ψ(1/2 + BΦ/B) and ln[(BΦ+BSO)/Btr].

**Alternatives.** The plotted fits are smooth, so the error is most likely in the typesetting and not in the code; the paper does not let a reader check.

**Standard practice.** Correct formula and fitted parameters (P-18, P-19).

**Strongest reading.** The standard formula was probably used; the printed one is wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (B1); C-006
- **Would settle it:** Corrected equation and the fitting code.
- **Summary:** Eq. (B1) has a sign error and a missing logarithm.

### B-05: weak-localization framework applies

**Claim (verbatim).** "we evaluate the gate-dependent magnetotransport within the framework of weak-localization theory." (p. 2)

**Internal evidence.** The theory is perturbative and needs kF·l >> 1. With n and µ from Fig. 1d,e, one spin-degenerate 2D band (kF = √(2πn), l = ħkFµ/e, so kF·l = h n µ/e, independent of mass): x = 0, about 11–25; x = 0.02, about 4–5; x = 0.03, about 2 at 100 V, 0.9 at 80 V and 0.13 at 60 V. At 60 V the x = 0.03 sheet conductance is neµ ≈ 4.7 µS ≈ 0.38 G0 (G0 = e²/πh), about 210 kΩ/□ or 8 h/e², while its magnetoconductance in Fig. 2d reaches about 0.16 G0: a "correction" of some 40% of the conductance. Yet Fig. 3a quotes αR = 2.7 ± 0.2 meV nm at the lowest densities, with the smallest error bars of that sample.

**Literature.** Fits of this kind in [C-005] and [C-006] are on metallic gases with µ and n far from this limit.

**Alternatives.** Positive magnetoconductance in a strongly localized film can arise from hopping and orbital shrinkage or interference effects unrelated to τSO. Nothing excludes this. Splitting the carriers over several subbands lowers kF·l per band.

**Standard practice.** State kF·l and restrict the fits to the diffusive metallic range (P-17).

**Strongest reading.** The framework is reasonable for x = 0 and 0.01 and marginal to reasonable for 0.02; for x = 0.03 over much of its gate range it is outside its validity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e, Fig. 2d, Fig. 3a
- **Would settle it:** Zero-field sheet conductance at each fitted VG, with R(T), and αR only where kF·l >> 1.
- **Summary:** x = 0.03 has kF·l between about 0.1 and 2 by the paper's own n and µ.

### B-06: DP mechanism turns τSO into αR

**Claim (verbatim).** "Because the D'yakonov-Perel' mechanism governs spin relaxation in the 2DEG, τSO directly yields the Rashba SOC coefficient αR" (p. 2)

**Internal evidence.** The relation τSO = ħ⁴/(4αR²m²2D) is standard [C-005]. It gives αR² = ħ³ e BSO/(2m²), so the quoted 1.3 and 3 meV nm correspond to BSO ≈ 0.19 and 1.0 T for m = 0.7 me. BSO, Bφ and AK are not reported. For x = 0.02 and 0.03 the traces are positive and nearly featureless (Fig. 2c,d), so three parameters must be separated from a smooth monotonic curve, and the largest αR come from the samples with no antilocalization signature. The mass is assumed (0.7 me; [C-005] used 3 me, which would lower every αR about fourfold).

**Literature.** DP with linear Rashba coupling is the common assumption [C-005], [C-006].

**Alternatives.** Elliott-Yafet relaxation, cubic Rashba terms, multiband conduction, or a parameter correlation between BSO, Bφ and AK. The evidence offered against them is in the missing SM (B-07).

**Standard practice.** Report all fitted parameters with covariances; show sensitivity to fit range and to fixing AK (P-4, P-18).

**Strongest reading.** Under DP, linear Rashba and one band of fixed mass, the fits give an effective αR, best constrained where antilocalization is visible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. B, Fig. 2c,d; C-005
- **Would settle it:** Fitted BSO, Bφ, AK versus VG for all samples, with χ² maps.
- **Summary:** αR is model-dependent and poorly constrained where magnetoconductance is only positive.

### B-07: τSO ∝ 1/τe shown

**Claim (verbatim).** "the spin-orbit relaxation time is inversely proportional to the elastic scattering time (τSO ∝ τe^−1), providing a quantitative and unambiguous indication of the D'yakonov-Perel' spin relaxation mechanism" (p. 3)

**Internal evidence.** Said to be in the Supplemental Material, which was not supplied ("[url]").

**Literature.** DP predicts this scaling at fixed spin splitting.

**Alternatives.** Cannot be checked. A check would also need the variation of kF and αR with gate removed.

**Standard practice.** A plot of τSO against τe per sample (P-1).

**Strongest reading.** Nothing visible.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, ref. [25]
- **Would settle it:** The SM figure of τSO against τe with uncertainties.
- **Summary:** The evidence is in missing supplementary material.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Registry changes made in this phase: none
