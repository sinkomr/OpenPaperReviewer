# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent, as SKILL.md allows. The checks below were run as separate scripted passes over the written files, but the checker had seen the reasoning behind the review.
Web access: yes
Run resumed: no (fresh run; the output folder did not exist at start).
Sub-agents used: 0.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Gazibegovic et al., Nature 548, 434 (2017) | full text (arXiv) | error | other | Retracted on 2022-04-19 (Retraction Note doi:10.1038/s41586-022-04704-2, read at nature.com: "some data had been inappropriately deleted or cropped … which affect the agreement between the theoretical curves and the experimental data and the claims of ballistic transport"). Removed from E-01, 01, 02 and 06. Replaced by C-018 (Gül et al., Nano Lett. 17, 2690 (2017), full text), which supports the same point (hard gap in MOVPE InSb wires with ex situ superconductor). E-01 verdict unchanged. |
| C-016 | Anandan et al., J. Cryst. Growth 522, 30 (2019) | metadata | could not open | none | Kept as unverified; used only in E-05 (Cannot Evaluate), not as basis for a negative verdict. |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-017, C-018 (16 sources). All records were checked with `scripts/verify_citations.py` on `citations.json`: 16 match. C-013 was reported as a first-author mismatch because the record's family name is "Noor Mohammad"; the reference text in `citations.json` was changed to "S. Noor Mohammad" (a name-form correction to the review's own entry, not a source error). No correction, expression of concern or retraction is attached to any source still in use (the script reports notices and found none).

Each confirmed quotation was copied from the text read in this run (arXiv full text for C-001, C-002, C-004, C-018; Crossref/OpenAlex abstracts for the others) and checked to say what the review attributes to it. C-009 is confirmed for its abstract content; the review does not claim it supports the paper's use (ref_33.md: Could not access).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, B-02 | BEP ratios 1.58, 1.59 | 1.577, 1.588 | 1.53/0.97; 2.43/1.53 | yes |
| B-03, synthesis | flux ratio ~6.3 | 6.34 | 0.97×10⁻⁶ / 1.53×10⁻⁷ | yes |
| B-03 | 0.032 and 0.043 μm/min; slope 0.051 μm/min; intercept ≈ −0.49 μm | 0.032; 0.0433; 0.0514; −0.486 | 0.8/25; 2.6/60; 1.8/35; 0.8 − 0.0514×25 | yes (an earlier draft had a wrong "−0.68 μm"; corrected in Phase 3) |
| C-02 | mismatch ≈ 14.6% | 14.61% | (6.479 − 5.653)/5.653 | yes |
| C-02 | dislocation spacing ≈ 2.7 nm | 2.74 nm | (0.5653 nm/√2)/0.1461 | yes |
| D-02 | C/L ≈ 5.7×10⁻¹¹ F/m; ~5.7×10⁻¹⁷ F; ~2.3× stated value | 5.65×10⁻¹¹; 5.65×10⁻¹⁷; 2.32 | 2π ε₀ (2.45) / arccosh(365/65); arccosh = 2.411 | yes |
| D-06 | N ≈ 3.0×10³ per μm; n ≈ 2×10¹⁷ cm⁻³; k_F ≈ 1.8×10⁸ m⁻¹; l ≈ 0.23 μm | 3046; 2.08×10¹⁷; 1.83×10⁸; 229 nm | C·20 V/e; area (√3/2)(130 nm)² = 1.46×10⁻¹⁰ cm²; (3π²n)^(1/3); ħk_Fμ/e with μ = 1.9 m²/Vs | yes |
| D-05, Topic 6 | ±1 kΩ moves 0.5 plateau ~4%, 1.5 plateau ~12% | 3.9%, 11.6% | 1 kΩ / 25.8 kΩ; 1 kΩ / 8.60 kΩ | yes |
| Group C | InSb ~1.4 μm × ~140 nm; stem ~35-45 nm | read from Fig. 3a at 400 dpi with 200 nm bar (145 px): 1020 px, 103 px, 27 px | 1020/145×200; 103/145×200; 27/145×200 | yes (estimates) |

