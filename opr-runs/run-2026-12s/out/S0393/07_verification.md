# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Zhao et al. 2024 ([26]) | metadata | could not open | — | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

The recorded quotations of C-001 to C-004 were matched against the fetched texts. C-005 and C-006 were checked from the recorded abstract quotations, not reopened. The record lookup matched all seven records (C-003 on a second run, after an HTTP 429). C-006's title was compared by hand (formula markup in the record). The other paper references listed in the Phase 1 triage were record-checked only there and support no statement of the review.

## 2. Numbers

Values were rechecked against 300 dpi renders of pp. 14-17.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 2.2 to 2.8 | 2.24, 2.52, 2.79 | 112/50, 106/42, 106/38 | yes |
| A-03 | 2.5 to 2.8 at Ni 3 nm | 2.5 to 2.8 | 106/42, 115/44, 110/42 | yes |
| A-03, I-1 | 1.1 in Fig 3b | 1.11 | 31/28 | yes |
| A-03, I-1 | about 3.7; optimum ratios 2.6 and 3.7 | 3.74; 2.57, 3.74 | 71/19; 72/28 | yes |
| A-03 | above 10 at Ni 1 nm | ≥14 | 72/≤5 (reference trace flat) | yes |
| C-06 | legend samples match Fig 3b | 66 and 16 in both | Fig 3b at Ni 1.5 nm, Fig 3e at Pt 3 nm | yes |
| D-06, D-07 | 47 % of excess, 1.8×, 28 % drop | 47-48 %, 1.8, 28 % | (106−76)/64; 76/42; 30/106 (bar reads 75-76) | yes |
| D-07 (added here) | 26 % drop, Cu on glass | 26 % | (42−31)/42 | yes |
| D-04 | 2.6×, 1.24×, 0.74× | 2.62, 1.24, 0.74 | 110/42, 52/42, 31/42 | yes |
| D-12 | Fe/Pt 2.6× Ni/Pt | 2.64 | 111/42 | yes |
| C-04 | λ/4n about 100 nm | 100 nm | 800/(4×2) | yes |

## 3. Quotations

All 36 claim texts were matched by script: 29 exact, 2 as words only (D-05, E-01: intervening page numbers), 5 not found (B-03, C-01, D-08, F-03, F-04). The five were compared by hand with the text; each is verbatim and differs only by a line-end hyphen in the extraction. Locations of the Critical/Major claims checked. The synthesis heading "Direct contact is required" was not the paper's wording; it was reworded without quotation marks.

## 4. Consistency

No disagreement between scrutiny blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks and the synthesis table updated to match.

## 5. Defence pass

Ratings are those after this pass.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | "Up to 2.8" refers to matched or optimum stacks and agrees with Figs 1, 2, 4; larger ratios at near-zero reference only understate it | partly | answered with evidence in I-1; Major kept, since Fig 3b reads 1.1 for the nominal reference pair and there are no replicates | — |
| C-01 | The next sentence confines the gain to thin Ni | no | severity lowered Major → Minor | p6, "This enhancement is more pronounced in the thin-Ni regime": the conclusion drawn is the thin-Ni one, which Fig 3b supports (C-02) |
| C-03 | "Modifies the near-interface region" includes growth and magnetic changes, which the paper names | no | severity lowered Major → Minor | p4, "This interface may affect Ni growth, interfacial magnetic order": the claim does not exclude these; p6, Fig 2d supports the interface location (C-04) |
| C-06 | A labelling slip; saturation makes 4 or 40 nm ZnO immaterial, and the trend stands | partly | severity lowered Major → Minor | p16 legends of Fig 3d,e agree with Fig 3b at Ni 1.5 nm, and p6, Fig 2d is saturated: corrected labels leave C-05 and C-07 standing |
| D-03 | The wording is hedged and the data are in S6 | yes | none; the growth-quality part of D-08 rests on it | — |
| D-05 | The mechanism these trends support is only "possible" | no | severity lowered Major → Minor | Abstract, "possibly involving oxygen-related defects": no conclusion depends on the trends as established |
| D-06 | 76 is nearer the reference than a large gain would be | yes | none; 76 against 42 is 1.8× | — |
| D-07 | Cu clearly lowers the signal, showing short range | partly | confidence High → Medium; the Cu-underlayer comparison added, which weakens the reply; the short-range conclusion survives through C-04 | — |
| D-08 | ZnO-thickness saturation, Al2O3, Cu and Fe exclude the simple origins | yes | none | — |
| D-09 | The sentence may mean only that ZnO raises the signal in both orders; S5 not seen | yes | none; the figure is needed | — |
| D-12 | Worded as "suggests" and "may" | no | severity lowered Major → Minor | p8, "The Ni selectivity suggests": a hedged interpretation; a caveat on magnetic or growth state leaves the observed selectivity (D-11) standing |
| E-01 | Bulk ZnO optics is excluded and the signal is odd in field | yes | none; neither fixes pump absorption or impedance | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Five severities were above the rubric's test | Major → Minor | group_C.md, group_D.md, 06_synthesis.md, claims.json | C-01, C-03, C-06, D-05, D-12 | no (severity) |
| 2 | D-07 treated "contact contributes" as shown, though Cu alone lowers the signal by a similar fraction | Narrower statement and summary reworded; confidence Medium | group_D.md, 06_synthesis.md, claims.json | D-07 | no (confidence) |
| 3 | Synthesis main problems followed the old ratings; one quotation mark around non-verbatim wording | Sections 3, 4 and 8 rewritten to match | 06_synthesis.md | — | no |
| 4 | A-03 text in synthesis did not give the reading under which "up to 2.8" holds | Added the Figs 1, 2, 4 and optimum-to-optimum ratios | 06_synthesis.md | A-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 ([26]), one of the two references the paper gives for F-04; the review's Supported verdict on F-04 rests on established properties of ZnO and on C-002 for part, and says [26] was not reached.
