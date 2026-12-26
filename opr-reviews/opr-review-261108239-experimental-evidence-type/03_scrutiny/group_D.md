# Group D: Heat capacity in field

Figure re-read at 300 dpi before writing (Fig. 2, p. 3). Readings, C in mJ/mol K:

- Xtal1 (a): H = 0: normal ≈4.7 at 2.11 K; superconducting ≈9.2 at 1.98–2.00 K, ≈8.4 at 2.05 K; transition between 2.05 and 2.11 K. 10 Oe: peak ≈10.8 at 1.96 K; 20 Oe: ≈11.0 at 1.89 K; 30 Oe: ≈10.6 at 1.82 K, normal from ≈1.91 K. Below each peak the in-field curves lie above the zero-field curve (e.g. 30 Oe ≈9.9 vs 0 Oe ≈7.6 at 1.77 K).
- Xtal2 (b): H = 0: normal ≈4.3 at 2.10 K, superconducting ≈11.2 at 2.05 K; 10 Oe: peak ≈16.6 at 1.99 K; 20 Oe: ≈16.6 at 1.93 K; 25 Oe: ≈15.9 at 1.88 K; 35 Oe: ≈15.8 at 1.82 K; 44 and 55 Oe: no anomaly above 1.77 K.
- Point spacing near the transitions ≈0.03–0.06 K; each in-field peak is defined by one to three points.

### D-01: Zero-field step at about 2.1 K

**Check.** Both panels show a step at ≈2.06–2.10 K at H = 0, consistent with C-01 and with [3, 4] (Tc = 2.1 K; ∆C/γTc 0.94 and 1.32) [C-003, C-004].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: ∆C/γTc ≈ 1.2

**Claim (verbatim).** "At H = 0, the transition is a standard second-order jump with ∆C/γTc ≈ 1.2." (Fig. 2 caption)

**Internal evidence.** The paper gives no γ, no construction and no uncertainty, and does not say which crystal the value refers to. Recomputed with γ = 1.95 mJ/mol K² from [4] and Tc ≈ 2.07–2.08 K (γTc ≈ 4.05 mJ/mol K): Xtal1 ∆C ≈ 9.2 − 4.7 = 4.5, ratio ≈ 1.1; Xtal2 ∆C ≈ 11.2 − 4.3 = 6.9, ratio ≈ 1.7. The quoted 1.2 matches Xtal1 within reading error but not Xtal2. The two crystals also differ by ≈30 % in superconducting-state C at 1.77 K (≈7.5 vs ≈9.4) while their normal-state values agree within ≈10 %, which points to a difference in mass normalization, addenda or sample quality that the paper does not discuss (P-36).

**Literature.** [3] and [4] report 0.94 and 1.32 for their samples [C-003, C-004]; 1.7 for Xtal2 would be outside that range and above the weak-coupling BCS value.

**Alternatives.** Mass error on the 4 mg Xtal2; different addenda; differences between crystals.

**Standard practice.** P-28 (anomaly with its construction and γ), P-19 (uncertainty), P-36 (agreement between crystals).

**Strongest reading.** Xtal1 shows ∆C/γTc ≈ 1.1–1.2 (with γ from [4]); Xtal2's jump is markedly larger and unexplained.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), (b); C-004
- **Would settle it:** γ and the equal-entropy construction for each crystal, with uncertainty.

### D-03: In-field peak larger than the zero-field jump

**Check.** In both crystals the in-field anomaly is a peak above the zero-field maximum: Xtal1 ≈10.8–11.0 vs ≈9.2 (≈+18 %); Xtal2 ≈15.8–16.6 vs ≈11.2 (≈+45 %). The effect is seen in two crystals from different batches and at every field shown, and it agrees with the earlier report of [4] that ∆C/γTc rises from 1.32 at zero field to ≈2.5 near 25 Oe in OsB2 crystals [C-004]. The peaks are defined by few points, so their heights are lower bounds or rough values, but the observation that the in-field anomaly exceeds the zero-field one is robust.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: The peak confirms latent heat of a first-order transition

**Claim (verbatim).** "This behaviour at the normal-superconductor transition confirms the latent heat absorption characteristic of a field-induced first-order phase transition." (Sec. III.B, p. 2)

