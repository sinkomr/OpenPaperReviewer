# Phase 3: Group D, Vortex viscosity and core quasiparticles

### D-01: Units of Fig. 6

**Check.** Fig. 6 labels η in kN s/cm² with values 0–3. 1 kN s/cm² = 10⁷ N s/m². Fig. 7 gives η ≈ 10⁻⁷ N s/m², and η = kp/(2π fp) with kp = 10⁵ N/m² and fp = 90 GHz gives 1.8×10⁻⁷ N s/m². The plotted numbers are in units of about 10⁻⁷ N s/m². Other panels are consistent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6, Fig. 7
- **Would settle it:** Correct the axis label.
- **Summary:** The η axis reads kN s/cm², which is wrong by many orders of magnitude.

### D-02: Fit of η(T)

**Check.** With Tc = 91 K, Eq. 10 gives 2.25, 1.68, 1.07 and 0.75 ×10⁻⁷ N s/m² at 74, 78, 82.5 and 85 K; sample #2 reads 2.26, 1.47, 0.77 and 0.51. Agreement is good at 74–76 K and drifts apart toward Tc. No data below 74 K constrain η(0). Fig. 7 labels the curve "Eq. 11".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Eq. 10
- **Would settle it:** Show residuals and state Tc and the uncertainty of η(0).
- **Summary:** The curve lies 30–45 % above the data at 82.5–85 K, and η(0) is extrapolated from t > 0.8.

### D-03: Same η in all tapes

**Check.** Fig. 7: at 82.5–83 K sample #1 is ≈1.0×10⁻⁷ against ≈0.75×10⁻⁷ N s/m² for #2 and #3; elsewhere the three agree within error bars. η is also the most ill-conditioned output: in the re-inversion a 5 % change of ΔRs(26.5) moves η by about 20 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** Quote the spread of η between samples as a number.
- **Summary:** Sample #1 is up to about 30 % above the others, at the edge of the error bars.

### D-04: η matches or exceeds films and crystals

**Claim (verbatim).** "the values of η are in agreement, or even exceed, the reported values in thin ﬁlms [21],[24] and single crystals [26]" (Sec. V A, p.8; Fig. 7)

**Internal evidence.** Fig. 7: near 80–85 K the tapes lie on the 31.7 GHz crystal points (≈10⁻⁷ and 6×10⁻⁸ N s/m²) and above the [24] film and [27] tapes. The [21] films stop at 65 K, so that comparison is by trend.

**Literature.** [26] is one crystal measured at 19.1, 31.7 and 40.8 GHz, analysed without creep, and says creep is needed above 70 K [C-005].

**Alternatives.** Different frequencies, λ(T) and creep treatment shift literature η by tens of per cent.

**Standard practice.** P-10, P-11: analysis differences are not discussed.

**Strongest reading.** η of the tapes is not lower than the literature values shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The tape values are at or above the plotted literature values where they can be compared.

### D-05: APCs leave core scattering unaffected

**Claim (verbatim).** "the microscopic state of the second generation REBCO tapes is very robust against the introduction of a substantial amount of APCs" (Sec. V A, p.8)

**Internal evidence.** The inference runs η → τ (Eq. 9) → crystalline quality. η is compared across samples that differ in material, growth, frequency and analysis, and no tape without APCs is measured. Literature η values themselves spread by about a factor of four at 70 K (Fig. 7).

**Literature.** [26] reports a creep-free analysis, stated there to be imprecise above 70 K [C-005].

**Alternatives.** Differences in carrier density, or compensating differences in n and τ, or analysis choices could give similar η. The proposed strain relaxation is not measured.

**Standard practice.** P-4: no APC-free control from the same process.

**Strongest reading.** The core viscosity of these APC tapes is not lower than that of the plotted crystals and films.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-005
- **Would settle it:** η measured in the same resonator on tapes from the same line with and without APCs.
- **Summary:** η comparable to films and crystals shows the core damping is not degraded to within the large spread of that comparison; it does not isolate the effect of APCs.

### D-06: Microscopic properties as in single crystals

**Claim (verbatim).** "the REBCO microscopic properties in these tapes are almost identical to those of single crystals" (Sec. VII, p.12)

**Internal evidence.** The comparisons offered are η (Fig. 7), and τ and l derived from it (Fig. 8). τ is set against crystal values that are not shown (D-11), and l agrees with thermal Hall data only to within about a factor of two once D-10 is allowed for (D-12). λ and n are assumed, not measured.

**Literature.** The crystal η data are one sample [C-005].

**Alternatives.** Similar η can arise from compensating differences in n and τ.

**Standard practice.** P-6: the conclusion is broader than the result.

