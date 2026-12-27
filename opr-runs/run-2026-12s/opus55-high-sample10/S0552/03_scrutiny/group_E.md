# Group E: Magnetization from the NMR shift, plateaus and HC2

Values from Fig. 8 used throughout (read from the 400 dpi crop; ± 0.01 reading; error bars as drawn ± 0.04): Δf(H)/Δf(26 T) = 0.06 (4 T), 0.135 (6 T), 0.225 (8 T), 0.38 (10 T), 0.475 (11.5 T), 0.60 (13.5 T), 0.675 (15.5 T), 0.76 (18 T), 0.91 (20 T), 0.955 (22 T), 0.98 (24 T), 1.01 (26 T).

### E-01: Δf(H) ∝ M(H)

**Claim (verbatim).** "Note that ∆f (H)∝M (H), where M (H) is the bulk magnetization of the material." (Sec. VI, p. 5)

**Internal evidence.** Asserted. Δf = f − γH contains, besides the hyperfine term A·M, a T-independent orbital/chemical shift Korb·γH, which grows linearly with H; it is not subtracted, and the hyperfine constant is not shown to be field- and phase-independent (no K–χ comparison: no bulk magnetization was measured). "Average frequency" is not defined (first moment, or mean of peak positions). Calculation of the sensitivity: take the largest plausible Korb, the residual low-T shift Kn ≈ 0.57 % at 0.5 T (Fig. 2b inset), so Δforb = 0.0057 × 17.235 MHz/T × H = 0.098 MHz/T × H (2.55 MHz at 26 T). With Δf(26 T) ≈ 12.0 MHz (mean of the 10.8 and 13.3 MHz peaks, Fig. 6b), the corrected M/Ms at 10 T is (0.38 × 12.0 − 0.98)/(12.0 − 2.55) = 3.58/9.45 = 0.38; at 15.5 T, (8.10 − 1.52)/9.45 = 0.70; at 20 T, 0.95; at 24 T, 1.00. The 1/3 and 2/3 crossings move by ≤ 0.03 in M/Ms, so the omission matters little for the fractional values, though it affects how flat saturation looks (E-02).

**Literature.** The standard check is the linearity of K against bulk χ [C-009, unverified]; the Rb2Co2(SeO3)3 magnetization study subtracts a Van Vleck term, which "commonly appears in cobalt-based compounds" [C-004].

**Alternatives.** A field-dependent hyperfine coupling across phases (different spin structures put different transferred fields on P), which would distort Δf(H) relative to M(H).

**Standard practice.** Subtract Korb, show K–χ linearity, or compare with bulk M(H) (P-26, P-12).

**Strongest reading.** Δf tracks M(H) up to an untested linear term whose plausible size changes the fractional values by ≤ 0.03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI, p. 5; Fig. 2(b) inset; Fig. 6(b); C-004
- **Would settle it:** Bulk M(H) on the same powder to 26 T, or a K–χ plot.
- **Summary:** Proportionality is assumed without an orbital-shift subtraction or K–χ check; a plausible correction moves M/Ms by ≤ 0.03.

### E-02: Δf constant from 20 T to 26 T

**Claim (verbatim).** "∆f reaches a constant value with field from 20 T to 26 T, indicating the fully polarized (FP) state." (Sec. VI, p. 5)

**Internal evidence.** The points rise in every step: 0.91 (20 T), 0.955 (22 T), 0.98 (24 T), 1.01 (26 T), a 10 % increase, 0.10 ± 0.057 (about 1.8σ with the drawn bars). With the orbital correction of E-01 the 22–26 T values become flat within 0.01, so near-saturation from about 22 T is plausible; at 20 T, M ≈ 0.91–0.95 Ms.

**Literature.** None needed.

**Alternatives.** Incomplete saturation in a powder (grains with the smallest g saturate last), plus the orbital term.

**Standard practice.** P-26.

**Strongest reading.** Δf approaches saturation above 20 T and is nearly constant from about 22 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** E-01
- **Basis:** paper: Fig. 8
- **Would settle it:** Δf with an orbital-shift subtraction, or bulk M(H), between 18 and 26 T.
- **Summary:** Δf still rises by 10 % between 20 and 26 T; saturation is approached rather than reached at 20 T.

### E-03: Slope changes at ≈ 10, 15.5 and 18 T

