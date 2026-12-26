# Verification log

Done in a fresh context: yes
Web access: yes

Source checks used the arXiv copies downloaded for this run and record lookups (`verify_citations.py`).

## 1. Sources

No source has result error or could not open. All 9 records match, and each recorded quotation was found in the arXiv copy named in `citations.json`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

## 2. Numbers

Site values were re-read independently from the vector graphics of the PDF (PyMuPDF), inverting the fill colour on the colour bar, with marker size as a second encoding. Mirror axis: vertical, through the lattice centre (all simulated symmetric panels give A = 0; 14 sites on each side, 5 on the axis). Sublattices: two-colouring of the nearest-neighbour graph (15 and 18 sites).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 A, Figs. 2c,d,e | .0096, .021, .017 | .0113, .0222, .0176 | Eq. 8; marker size gives .0111, .0217, .0174 | roughly; replaced |
| C-01 A, Figs. 6b,c,d | .0125, .014, .0043 | .0106, .0123, .0055 | Eq. 8; marker size .0103, .0126, .0056 | roughly; replaced |
| C-01 mean of six; ratio | 0.013; 2.4 | 0.0132; 2.45 | sum 0.079 / 6; / 0.0054 | yes |
| C-01 six against 14-mode total | 0.078, ≥0.0056 | 0.079, ≥0.0057 | 14 × 0.0054 = 0.0756 | yes |
| C-01 other 11, from Fig. 2 only | 0.0025 | 0.0022 | (0.0756 − 0.0511)/11 | yes; replaced |
| C-01 signed average | 0.0060 | 0.0059 | signed (L − R)/total, six maps | yes |
| Fig. 3 measurement line | 0.0054 | 0.00540 | dashed line against axis ticks | yes |
| C-01 σ for A ≈ 0.013 | 25–35 MHz | ≈34 MHz or more at η = 0.25; 22 MHz at η = 0; 26 MHz for A = 0.0113 at η = 0.25 | interpolation of Fig. 3 vector points (η = 0.25 curve ends at 0.0129, 34 MHz) | partly; reworded |
| Fig. 3 crossing of 0.0054 | σ 7–12 MHz | 7.0–11.5 MHz | same | yes |
| B: mean PR of six maps | 26.8 | 26.96 | Eq. 9 | close; replaced |
| B-03 PR, edge map and 2c/f | 26.6/14.2; 26.8/20.8 | 26.7/14.4; 26.9/21.1 | Eq. 9 (dark simulated sites saturate) | close; replaced |
| B-05 polarization | 0.286 | 0.283 | Eq. 7, Fig. 2d | yes |
| B-01 correlations | 0.78–0.94, 0.53–0.73 | same | site-by-site | yes |
| B-06 background 50–70% | P 0.47–0.28, PR 25–30 | 0.46–0.27, 25–30 | uniform floor added to Fig. 2g | arithmetic yes; the premise fails (below) |
| B-06 flat-floor limit | 20–30% | 18% for Fig. 2d (25–33% for 2c, 2e) | 33 × lowest site | no for the edge map; replaced |
| D-05 NV polarization | 0.73, 0.73 | 0.71, 0.72 (colour); 0.73, 0.75 (marker size) | Eq. 7 on squared values, Fig. 4f, i | yes |
| D-03 correlations | 0.85, 0.66 | same | Fig. 4d/g, e/h | yes |
| A-03 loaded Q | 746.9 | 746.9 | 1/(1/756.5 + 1/59000) | yes |
| A-06 reflection | S11 up to 3 | 1 + 2κe/κ: up to 2 with equal ports, 3 with one dominant | G = 2i/κ at resonance, so iKGKᵀ = −2κe/κ | sign point confirmed; wording narrowed |

## 3. Quotations

`build_claims.py --paper` matched 35 of 37 claim texts exactly. A-07 and D-07 were not matched; both were checked by hand against the layout text (the sentences are split across columns and symbols) and are verbatim. The nine source quotations were matched mechanically against the arXiv copies.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. B-06 and E-04 changed severity in the blocks, the synthesis table and `claims.json` together. Counts: 19 Supported, 11 Partially Supported, 4 Cannot Evaluate, 3 Unsupported; 2 Major, 16 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01, Major | The six shown maps are not typical; 0.0054 is the average of all 14 | partly | answered with evidence: the six alone exceed the 14-mode total if Fig. 6 is included; alternative readings listed; extrapolation marked as resting on six modes | — |
| C-03, Major | The text says "≈", and Sec. III calls it an estimate | yes | none; the abstract and Sec. V call it an upper bound with no procedure, and its input is in question. A narrower statement (disorder weak against J) survives, so not Critical | — |
| B-06, was Major | There is no large pedestal: the lowest sites of Fig. 2d and the off-band level of Fig. 2b are small; the one-parameter fit to PR predicts P = 0.26 | no | severity lowered to Minor; verdict stays Partially Supported | Fig. 2b (lower trace off band ≈0.02×10⁻⁴, under 10% of the weight); Fig. 2d lowest site (≤18%); Fig. 3 (η = 0 cannot reach the measured PR) and Sec. III (0.26). The attribution survives, as modelled rather than measured |
| E-04, was Major | The sentence combines NV (lattice is polarized) with the Fig. 3 analysis (non-locality) | no | severity lowered to Minor | Sec. III and Fig. 3 carry the non-locality argument; the conclusion that the reduction is mainly the probe stands, and only "confirms" needs softening |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A background pedestal was offered as a competing explanation of the low LSM polarization; the paper's own data bound it far below the 50–70% needed | Main problem I-2 removed and replaced by a minor point; Summary sentence rewritten; Topic 1 and Sec. 8 adjusted | 06, group_B, group_C, group_E, 05 | B-06, E-04, C-03 | No; severity Major → Minor for B-06 and E-04 |
| 2 | Per-map A values differed from an exact reading by up to 0.002; stated reading uncertainty 0.001 was too small | Table and dependent numbers replaced | 06, group_C | C-01, C-03 | No |
| 3 | "25–35 MHz" understated where 0.013 falls at the paper's η | "about 30 MHz or more", with the η = 0 value and the six-mode caveat | 06, group_C | C-01, C-03 | No |
| 4 | PR and polarization values slightly off | 27.0, 26.7/14.4, 26.9/21.1, 0.283 | group_B | B-03, B-05 | No |
| 5 | "|S11| up to 3" holds only if one port dominates | Reworded | 06, group_A | A-06 | No |
| 6 | Integration frequencies and the Fig. 2b offset were left open | The plotted traces fit the maps at the arrow frequencies with the offset removed; the star and square markers of Fig. 2c appear exchanged | 06, group_B, 05 | B-03 | No |
| 7 | `run.json` said citation verification partial | Set to all, matching `citations.json` | run.json | — | No |

Final sweep: no source is marked as an error; the phase files were searched for the removed pedestal argument and the superseded values.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources were read as arXiv versions; published versions were not opened.
