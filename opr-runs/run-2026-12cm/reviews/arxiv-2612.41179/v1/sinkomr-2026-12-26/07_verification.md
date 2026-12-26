# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's outputs, not the reasoning that produced them; same model)
Web access: yes

## 1. Sources

`verify_citations.py`: 7 records match, 1 (C-008) has no DOI. Sources behind Major findings and Contradicted verdicts: C-001 and C-002, both re-read as full article pages from PubMed Central.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Guo et al., Adv. Sci. 2026 (ref. 40) | full_text | error (in the review's description) | other | The review said no specimen-to-column ratio could be found; the Experimental Section gives column about 2.7×10−2 Pa and specimen about 3 Pa. F-01 and F-02 re-judged. It also shows no reduction of an oxide to metallic Fe, so it was removed from the basis of E-15. |
| C-008 | Zeng et al. (ref. 39) | none | could not open (not retried, host blocked) | — | No verdict rests on it |

Valid: C-001 (the source supports E-15; the review's wording of it was corrected, see 6), C-003, C-004, C-005, C-006, C-007 (6 sources). C-007 was re-fetched; C-003 to C-006 were checked against their recorded quotations only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-1: choked flow | 1.1-1.8 kPa | 1.1-1.8 kPa | p0 = 1.81e-3 / (8.1e-9 × 0.685 × 295) = 1106 Pa; /0.6 = 1.84 kPa | yes; but it is only a lower bound, wording corrected |
| Fig. 2b, 1 sccm | inlet 9, centre 2 kPa | inlet about 9, centre 1.5-2, beside orifice 5-6 kPa | read at 300 dpi | yes |
| Fig. S12, H = 25 µm, D = 80-100 µm | inlet 9, substrate 1.5-2.5 kPa | 9.0-9.2; 1.5-2.5 kPa | read at 300 dpi | yes |
| C-05: S12b, 15 to 25 µm, D = 80 µm | factor about 10 (about 5 at 90 µm) | about 4 | 2.5 / 0.6 | no, corrected |
| C-05, B-04: ratio to column | 0.76-0.87e5; 9e4 at 1 sccm | 0.76-0.87e5 (3-10 sccm); 0.7-0.9e5 at 1 sccm | S7 about 0.72e5; 2 kPa / 0.022 Pa = 9e4 | partly, range widened |
| B-06: uniform-column bound | 6.7 nm ("under 7") | 7-8 nm | n = 1.35-1.5e24 (colour bar); N × 5.31e-26 kg / 3100 | no, corrected |
| B-06: profile integral | 1.5 nm | 1.5-2 nm | about 0.39 Pa m at 3 sccm / kT = 9.6e19 m^-2 | yes |
| E-04, I-2: H2 partial pressure | 0.1 Pa and 100 Pa | 0.1 and 100 Pa | 5% of 2 Pa and of 2 kPa; ref. 43 at 0.5 Pa | yes |
| C-04: Fig. S9 values | 0.075 plateau; 0.12 at 1 sccm; 9 to 29 mW | same | read at 300 dpi | yes |
| F-02: gain over open cell | about 900 | 600-800 | 7-9e4 / 110 | approximately, corrected |

## 3. Quotations

`build_claims.py --paper`: 46 of 47 claim texts exact, B-06 matches ignoring symbols (the paper prints SixNy with subscripts); checked by eye. Quoted strings in the phase files were matched against the extracted text; the unmatched ones are the review's own words in quotation marks, a source title, or symbol loss. The synthesis heading "Does not occur" was corrected to the paper's "Do not occur", and a paraphrase shown as a quotation ("9-11 kPa at the sample") was unquoted. E-13's location named the Conclusion, which does not contain the sentence; corrected to p. 4 and p. 15.

## 4. Consistency

Verdicts, severities and confidences agreed between blocks, synthesis and `claims.json` before the changes. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The experiments give 9 kPa at 1 sccm, rising with flow, so tens of kPa | no | answered with evidence (inlet value, Fig. 2b) | — |
| C-03, C-04, C-06 | The mismatch is stated and put down to channel height or simulation limits | partly | answered: the values refer to different places | — |
| C-05 | "Estimated"; flow measurements feed the simulation | no | answered; kept Major for the unmeasured height | — |
| C-07 | Five orders is an order of magnitude; p. 10 says "nearly" | no | verdict raised to Partially Supported, severity lowered to Minor | p. 10, "nearly five orders of magnitude higher": with that wording the conclusion stands |
| C-08, C-10 | Inlet and boundary values are consistent; CFD with measured boundaries is standard | partly | kept: no sample-position test | — |
| E-04, E-13 | Fig. 1d shows both cells at 550 °C: terraces in one only | no | answered: one field each, no times, different chips; kept | — |
| E-05 | Fe is the expected end product and is seen at low pressure | yes | none | — |
| E-06, E-07, E-14 | The comparison is with the paper's own open-cell runs | yes | none | — |
| E-09 | Fig. 4d is clean at 300 °C, Fig. 4c dirty at 650 °C | partly | answered with evidence; kept | — |
| E-12 | The text calls hematite tentative | no | severity lowered to Minor | p. 15, "with tentative indication of hematite (Figure S11)": no conclusion needs the islands' phase |
| E-15 | The sentence concerns SE-visible roughening in the authors' own runs; ref. 43 is transmission imaging | no | answered; kept Contradicted at Medium confidence, as a judgement experts might weigh differently | — |
| F-03 | The sentence is hedged ("We suggest") | no | noted; Major kept under the headline rule | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 40's pressure ratio reported as not found | Ratio of about 110 recorded | group_F, ref_40, citations, synthesis | F-01, F-02 | F-01, F-02: Partially Supported (Minor) to Supported; F-01 confidence Low to High |
| 2 | Ref. 43's pits and saw-tooth edges attached to the metallic Fe stage; ref. 40 said to follow metallic Fe formation | Stages separated; ref. 40 removed from E-15 basis | group_E, synthesis, ref_43 | E-06, E-15 | no |
| 3 | Choked-orifice estimate presented as excluding 9 kPa | Stated as a lower bound | group_B, group_C, methods, synthesis | B-02, C-03, C-05 | no |
| 4 | Channel-height sensitivity factor; uniform-column SiN bound; ratio at 1 sccm | Recomputed | group_B, group_C, synthesis | B-04, B-06, C-05 | no |
| 5 | C-07 severity | See defence pass | group_C, synthesis | C-07 | Unsupported (Major) to Partially Supported (Minor) |
| 6 | E-12 severity | See defence pass | group_E, synthesis | E-12 | Major to Minor |
| 7 | Fig. 1d, the paper's best evidence, not weighed against the onset finding | Added | group_E, synthesis | E-04, E-13 | no |
| 8 | Unsupported aside that ref. 41 covers magnetite oxidation | Dropped | group_E | E-07 | no |
| 9 | Location and quotation slips | See 3 | group_E, registry, synthesis | E-13 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the statement that ref. 40 gives no ratio, or of ref. 40 as evidence of oxide reduction to Fe.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (ref. 39), cited only as the paper's pointer to further detail (F-04 context); no verdict rests on it.