**Claim (verbatim).** "The field derivative of the low-temperature Knight shift Kn reveals changes in slope at approximately 10 T, 15.5 T, and 18 T." (Abstract; Sec. VI, p. 5)

**Internal evidence.** The derivative in Fig. 8 is the analytical derivative of "a smooth interpolation curve" through 15 points, which the text calls "only as a guide to the eye" and "qualitative". It is the derivative of Δf, not of Kn (Kn = Δf/γH has a different derivative). Calculation, finite-difference slopes of the plotted points (per T): 0.038 (4–6 T), 0.045 (6–8), 0.078 (8–10), 0.063 (10–11.5), 0.063 (11.5–13.5), 0.038 (13.5–15.5), 0.034 (15.5–18), 0.075 (18–20), 0.023 (20–22), 0.013 (22–24), 0.015 (24–26). If the drawn bars (± 0.04) are one standard deviation, each slope carries ± 0.02–0.04 per T. The steepest region near 8–10 T stands out against the low-field and saturated slopes, and so does the steep 18–20 T step. The "dip" at 15.5 T is a fall from 0.063 to 0.034–0.038 per T, a difference of 0.025–0.03 ± 0.04, and the 18 T maximum is one interval (18–20 T). So only the broad slope maximum near 9–10 T and the step before saturation are resolved; the 15.5 T dip, and hence a separate feature at 18 T, are not. A caveat: the points scatter far less about a smooth curve than ± 0.04 bars would allow (P-22), so the bars may describe linewidth, not the uncertainty of the mean frequency. If the true uncertainty is smaller, the dip could be significant; the paper does not say what the bars are.

**Literature.** None needed.

**Alternatives.** Interpolation artefacts: a smoothing spline through unevenly spaced points (1.5–2.5 T steps) can create a dip between two steep intervals.

**Standard practice.** Show finite differences with error bars, or use a continuous field sweep, and state what the bars represent (P-8, P-10, P-20, P-22).

**Strongest reading.** Δf(H) is S-shaped, steepest near 9–10 T, with a reduced slope near 14–17 T of marginal significance and a steep rise between 18 and 20 T before saturation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8 and caption; Sec. VI, p. 5
- **Would settle it:** A continuous or finely stepped field sweep of the spectrum at fixed T (or bulk M(H)) between 8 and 22 T, with stated uncertainties.
- **Summary:** The 10 T slope maximum and the 18–20 T step are resolved; the 15.5 T dip is within the plotted error bars of an interpolated derivative.

### E-04: The features sit at 1/3 and 2/3 of saturation

**Claim (verbatim).** "The first two features correspond to bulk magnetizations of 1/3 and 2/3 of the fully saturated moment, respectively" (Abstract; Fig. 8 caption; Summary)

**Internal evidence.** At 10 T, Δf/Δf(26 T) = 0.38 ± 0.04 (1/3 = 0.333, a 1.2σ difference); at 15.5 T, 0.675 ± 0.04 (2/3 = 0.667). The dashed 1/3 and 2/3 lines cross the data at ≈ 9.6 and ≈ 15.3 T. An orbital correction moves these values by ≤ 0.03 (E-01), and normalizing to 26 T rather than true saturation by ≤ 0.05 (E-02). The 10 T value therefore holds. The second "feature" is not resolved (E-03), so its correspondence to 2/3 is a statement about where an unresolved dip was placed, although M(15.5 T) ≈ 0.68 Ms is itself correct.

**Literature.** None needed.

**Alternatives.** Any monotonic curve crosses 1/3 and 2/3 somewhere; the correspondence is meaningful only if the features themselves are real.

**Standard practice.** P-4, P-16.

**Strongest reading.** The field of steepest slope (≈ 10 T) coincides with M ≈ 0.38 ± 0.04 Ms; M(15.5 T) ≈ 0.68 Ms, where no feature is resolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-01, E-02, E-03
- **Basis:** paper: Fig. 8
- **Would settle it:** As for E-03.
- **Summary:** M ≈ 0.38 Ms at the 10 T feature holds; the 2/3 correspondence rests on an unresolved 15.5 T feature.

### E-05: 1/3 plateau at 10 T from a dM/dH peak

**Claim (verbatim).** "Quantitatively, the magnetization reaches approximately 1/3 MS around 10 T, where a pronounced peak in dM/dH is also observed, indicating a field-induced stabilization of a fractional magnetization state." (Sec. VI, p. 5)

