# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so, as SKILL.md allows and the orchestrator's brief directs, the whole method (phases 0–7) ran in one agent, and this phase was done by the same agent that wrote the review. To reduce that risk, every source was re-opened from the downloaded copies or the record APIs, every claim quotation was compared mechanically with the PDF text, and every number was recomputed by script. Not a resumed run (the output folder did not exist at start).
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Datta et al., JPCM 32, 315701 (2020) [7] | metadata | could not open (record only) | none | background only; kept as unverified; no claim rests on it |
| C-007 | Mehta et al., PRB 113, 134529 (2026) [8], as cited | none | could not open (no record) | none | B-08 judged on [9] for RuB2; OsB2 part reported as unlocatable; kept unverified |
| C-010 | Bekaert et al., Univ. Antwerp report (2015) [11] | none | could not open (no identifier) | none | B-06 end-points marked as resting only on [11]; kept unverified |
| C-012 | Gao et al., PRB 113, 075115 (2026) [13], as cited | none | could not open (no record) | none | B-11 and F-03 judged on Zhao et al. (C-014); kept unverified |
| C-015 | Suh et al., PRB 76, 144511 (2007) [5] | metadata | could not open (record only) | none | B-03/B-04 judged on [3], [4]; kept unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-009, C-011, C-013, C-014 (10 sources). Each was re-checked: record matches (verify_citations.py for C-001 to C-005, C-008, C-009, C-011, C-013; Crossref for C-014), and the quotation in citations.json was found in the opened text. Arxiv versions were read for C-003, C-004, C-005, C-009, C-011, C-014; each carries the journal reference of the cited article (or the same title and authors). C-013 and C-001 were read as abstracts via OpenAlex; C-002 as the abstract on nature.com.

No source was found to be misattributed or not to say what the review attributes to it, so no source has status corrected or removed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, C-01, Topic 1 | density 12.8 g/cm³; full shielding −6.2 × 10⁻³ cm³/g | 12.82 g/cm³; −6.21 × 10⁻³ cm³/g | V = 4.6851 × 2.8734 × 4.0771 = 54.89 Å³, Z = 2, M = 211.85 g/mol; ρ = 2M/(NA V); χ = −1/(4πρ) | yes |
| B-06, Q-10 | Eq. (1) gives 244–599 nm | 244.1 and 598.6 nm | ∆(0) = 1.76 kB × 2.1 K = 5.10 × 10⁻¹⁶ erg; ξ0 = ħvF/(π∆) for vF = 3.71 and 9.1 × 10⁷ cm/s | yes |
| B-06, F-01 | κ = 1.3–2.3 with λ = 0.3 μm | 1.31–2.26 | 300/229, 300/133 | yes |
| B-06 | 133 nm is the GL ξ from Hc2 = 186 Oe | 133.0 nm | ξ = (Φ0/2πHc2)^½, Φ0 = 2.068 × 10⁻⁷ G cm² | yes |
| C-04 | peak 11–21 % of diamagnetic magnitude | 11.3–21.0 % | 0.7/6.2, 1.3/6.2 | yes |
| D-02 | ∆C/γTc ≈ 1.1 (Xtal1), ≈1.7 (Xtal2) | 1.11, 1.71 | ∆C = 4.5, 6.9 mJ/mol K; γ = 1.95 mJ/mol K², Tc = 2.075 K | yes |
| D-06 | γT + βT³ ≈ 4.4 mJ/mol K at 2.1 K | 4.44 | β = 12π⁴R·3/(5ΘD³) = 0.0372 mJ/mol K⁴ with ΘD = 539 K | yes (first draft said 4.1, corrected) |
| D-04 | ∆S ≈ 0.17 mJ/mol K; ≈7 mJ/mol K over 0.05 K | 0.171; 6.8 | ∆S = Vm Hc |dHc/dT|/4π, Vm = 16.53 cm³/mol, Hc = 10 Oe, slope 130 Oe/K; C ≈ T∆S/0.05 K at 2.0 K | yes |
| D-04 | excess over zero-field curve ≈2–6 mJ/mol K | 1.8 (Xtal1: 10.8 − 9.0), 5.7 (Xtal2: 16.6 − 10.9) | read from Fig. 2 | yes (first draft said 2–5, corrected) |
| F-01, Topic 6 | Rutgers ∆C ≈ 4.3 vs measured ≈5.4 mJ/mol K | 4.32; 5.41 | ∆C = Tc Vm (dHc/dT)²/4π with 125 Oe/K, Tc = 2.1 K; 1.32 × 1.95 × 2.1 | yes |
| B-06, F-01 | κ = 0.86 in [4] | 0.860 | 186/(√2 × 153) | yes |
| E-02 | branch centres and widths | as tabulated | half-height crossings read at 300 dpi; centre = mean of edges; width = difference | yes, to ±1 Oe |
| D-04 | |dHc/dT| ≈ 130 Oe/K from Fig. 1 | 133 Oe/K | (44 − 14) Oe / (2.045 − 1.82) K | yes |
| Synthesis header | 10 confirmed (7 full text, 3 abstract), 5 unverified | same | count of citations.json | yes |

## 3. Quotations

All 31 claim texts were compared with the PDF text layer (pdftotext, whitespace and hyphenation normalized): 29 match exactly. B-07 differs only in the rendering of "1/√2", which is set as mathematics; D-06 is an axis label inside the figure image, checked visually on the 300 dpi rendering. All locations were checked against the PDF pages. Quotations from sources in citations.json were checked against the opened texts.

## 4. Consistency

