# Verification log

Done in a fresh context: no. This run had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent, as SKILL.md allows. To make up for that in part, the checks below were mechanical where possible: scripts compared quotations with the source texts, and the synthesis table with `claims.json`.
Web access: yes

Run notes: this was not a resumed run (the output folder did not exist at the start). No sub-agents were used.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Liu et al., PRX 13, 031015 (2023) | metadata | could not open | n/a | keep as unverified; mentioned only as the paper's second support for C-03, no verdict rests on it |
| C-007 | Dong et al., CPL 43, 060716 (2026) | metadata | could not open (not attempted beyond record) | n/a | keep as unverified; mentioned in A-07 and E-06 as not opened, no verdict rests on it |
| C-008 | Tinkham, Introduction to Superconductivity (1996) | metadata | could not open | n/a | keep as unverified; P-66 marked as unverified judgement; author-name point is cosmetic |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). All records were rechecked with `scripts/verify_citations.py citations.json`: 7 match, 1 has no identifier (C-008). Each confirmed source's quotation was compared by script with the downloaded text, and all five are verbatim. C-004 was read as its arXiv preprint (the title differs from the published version; noted in citations.json). C-005 was confirmed from its abstract, for the quarter-metal definition only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, E group | λM(1.20°) = 11.75 nm; ns = 8.37 × 10¹¹ cm⁻²; ν = 4 at 3.35 × 10¹² | 11.746 nm; 8.370 × 10¹¹; 3.348 × 10¹² | λ = 0.246 nm/(2 sin 0.6°); A = (√3/2)λ²; ns = 1/A | yes |
| E-01–E-03 | Δν per T per C = 0.0289; 0.116 over 4 T; C ≈ 2.9, 1.0, −3.0 | 0.02889; 0.1156; 2.86, 0.95–1.04, −3.03 | (e/h)/ns with e/h = 2.418 × 10¹⁰ cm⁻² T⁻¹; C = Δν/0.1156 | yes |
| C-04 | g = 1 period 0.024 × 10¹² cm⁻² at 1 T; g = 4: 0.097 | 0.0242; 0.0967 | g·eB/h | yes |
| D-01 | BP ≈ 0.34 T for Tc = 0.18 K; ≈6× | 0.335 T; 5.97 | BP = 1.25 kBTc/μB = 1.861 T/K × Tc | yes |
| D-03 | B⊥c(0) ≈ 15.5 mT → ξ ≈ 146 nm | 145.7 nm | ξ = [Φ0/(2πB)]^½, Φ0 = 2.068 × 10⁻¹⁵ Wb | yes |
| D-02, D-03 | ξ = 467 nm ↔ 1.5 mT; ξ ≈ 200 nm ↔ 8 mT; B⊥c ≥ 8 mT → ξ ≲ 200 nm | 1.51 mT; 8.23 mT; 202.8 nm | as above | yes |
| F-05 | λM(1.31°) = 10.76 nm; U up ≈9% | 10.760 nm; ratio 1.092 | U ∝ 1/λM | yes |
| B-03, B-04 | residual ≈15% of RN | 14–17% | 20 Ω / 120–140 Ω | yes |
| B-06 | TBKT/Tc ≈ 0.75 | 0.75 | 135/180 | yes |

Values read from figures (RN, B⊥c intercept, Streda end points, oscillation period) carry reading uncertainties of roughly 5–10%; no conclusion depends on that level of precision.

## 3. Quotations

All 49 claim texts in `02_claims_registry.md` were compared by script with the paper's extracted text, after whitespace normalization and with "…" splitting. All matched except two whose only difference is a line-break hyphenation artifact of the PDF extraction ("Berezinskii–Kosterlitz–Thouless" across a line break in B-06; "vH -v0" across a line break in C-10). Both were checked by eye against the PDF and are verbatim. Locations were checked against the page map in `00_extraction.md`. All claim quotes are within 60 words (longest: E-01, 41 words). Quotations of figure content in the scrutiny files are descriptions, not quotations.

## 4. Consistency