**Internal evidence.** A magnetization plateau, or a "stabilization of a fractional magnetization state", is a field interval where M stays nearly constant: a minimum of dM/dH. Fig. 8 shows the opposite at 10 T. There the derivative has its maximum (finite-difference slope 0.078 per T at 8–10 T, the largest in the data), and Δf rises from 0.225 to 0.475 between 8 and 11.5 T. The paper's own inference is inverted: a "pronounced peak in dM/dH" marks the fastest change of M, not its stabilization. The same reading is carried into the Fig. 9 caption ("AFM2 … the 1/3-plateau") and the Discussion.

**Literature.** A plateau is a flat, gapped region of the magnetization curve: "the spin gap leads to an ⟨M⟩ = 0 plateau in the magnetization curve" [C-003]. Plateaus in the sister bilayer compounds appear as flat regions with a "finite slope" [C-004] and are located by high-field magnetization and its derivative [C-002].

**Alternatives.** Powder averaging with a strongly anisotropic g spreads each grain's plateau over different fields and can wash a plateau out. That could explain why no plateau is seen, but the powder data would then be silent on a plateau: the magnetization actually measured at 10 T is changing fastest, not stabilized, which is what the claim's wording contradicts. A 1/3 plateau in single crystals is not excluded; it is not shown here. (Phase 7 replaced an overstated sentence that powder averaging cannot place the slope maximum at M = 1/3.)

**Standard practice.** Identify plateaus as dM/dH minima, confirmed by bulk magnetization (P-27, P-12).

**Strongest reading.** M passes 1/3 Ms near 10 T, where it rises fastest; the data give no sign of a 1/3 plateau in the powder.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-03, E-04
- **Basis:** paper: Fig. 8; Sec. VI, p. 5; Fig. 9 caption; C-003
- **Would settle it:** High-field magnetization on the powder, or on single crystals with H ∥ c and H ⊥ c.
- **Summary:** At 10 T dM/dH is at its maximum, the opposite of the dM/dH minimum a plateau requires.

### E-06: Flat region near 15.5 T at ≈ 2/3 Ms

**Claim (verbatim).** "Upon further increasing the field, ∆f (H) shows another flat region around 15.5 T, corresponding to approximately 2/3 MS ." (Sec. VI, p. 5–6)

**Internal evidence.** The slope near 15.5 T, ≈ 0.034–0.038 per T, is about half the 9–13 T slope but more than twice the slope in the near-saturated range (0.013–0.023 per T, E-03), so the region is not flat. Its contrast with the neighbouring intervals is within the drawn bars (E-03). The paper adds that the 2/3 phase "needs to be verified by high-field magnetization measurements" and labels it "AFM3?" in Fig. 9.

**Literature.** 2/3 plateaus exist in bilayer Co triangular compounds measured on single crystals with H ∥ c [C-002, C-004].

**Alternatives.** Powder smearing of a single-crystal plateau; an interpolation artefact (E-03).

**Standard practice.** P-27, P-22.

**Strongest reading.** A reduced-slope shoulder near 14–17 T at M ≈ 0.6–0.76 Ms, of marginal significance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** E-03
- **Basis:** paper: Fig. 8; Sec. VI, p. 6; Fig. 9
- **Would settle it:** High-field bulk magnetization, as the paper proposes.
- **Summary:** A reduced-slope shoulder, not a flat region, of marginal significance; the paper itself asks for magnetization to verify it.

### E-07: Plateaus at 1/3 and 2/3, consistent with gaps

**Claim (verbatim).** "the magnetization inferred from the Knight shift reveals plateaus at approximately 1/3 and 2/3 of the saturated moment, which are consistent with the gapped excitations observed in the corresponding field regions." (Sec. I, p. 1–2)

**Internal evidence.** Unlike Sec. VI, the introduction states the plateaus as revealed, without the caveat. The magnetization shows no plateau at 1/3 (E-05) and at most a shoulder near 2/3 (E-06). The fitted gap is ≈ 7–9 K throughout 8–18 T (D-09), including 10–13 T, where M rises fastest. So the gap does not single out "the corresponding field regions", and whether the phase is fully gapped is itself open (D-08). A plateau would require the gap to vanish between plateaus, which the inset does not show.

**Literature.** C-003 (a plateau requires a gap; between plateaus excitations are gapless).

**Alternatives.** A gap, or an apparent gap, common to the whole AFM2 phase, unrelated to plateaus.

