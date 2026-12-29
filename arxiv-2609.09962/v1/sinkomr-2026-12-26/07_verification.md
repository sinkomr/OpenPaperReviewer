# Verification log

Done in a fresh context: yes
Web access: yes (sources checked against the copies downloaded in this run; the record lookup was repeated)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Delahaye and Jeckelmann guidelines (2002 draft) | full_text | error in one statement | unsupported | D-03 literature sentence rewritten; A-02 and D-02 uses hold |

Valid: C-001, C-002, C-003, C-004, C-005, C-007 (6 sources). All 7 records match (verify_citations.py). All 7 recorded quotations were found mechanically in the copies read. C-007 was read only from its opening page. The paper's references named in the triage but not relied on for any statement ([9-12], [50], [64], [98], [121] and others) have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 | -3.5×10⁻¹⁰ | -3.5×10⁻¹⁰ | -0.7 nV / 2 V | yes |
| C-05 | 2.59 | 2.59 | √(1.3² + 1² + 2²) | yes |
| D-03 | 0.56; 14.1 | 0.563; 14.12 | 8.0/14.2; √(13.2² + 0.2² + 5.0²) | yes |
| E-03 | 6.54 | 6.54 | √(5.3² + 3.8² + 0.5² + 0.02²) | yes |
| F-04, E-02 | 0.645 V | 0.6453 V | 50 µA × 12906.40 Ω | yes |
| C-04 | -0.73; 7.9; 2.5 nV; 3 points; χ² ≈ 40 | -0.74; 7.95; 2.52; 3; 40.9 | ten values read from ED Fig. 4, half-bars 3.2-4.7 nV | yes |
| B-03 | 240; 6.6×10⁵ | 240; 6.6×10⁵ | 6 T/25 mT; 25 mT/38 nT | yes |
| B-04 | 916 | 916 | 3.51×10⁻⁵/3.83×10⁻⁸ | yes |
| C-01 | 61 300 junctions | 61 282 | 2.3 V × K_J / 18.15 GHz | yes |
| D-02 | 50 nV | 50 nV | 1 mΩ × 50 µA | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's text by build_claims.py: 31 exact. A-03 did not match by machine; checked by hand in the layout text (p. 2), where it is verbatim across a line break at "current-carrying". The quotations carrying Major findings were also read in the layout text (pp. 1, 5-7). One statement about the paper was wrong: the F-04 block said no simultaneous run was stated, while pp. 4-5 state simultaneous, fully synchronized operation.

## 4. Consistency

Blocks, synthesis appendix and claims.json were compared after the repairs (claims.json is built from the blocks); no difference remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | V, R and circuit are validated, so Ohm's law fixes the current | no | answered with evidence: only a current-to-V/R comparison tests this set-up | — |
| E-04 | External references are for validation, not for use | partly | answered with evidence; Major kept | — |
| B-02 | Measurements validate the simulation (pp. 5, 9); the array works | partly | answered with evidence; confidence High to Medium | — |
| F-02 | 'Performance' means accuracy; the margin loss is thermal design, disclosed, margin sufficient | no | verdict lowered from Contradicted to Partially Supported; severity Major to Minor | p. 5 ("moderate operational trade-off"; margin sufficient) and Tables 1-2, pp. 6-7: the conclusion of preserved quantization performance stands, and the loss is stated by the paper |
| F-03 | Field change 5 nT, agreements under integrated operation with microwaves on; margin loss is not from the Hall subsystem | partly | verdict raised from Partially Supported to Supported; Major removed | p. 6 (5 nT; Hall comparison with continuous microwaves, Table 2), p. 5 (margin loss attributed to thermal regulation), Table 1: in its sentence the claim concerns coexisting fields, and no effect is seen at the claimed accuracies; missing off/on runs are optional controls. A judgement experts may weigh differently |
| F-04 | Simultaneous operation is stated and the current loop uses both devices | no (block denied any such statement) | block and I-2 corrected; Major kept, confidence High to Medium | pp. 4-5 answer the simultaneity part only; no consistency figure exists, so the headline is still narrowed |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 Contradicted/Major | Partially Supported/Minor | group_F, synthesis, claims.json | F-02 | yes |
| 2 | F-03 Partially Supported/Major | Supported | group_F, synthesis, claims.json | F-03 | yes |
| 3 | F-04 said no simultaneous operation was stated; issue I-2 worded accordingly | Rewritten; confidence Medium | group_F, synthesis | F-04 | no |
| 4 | Former issue I-4 (cross-coupling) rested on F-02 and F-03 | Removed from Major; F-02 point moved to section 4; summary, sections 2, 7, 8, 9 updated | synthesis | F-02, F-03 | see 1, 2 |
| 5 | Microwave effect on the Hall device described as resting on simulation alone | Added the bound from the comparison made with microwaves on | group_B, group_F, 05_methods | B-05, F-03 | no |
| 6 | C-006 cited for a statement it does not contain | Rewritten; quotation completed | group_D, citations.json | D-03 | no |
| 7 | A-04 confidence High although refs [9-12] were unopened | Medium; "not all opened" to "not opened" | group_A, synthesis | A-04 | no |
| 8 | B-04 caveat on pointwise attenuation missing | Added; confidence Medium | group_B, synthesis | B-04 | no |
| 9 | Authors' replies missing from B-02, E-03, E-04 | Added; B-02 confidence Medium | group_B, group_E, synthesis | B-02, E-03, E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the corrected statement about C-006.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: cited works were read as arXiv versions, C-006 as a 2002 working draft, C-007 from its opening page only.