## 3. Quotations

All 35 claim texts in `claims.json` and every "Claim (verbatim)" quotation in `03_scrutiny/` were compared by script with the PDF text (whitespace normalised, page numbers removed, ellipses split): all found verbatim. Forms such as "zincblende", "substrateindependent", "semiconductorsuperconductor" and "highquality" are as the extracted PDF text gives them (line-break hyphens dropped). Locations were spot-checked against page numbers in the PDF.

## 4. Consistency

`claims.json` and the synthesis Appendix A were generated from one verdict table and compared with each scrutiny block by script: verdict, severity and confidence agree for all 35 claims. Group summaries agree with the counts (10 Supported, 12 Partially Supported, 6 Unsupported, 0 Contradicted, 7 Cannot Evaluate).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-01 | InSb strongly prefers zinc-blende, and Fig. 3a shows a uniform segment; Fig. 4 adds a second view. | yes, in C-01 and Topic 3: Fig. 3a is too thick to show faults, and the [111] cross-section cannot show (111) faults; plausibility is acknowledged [C-006, C-012] | none |
| C-04 | "Atomically sharp" summarises Fig. 3c, where fringes meet at a sharp boundary. | yes, in C-04: Fig. 3c shows lattice continuity, not chemistry; the body text itself says "sharp and clear contrast boundary" | none |
| B-03 | The authors meant "length scales with time", and two points suffice for a growth paper. | yes, in B-03: the non-proportional rates and "a maximum" wording show the two points do not fix the dependence; verdict already Partially Supported, not Unsupported | none |
| D-01 | The method is the standard one of [36], and the abstract says "near" 19 000. | yes, in D-01: the method is credited; the gap is one device, one sweep and no uncertainty | none |
| D-06 | The abstract says only "quasi-ballistic", which the field-induced plateau and a ~0.2 μm mean free path support. | yes, in D-06: the review accepts "quasi-ballistic" at high field; the Major severity is for the unqualified conclusion and the single device | none |
| D-08, E-07 | The evidence exists in Fig. S5. | yes: verdict is Cannot Evaluate, not Unsupported, for exactly this reason | none |
| E-08 | The InSb step depends only on the GaAs stem, so it is substrate-independent by construction. | yes, in E-08: accepted for the InSb step, but the GaAs stem growth is itself substrate-dependent and only Si(111) is shown | none |
| E-09 | "Platform" refers to the potential for in situ superconductor growth, which MBE allows. | yes, in E-09: the narrower statement credits the route as promising; "robust" is what is not shown | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 relied on a retracted source (C-003) | Replaced with C-018 (full text); C-003 marked removed | 03_scrutiny/group_E.md, 01_checklist_and_references.md, 02_claims_registry.md, 06_synthesis.md, claims.json, citations.json | E-01 | no |
| 2 | Wrong intercept (−0.68 μm) in B-03 draft | Recomputed to −0.49 μm | 03_scrutiny/group_B.md | B-03 | no |
| 3 | Mismatch first given as 14.7% from rounded lattice constants | 14.6% with 6.479/5.653 Å | 03_scrutiny/group_C.md | C-02 | no |
| 4 | Topic 8 said five claims were Cannot Evaluate for missing SI | Six, listed | 05_methods.md | none | no |
| 5 | C-013 reference author form | "S. Noor Mohammad" | citations.json | E-04 | no |

Final sweep: after corrections, a search of every phase file found C-003 / Gazibegovic only where it is reported as removed (01, 02, 06 Appendix B and §6, this log, citations.json).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (Anandan et al. 2019, record only) — part of the basis of E-05, which is Cannot Evaluate. Sources read only as abstracts (C-005 to C-015, C-017) are confirmed for the statements they are cited for, at Medium confidence; none is the basis of a Contradicted verdict or a Critical severity (there are none).