Verdict, severity and confidence of every claim were compared between the scrutiny files, the Appendix A table of 06_synthesis.md and claims.json; no differences. Verdict counts (16 Supported / 11 Partially Supported / 3 Unsupported / 1 Contradicted / 0 Cannot Evaluate) agree in all three, after correction 8 below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-04 | The peak is narrow and sits only at the upper edge of the transition, as the intermediate state does; a type-II mixed state would give a broad positive region. | yes, in C-04: for κ near 0.7–1 (κ = 0.86 in [4]) the mixed-state window between Hc1 and Hc2 is also narrow, so narrowness does not discriminate; the Zhao bound itself only holds for κ ≳ 1, which was added to C-04 | answered with evidence; qualification added |
| D-04 | A peak above the zero-field jump cannot come from a second-order Hc2 transition, so the transition must be first order; a latent-heat value is not needed to identify it. | yes, in D-04: the review credits this argument and the Clausius–Clapeyron size; "confirms latent heat" still requires a method able to resolve latent heat in relaxation calorimetry (T-SPECIFIC-HEAT item 4), and the analysis is not described | none (verdict kept Partially Supported, not lowered further) |
| D-05 | "Divergent" follows the usage of [4] for a sharp field-induced peak. | yes, in D-05 | none |
| E-02 | Once the remanent offset is subtracted, both branches show the normal-to-superconducting edge at smaller |H| than the superconducting-to-normal edge, i.e. ≈4 Oe of supercooling. | yes, in E-02 (added in this phase): the offset must be measured, not assumed, and a sweep-direction-dependent magnet error gives the same rigid shift; in nominal field the up branch has the opposite asymmetry | answered with evidence |
| E-03 | As E-02. | yes | none |
| F-01, F-02 | Three different bulk probes and first-principles theory all point the same way; Type-I is the most economical reading. | yes, in F-01: this is why the verdict is Partially Supported (evidence consistent with Type-I) and not Unsupported; "establishing" needs a measurement that separates Type-I from near-boundary Type-II | none |

The Critical findings (E-02, E-03) rest on a location in the paper (Fig. 3, branch centres; Sec. II, no field calibration) and on a confirmed full-text source (C-004). The Major findings rest on Figs. 1–3, Sec. II and on confirmed full-text sources (C-004, C-009, C-014); none rests on an unverified source.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Normal-state estimate γT + βT³ given as 4.1 mJ/mol K (phonon term omitted) | 4.4 mJ/mol K | 03_scrutiny/group_D.md | D-06 | no |
| 2 | Excess heat capacity given as ≈2–5 mJ/mol K | ≈2–6 mJ/mol K above the zero-field curve | 03_scrutiny/group_D.md | D-04 | no |
| 3 | Instrument in ref_4 given as "PPMS relaxation, with He-3" (He-3 not stated in [4]) | "PPMS, Quantum Design" | 04_references/ref_4.md | none | no |
| 4 | C-04 cited the Zhao bound without its range of validity | added that it holds for κ ≳ 1 | 03_scrutiny/group_C.md | C-04 | no |
| 5 | E-02 did not note that, in nominal field, the up branch has the asymmetry opposite to supercooling | added, also to the synthesis | 03_scrutiny/group_E.md, 06_synthesis.md | E-02 | no |
| 6 | B-06 and F-01 blocks over the rubric word limits (386/350, 662/600) | trimmed without changing content | 03_scrutiny/group_B.md, group_F.md | B-06, F-01 | no |
| 8 | First validation run: C-04, E-02, E-03 are headline claims (abstract hallmarks) judged Unsupported but given Major. On review of the merits: (a) C-04's own strongest reading already stated a weaker form that the evidence does support (the peak is consistent with an intermediate state but not specific to it); by the rubric that is Partially Supported, and it is the same standard applied to F-01 and D-04, so the Unsupported verdict was inconsistent with the block's own reasoning; (b) for E-02 and E-03 no weaker form of the supercooling claim stands (in nominal field the up branch has the opposite asymmetry), so Unsupported is kept, and the rubric rule that a headline claim that does not stand is Critical applies; the basis (Fig. 3, C-004) is checkable. | C-04 verdict Unsupported → Partially Supported (severity Major unchanged); E-02, E-03 severity Major → Critical | 03_scrutiny/group_C.md, group_E.md, claims.json, 06_synthesis.md | C-04, E-02, E-03 | yes (C-04 verdict; E-02, E-03 severity) |
| 7 | Extraction Q-9 raised a possible anisotropy of the critical field; the 300 dpi reading shows agreement on Xtal1 | answered in Topic 4 and F-01 (in the paper's favour); Q-9 left as asked | 05_methods.md, group_F.md | F-01 | no |

Final sweep: no source has status error, corrected or removed, so there is nothing to purge; a search of all phase files for C-006, C-007, C-010, C-012, C-015 found them used only where they are explicitly marked unverified or not found.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-007 ([8]): the OsB2 half of B-08 (reported as unlocatable; B-08 Partially Supported).
- C-010 ([11]): the end-points ξ0 = 315 nm and κ = 0.10, 0.24 in B-06 (reported as resting only on [11]).
- C-012 ([13]): the YbSb2 citation in B-11 and F-03 (judged on C-014 instead).
- C-006 ([7]), C-015 ([5]): background; no verdict rests on them.

Correction 8 followed a validator message, but each change was made on the merits as stated there: C-04 to match its own strongest reading and the standard used for F-01 and D-04; E-02 and E-03 because the rubric rule for headline claims that do not stand applies and the verdict itself was re-examined and kept. No tier was changed.
