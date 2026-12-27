# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent. The checks below were done against the paper text and page images and against the saved source texts, not from memory.
Web access: yes

Run continuity: the run was interrupted once by a usage limit. On resumption the coordinator said the run had stopped "about to write the synthesis". The saved files were checked instead: `06_synthesis.md` was already complete, and every phase file from 00 to 06 was present and complete. The run carried on from Phase 7 without redoing any phase, and no file was regenerated from scratch. The output folder did not exist at the start of the run, so this is not a resumed run in the sense of an earlier attempt.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Heigl et al. 2021 [37] | metadata | could not open (not attempted beyond record) | — | kept as unverified; no verdict rests on it |
| C-011 | Stein et al. 2013 [54] | metadata | could not open (not attempted beyond record) | — | kept as unverified; no verdict rests on it |
| C-012 | Komineas et al. 2023 [58] | metadata | could not open (not attempted beyond record) | — | kept as unverified; C-06 rests on C-004, C-005 |

Valid: C-001 to C-009 (9 sources). All were opened in full text in this run. Every record was rechecked with `verify_citations.py` on `citations.json`: 12 of 12 records match. C-009 first returned HTTP 429 and matched on retry. Each quotation in `citations.json` was compared with the saved source text.

- C-001 was read as the arXiv preprint (arXiv:2008.00725v1). The published Nanoscale text was not reachable, and this is stated wherever C-001 is used.
- C-004, C-005 and C-008 were read as arXiv versions.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | Keff ≈ 57 kJ/m³ | 57.2 kJ/m³ | 1.68e5 − 4π·1e-7·(4.2e5)²/2 = 1.68e5 − 1.108e5 | yes |
| A-04 | ℓex ≈ 7.36 nm | 7.36 nm | sqrt(2·6e-12 / (4π·1e-7·1.764e11)) = sqrt(5.41e-17) | yes |
| B-04 | type 1 excess 2.55e-19 J (2.540–2.560 with rounding) | 2.55e-19 | 2.562700e-15 − 2.562445e-15 | yes |
| B-04 | type 2 excess 3.737e-18 J | 3.737e-18 | 2.566182e-15 − 2.562445e-15 | yes |
| B-05 | gap ≈ 14 × type 1 excess | 13.7 | (3.737e-18 − 2.541e-19)/2.541e-19 | yes |
| C-01 | R span ≈ 0.8 nm, 1.2 % | 0.8 nm; 1.25 % | 64.75 − 63.95; 0.8/64 | yes |
| C-03 | w factor ≈ 1.7, ±25 % of 7.8 nm | 1.70; ±27 % | 10.2/6.0; (10.2 − 6.0)/2/7.8 | yes (±25–27 %) |
| C-05 | γ span ≈ 0.78π | 0.78π | 0.90π − 0.12π (read from Fig. 4f) | yes |
| E-07 | D grid 0.02 mJ/m² | 0.0204 | 1/49 | yes |
| D-04 | spacing 0.05 mJ/m²; about 8–9 runs not shown | 0.05 (or 0.0526); 8 or 9 | 1/20 or 1/19; points beyond ≈ 0.55–0.6 | yes |
| F-04, H-02 | Keff "more than twice" that of [26] | 2.29 | 57.2/25 | yes |
| F-04, E-08 | single-cell R about a third below ten-layer R | 0.30–0.38 | (64.5 − 45)/64.5 to (64.5 − 40)/64.5; 40–45 nm read from the Fig. 7(a) colour map | yes (read from a colour scale, so approximate) |
| ref_26 | Ku implied by Keff = 25 kJ/m³ at this Ms | 136 kJ/m³ | 25e3 + 110.8e3 (not used in a verdict) | n/a |

## 3. Quotations

All 52 claim texts in `claims.json` were compared with `paper.txt` by a script that matches six-word chunks after normalisation. Eight chunks were flagged. Each was checked by hand:

- Six were only Unicode differences (é and ä are decomposed in the extracted text: B-01, D-01, E-04, E-07, F-02).
- Two were text broken by an interleaved figure or footnote (C-02, F-01).
- All eight are verbatim in the PDF.