**Standard practice.** P-12, P-27.

**Strongest reading.** The ordered phase between 6 and 18 T shows fast 1/T1 suppression at every field, while M(H) rises without plateaus resolved in this powder.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-05, E-06, D-09
- **Basis:** paper: Sec. I, p. 1–2; Fig. 7(b) inset; Fig. 8
- **Would settle it:** Bulk M(H) to saturation, and 1/T1 at fine field steps through 9–17 T.
- **Summary:** No 1/3 plateau and at most a 2/3 shoulder are seen, and the gap is uniform over 8–18 T rather than tied to plateau fields.

### E-08: 18 T marks the QPT to the fully polarized state

**Claim (verbatim).** "while the last one marks a quantum phase transition from the second ordered phase to the fully polarized state." (Abstract; also Sec. V B, p. 5; Sec. VI, p. 6)

**Internal evidence.** In support: the steep Δf rise between 18 and 20 T followed by near-saturation (E-02, E-03), and the rise of the fitted gap above 18 T (D-09). Against a sharp statement: (i) no TN or line-splitting determination exists between 15.5 and 20 T, so the end of the ordered phase is not observed; (ii) the phase below HC2 is "the second ordered phase" (AFM2) in the abstract, "AFM3" in Sec. VI, and in Fig. 8's caption HC2 is "the transition field to the paramagnetic phase", while Fig. 9's caption puts the FP phase "above 20 T"; (iii) the gap data place the change between 18 and 20 T rather than at 18 T. Calculation (assuming a linear Zeeman gap, which the convex 20–26 T values only approximate; the 20–22 T slope alone extrapolates to zero at ≈ 12 T, lower still): a least-squares line through the 20–26 T gaps (13.5, 17, 22, 28 K) has slope 2.43 K/T (g ≈ 2.43/0.672 ≈ 3.6 for a Zeeman gap gμB(H − Hs)) and reaches zero at 14.7 T. For a gap closing at 18 T with that slope, Δ(20 T) would be ≈ 4.9 K, not 13.5 K. In a powder with anisotropic g there is no single saturation field, which the paper acknowledges ("polycrystalline nature … difficult to determine the phase boundaries precisely").

**Literature.** In the S = 1/2 TLAFM Ba8CoNb6O24 the ordering boundary near saturation is fitted by Tm ∝ (Hs − H)^1/2 [C-007]; locating the QPT needs TN(H) near Hs.

**Alternatives.** A smeared crossover to saturation in a powder; a transition between 18 and 22 T.

**Standard practice.** TN(H) or spectra through 16–22 T (P-12, P-15).

**Strongest reading.** The system approaches full polarization between about 18 and 22 T, with a gap that grows above 18 T; the field and character of the transition, and which ordered phase it leaves, are not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-02, E-03, D-09
- **Basis:** paper: Fig. 7(b) inset; Fig. 8 and caption; Fig. 9 caption; Sec. V B, p. 5; Sec. VI, p. 6
- **Would settle it:** Spectra and 1/T1 at 16–22 T in 1 T steps, down to the lowest temperature available.
- **Summary:** Saturation is approached between ≈ 18 and 22 T, but no TN is measured there, the phase naming disagrees, and the gap does not extrapolate to 18 T.

### E-09: HC2 ≈ 18 T from the gap

**Claim (verbatim).** "Therefore, a second transition field is suggested at HC2 ≈ 18 T." (Sec. V B, p. 5)

**Internal evidence.** The fitted gap is flat to 18 T and rises from 20 T on (Fig. 7b inset), so the change lies between 18 and 20 T. The 20–26 T gaps extrapolate to zero near 15 T, not 18 T (calculation in E-08).

**Literature.** None needed.

**Alternatives.** A powder-smeared saturation spread over 18–22 T.

**Standard practice.** P-3: a critical field with an uncertainty.

**Strongest reading.** A change in the gap's field dependence between 18 and 20 T; "suggested" is the paper's own hedge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** D-09
- **Basis:** paper: Fig. 7(b) inset; Sec. V B, p. 5
- **Would settle it:** As for E-08.
- **Summary:** The gap rises above 18 T, but its field dependence does not fix HC2 at 18 T.

## Group E summary

- Verdicts: 0 Supported, 7 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06, E-08 (F-01, F-05)
- Registry changes made in this phase: none
