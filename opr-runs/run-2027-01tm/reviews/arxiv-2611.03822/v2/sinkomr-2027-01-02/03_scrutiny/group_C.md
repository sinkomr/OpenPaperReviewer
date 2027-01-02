# Phase 3: Group C (High-field longitudinal channel)

### C-01: Negative MR unsaturated to 32 T

**Claim (verbatim).** "At 0.44 K, the MR of Yb0.48 Co3 Ge2.95 Sn0.05 reaches −21 % at 32 T and continues to decrease" (§3.4, Fig. 3a,c)

**Check.** Points recovered from the vector graphics of Fig. 3c give −20.7 % at 31.9 T and a continuing downward slope. This is the sound core of the high-field result.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** The data reach about −20.7 % at 31.9 T with a persisting slope.

### C-02: Extra channel quadratic in field

**Claim (verbatim).** "longitudinal magnetoresistance contains an additional negative contribution proportional to B 2 and remains unsaturated up to 32 T" (§2, p. 3; §3.4)

**Internal evidence.** The markers and the Schlottmann curve were recovered from the vector graphics of Figs. 3 and 2a. The refit reproduces the paper (0.44 K: standard error 1.13 pp without and 0.31 pp with the B² channel, against 1.18 and 0.32; Bch = 110 T). On the same data:

| Yb0.48, 0.44 K | parameters | standard error (pp) |
|---|---|---|
| Schlottmann + parallel B² | 3 | 0.31 |
| Schlottmann + parallel \|B\| | 3 | 0.23 |
| Schlottmann − cB | 3 | 0.23 |
| two Schlottmann terms | 4 | 0.23 |

With the exponent n of the parallel channel free, n = 1.12 ± 0.08 (0.44 K), 1.21 ± 0.08 (1.35 K), 1.76 (2.7 K), 2.8 ± 0.5 (4.3 K), 5.8 ± 1.1 (10 K). Yb0.37 gives 0.9 ± 0.3 and 1.1 ± 0.3 at 0.44 and 1.35 K. Errors are formal, and residuals are correlated, but the ordering holds for fits from 1 T or 3 T upward, up to 25 T only, and with least-squares loss.

**Robustness (Phase 7).** The digitized baseline agrees with an independently computed Bethe-ansatz j = 1/2 curve to 0.0003 after one field scale, with the same fit results. At 0.44 K, n stays between 0.8 and 1.4 for fit ranges starting at 1–5 T or ending at 20–25 T. It is correlated with the fitted Kondo scale B*: holding B* at 3 or 4 T gives 1.0 or 1.5, and at 5–8 T about 0.4–0.5, all with worse fits. The formal ±0.08 therefore understates the uncertainty.

**Alternatives.** A linear term, or a second Kondo field scale (about 58 T).

**Standard practice.** Leave the exponent free (P-13).

**Strongest reading.** A negative contribution beyond one Schlottmann curve is needed; at base temperature it is close to linear in B, and no single power law holds across temperature. B² is compatible with the data from 2.7 to 10 K in Yb0.48 (n = 1.8 at 2.7 K) but is not selected at base temperature. The narrower statement established is: there is a negative longitudinal contribution beyond one Schlottmann curve, unsaturated to 32 T, whose field exponent is not fixed by these data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d; paper: Fig. 3a
- **Would settle it:** The same comparison on the unbinned data, with n reported for every isotherm.
- **Summary:** An unsaturated extra contribution is shown; its B² form is not: refitting the plotted points gives about B^1.1 at 0.44 K, and linear or second-Kondo terms fit better.

### C-03: Fit improvement from the extra channel

**Check.** 1 − 0.32/1.18 = 0.73; 1.18/0.32 = 3.7. The reviewer refit gives 1.13 → 0.31 pp. The improvement shows that some extra term is needed, not which one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Arithmetic is correct and a refit reproduces both standard errors closely.

### C-04: Channel resolved to 10 K and to 2.7 K