Mathematical expressions are written in linear form (e.g. "4.2×10^5", "sqrt(2A/(µ0Ms^2))" in A-04) where the PDF uses superscripts and a radical. The words are verbatim. Locations were checked against the page images (e.g. A-02 is on p. 2, D-03 on p. 8). Quotations from the sources in the scrutiny files and in `citations.json` were compared with the saved texts and are verbatim.

## 4. Consistency

`claims.json` was generated directly from the registry and the scrutiny blocks by a script, so verdict, severity and confidence agree there. Appendix A of the synthesis was compared with `claims.json` entry by entry, with no differences:

- 38 Supported, 12 Partially Supported, 2 Contradicted.
- Group summaries: A 3/2, B 9/1, C 5/2/1, D 5/1/1, E 6/2, F 5/1, G 4/1, H 1/2. These sum to the totals.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-03 type 2 metastability | Type 2 bubbles are experimentally known (Fe/Gd, [37], [42]); the cell size is below ℓex; the OOMMF minimiser converged. | yes, in B-03 and Topic 2: the existence of type 2 bubbles in general is not questioned; the issue is the implied surface Bloch points on a 5 nm z mesh, for which no convergence or perturbation test is given | none |
| F-04 radius comparison | Sec. II B says the single-cell model gives only "approximate" length scales, and Sec. III F says the comparison is not unique. | yes, in F-04: the review credits both and still finds that the size of the shift (about a third) and the omitted 50 nm wall width are not addressed | none |
| G-03 tilted XMCD | Sec. III G says the simulations "can act as a reference for further experiments", i.e. they are a proposal. | yes, in G-03/H-01: the body is hedged, but the abstract states "separates them clearly" without qualification | none |
| H-01 testable route | "Testable route" means a proposal, not a demonstration. | yes: the review accepts "testable" and narrows only "resolving hidden bubble topology in ferrimagnetic thin films" | none |
| H-02 DyCo3 scope | The paper says it is "motivated by" the experiment and states the single-magnetization simplification. | yes, in H-02: the hedging is credited, but the title and conclusions name DyCo3, and the parameters (Ku, D = 0) and outputs (R, w) do not match the measured film | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 said [20] shows larger radii with DMI; the text read does not state this | D-05 now rests on C-003 only; the C-006 note explains | 03_scrutiny/group_D.md, citations.json, 04_references/ref_20.md | D-05 | no |
| 2 | G-01 attributed an LTEM phrase of [43] to its X-ray module | replaced with the X-ray sentence of C-007 | 03_scrutiny/group_G.md | G-01 | no |
| 3 | D-04 said "8 of the 20 runs" although the step count is ambiguous | "about eight or nine of the runs" | 03_scrutiny/group_D.md | D-04 | no |
| 4 | F-04 gave the Fig. 7(a) reading at [26]'s parameters as 60–65 nm | 55–65 nm (colour-scale reading) | 03_scrutiny/group_F.md | F-04 | no |
| 5 | Abstract sentence count given as ten in the extraction | eleven | 00_extraction.md | none | no |
| 6 | References mentioned without citation ids ([37], [54], [58]) | added C-010 to C-012 as unverified | 03_scrutiny/group_B.md, group_C.md, group_G.md, citations.json | none | no |
| 7 | Phase 1 cited the MuMax3 benchmark as C-012 | renumbered to C-008 | 01_checklist_and_references.md | none | no |

Final sweep: after the corrections, a search of every phase file found no remaining use of a source marked as an error. No source was found to be in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-010 ([37]): the background remark that type 1/type 2 bubble behaviour is standard (B-01, B-02, B-08, H-03). Each of these verdicts rests on the paper's own figures.
- C-011 ([54]): a precedent for tilted XMCD (G-03). Not a basis for the verdict.
- C-012 ([58]): the radial Néel component (C-06). That verdict rests on C-004 and C-005.

In addition, C-001 was verified against its preprint, not the published version. A-01's Low confidence reflects this.
