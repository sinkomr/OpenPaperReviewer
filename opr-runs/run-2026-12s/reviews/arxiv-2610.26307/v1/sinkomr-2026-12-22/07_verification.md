# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and database hosts are blocked by the network settings). The sources were re-read in this phase from the copies downloaded in this run; records were looked up live.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Aslandukov et al. 2024 | metadata | could not open | none | kept as unverified; B-06 (Cosmetic) also rests on the paper's own description, p. 2 |
| C-005 | Gaude et al. 1985 | metadata | could not open | none | kept as unverified; B-08 stays Cannot Evaluate; B-07 rests on Table S1 |

Valid: C-002, C-003, C-006, C-007 (4 sources). The record lookup returned "matches" for all six entries. C-002, C-006 and C-007 were opened and read at the cited passages; C-003 was checked against its recorded abstract quotation and record. Recorded quotations for C-006 and C-007 did not show the values the findings use and were replaced by the table rows that do.

No entry C-001 exists; no phase file cites it. Ad hoc checklist benchmarks that name a source are C-006 and C-007; P-17 and P-20 are marked unverified judgement. The source lists inside the core checklist cards are part of the method and are not cited by the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | La per formula unit 14.559 | 14.559 | 12 + 3 × 0.853 (36f/6 + 36f/6 + 18e/6 × 0.853) | yes |
| B-01 | formula weight 2468.6 and 2437.2 | 2468.6; 2437.2 | n × 138.905 + 8 × 12.011 + 25 × 14.007 | yes |
| B-01 | density 6.317 and 6.237 g/cm3 | 6.317; 6.237 | 6 M / (N_A × 3893.6 Å3) | yes |
| B-01 | La3 occupancy 7/9, about 25 standard uncertainties | 0.778; 25 | (0.853 − 0.7778)/0.003 | yes |
| B-01, B-02 | excess charge +0.68 | +0.68 | 3 × 14.559 − (8 × 5 + 3) | yes |
| B-04 | C1–N 1.372, 1.389, 1.404 Å; C2–N 1.374 Å; angle sums 359.9°, 359.7° | same | from Table S1 with the Table 1 cell and R-3c operations | yes |
| D-02 | area ratio about 2; 81:48 = 1.7 | about 2; 1.69 | width × height read from Fig. 8 | yes (approximate) |
| E-01 | 11 % | 11.0 % | 460/4184 | yes |
| E-03 | 6.1 % and 3.9 % mass loss | 6.13 %; 3.92 % | 5.333 × 28.014 / 2437.2; × (3 × 2437.2)/11428 | yes |
| E-06 | about 650 K | 657 K | 460/0.7 (assumed heat capacity) | yes |

## 3. Quotations

All 33 claim texts were matched against `paper_raw.txt`: 27 exactly and 6 only as words (A-03, A-04, B-01, B-03, B-08, C-04), which differ by subscripts, spacing and symbols. B-01 (Critical) was compared with the rendered page 3 and is verbatim. B-03 had lost the overbar of the space group (R3̄c) in extraction and was corrected. A-03, A-04, B-08 and C-04 carry no Critical or Major finding and were not all compared by hand. The absence of the Figure 5 graphic was confirmed on the rendered page 4.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | La14.33 is what electroneutrality requires and what the reagent ratio targets (p. 3, p. 7); the deficiency is refined; the occupancy may carry a systematic error, and a La-deficient compound exists either way. | yes, in I-1 and the B-01 alternatives | none; stays Critical. The paper's refinement, formula weight and density give 14.56, and no passage reconciles them. The stated amount has no narrower form of its own; the deficiency itself is judged separately (B-09, Supported). | — |
| B-02 | The sentence says neutrality is reached by a "slight deficiency", which is qualitatively right. | yes, strongest reading | none; stays Major. The refined deficiency does not give neutrality (+0.68). | — |
| D-01 | Only "additional support" is claimed; identity rests on diffraction; single 7Li and 23Na lines argue against alkali in the compound; p. 5 states the poor signal-to-noise. | partly | answered with evidence (alkali point added to D-01 and I-2); stays Major. It is a headline claim that holds only in a narrower form, which the rubric rates Major; the stated noise limit does not cover assignment by elimination. | — |
| D-03 | The line is absent from the La2O2CN2 reference, and p. 5 states the poor signal-to-noise. | yes, in the D-03 block | none; stays Major. Unidentified carbon-bearing material is present, no shift is calculated, and D-01 and D-05 rest on this line. | — |
| E-01 | The ignition temperature and energy are stated in the text, and the product is shown by diffraction. | yes | none; stays Major. The formation analysis named in the abstract has no visible data. | — |
| E-06 | The mechanism is hedged ("most likely") and left to future work. | no | severity lowered, Major to Minor | p. 7, Conclusion: "most likely through the formation of a molten state" and "Future studies will show whether the formation or intentional introduction of a melt is a beneficial strategy". The paper states the limit; synthesis, structure and composition findings do not depend on it, and no claim is blocked by it. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 severity overstated for a hedged proposal the paper leaves open | Major to Minor; I-4 moved to section 4 of the synthesis | group_E.md, 06_synthesis.md, claims.json | E-06 | no (severity only) |
| 2 | Space group written R3c in the B-03 claim text | R3̄c | 02_claims_registry.md, group_B.md, claims.json | B-03 | no |
| 3 | "LaF-free by-products" (the by-products contain La) | by-products named | group_A.md | A-01 | no |
| 4 | D-01 said 7Li and 23Na speak only to by-products, and "no Li or Na in another phase" | they argue against alkali in the La compound | group_D.md, 06_synthesis.md | D-01 | no |
| 5 | Quotations for C-006 and C-007 did not show the values relied on; C-002 quotation stopped before the value | replaced or completed | citations.json | C-02, D-02, B-04, B-06 | no |
| 6 | Statements resting on unread sources not marked where made; unclear note on checklist sources | marked; note reworded | 06_synthesis.md | B-06, B-07 | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (the CN4 nature of reference 40, B-06, also stated by the paper itself); C-005 (the mixed-valence description of Ce15(BN3)8N, B-08; the published Ce structure behind B-07). No Critical or Major finding and no Contradicted verdict rests on either.
