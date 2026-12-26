# Group C: Critical-voltage scaling versus evaporation rate

### C-01: Collapse of the data

**Claim (verbatim).** "the normalized critical voltages collapse onto a common scaling relation over the investigated range of plasma frequencies." (Sec. 3.1.1, p. 9, Fig. 2h)

**Internal evidence.** Fig. 2h has about 15 points at 1 Å/s and 3 each at 0.5 and 4 Å/s. Residuals from a quadratic through the 1 Å/s points are -0.5, -0.1, +0.05 (0.5 Å/s) and +0.3, +0.4, -0.15 (4 Å/s), against an rms of 0.17 for the 1 Å/s points (digitised, ±0.1).

**Literature.** Ref. [15] reports collapse of single-junction chains over a wide range [C-001].

**Alternatives.** Device-to-device scatter of up to a factor of 1.6 in v could hide a modest rate dependence.

**Standard practice.** Error bars and the ħωp of each device (P-2).

**Strongest reading.** Data at 0.5, 1 and 4 Å/s follow one trend to within about a factor of 1.5 in v.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h
- **Would settle it:** More devices at 0.5 and 4 Å/s with uncertainties.
- **Summary:** The six non-reference points lie within about 0.5 in ln v of the 1 Å/s trend; plasma frequencies are not stated.

### C-02: Robustness to evaporation rate

**Claim (verbatim).** "Despite these substantial structural modifications, the normalized critical-voltage scaling is preserved, demonstrating that the collective transport behaviour is remarkably robust against this class of fabrication-induced defects." (Abstract)

**Internal evidence.** The SEM and resistance contrasts that make the modifications 'substantial' are mainly between 0.3 Å/s and the others (Fig. 2a,d,e). Fig. 2h contains no 0.3 Å/s or 0.6 Å/s device, although its caption refers to the arrays of panels (d)-(g). The paper gives no reason.

**Literature.** Ref. [15] found critical voltage controlled by offset-charge pinning across many chains [C-001], consistent with insensitivity to film details.

**Authors' reply.** The 0.5 Å/s arrays in Fig. 2h are themselves modified films: the paper reports 44 % against 29 % oxide fraction (0.5 against 1 Å/s) and about five times higher resistance after correcting for oxygen exposure (p. 9; see B-05, B-07), and they were oxidised at a much lower pressure. Collapse across that difference is real support for the narrower statement; it does not reach the 0.3 Å/s films.

**Alternatives.** 0.3 Å/s arrays may be unmeasurable, out of range or deviating; the paper does not say.

**Standard practice.** Every variant named in the comparison should appear in the scaling plot, or its absence be explained (P-6).

**Strongest reading.** Between 0.5 and 4 Å/s, including the more oxidised 0.5 Å/s films, no departure from a common scaling is resolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a,h
- **Would settle it:** Critical voltages of the 0.3 Å/s arrays on the same axes.
- **Summary:** Shown for 0.5, 1 and 4 Å/s; the most different films, 0.3 Å/s, have no critical-voltage data.

### C-03: Curvature of the 1 Å/s data

**Check.** Five-point slopes re-fitted from digitised 1 Å/s points are about 2.8 to 3.2 at ln w below -3 and 1.8 at ln w above -1.7. Ref. [15] reports the same steepening [C-001]. The per-window values themselves are not tabulated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2h; C-001
- **Summary:** Re-fitted five-point slopes fall from about 3 to about 1.8 with increasing w.

### C-04: Joint slope

**Check.** An ordinary least-squares fit to the eight points in the window gives 2.10 ± 0.35, matching within digitisation error. What the number means is judged at C-05 and C-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2h
- **Summary:** Reproduced from digitised points (2.10 ± 0.35).

### C-05: Rate insensitivity of the local slope

**Claim (verbatim).** "the available data demonstrate that the local depinning response is insensitive to evaporation rate when compared at the same scaled Bloch bandwidth." (Sec. 3.1.1, p. 9)

**Internal evidence.** In the window the 0.5 Å/s set has two points (ln w -2.39, -2.09) and the 4 Å/s set two (-2.82, -2.65). Neither has a meaningful slope of its own, and they share no range with each other. One slope with an uncertainty of 0.31 'describing' the pooled points is not a comparison between rates.

**Literature.** Not needed.

**Alternatives.** Offsets between rates of +0.2 and -0.2 in mean ln v (digitised) can be absorbed into one pooled slope.

**Standard practice.** Fit each set, or test residuals against the 1 Å/s curve, with uncertainties.

**Strongest reading.** No rate dependence is detected at the level of about 0.4 in ln v.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2h, Table 1
- **Would settle it:** Five or more devices per rate over a common window.
- **Summary:** A pooled slope cannot test for differences: the 0.5 and 4 Å/s points do not overlap each other in the window.

### C-06: Inverting the local slope

**Claim (verbatim).** "which was subsequently interpreted within the pinned-Luttinger-liquid framework to obtain the model-inferred effective Luttinger parameter" (Sec. 3.1.1, p. 9, Eq. 6)

