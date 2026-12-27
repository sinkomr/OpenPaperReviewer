# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Scott 2008, bananas | abstract | error | unsupported | two uses dropped (field redistribution; PUND benchmark); kept for pseudo-hysteresis loops |
| C-010 | Haeni 2004 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-011 | reference [30] as cited | none | could not open | — | stays "not found"; not proof of nonexistence |
| C-012 | Seong 2024 | metadata | could not open | — | only the article number (record) is used |
| C-013 | Hussain 2025 | metadata | could not open | — | only the record is used |
| C-017 | Cohen 1992 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-014 (10 sources). Abstracts of C-001 to C-005, C-007 to C-009, C-014 and C-016 were re-read in this phase (OpenAlex); C-006 was checked in the retrieved full text. Record lookup: 15 match, 1 entry has no identifier. No retraction flag on the abstracts' records.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | 34×, 51×, 46× | 34, 51, 46 | 31.6/(2.3×0.4); 36.9/(1.8×0.4); 8.9/(0.58×0.333) | yes |
| C-01 | zero field +17.6/−19.3 | about +17.0 to +17.6 / −19.3 | read from Fig. 6c | yes |
| E-02 | 56% | 56% | √(2.78e-6×0.28×4.7e6)=1.91 V; (5.66−1.91)²/(4.7e6×0.28)=10.7; 1−10.7/24.31 | yes |
| B-01 | 0.06% | 0.062% | cot(15.8°)×(0.01° in rad) | yes |
| A-05 | ≥18 nm | 17.6 nm | 0.9×1.5406/(0.0082×0.962) Å | yes |
| F-02 | factor 1000 | 1000 | 4.07 mW/m² = 0.407 µW/cm² | yes |
| D-03 | 1.20 µA, 1.70 µW/cm² | same | V=5.66 V; V/R; V²/R/4 cm² | yes |
| D-04 | 2.4×, 8.7× | 2.43, 8.74 | ratios of power densities | yes |
| B-08 | 97 emu/cm³, 12 emu/g | 97, 12.2 | µeff²/8T=0.047; ×70 kOe; /33.8 cm³/mol; /268.8 g/mol | yes |
| B-07 | 0.225, 0.219 | same | 2.95/13.1; 24.7/112.6 | yes |

## 3. Quotations

All 41 claim texts were matched against the paper's plain text: 38 exact. A-08 (line break) and F-03 (table cell) are verbatim on inspection. F-02 was not verbatim (two table-cell words, "nanofibers" and "compression", were missing) and was corrected. Raman positions and figure readings behind B-03, B-04 were checked against Fig. 4.

## 4. Consistency

`claims.json` was rebuilt from the blocks. No difference was found between blocks and synthesis table before the changes below; all changes were applied to both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Critical) | distortion is local, so XRD need not see it | partly | answered in block | — |
| C-01 (Critical) | an axis unit label is wrong; the loops are upper bounds anyway | partly | answered in block; kept | — |
| C-03 (Critical) | wording is only "consistent with"; PUND caveat stated | yes: title and conclusions still claim stabilization | none | — |
| E-01 (Critical) | the HFO device isolates the non-piezoelectric part, BTO and HFO-BTO exceed it | yes, E-02 and I-2 | none | — |
| E-03 (Critical) | several measurements together make the link | yes, each link fails separately | none | — |
| A-01 (Major) | Raman shows tetragonal BTO; TEM/EDS show both phases in a fibre | partly | block narrowed; severity kept (headline) | — |
| B-03 (Major) | the fitted component in Fig. 4 and Table 1 both move upward | no | verdict Contradicted → Unsupported | Fig. 4 component near 525 cm−1 and Table 1 (514→518) agree in direction; the shift stays unestablished because no uncertainty is given |
| B-04 (Major) | broad bands lie where both phases are active | yes | none | — |
| B-05, B-06 (Major) | offered as plausible | yes: conclusions drop the hedge | none | — |
| B-09 (Major) | magnetism is ancillary | no | severity → Minor | Results, magnetism ("magnetic order does not contribute to the nanogenerator output"); Abstract and Conclusions do not use it, so they stand |
| A-05 (Major) | grain size is incidental | no | severity → Minor | Results, Raman names grain size only as a secondary cause of broadening; no conclusion uses 4–9 nm |
| A-06 (Major) | EDS independently shows both phases along one fibre | no | severity → Minor | Fig. 3c5 and Results, morphology; contact within a fibre stands without the indexing |
| D-03, D-04 (Major) | cycle-to-cycle uniformity; load sweep need is stated | yes: conclusions quote values without caveat; uniformity is not replication | none | — |
| D-06 (Major) | schematic is illustrative; procedure is stated | no | severity → Minor | Experimental, device fabrication; no conclusion rests on layers |
| E-02, E-04, E-05 (Major) | HFO reference; leakage excluded; general behaviour of hard ferroelectrics | yes | none | — |
| F-02 (Major) | a table transcription error | no | severity → Minor | Conclusions compare only with the paper's own BTO device; Table 2 row can be corrected without changing them |
| F-04 (Major) | "promising" is modest | yes | none | — |
| F-05 (Major) | forward-looking design discussion | no | severity → Minor | Abstract and Conclusions do not repeat it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Tetragonality of BTO fibres called not shown; the sharp 305 cm−1 mode was overlooked | A-02 Supported; A-01 reasoning narrowed | group_A, synthesis, claims.json | A-01, A-02 | A-02: Partially Supported (Minor) → Supported |
| 2 | B-03 called opposite in sign using the envelope maximum, not the fitted component | verdict and text revised | group_B, synthesis, claims.json | B-03 | Contradicted → Unsupported |
| 3 | Severities too high on the rubric's tests | A-05, A-06, B-09, D-06, F-02, F-05: Major → Minor | groups A, B, D, F, synthesis, claims.json | six claims | severity only |
| 4 | C-016 cited for things its abstract does not say | uses removed | synthesis, 05_methods, 01_checklist, citations.json | C-03 | no |
| 5 | F-02 quotation not verbatim | corrected | registry, group_F, claims.json | F-02 | no |
| 6 | ref_34 said DyFeO3 frequencies do not match Table 1; some do | reworded | 04_references/ref_34.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the unsupported statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (what reference [14] shows), C-011 (reference [30] not found), C-012 (article number of [31]), C-013 (likely record for [46]), C-017 (role of Ti–O hybridization, noted in B-06; the verdict does not rest on it).