**Claim (verbatim).** "In Yb0.48 Co3 Ge2.95 Sn0.05 , it is resolved from 0.44 to 10 K and weakens on warming. In Yb0.37 Co3 Ge2.74 Sn0.26 , it is weaker and is resolved only up to 2.7 K" (§3.4, Fig. 3a,b)

**Internal evidence.** In the refit, Yb0.37 at 2.7 K goes from 0.170 to 0.152 pp on adding the channel; with Bch ≈ 330 T the term is about 0.5–0.7 pp at 32 T. Yb0.48 results are as described, though at 10 K the gain is also modest (0.33 → 0.23 pp).

**Strongest reading.** Resolved in Yb0.48 to about 4 K and in Yb0.37 clearly to 1.35 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** A stated detection criterion with uncertainties.
- **Summary:** The 2.7 K detection in Yb0.37 improves the fit only marginally and amounts to under one percentage point.

### C-05: Channel field values

**Claim (verbatim).** "The characteristic channel field Bch , for which a smaller value denotes a stronger contribution, rises from 110 to 148 T between 0.44 and 10 K in Yb0.48 Co3 Ge2.95 Sn0.05 . In Yb0.37 Co3 Ge2.74 Sn0.26 , it rises from 149 to 338 T between 0.44 and 2.7 K." (§3.4)

**Internal evidence.** Refit: 110 → 142 T and 157 → 333 T, close to the quoted values. No uncertainties are given although §5.6 mentions jackknife errors. The values are meaningful only if the exponent is 2 (C-02).

**Strongest reading.** In the B² parameterization the channel is weaker at lower filling and higher temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.4; paper: §5.6
- **Would settle it:** Uncertainties and model-independent excess values at a fixed field.
- **Summary:** Values reproduce but carry no uncertainties and belong to a B² form the data do not select.

### C-06: Weak localization is far too small

**Check.** Kawabata 3D form, Δσ ≈ 0.605 e²/(2π²ħ l_B), with l_B = 4.5 nm at 32 T gives 1.7×10³ S/m. With ρ0 ≈ 15 µΩ cm for a Yb0.5Co3Ge3 crystal [C-005] (σ = 6.8×10⁶ S/m), Δσ/σ ≈ 0.025 %. Ref. 38 itself was not opened [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-005
- **Summary:** An independent estimate gives the same order of magnitude.

### C-07: Spin-disorder term misses high-field decrease

**Check.** The dash-dotted curve is flat above about 7 T while the data keep falling; standard error 2.88 pp. The statement concerns the constrained version only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Summary:** Fig. 3c shows the saturating curve failing at high field.

### C-08: Only Kondo plus the extra channel fits

**Claim (verbatim).** "Among the descriptions tested, only the Kondo response plus the additional negative MR channel accounts for the full field range." (§3.4)

**Internal evidence.** The qualifier "among the descriptions tested" is correct for Fig. 3c. A linear term and a two-scale Kondo form, neither tested in the main text, fit better at 0.44 and 1.35 K (C-02). A single log-normal spread of B* fits worse (0.54 pp), so that particular disorder model is not sufficient.

**Alternatives.** Second Kondo scale; linear-in-B scattering reduction; magnetic (Co or Yb correlated) fluctuation scattering [C-011 for disorder effects].

**Strongest reading.** Weak localization and the constrained Yosida term cannot explain the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d; C-011
- **Would settle it:** A model comparison that includes these alternatives, applied to every isotherm.
- **Summary:** True of the models tested, but untested simple alternatives fit the same data as well or better.

### C-09: Current jetting disfavoured

**Claim (verbatim).** "Furthermore, contact-pair measurements disfavor the current-jetting scenario considered in Supplementary Section 6.4." (§3.4)

**Check.** Methods give two voltage pairs (230 and 1100 µm), but no data from V12 are shown. Along-axis pairs test this less directly than a spine–edge comparison [C-003]. A change of only about 20 % in a long needle makes severe jetting unlikely (reviewer judgement).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.4, §5.2; C-003
- **Would settle it:** SI §6.4 with both pairs overlaid.
- **Summary:** The two-contact-pair comparison is only in the missing supplement.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