A script compared every row of Appendix A of `06_synthesis.md` with `claims.json`: 49 rows, 0 mismatches in tier, verdict, severity or confidence. `claims.json` was generated from the registry and scrutiny files, so those agree by construction. Group-summary counts were checked against the blocks: A 5/1/0/0/1, B 6/2/1/0/1, C 4/4/0/0/3, D 2/3/1/0/1, E 4/1/0/0/1, F 1/3/1/0/1, G 0/2/0/0/0; total 22 Supported, 16 Partially Supported, 3 Unsupported, 0 Contradicted, 8 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-08 (Critical) | "Fraunhofer-like" refers to the spindle-shaped central lobe; side lobes may lie beyond ±8 mT or appear in Fig. S4. | yes, in B-08: a monotonic central diamond carries no phase information [C-002, C-004]; the text cites Fig. 2(e), not Fig. S4, for the pattern, and the abstract asserts a "signature of phase-sensitive interference", which needs periodic modulation | none; confidence kept at Medium because Fig. S4 could not be seen |
| B-04 (Major) | Residual resistance is common in moiré devices from twist inhomogeneity; all standard signatures are present. | yes, in B-04: the verdict is Partially Supported, not Unsupported, and states the narrower result that holds | none |
| B-06 (Major) | The V ∝ I³ criterion is standard [41]. | yes: the criterion is accepted; the problem is that the figure does not let a reader identify the 135 mK curve or an uncertainty | none |
| C-11 (Major) | Hysteretic boundaries and B//-dependent Hall filling show the region near ν = −2 is symmetry-broken. | yes, in C-11: the adjacency is credited; the pocket's own normal state is not shown to be polarized | none |
| D-02, D-03 (Major) | Fig. 2(e) may be at another (ν, D) or B//; Fig. S6 shows the zero-field fit. | yes: this is why the verdict is Partially Supported and not Contradicted | none |
| D-05 (Major) | GL ξ is the pair size, so a smaller ξ literally means smaller (more tightly bound) pairs. | yes, in D-04/D-05: in the dirty limit ξGL also shrinks with mean free path; B// changes the normal state (C-08); Tc is unchanged; "conclusively" excludes untested alternatives | none |
| F-02 (Major) | The data are in Fig. S12. | yes: Cannot Evaluate, not a negative verdict | none |
| F-03 (Major) | [47] is a concurrent study, acknowledged in the Note added; "previous studies" means earlier RMG work. | yes, in F-03: the strongest reading credits novelty against non-twisted RMG and states the concurrency | none |
| G-01 (Major) | "Coexistence in the same device" is literally shown. | yes: the device-level coexistence is credited; the verdict is partial only through B-04 (blocked by B-04) | none |
| G-02 (Major) | The sentence is forward-looking: it establishes a system in which to investigate the interplay, not that the interplay was investigated. | partly: the first draft faulted the absence of an interplay measurement | reasoning revised: the forward-looking reading is accepted; the verdict stays Partially Supported on the remaining grounds (generalization from one 2+3 configuration to "multilayers", and SC qualified by B-04). Verdict, severity and confidence unchanged |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-02 reasoning treated a forward-looking significance statement as if it claimed an interplay measurement | Internal evidence, strongest reading and "would settle it" rewritten; synthesis sentence and claims.json summary updated | 03_scrutiny/group_G.md, 06_synthesis.md, claims.json | G-02 | no |
| 2 | D-03 and D-05 listed blocked-by claims although each fails partly on its own evidence | Blocked-by lines removed (rubric: blocked-by is for claims that fail only because another fails) | 03_scrutiny/group_D.md, claims.json | D-03, D-05 | no |

Final sweep: no source was marked as an error. A search of every phase file for C-006, C-007 and C-008 found them used only as described in Section 1, each marked as not opened or unverified where it appears.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 (ref. [42]): named in C-03 as the paper's second support for "hysteresis suggests a first-order transition"; C-03's verdict rests on Fig. 3(b),(c).
- C-007 (ref. [39]): named in A-07 and E-06 as not opened; neither verdict rests on it.
- C-008 (ref. [40], Tinkham): benchmark for ad hoc item P-66 (unverified judgement), used in D-04's reasoning, which is stated as the review's own reasoning; and the cosmetic author-name point. No Contradicted verdict or Critical severity rests on any unverified source.
