# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Hÿtch et al., Ultramicroscopy 1998 | metadata | could not open | none | kept as unverified; no verdict rests on it |
| C-011 | Ref. 41, Jeong et al. 2025 | metadata | could not open | none | kept as unverified; its plotted point is marked unverified |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-012, C-013, C-014 (12 sources).

Record lookup: 14 of 14 match (C-009's title, which carries subscript markup in the record, agrees by hand). Abstracts of C-002, C-003, C-006, C-010 and C-013 were re-opened through OpenAlex and C-008 through Semantic Scholar. For C-001, C-004, C-007, C-009, C-012 and C-014 the recorded quotations and the statements used were checked against the copies downloaded during this run. The text of 04_references (Alignment, Consequence, paper locations) was generic and in places wrong (for example "same class of material" for a lithium-ion study and for an unread source); it was rewritten.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07, I-2 | R² on 12: retention −0.03, capacity −0.32 | −0.030, −0.323 | 1 − Σ(y−p)²/Σ(y−ȳ)², Table 1 | yes |
| A-07, I-2 | MAPE model 4.81, 5.17 %; mean 4.72, 4.76 % | 4.81, 5.17; 4.72, 4.76 | Table 1 | yes |
| A-07, A-08 (added) | four OOD rows | retention R² 0.78, MAPE 10.2 against 19.0 %; capacity R² −2.16, MAPE 9.1 against 5.4 % | Table 1 | new |
| A-09 | 5 of 24 beyond two uncertainties | 5 of 24 | (y−p)/u | yes |
| C-04 | M = 102.45; 261.6 mAh/g; 0.776 Na; 172.7 mAh/g | 102.45; 261.6; 0.776; 172.7 | 26801/M; 203.04/261.6; 0.66×261.6 | yes |
| C-04 | first charge 196, 13 % above | 195.8, 1.134; with 98 %: 206.9, 1.198 | 203/ICE | yes; holds for any ICE below 117 % |
| E-04 | ΔV −1.7, −5.1, −2.5, −7.0 % | −1.69, −5.09, −2.50, −6.98 | (1+Δa/a)²(1+Δc/c) − 1 | yes; Cu-free 2.50 against 2.79 quoted is only approximate, wording corrected |
| C-02 | 203/120, 98.85/39 | 1.69, 2.53 | Fig. 3F | yes (155 % within reading error) |
| C-06 | about 64 % retention | 64 % | 1 − 0.00009×4000 | yes |
| C-12 | 26 g | 26.2 g | 1.45×3.1/171.3 | yes |
| F-01 | round means 87.2, 85.6, 92.6 %; 177, 190, 193 mAh/g | 87.2, 85.6, 92.6; 176.8, 189.7, 192.9 | Table 1 | yes |

Figures re-read for Critical, Major and Contradicted findings: Figs. 1A, 3B, 3F, 4A, 4D, 5A, 5G, 6, 7A–D, 7I–J. Fig. 1A does show 2 × 10¹⁴. Fig. 5A does show weak unindexed features.

## 3. Quotations

All 47 claim texts were matched against the paper text: 44 exact, 1 as words only (E-06), 2 not found (A-01, E-08). The three were checked by hand and are verbatim; a line-break hyphen or a page break defeats the match.

## 4. Consistency

claims.json did not exist and was built from the registry and blocks. The synthesis appendix was updated for the changed verdicts and matches it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (was Critical) | The sentence only says "are consistent with"; Fig. 5G has compression on both sides of the layer; R3-4 distorts and degrades less; the Discussion says "correlate with" | no | verdict lowered (Unsupported to Partially Supported), severity lowered (Critical to Major) | Abstract wording; Fig. 5G flanking bands; Fig. 7A, C; Fig. 4D, F; Discussion pp. 17–18. The structural explanation survives only as a compatibility with these observations. Pinning and suppression of irreversible transitions remain unshown. Judgement call: a reader who does not count the compatibility as a narrower form of the claim would keep Critical |
| D-05 | The paper says compression "around" the layers, and the map's flanking bands are negative | partly; the synthesis omitted it | verdict lowered to Partially Supported; severity kept; blocked-by removed | Fig. 5G. The observation survives as a map anomaly; component, magnitude and artefact question remain |
| C-02 (was Contradicted) | The Fig. 3F arrows compare at equal retention and at similar capacity, and the arithmetic is right | partly; the block misdescribed the comparison | verdict lowered to Partially Supported; severity kept | Fig. 3F arrows and "at the capacity-retention frontier" (p. 10). The margins survive at matched values only |
| A-08 (was Unsupported) | The sentence cites Table 1, whose four "OOD" rows follow the retention predictions | no | verdict lowered to Partially Supported; severity kept | Table 1, OOD rows. A retention trend survives on four samples; not for the 12 or capacity |
| A-07 | Same OOD rows; later literature records follow the diagonal | literature records yes, OOD rows no | answered with evidence | — |
| D-02 (was Major) | The unindexed features are very weak, and refinement and ICP are cited | partly | severity lowered to Minor; the statement that they would confound every comparison removed | Fig. 5A: every strong reflection of both traces is indexed as P2, so "predominantly P2" and the measured comparisons stand |
| E-04 | At 4.2 V (002) is above its starting angle, so there is a net contraction; the sign in Fig. 7B is a convention | partly | none; wording made precise | — |
| E-07 | The dark band may be a preparation artefact or predate cycling | yes | answered with evidence: Fig. 7J labels thinner dark lines "nano cracks" | — |
| C-04 | Discharge capacity in Na half cells is the field's usual metric and Fig. 4D repeats it | yes | none; Fig. 4D first-cycle efficiency and table S16 added | — |
| C-05, C-06 | Curves are in the supplement | yes | none | — |
| A-03 | Retention gain is visible in Fig. 3A | yes | none | — |
| C-01 | The paper states that conditions differ (p. 10) and gives a matched comparison | yes (C-03) | none; conclusions go on to use the unmatched count | — |
| B-02, F-01 | Ψ is called phenomenological; twelve syntheses gave good materials | yes | none | — |
| D-04, E-05, E-08 | One layer and one cycle are illustrative | yes | E-08 summary narrowed | — |
| B-06, C-03 | Supplementary refinements and fig. S27 would answer | yes | none | — |

A-05, B-01 (Contradicted, Minor): confirmed from Fig. 3B and Fig. 1A.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Synthesis said the GPA feature was expansion "not the stated compression" and omitted the negative flanking bands; "50 % strain" overstated the read value (about +0.3) | rewritten | group_D, 06, 05 | D-05, D-06 | yes |
| 2 | C-02 block said the comparison was not at matched values | rewritten | group_C, 06 | C-02 | yes |
| 3 | Table 1's four OOD rows were not used in judging A-07 and A-08 | added | group_A, 06 | A-07, A-08 | A-08 yes |
| 4 | D-02 overstated the weight of weak reflections | narrowed | group_D, 06 | D-02 | severity |
| 5 | Volume changes said to be "reproducible" for both samples | "nearly" for Cu-free | group_E, 06 | E-04 | no |
| 6 | Minor-points list said the text after Eq. 5 gave a wrong value; "this term" there refers to max(0, ΔHmix), which is 0 | dropped | 06 | none | no |
| 7 | Generic sections in the reference files | rewritten | 04_references | C-01, C-02 | no |
| 8 | Blocked-by entries for claims that also fail on their own grounds | removed (D-05, D-06, E-05) | group_D, group_E | D-05, D-06, E-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (GPA strain is defined against a reference region; used in D-05 and checklist item P-28, with no verdict resting on it); C-011 (the Ref. 41 point in Fig. 3F, taken as plotted in the C-01 recount).
