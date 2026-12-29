# Group B: spectra and fits

### B-01: no static Kubo–Toyabe features

**Check.** The spectra shown in Fig. 2 have no oscillation, dip or recovery within 6 µs, down to 0.021 K. This is an observation about line shape only; it does not by itself exclude broad static fields (B-05). Only four temperatures per run are plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted spectra decay without oscillation or recovery.

### B-02: large early-time loss

**Claim (verbatim).** "a massive early-time depolarization is universally observed, with the early loss reaching exceptionally high values ranging from ∼ 0.11 to 0.15." (p. 3)

**Internal evidence.** The range agrees with Table 1 and each row adds up, but Table 1 does not agree with the spectra of Fig. 2 it is said to be taken from. The early share of the total loss, early/(early + late), does not depend on the initial asymmetry or on a constant background. From Table 1 it is 0.64, 0.60 and 0.69 at 0.053, 0.118 and 0.158 K (M III) and 0.55 at 1.753 K. The plotted spectra give much less: at 1.753 K the Fig. 2a curve is still near 0.84 at 0.30 µs and falls to about 0.22 by 6 µs, a share near 0.15. Evaluating Eq. (1) with the fitted rates of Fig. 3 (unscaled), which follow the plotted spectra, gives 0.26, 0.28, 0.27 and 0.14 for the same four rows, 0.18–0.39 for M II, and 0.71 for M I at 0.021 K (Table 1: 0.81). With the amplitude that reproduces each total loss, the M III early loss would be about 0.04–0.06, not 0.11–0.12.

**Literature.** None.

**Alternatives.** The stated windows may not be the ones used (a split near 1 µs would give shares closer to the table), or the table may come from other data.

**Standard practice.** A model-independent table must be recomputable from the plotted spectra (P-4, P-5).

**Strongest reading.** At base temperature there is a fast early loss, large in M I (about 0.6 of the sample signal by 0.30 µs) and smaller in M II and M III (about 0.25–0.4), as Fig. 2 shows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. 2; paper: Fig. 3
- **Would settle it:** the raw asymmetry at 0.01, 0.30 and 6.0 µs for each row, or the windows actually used.
- **Summary:** Table 1's early and late losses cannot be reconciled with the spectra of Fig. 2 and the fitted rates.

### B-03: Table 1 shows several time scales

**Claim (verbatim).** "This model-independent metric unequivocally demonstrates that the relaxation is distributed across different time scales and thereby justifies the necessity of a multi-component description." (p. 3)

**Internal evidence.** Loss in both an early and a late window also occurs for a single exponential: with λ ≈ 2.7 µs^-1, early/late = (1 − e^−0.29λ)/e^−0.29λ ≈ 1.2, the ratio 0.091/0.075 at 1.753 K. Table 1 alone does not require two components. (That λ is also far from the fitted 0.6 µs^-1 at 1.75 K; the Table 1 values themselves do not match Fig. 2, see B-02.) The low-temperature spectra of Fig. 2a, with a fast drop followed by a slow tail, visibly do.

**Literature.** None cited.

**Alternatives.** Stretched exponential or a distribution of rates.

**Standard practice.** Compare goodness of fit of candidate functions (P-12).

**Strongest reading.** The base-temperature line shape is not a single exponential.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. 2a
- **Would settle it:** reduced χ² for single, stretched and two-exponential fits.
- **Summary:** Fig. 2a, not the two-window losses, shows the need for more than one exponential.

### B-04: fixed 2:1 fractions

**Claim (verbatim).** "f1 and f2 are fixed at 0.67 and 0.33, respectively, based on preliminary unconstrained fits." (p. 4)

**Internal evidence.** The unconstrained fits, their fractions and temperature dependence are not shown; fs is not given; no fit quality is given.

**Literature.** None.

**Alternatives.** Fractions could vary with temperature or run and be traded against λ1.

**Standard practice.** Report the free fractions and the sensitivity of λ1 to them (P-12, P-17).

**Strongest reading.** A 2:1 constraint gives fits that follow the plotted spectra.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Eq. (1)
- **Would settle it:** free-fraction fit results per temperature and the fs values.
- **Summary:** The fits that justify the fixed fractions are not shown.

### B-05: motional narrowing "rigorously satisfied"

**Claim (verbatim).** "In both components, the motional narrowing condition ∆ ≪ ν is rigorously satisfied." (p. 4)

**Internal evidence.** ν = 2.7e10 s^-1 is a paramagnetic exchange-fluctuation estimate valid for T ≫ J. Recomputed: Δ = sqrt(λν/2) gives 9.0e7 and 3.7e7 s^-1 at 1.75 K, as printed. This shows fast fluctuation at 1.75 K. It says nothing about ν at 0.02 K, where exchange fluctuations are no longer the estimate. Δ was also obtained by assuming the fast limit, so the check at 1.75 K is partly circular. If Δ stayed at 9e7 s^-1 at base temperature, λ1 = 15.6 µs^-1 would need ν = 2Δ²/λ ≈ 1.0e9 s^-1, a 26-fold slowing that is assumed, not measured. A dipole sum made for this review for free moments at site I (g = 4.2 in plane, 4.9 along c) gives a transverse width of 90 µs^-1, so Δ1 itself is of the expected size.

**Literature.** The earlier study of this compound used longitudinal fields [C-003].

**Alternatives.** Static or quasi-static fields with a broad distribution (disordered or incommensurate order) also give a fast initial decay and a slow tail. A field of λ1/γµ ≈ 18 mT would suffice; the same dipole sum gives 28–30 mT per µB of frozen in-plane moment at two of three sites. Nothing measured here excludes this.

**Standard practice.** Longitudinal-field decoupling (P-16). A field of order 0.1–0.2 T along c would decouple a static 18 mT, although it also perturbs a magnet with ~1 K exchange, so the field dependence needs care.

**Strongest reading.** At 1.75 K, the temperature of the calculation, the relaxation is motionally narrowed. That narrower statement is established; the extension to base temperature (pp. 4 and 6) is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; C-003
- **Would settle it:** longitudinal-field spectra at 0.02 K and near 0.15 K.
- **Summary:** The estimate holds at 1.75 K but not down to 0.02 K; no longitudinal field was applied.

### B-06: λ2 plateau

**Check.** Fig. 3b shows 0.24–0.28 µs^-1 in all three runs from 0.021 to 0.898 K, consistent with a constant within the error bars, under the fixed-fraction model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** λ2 is flat within errors in all three runs.

### B-07: concurrent increase below 1.70 K

**Claim (verbatim).** "Below T = 1.70 K, both λ1 and λ2 first show a concurrent increase" (p. 6)

**Internal evidence.** There is one point above 0.9 K (1.753 K, M I). The next are at 0.7–0.9 K from other runs. The increase between them is established; where it begins (1.70 K) is not measured, and the λ1 comparison crosses runs that need a scale factor.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Points between 0.9 and 2 K in one run (P-15).

**Strongest reading.** Both rates are higher below 0.9 K than at 1.75 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** data between 0.9 and 2 K within one run.
- **Summary:** The rise is seen; its onset temperature is not sampled.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
