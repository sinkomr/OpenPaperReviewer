# Verification log

Done in a fresh context: no. No tool for spawning sub-agents was available in this run, so the whole method, Phase 7 included, ran in a single agent (as SKILL.md allows). The checks below were made against the phase files, the paper text and page images, and the opened sources, but by the same agent that wrote them.
Web access: yes

Run history: the run was interrupted once by a usage limit during Phase 1, after the reference records had been looked up and checked with `verify_citations.py`. On resumption, a message from the orchestrating session asked to continue from saved files without starting over. The saved work files (reference lists, lookup and verification results, rendered pages) were reused, and no phase was redone. This is also recorded in `prompt.md` under Later instructions.

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources). Each was opened in this run. C-001 was read as publisher full text. C-005, C-007 and C-008 were read as arXiv full text. C-002, C-003, C-004, C-006, C-009, C-010 and C-011 were read at abstract level, through OpenAlex, because the APS pages returned a browser check and the other full texts were not reached. Each record was re-checked with `scripts/verify_citations.py citations.json` (11 matches, no notices), and each quotation in `citations.json` was taken from the opened text. For each source, the statement attached to it in the review was re-read against the opened text:
- C-002 is cited only for the system it studies (twisted bilayer graphene) and for angle-dependent resonance. The abstract settles both points.
- C-003 is cited for being the tabulation of Raman tensors. The individual entries of Eq. 2 were not compared with its table, and the review says so.
- C-004 is cited for the PAM conservation law and as the selection-rule benchmark for P-36 to P-38. The calibration-practice part of those items is marked as reviewer judgement.
- C-007 is used in D-07 for "a smaller rotation angle gives a reduced saddle-point energy". This is from its introduction (arXiv p. 1), which was read.

Paper references checked at record level only (Phase 1 triage, 49 of 50 through `verify_citations.py`, all matching) are not sources the review relies on for content. They are not listed in `citations.json`.

One recalled identifier was caught before use. In Phase 1, a DOI recalled for a candidate helicity-resolved Raman benchmark resolved to an unrelated paper. That source was not cited anywhere, and the note in `01_checklist_and_references.md` records this.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | DoCP = 2Im(ce*)/(|c|²+|e|²); Iσ+σ− = 2|c+ie|², Iσ−σ+ = 2|c−ie|² | same | es†·R±·ei with R1 = [[c,e,f],[e,−c,d],[f,d,0]], R2 = [[e,−c,−d],[−c,−e,f],[−d,f,0]], ei = (1, ±i, 0)/√2; numerical check with random complex c,d,e,f: 0.65027 from intensities, 0.65027 from formula; co-circular intensities 0 | yes |
| B-03 | Iσ+σ−/Iσ−σ+ ≈ 5.7 gives DoCP ≈ 0.70 | 0.702 | (5.7 − 1)/(5.7 + 1) | yes |
| C-06 | C phonon ≈ 4 meV; G phonon ≈ 0.2 eV | 3.84 meV; 0.196 eV | 31 cm⁻¹ × 0.12398 meV/cm⁻¹; 1580 × 0.12398 meV | yes |
| D-07 | maxima shift 2.18→2.28→2.41 eV, minima 2.47→2.60→2.71 eV; ≈0.10–0.13 eV per step | 0.10, 0.13; 0.13, 0.11 | differences of the read positions | yes |
| D-07, A-06, D-04 | "≈0.1 eV per degree" | 0.10 eV/1.0°; 0.12 eV/1.2° (max); 0.13/1.0, 0.11/1.2 (min) | shifts divided by angle steps 11.0→12.0→13.2° | yes (0.09–0.13 eV/°) |
| D-09 | one sample spans −0.90 to +0.88 | span 1.78 | read from Fig. 5b1 (11.0°) | yes |
| E-06 | DoCP change ≈1.4 | 1.4 | 0.5 − (−0.9) | yes |
| D-04 | CW + CCW sums of 0.3–0.4 for several points | 0.35 (C4,1, 2.33 eV), 0.30 (C3,2, 2.28 eV), 0.25 (C4,2, 2.41 eV) | 0.0 + (−0.35); −0.35 + 0.05; −0.35 + 0.1 | partly: the third is 0.25. Text changed to "0.25–0.4" (see §6) |
| Synthesis Appendix A | 18 Supported, 14 Partially Supported, 1 Unsupported, 0 Contradicted, 4 Cannot Evaluate, 37 claims | same | count over `claims.json` | yes |

