# Verification log

Done in a fresh context: yes
Web access: yes (partial: some publisher hosts are blocked by this run's network; refusals were not worked around)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Nicholas 2006 | none | could not open | — | stays unverified; step formula and staircase practice marked as reconstruction and judgement |
| C-006 | Oberwinkler 2016 | metadata | could not open (not attempted beyond the record) | — | added to the table, unverified; no Major finding rests on it |
| C-007 | Britton and Wilkinson 2012 | metadata | could not open (not attempted beyond the record) | — | added, unverified; record differs only in the form of the first author's name |
| C-008 | Liu and Dunne 2021 | metadata | could not open (not attempted beyond the record) | — | added, unverified |
| C-009 | Le Biavant et al. 2002 | metadata | could not open (not attempted beyond the record) | — | added, unverified; name written as in the record |

Valid: C-001, C-002, C-003, C-004 (4 sources). Records matched by `verify_citations.py`; C-007 and C-009 (before the name was corrected for C-009) were flagged on the first author only. The abstracts of C-001, C-002 and C-004 were re-read through OpenAlex and contain the recorded quotations; C-001 also states R = 0.5. The C-003 quotation was found in the text of the preprint saved in Phase 4. Publisher full text of C-001 and C-002 was not reached, as recorded in Phase 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | 459 and 375 MPa net; 72%, 39% | same | 881/1.92 = 458.9; 720/1.92 = 375; /640, /970 | yes |
| B-02 step reconstruction | ds about 61 MPa (Ti-407), 48 (Ti-64) | same | 924 − ds(1 − 0.29) = 881 gives 60.6; 986 − ds(1 − 0.04) = 926 gives 62.5 (= 32 MPa net × 1.92); 768 − 48(1 − 0.01) = 720.5 | yes |
| Topic 1, other R | 61 and 25-28 MPa | same | 678 − 0.87 ds = 624: 62; 600 − 0.40 ds = 590: 25; 580 − 0.64 ds = 562: 28; 400 − 0.69 ds = 383: 25 | yes |
| B-02 fresh specimens | 816 MPa: 425 MPa net, 66% | same | 816/1.92 = 425; /640 = 66.4% | yes |
| B-05 | 61% | 60.8% | 590/970 | yes |
| B-06 | 0.78-0.82, 0.73, 0.71 | same | P = 1/(1/(4×562) + 3/(4×1689)) = 1125; 1019 for Ti-64 | yes |
| B-10 | factor 10.5 | same | 58.6/5.6 | yes |
| D-02 | 166 | 166 | 49/0.295 | yes |
| E-01 | g.B = 12 | 12 | (0,1,−1,2)·(−2,4,−2,3) = 4 + 2 + 6 | yes |
| Synthesis, Sec. 4 | 34.7 h | 34.7 h | 10^7/80/3600 | yes |

Figure readings re-checked on new renders: Fig. 1a,b (equiaxed grains visibly larger in the panel labelled Ti-407); Fig. 3 (R = −1 and 0.5 points at Table 3 failure stresses; R = 1 at about 1655 and 2205 MPa); Fig. 10c, colours matched to the colour bar (grain at the arrow about 0.31-0.32, pale blue about 0.15-0.18, pale yellow about 0.27-0.29, red-brown about 0.38-0.41 before shading); Fig. 6b (the 105 nm step has two risers).

Table 3 reading checked against the text: stresses, cycles and step or clean labels are as the review states. The 615 MPa entry is marked as using the geometry of [13]; B-04 now says so.

## 3. Quotations

All 42 claim texts were matched by `build_claims.py`: 40 exactly, C-02 and E-03 as words only; both were compared by hand and are verbatim. E-07 and F-02 were verbatim but had dropped the authors' hedge ("It is suggested, then, that"; "This would suggest, then, that"); both now include it.

## 4. Consistency

No difference between scrutiny blocks and the synthesis table was found before the changes below; `claims.json` was then built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Sec. 3 says "broadly equivalent in type" and states the grain and lath differences | no | answered with evidence | — |
| A-03 | A table assignment error that no conclusion uses | no | severity lowered | Sec. 3 (equivalence "in type"; grain-size aside hedged "probably") and Conclusions 1-5, none of which uses grain size: the headline claims stand once the values are corrected |
| B-01 | Two named forgings, every result listed, consistent with [26] | partly | answered with evidence | — |
| B-02 | A published step method, fresh results listed, scatter expected | partly | answered with evidence | — |
| B-03 | "Nominal" stated, relaxation expected, fresh specimens lasted millions of cycles | partly | answered with evidence | — |
| D-03 | Initiating grains show the same contrast; Fig. 6e shows cross-slip | partly | answered with evidence | — |
| E-07 | Offered only as a suggestion, and TEM called local | no | severity lowered | Sec. 3.4 ("It is suggested"; "it relies on a highly local observation") and Conclusions 1-5, none of which mentions boundary stress: they stand with a caveat |
| F-01 | Worded "can be explained"; planarity is shown | partly | answered with evidence | — |
| F-02 | Hedged "would suggest"; not repeated in the conclusions | no | answered with evidence; kept Major as the discussion's stated cause, which lacks the evidence | — |
| F-03 | The abstract claims only poor orientation for prism slip; uniaxial caveat stated | partly | answered with evidence | — |
| F-04 | Factors are a proxy for orientation; neighbours are clearly lower | partly | answered with evidence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 rated Major although correcting it leaves every conclusion standing | Minor; synthesis problem I-3 retitled, A-03 moved to minor points | group_A, 06, claims.json | A-03 | no (severity) |
| 2 | E-07 rated Major although hedged and unused by any conclusion; hedge missing from quotation | Minor; quotation extended; former I-6 moved to minor points, I-7 renumbered I-6 | group_E, 02, 06, claims.json | E-07 | no (severity) |
| 3 | F-02 quotation dropped the hedge | extended | group_F, 02, claims.json | F-02 | no |
| 4 | Gao comparison omitted that its lives also match or exceed the Ti-407 ones | added | group_B, 06, ref_13 | B-01 | no |
| 5 | "Ti-407 lasted longer at equal or higher stress" does not hold for the 986 MPa final step (0.4 million) | reworded | group_B, 06 | B-01 | no |
| 6 | 10^7 bound from single fresh specimens stated without its limit; only engineering maximum stress given | scatter noted; true stress added | group_B, 06 | B-02, B-03 | no |
| 7 | Conclusion 2 names prismatic <a> dislocations for tensile foils that analyse basal slip: not noted | added | group_D, 06 | D-03 | no |
| 8 | Fig. 10c neighbour range given as 0.2-0.45 | about 0.15-0.45 | group_F, 06 | F-04 | no |
| 9 | 615 MPa result not tied to [13] as the figure caption does | stated | group_B | B-04 | no |
| 10 | [27], [38], [44], [45] cited but missing from the citations table | added as unverified | citations.json, 06 | B-06, E-07, F-03, F-06 | no |
| 11 | Methods wording "failed below the interpolated strengths" did not fit the 924 MPa specimen | reworded | 05 | B-02 | no |
| 12 | Synthesis said the first three tests settle the Major findings | corrected | 06 | F-01, F-03, F-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (step interpolation formula and staircase practice, B-02 and Topic 1); C-006 (mean-stress dip literature, B-06); C-007 (boundary stress literature, E-07); C-008 and C-009 (macrozone literature, F-03 and F-06). C-001 and C-002 were read as abstracts only.