**Internal evidence.** The basis is D-03. In favour: at the upper (superconducting-to-normal) boundary, a Type-II superconductor has a second-order transition whose jump shrinks with field, so an in-field anomaly larger than the zero-field jump is what a first-order transition with latent heat would give. The size is plausible: with Hc ≈ 10 Oe and |dHc/dT| ≈ 130 Oe/K from Fig. 1 and molar volume 16.5 cm³/mol, the Clausius–Clapeyron entropy jump is ∆S = Vm Hc |dHc/dT|/4π ≈ 0.17 mJ/mol K; released over ≈0.05 K at 2 K it would add ≈7 mJ/mol K, the same order as the excess seen (≈2–6 mJ/mol K above the zero-field curve). The broad enhancement below each peak in Fig. 2(a) is also what a plate with H ∥ c (large N) in the intermediate state would show. Against "confirms": the paper extracts no latent heat, does not describe how the relaxation curves were analysed across the transition (a standard two-time-constant fit assumes no latent heat and can distort or smear it), shows no comparison of heating and cooling, no raw relaxation curves, and no entropy balance between zero-field and in-field curves. Peak heights rest on one to three points per field.

**Literature.** [4] reported the same anomaly in OsB2 crystals, compared it with Type-I thallium and with T2Ga9 and ZrB12, and called its origin not understood because its own κ estimate put OsB2 on the Type-II side [C-004]. The paper does not mention this earlier result.

**Alternatives.** (1) An artefact of the standard relaxation fit near a sharp transition: possible but would not usually produce a peak this far above the zero-field step in two crystals; not excluded by the paper. (2) A first-order transition in a near-boundary (κ ≈ 0.7–1) superconductor, where intermediate-mixed states occur; [10] notes a transitional regime between types I and II [C-009]. Not excluded.

**Standard practice.** P-27 (how relaxation data were taken and analysed across a first-order transition; latent heat from a method able to resolve it, such as single-pulse slope analysis or a heating/cooling comparison), P-14 (raw curves), P-33 (comparison with the thermodynamic critical field). These are needed for "confirms".

**Strongest reading.** Both crystals show a field-induced heat-capacity peak larger than the zero-field jump, reproducing [4]; it is consistent in sign and rough size with latent heat at a first-order transition, but the latent heat has not been measured.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Sec. II (no analysis described); C-004
- **Would settle it:** single-pulse (slope) analysis of relaxation curves through the transition at fixed field, giving the latent heat and comparing it with Vm Hc |dHc/dT| T/4π.

### D-05: "Divergent" first-order transition in C/T (abstract)

**Claim (verbatim).** "(ii) a field-induced crossover to a divergent first-order phase transition in specific heat (C/T )" (Abstract)

**Internal evidence.** The data are C, not C/T (Fig. 2(a) axis; Fig. 2(b) axis label is inconsistent, D-06). The peaks are finite (≈11 and ≈16.6 mJ/mol K) and each is defined by one to three points; no divergence (a peak whose height grows as the temperature step shrinks) is shown. The first-order part is as in D-04.

**Literature.** [4] used "divergent nature" for the same observation [C-004]; it was not shown there either beyond the enhanced ∆C.

**Alternatives.** As in D-04.

**Standard practice.** P-11 (conclusion no stronger than the result), P-27.

**Strongest reading.** In field the anomaly becomes a peak larger than the zero-field jump, consistent with (not demonstrated to be) a first-order transition.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; abstract
- **Would settle it:** as for D-04, plus data with temperature steps smaller than the transition width.

### D-06: Axis label of Fig. 2(b)

**Claim (verbatim).** "C (mJ/mol K2)" (Fig. 2(b), y-axis)

**Internal evidence.** If Fig. 2(b) showed C/T in mJ/mol K², the normal-state value ≈4.3 at 2.1 K would mean C ≈ 9 mJ/mol K, about twice Xtal1's ≈4.7 mJ/mol K in Fig. 2(a) and about twice γT + βT³ ≈ 4.4 mJ/mol K computed from γ = 1.95 mJ/mol K² and ΘD = 539 K of [4] [C-004]. The plotted quantity is therefore C in mJ/mol K and the label is wrong. The abstract's "(C/T)" is also not what is plotted.

**Strongest reading.** Fig. 2(b) plots C in mJ/mol K.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2(a) and 2(b) normal-state values
- **Would settle it:** correct the label.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (F-01, F-02)
- Registry changes made in this phase: none