**Strongest reading.** The vortex-core viscosity of the tapes is similar to that of a YBCO crystal. The large difference in kp is a defect effect the authors intend, and is not counted against the sentence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V A, Figs. 7, 8
- **Would settle it:** Restrict the sentence to the core viscosity, or compare independently measured microscopic quantities.
- **Summary:** Only the core viscosity, and quantities derived from it with assumed inputs, are compared with crystals.

### D-07: Carrier density

**Check.** n = p per plane would give 2×0.18/1.74×10⁻²⁸ m³ = 2.1×10²⁷ m⁻³. The paper's value corresponds to 0.32 carriers per plane, which is what Fig. 5 of [62] shows near p = 0.18, inside the gradual p to 1+p crossover [C-002]. The text does not say that this step, not p itself, gives the number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The value matches the planar carrier density of about 0.32 per Cu that [62] shows at p = 0.18.

### D-08: Moderately clean cores

**Check.** ωc2τ = η/(πħn) = 2.26×10⁻⁷/(1.23×10⁻⁶) = 0.18 at 74 K, as plotted. [26] also places YBCO cores in the moderately clean regime, using the minigap frequency [C-005]. The label rests on l ≫ ξ more than on ωc2τ, which is small here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed ωc2τ ≈ 0.18 at 74 K, and [26] reaches the same classification.

### D-09: Bc2 slope from Fig. 4

**Check.** 140/(0.693×91) = 2.22 T/K is correct. For 2.3 T/K the shift of Tc at 1.3 T would be 0.57 K, but Fig. 4 gives construction lines for the 0 T curve only and the 1.3 T onset merges with it; the criterion, and how ±0.2 T/K follows, are not given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Sec. V A
- **Would settle it:** State the criterion and show Tc(H) points.
- **Summary:** No procedure or data points for the 2.3 T/K value are shown.

### D-10: Bc2(T) used for τ

**Claim (verbatim).** "By extrapolating Bc2 (T ) at high temperatures with the WHH model [64, 65] and assuming an eﬀective mass of m∗ ∼ 4me [66, 67], with me the free electron mass, the quasiparticles scattering time τ can be calculated" (Sec. V A, p.9; Fig. 8 inset)

**Internal evidence.** τ = η m*/(πħ n e Bc2). With m* = 4me and n = 3.7×10²⁷ m⁻³, the inset values for sample #2 (τ ≈ 168, 142, 115, 105 fs at t = 0.81, 0.86, 0.91, 0.935, read ±5 fs) and η from Fig. 7 require Bc2 = 25, 19, 12.4, 9.0 T. These are 140·(1 − t) T. WHH near Tc with Bc2(0) = 140 T is 140(1 − t)/0.693 = 38, 29, 19, 13 T (1 − t^1.52 gives much the same). So τ and l in the inset are about 1.5 times too large if the text is right.

**Literature.** No outside source needed.

**Alternatives.** A different m* than stated would give the same factor; the text gives 4me.

**Standard practice.** P-7.

**Strongest reading.** τ is of order 100 fs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. 8 inset, Sec. V A
- **Would settle it:** State the Bc2(T) values used and recompute the inset.
- **Summary:** The plotted τ implies Bc2(T) ≈ 140 T·(1 − t), not the WHH slope of 2.22 T/K that the text derives.

### D-11: Agreement with Meissner-state τ

**Check.** The abstracts of [68] and [69] report a rapid fall of the scattering rate below Tc but give no τ at 74–85 K [C-010, C-011].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010, C-011
- **Would settle it:** Plot the literature τ(T) next to the inset.
- **Summary:** No literature values are given, and only abstracts of the sources were opened.

### D-12: Agreement with thermal Hall mean free path

**Claim (verbatim).** "Quasiparticles mean free path values are also in excellent agreement with thermal Hall conductivity measurements" (Sec. V A, p.9)

**Check.** Fig. 4 of [71] gives a zero-field l of about 37, 23 and 14 nm at 75, 80 and 85 K [C-003]. The inset of Fig. 8 gives about 25, 21 and 16 nm (ratios 0.7, 0.9, 1.1). With the Bc2 that the text describes (D-10) the inset values fall to about 17, 14 and 11 nm (0.45–0.75). The comparison is at weak field, not at the same (T, B) as the paper says. [70] also reports ultraclean YBCO at p = 0.18 [C-004].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8 inset; C-003
- **Would settle it:** Overlay the two data sets, state the fields, and recompute the inset.
- **Summary:** Same order of magnitude, within a factor of about two, at different fields; not the excellent agreement at equal conditions that is stated.

## Group D summary

- Verdicts: 3 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