Values described as read from figures were taken from pages rendered at 100 and 220 dpi and are approximate (a few hundredths in DoCP, about 0.01–0.02 eV in energy).

## 3. Quotations

All 37 claim texts in `claims.json` were compared programmatically with the PDF text (whitespace and symbol variants normalized; each segment between ellipses checked). 34 matched directly. The other three were checked by hand:
- B-06: the equation is garbled in the extracted text; checked against the rendered page 6.
- D-08: a page number is interleaved in the extracted text.
- F-01: "moiré" is written with a combining accent in the extracted text.
All three are verbatim. Locations were spot-checked against the rendered pages for all headline claims. The quotations from sources in `citations.json` and in the `04_references` files were compared with the opened texts.

## 4. Consistency

Verdict, severity and confidence were compared for every claim across the scrutiny blocks, the synthesis Appendix A and `claims.json`. `claims.json` was generated from the scrutiny files, and Appendix A was checked against it line by line. No differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-06 (twist angles and senses) | The Supplementary Materials describe fabrication and characterization; the labels are internally consistent (±0.70 with predicted signs; 12.5° profile between 12.0° and 13.2°). | yes, A-06 and Topic 2 credit the consistency; the verdict is Cannot Evaluate, not a negative finding | none |
| E-05 (gate calculation at a different θ and Eex) | Fig. S9 shows the two cases sit in analogous positions in the resonance, not just at equal DoCP; a commensurate 8.0° cell is too large to compute. | partly: the size argument is not in the paper; the review cannot see Fig. S9 | none; the verdict stays Partially Supported, because equal zero-field DoCP alone does not show equivalence (Fig. 5b1). A computational-cost reason for not modelling 8.0° would be a fair reply, but the paper does not give one |
| E-06 ("reversible", mechanism) | Electrostatic SiO2 back-gating is routinely reversible; the calculation with only a Stark term reproduces the trend, so doping need not be invoked. | yes: E-06 says reversibility is plausible but not shown; the mechanism point stands because the paper itself invokes doping for the frequency shift (E-04) and [49] says the gate does both | none |
| F-01 ("generating and controlling") | Each Stokes event in HRRS creates a phonon of definite PAM, so the stacks do generate chiral phonons, and the DoCP controls which chirality dominates; the title says "Selection". | yes: F-01 grants that generation per scattering event is real and that selection is shown, and narrows only "controlling chiral phonons" to controlling the selectivity | none |
| D-04 (CW/CCW deviations, Minor) | The deviations reflect a small twist-angle difference between samples, which does not affect the symmetry relation. | yes: D-04 offers this as the likely cause and keeps the symmetry claim (B-08) Supported | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 and D-04 summary said several CW+CCW sums were "0.3–0.4 from zero"; one of the listed points sums to 0.25 | changed to "0.25–0.4" | 03_scrutiny/group_D.md, claims.json | D-04 | no |
| 2 | Group B summary initially counted 4 Supported instead of 5 | corrected during Phase 3 | 03_scrutiny/group_B.md | none | no |
| 3 | F-01 bundled the "implications" clause, which needs a different verdict | split into F-01 and F-02 during Phase 3 | 02_claims_registry.md, group_F.md | F-01, F-02 | F-02 new (Unsupported, Minor) |
| 4 | D-07 first cited C-002 (abstract) for "vHS energy increases with twist angle", which that abstract does not state | replaced by C-007 (full text states the reduced saddle-point energy at smaller angle) | 03_scrutiny/group_D.md | D-07 | no |
| 5 | C-06 first invoked refs. [44, 45] of the paper without opening them | removed; the point now rests on C-001 (opened) and on the reasoning | 03_scrutiny/group_C.md | C-06 | no |
| 6 | Citation verification first set to "partial", but every source relied on is confirmed | set to "all" | run.json, 06_synthesis.md | none | no |

Final sweep: after the corrections, a search of all phase files found no remaining use of C-002 for the angle dependence of the vHS energy, and no citation of refs. [44]–[46] as review sources. No source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Seven sources (C-002, C-003, C-004, C-006, C-009, C-010, C-011) are confirmed at abstract level only. The verdicts that lean on them (A-02, C-03, E-04) carry Medium confidence. No Contradicted verdict and no Critical severity occurs in the review.
