# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources). C-011 was unverified before this phase; its abstract was opened and it is now confirmed. The record lookup reported a year mismatch for C-002 only because the reference string gave no year; "(2025)" was added. C-001 was re-opened (OSTI record and OpenAlex abstract; OpenAlex prints the range with a typographical slip, "0 ≧ y < 0.7"; OSTI gives 0 ≤ y ≤ 0.7). C-009 abstract re-opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 | a = 8.767, 8.658, 8.743, 8.737; fit 8.729 Å | same | λ√2·n/(2 sinθ); least squares on sinθ | yes |
| E-02 | MgO(111) expected 29.86° | 29.866° | 2 asin(1.253/(2·4.211/√3)) | yes |
| E-02 | corrected a 8.80–8.83 Å | (303) 8.828, (404) 8.799; rescaled λ 8.830 | shift 0.354°; λ' = 1.2675 Å | yes |
| E-01 | 31.17° is d = 2.33 Å | 2.332 Å | λ/(2 sinθ) | yes |
| F-01 | in-plane distances 0.15, 0.26, 0.26 Å⁻¹; no 60° rotation helps | same | all h+k+l even reflections, rotations about [101] and mirrors, slab ±0.10 | yes |
| F-02, I-1 | 0.22–0.45 Å⁻¹ to plotted points | 0.20–0.45 (0.25, 0.20, 0.44, 0.33, 0.21) | b = 2π/8.73; model points from Miller indices | range corrected in the synthesis |
| F-02 | smallest with variants 0.20–0.38 Å⁻¹ | 0.20–0.38 | as above | yes |
| F-01, F-02 | \|Q\| of features 2.9–3.3 Å⁻¹ | 2.90–3.26 | √(Qu²+Qv²+Qn²) | yes |
| C-03 | map brightness profile | Mn 70/Fe 90 interior; Mn 44–60/Fe 86–99 top; Mn 69/Fe 15–20 above | row means, 400 dpi | pattern agrees; values replaced |

## 3. Quotations

All 34 claim texts were matched against `plain.txt`: 29 exact, 2 as words only (C-04, D-06), 3 not found (D-01, D-04, H-03). The five were compared by hand with the paper's text and are verbatim apart from line-break hyphenation. Short quotations in the synthesis were checked against the text. None was mislocated.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the blocks with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Major) | The quoted Qv values match; the other in-plane direction depends on the azimuth of in-plane variants | no | verdict lowered Contradicted → Partially Supported; severity kept | p. 7 and Fig. 4c: Qv 1.55, 2.52, 1.43 against 1.53, 2.55, 1.53, so the sentence's Qv statement holds; the three-component positions remain offset |
| F-02 (Major) | Features lie at the expected \|Q\|; "several" agree; no tolerance defines disagreement | partly | verdict lowered Contradicted → Unsupported; severity kept | Fig. 4d and caption: centroids without uncertainty; computed from the caption's axes, the film-normal and total in-plane components of three points agree within 0.1 Å⁻¹, so the data do not contradict the model, but the plot does not show agreement |
| G-02 (Major) | STEM and the four-peak series suffice | yes | none; confidence High → Medium | — (the abstract names XRD as confirmation, so it still needs narrowing or evidence) |
| E-02 (Major) | A 1 % change in a alters nothing | partly | severity lowered Major → Minor | Figs. 3 and 5 identify the structure without a; Fig. 4a indexing is unchanged; Fig. 4c,d model points would move about 0.03 Å⁻¹ |
| C-03 (Major) | The film is uniform; the extra Mn lies outside it | partly | severity lowered Major → Minor | Fig. 2c,d: uniform over the lower ~17 nm; abstract and conclusion (pp. 1, 7) draw nothing from uniformity near the surface. Verdict unchanged |
| C-05 (Major) | The buried interface is sharp; no conclusion uses the width | no | severity lowered Major → Minor | Fig. 2c–f at the MgO interface; p. 5 is the only use of the figure of 1 nm. Verdict unchanged |
| C-06 (Major) | Quantification was done on a selected region | yes | none | — |
| G-03 (Major) | The abstract says only "epitaxial" | no | none: p. 3 states single-crystalline films as what the work reports | — |
| H-02 (Major) | The paper itself calls the phase metastable and cites [23]; "novel" is loose wording | partly | severity lowered Major → Minor | p. 3: "this complex cubic structure becomes metastable upon alloying Mn with Fe.[23] Here, we seek to stabilize this metastable phase"; title and abstract claim no first synthesis. Verdict unchanged |
| H-03 (Major) | Labelled preliminary | yes | none: the result is still stated as found, with no data | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Positional mismatch in Fig. 4c,d stated without the agreement in Qv, \|Q\| and azimuth-independent components | Added; verdicts re-judged | group_F, group_G, 05_methods, 06_synthesis | F-01, F-02, G-02 | yes: F-01, F-02 |
| 2 | Severities above the rubric's tests | E-02, C-03, C-05, H-02 to Minor; issues regrouped and renumbered | group_C, group_E, group_H, 06_synthesis | E-02, C-03, C-05, H-02 | severity only |
| 3 | "several times the plotted marker accuracy" is not a meaningful measure | Removed; absence of tolerance stated | 06_synthesis | F-01, F-02 | no |
| 4 | Range 0.22–0.45 Å⁻¹ for Fig. 4d | 0.20–0.45 | 06_synthesis | F-02 | no |
| 5 | C-03 brightness values | Replaced by rechecked profile | group_C | C-03 | no |
| 6 | MgO value described as from a review of measurements | Described as compiled in a computational study | group_E | E-02 | no |
| 7 | [26] unread | Opened; deep-dive, H-04, tables and limits updated | ref_26, group_H, citations.json, 06_synthesis | H-04 | no |
| 8 | C-002 reference lacked a year | Added | citations.json, 06_synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Cited sources other than passages of C-002 were read as abstracts or publisher previews only; the full text of ref. [23] was not reached.
