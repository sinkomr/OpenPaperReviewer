# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has an error result and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-009 (9 sources).

- Record lookup (`verify_citations.py`): eight match. C-008 is flagged on first author only, because the Crossref record stores the family name with initials ("J.-B. Fournier"); title, year and venue agree, so the record is taken as matching.
- Read again in this phase: C-001 (PubMed Central author manuscript, saved copy; DMOAP sentence, hybrid and grid-supported films, retardance and thickness, dark homeotropic film), C-009 (quotation), C-002 and C-006 (abstract records fetched).
- Quotations matched in the saved preprints: C-003, C-004, C-005, C-007, C-008. C-005 preprint: a search for "faster", "velocit" and "mobil" finds nothing, as Phase 4 reported.
- Paper references that appear only in the Phase 1 record check (for example [8], [38], [62]) carry no statement of the review and have no citations-table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, I-4 depth/width | 0.52 and 0.26; box 1:2:1 | same | 13/25 = 0.52; 13/50 = 0.26; Table I 64:128:64 | yes |
| A-04 "about twice or more" | 1.9 to 3.8 | same | 1/0.52; 1/0.26 | yes |
| A-01 well sizes from scale bars | about 102 × 62 µm (Fig. 2b), 54 × 35 µm (Fig. 1e) | 103 × 62; 55 × 34 | pixel widths over bar length at 300 to 600 dpi | yes |
| A-01 imaged aspect ratio | 1.5–1.65 | about 1.4–1.7 | Figs. 1e, 2b, 2f, 2i, 3a frames | no, corrected |
| A-01, D-04 Fig. 3d | 61 µm; ratios 2.1, 1.4, 1.4 | 61; 2.1, 1.43, 1.46 | 41+20; 41/20, 8.3/5.8, 7.3/5.0 | yes |
| B-02, B-03 pixel means | g45 70,20,77; g0 0,0,0; e0 20,12,18; e45 58,73,75 | 71,20,77; 0,0,0; 19,12,22; 58,72,75 | mean of a central patch, 600 dpi | yes |
| D-11 Fig. 3c end positions | lower 0.26 to 0.51; upper near 0.55 | 0.27, 0.31, 0.36, 0.50; upper 0.53–0.57 | end x minus well left edge, over well length | yes, within ±0.03 |
| B-05, C-07, I-5 mismatch | 66° and 90° | same | 90 − 23.6 = 66.4 | yes |

Image-based findings checked against renders made in this phase: Fig. 1g centre colour (holds), Fig. 2k,l isosurfaces run through z at mid-length of the long walls (holds, for the simulation), Fig. 3c end-point motion (holds), 3D box and y–z slices against Table I (holds).

## 3. Quotations

All 31 claim texts were matched by `build_claims.py`: 30 exact. C-07 is not matched because a page break and the Fig. 3 caption split the sentence; read by hand (pp. 5 and 6), it is verbatim.

## 4. Consistency

Before corrections the blocks, the synthesis table and `claims.json` showed no difference that the script reports. After corrections `claims.json` was rebuilt from the registry and blocks, and the changed rows of Appendix A were edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 (Critical) | p. 5 gives the mechanism and Fig. 3e,f the simulated cases; the escaping spanning line of 3f is beyond line tension | partly | answered with evidence: no time series is shown; the 3f point is now stated in I-1 | — |
| D-08 (Critical) | Stable and transient lines were both seen (Fig. 3a–c) | yes | none: no experimental edge arrangement is identified | — |
| A-03 | Methods C heading says the epoxy was DMOAP functionalized | no; the review said the opposite | objection removed; verdict and severity kept for missing data and model | p. 7, Methods C heading (answers only the treatment point) |
| A-04 | "Geometry" means anchoring directions | no | answered with evidence in the block | — |
| B-01 | Brush patterns match; colour depends on optics | partly: evidence cited the air pair, not the cited e/f pair | evidence corrected; kept | — |
| B-03 | Paper notes residual in-plane director near walls (p. 3) | no | answered: the centre itself is lit at 45° | — |
| C-02 | Single examples are representative | yes | kept; block now notes "dominant" (p. 3) and the off-centre object | — |
| C-04 | Lines are shown under air; no point is shown | yes | none: "never" has no count | — |
| C-06 | Fig. 2i shows features along both long edges | partly | confidence High to Medium; reply stated; kept Contradicted for the simulated state | — |
| C-07 | Lines do form with tilted walls | yes | strengthened with the defect-free air baseline; verdict kept | — |
| C-01 | It is an introductory statement of prevalence | no | severity lowered, Major to Minor | Sec. III, pp. 5–6: no conclusion uses a fraction; Figs. 2 and 3 show the states exist |
| D-03, D-11 | Early frames are relaxation after the quench; ends fixed later | partly | reply stated in D-11; kept, since no frame after 2.90 s is shown | — |
| D-09 | Text and caption report the simulation outcome | yes | kept; claim that the two passages differ softened | — |
| E-01 | Sec. III says both controls are tunable | yes | none: tunability is proposed, not shown | — |
| E-02 | A forward-looking sentence with citations [3, 35, 43, 55] | yes | none: it is written as present fact, and rewording changes the conclusion | — |

B-05 was Minor, but its verdict was re-judged (see below).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said the Methods do not say the tested epoxy was DMOAP-treated; the Methods C heading says it was | Objection removed or reworded | 00_extraction, group_A, 05_methods, 06_synthesis | A-03 | no |
| 2 | B-05 read the paper as calling the mismatch weak; the sentence (p. 3) implies a large one | Block rewritten; Unsupported to Partially Supported, confidence High to Medium. Passage: p. 3, the claim sentence with Fig. 1d | group_B, 06_synthesis | B-05 | yes |
| 3 | C-01 severity above what the rubric's test gives | Major to Minor; removed from I-7, added to section 4 | group_C, 06_synthesis | C-01 | no |
| 4 | B-01 evidence described the air images, not the cited e/f pair | Both described | group_B | B-01 | no |
| 5 | C-06 did not weigh the experimental rims of Fig. 2i | Reply added, confidence Medium; unequal isosurface thresholds noted; "simulated" added | group_C, 06_synthesis | C-06 | no |
| 6 | "Round object at the centre" is slightly off centre | Reworded; "dominant" wording noted | group_C, 06_synthesis | C-02 | no |
| 7 | Imaged aspect range too narrow | About 1.4–1.7 | group_A | A-01 | no |
| 8 | Two descriptions of the matching-edge end state called different | Softened | group_D, 06_synthesis | D-09 | no |
| 9 | Replies not stated: defect-free air baseline (C-07), relaxation after quench (D-11), escape in Fig. 3f (D-07), anchoring reading of "geometry" (A-04), residual component (B-03) | Added | group_A, B, C, D, 06_synthesis | A-04, B-03, C-07, D-07, D-11 | no |
| 10 | Fig. 3c crop cut off the time labels of the first two frames | Image remade from a 600 dpi render | figures/fig3c.png | D-11 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002 and C-006 were read as abstracts only, and the other preprint-read sources are noted in `citations.json`.
