# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-011 (11 sources); record lookup: 11 match. C-011 (ref. 29), unread in Phases 3 to 6, was opened in full from Europe PMC; C-010 was raised from abstract to relevant passages of the full text. Titles in the first draft of the citations table for C-002 and C-007 were corrected to the registry records before finishing. Paper-reference records listed only in Phase 1 triage (including the erratum on ref. 1) are not sources the review relies on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 8 nm film 2.5 % below KTaO3; 19 nm ≈ 3.95 Å | d 2.243 vs 2.300 Å; a 3.954 Å | d = 1.5418/(2 sin θ), 2θ = 40.2, 39.15, 39.45° | yes |
| B-02 | 660 Ω, 470 Ω | 659, 472 Ω | 145e-8/2.2e-9; 117e-8/2.48e-9 | yes |
| B-02, I-3 | Hall angle "above 1" | 0.47-2.4 | 470/1000, 660/270; Rs of the two films not given | only conditionally; reworded |
| B-02 | example ≈ 1 µΩ cm | 1.1 | 4 Ω × 2.8e-7 cm | yes |
| 05 Topic 2 | two orders below neighbours | 10× (3 nm), 100× (2.48 nm) | 10/1.1; 117/1.1 | no; reworded |
| B-06 | ±35 µemu ≈ 3.5 µB per f.u. | 3.7 | 25 mm² × 2.5 nm / (3.96 Å)³ = 1.0e15 f.u.; 9.3 µemu per µB | yes |
| D-02 (Maryenko) | 1.4 K at 1.4-2.1 nm | 1.25-1.40 K | read from their Fig. 2c | no; corrected |
| F-03 | about 4 | 4.03 | 7.08/(1.86 × 0.945) | yes |
| E-05 | sixfold | 6.1 | 230/38 (Fig. 1e) | yes |
| F-04, F-05, F-07 | 30.7, 1.51, 5.25, 7.1 nm | same | Ginzburg-Landau relations; ħkFµ/e | yes |

Figure readings checked on enlarged panels: Fig. S4 (all eleven loops), Fig. 2d, Fig. S2, Figs. 1b,d,e, Fig. 4a,c,d.

## 3. Quotations

All 45 claim texts were matched against paper.txt: 42 exact. A-01, B-05 and G-02 were not matched because of page or column breaks; they were checked by hand and are verbatim. Source quotations in the citations table were matched against the opened texts; the C-006 quotation differs only in the extraction of the field symbol.

## 4. Consistency

No differences in verdict, severity or confidence between blocks, synthesis table and claims.json after the repairs below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Critical) | the square step is sharp only at low T; above, only a change of slope | no | answered with evidence: zero-field remanence near 1 µemu at all temperatures | — |
| B-05 (Critical) | coercive fields do match at 2 K, and the Hall loop shows ordering | yes (different films; kink persists); Hall evidence is rated under B-02, B-09 | none: this claim is the magnetometry match itself | — |
| B-06 (Critical) | little Ti XMCD and a moment too large for the film point away from the film | yes: that does not single out the substrate over interface or contamination | none | — |
| E-01 (Critical) | ρAHE falls while Tsc rises at 2.2, 2.48, 3 nm | partly | answered with evidence | — |
| A-02 (Major) | the 19 nm film is near the substrate; no result uses the spacing | partly | severity lowered to Minor | Figs. 2 and 4 (pp. 4, 6): transport, magnetic and critical-field conclusions do not use the lattice constant; identity is rated under A-03 |
| A-03 (Major) | SI p. 15: XAS agrees with STO/LaTiO3 data | no | answered with evidence (C-002) | — |
| B-02 (Major) | Rs may differ between films | no | narrowed wording; rating kept, angle ≈ 0.5 even at 1000 Ω/sq | — |
| B-08 (Major) | worded only as "consistent with" | yes (axis belongs to the unidentified total) | none: used again in the discussion, p. 7 | — |
| B-09 (Major) | hysteretic AHE and MR are direct | yes | none | — |
| C-04 (Major) | hedged with "likely" | yes | none: the Conclusion says DFT identifies the mechanism | — |
| C-05 (Major) | stated as a conjecture | no | severity lowered to Minor | p. 5 "We conjecture…"; Conclusion p. 8 does not carry the thickness mechanism; no measured result depends on it |
| D-02 (Major) | six films with clean transitions | yes | none | — |
| D-05 (Major) | the plot is dome-shaped | yes | none | — |
| E-02 (Major) | "robust" means the strongest-AHE film | yes (2.48 nm, 117 µΩ cm, superconducts) | none | — |
| E-03 (Major) | the paper says "suppresses or masks" | partly | none: the paper still counts it as support (p. 7) | — |
| E-04 (Major) | hedged; 2.48 nm has the lowest Tsc | no | answered in the block; rating kept, it is the paper's offered mechanism | — |
| E-05, E-06, E-07 (Major) | mobility still "reaches ~200"; same growth protocol; shared interface | yes | none | — |
| G-01 (Major) | moments are defect-induced, not intrinsic | no | answered with evidence (C-003, C-011) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 29 unread | opened; G-01 and E-03 updated | group_E, group_G, ref_29, synthesis, citations | E-03, G-01 | no |
| 2 | Hall angle "above 1" stated without the condition that sheet resistances belong to other films | reworded | group_B, 05, synthesis | B-02 | no |
| 3 | Fig. 2d arrows read as the paper marking the feature as present | reworded; remanence argument and authors' reply added | group_B, synthesis | B-04 | no |
| 4 | Authors' STO/LaTiO3 comparison and XRR statement not mentioned | added | group_A, synthesis | A-01, A-03 | no |
| 5 | A-02 rated Major | Minor | group_A, synthesis | A-02 | severity only |
| 6 | C-05 rated Major | Minor | group_C, synthesis | C-05 | severity only |
| 7 | Maryenko onset values; "two orders" | corrected | group_D, 05 | D-02, B-02 | no |
| 8 | Partial anticorrelation and low Tsc at 2.48 nm not credited | added | group_E | E-01, E-04 | no |
| 9 | Ref. 43 recorded at abstract level | full-text passages | ref_43, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