**Internal evidence.** From Eq. 4, ln υ = ln a + α(w) ln w, so d ln υ/d ln w = α(w) + ln w · dα/d ln w. The second term is positive here (ln w < 0, α falls as w rises). Numerically, for the best-fit Λ = 4.16 at ln w = -2.45: K = 0.38, α = 1.78, local slope 2.25, and Eq. 6 returns 0.61 (05_methods.md, Topic 3). The paper's Keff = 0.57 ± 0.13 in this range is thus what the same model gives with K ≈ 0.38 and no added effect.

**Literature.** Ref. [15] states that the fitted curves have a w-dependent slope and writes it as 4/(3-2K) [C-001]; its fit, like this one, uses K(w) inside υ = a w^α, so the derivative carries the extra term.

**Alternatives.** Eq. 6 would hold if K were constant across each window; the paper's Eq. 1 and its tables say it is not.

**Standard practice.** Fit Eq. 4 with K(w) directly and report Λ and a.

**Authors' reply.** Keff could be read as a defined, model-free rescaling of a measured slope, and Ref. [15] itself calls 4/(3-2K) the curves' "slope". But the paper calls it a Luttinger parameter inferred within the framework and compares it with K0 (Sec. 3.1.1, p. 10; Sec. 3.2); that use needs Eq. 6 to return K, which it does not. Even at Λ = 5.5 the model's own curve returns 0.47 where K is 0.25 to 0.32.

**Strongest reading.** αeff is a descriptive local slope that can be compared between data sets; (3 - 4/αeff)/2 is not the Luttinger parameter of the model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 4-6; C-001
- **Would settle it:** Refit with K(w) and compare fitted Λ between families.
- **Summary:** With K0 depending on w, the model's own local slope is not α, so Eq. 6 does not return the model's K.

### C-07: Matched K0 comparison

**Claim (verbatim).** "K0 was independently calculated for each device using the experimentally determined electrostatic screening length." (Sec. 3.1.1, p. 10, Table 1)

**Internal evidence.** K0 = (π/Λ) sqrt(g/2) and w = W/ħωp both depend on g alone. Table 1 pairs devices by nearest ln w, so ΔK0 measures only how close the pairing is: its sign follows the sign of the ln w mismatch (for example ln w -2.0861 against -2.1217 gives -1.3 %). No measured property of rate or film enters beyond g. The paper's conclusion that devices share microscopic phase stiffness 'despite substantial variations' follows for any devices whatever.

**Literature.** Ref. [15] defines W/ħωp and K through EJ, ECP and Λ [C-001].

**Alternatives.** A difference in Λ between rates would matter, but Λ was held at 5.5 for all.

**Standard practice.** An independent comparison needs Λ measured per family.

**Strongest reading.** The tabulated devices span similar g.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 1-3, Table 1
- **Would settle it:** Per-family gate or fit values of Λ.
- **Summary:** With one Λ, K0 and ln w are both functions of g, so devices matched in ln w must have matched K0.

### C-08: Undisclosed fit parameters

**Claim (verbatim).** "The solid red line is a fit based on the pinned Luttinger-liquid theory [15]." (Fig. 2 caption, p. 7)

**Internal evidence.** Refitting Eq. 4 to digitised points with numerical W: Λ ≈ 4.2 (standard Type-AI, rms 0.21), 2.9 (post-oxidised, 0.13), 9.4 (BII, 0.09), no fit for BI. With Λ = 5.5 the rms is 0.51, 0.52 and 0.35, with systematic residuals. The paper mentions a fitted screening length only for BI's upper bound (p. 16).

**Literature.** Ref. [15] fits Λ and the prefactor and reports both (13.1 and 4.0) [C-001].

**Alternatives.** Another fitting convention could give other numbers, but no single Λ describes all families.

**Standard practice.** Report Λ, a and uncertainties for every curve (P-11).

**Strongest reading.** Eq. 4 describes the AI, post-oxidised and BII data well when Λ and a are free.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2h, 3c, 5d; C-001
- **Would settle it:** Table of fitted Λ and a per family.
- **Summary:** The curves are reproducible only with a screening length that differs by family and is not the stated 5.5; no fitted value is reported.

### C-09: Disorder unchanged

**Claim (verbatim).** "varying the evaporation rate predominantly modifies the spatially averaged junction properties while producing no resolvable change in the effective disorder governing collective pinning." (Sec. 3.1.1, p. 10)

**Internal evidence.** Rests on C-01 and C-02.

**Literature.** Bard et al. list charge and junction-energy disorder as separate mechanisms [C-002].

**Alternatives.** Offset-charge pinning may be maximal in all samples, so junction disorder would not show even if it changed.

**Standard practice.** An independent disorder measure.

**Strongest reading.** Between 0.5 and 4 Å/s no change is resolved within the scatter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h
- **Would settle it:** Sensitivity estimate: how large a change in disorder would shift v by the observed scatter.
- **Summary:** No change is resolved in the measured range; the sensitivity and the missing 0.3 Å/s case limit the statement.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-06, C-07, C-08
- Registry changes made in this phase: none
