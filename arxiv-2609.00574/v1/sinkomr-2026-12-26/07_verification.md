# Verification log

Done in a fresh context: yes
Web access: yes (publisher page and file host of the paper refused access and were not retried)

## 1. Sources

No cited source was found in error. Could not open, or record only:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Zhang and Greenblatt 1995 ([47]) | metadata | could not open | n/a | kept unverified; A-02 rests on C-012 |
| C-015 | Olafsen et al. 2000 ([54]) | metadata | could not open | n/a | kept unverified; used in A-13 (Nd point); the Nd angle also enters the B-03 estimate |
| C-022 | Published version of the paper | metadata | could not open | n/a | kept unverified |
| C-023, C-024 | [13], [14] | metadata | could not open (not opened) | n/a | added to the table; no verdict rests on them |
| C-025, C-026 | Corrections to [22], [24] | metadata | record only | n/a | added; records and "correction" relations confirmed at Crossref |
| C-027 | SSRN preprint of the paper | metadata | record only | n/a | added; not opened |

Valid: C-001 to C-012, C-014, C-016 to C-021 (19 sources). Records: `verify_citations.py` reported all 22 original entries as matching; titles with markup were compared by eye. Recorded quotations were matched against the Phase 4 copies; C-001, C-002 and C-014 against the OpenAlex abstracts, fetched again. C-004, C-005, C-006, C-009, C-010, C-012, which Major findings or the B-03 and D-01 numbers use, were searched in the copies for the specific statements.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, Sec. 4 | 200, 183, 173, 154, 137 K | same within 5 K | Fig. 3a re-rendered at 300 dpi; e.g. 4.6 GPa crossing near 201 K | yes |
| D-01, Sec. 4 | transition near 80 or 50 GPa | 80; 51 | 35+(21/4.2)(161.4−152.4); 35+(21/7.5)(158.1−152.4) | yes |
| A-06, A-07 | 152.4°; 151.1, 156.6, 158.8° | same | from Table 1 cell, coordinates and Pbca operations | yes |
| B-03 | ≈177 K | 177.3 K | slope 23.4/0.01234 = 1896 K; 162+1896×0.00809 | yes |
| B-04 | about 260 and 70 times | 258; 67 | 0.4/0.00155; 0.4/0.00596 | yes |
| B-08 | C≈12.6, θ≈−950 K, μeff≈10, expected 4 | 12.6; −953; 10.0; 4.1 | C=120/9.5; θ=300−99.2C; √(8C); √(4×0.85²+2.8²+2×1.73²) | yes |
| B-09 | 2.33×10³ emu/mol | 2332 | 19.5×119.6 | yes |
| C-02 | 6.6 and 2.2 | 6.6; 2.2 | 455/69; 44/20 | yes |

## 3. Quotations

All 44 claim texts were matched mechanically: 36 exact, 7 as words only (A-05, B-04, C-01, D-02, E-01, E-03, E-06; symbols), 1 not found (F-02). F-02 was checked by hand: verbatim in Sec. 3, p. 12, where a page number splits "ambient-pressure".

## 4. Consistency

Before the changes below, `build_claims.py` reported no block problems. `claims.json` was built from the registry and the blocks. The synthesis tables were updated for C-03, D-01 and D-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | The kink matches La, Pr and Nd; p. 7 calls it "DW like" | yes, I-1; the abstract and Sec. 3 say "confirm" without the hedge | none | — |
| C-03 (Major) | The anomaly ends well below the ambient value and fades | no: the review said suppression relative to ambient was not shown, yet its own readings give 154 and 137 K against 180 K | verdict raised to Supported, severity removed; low-pressure offset kept as a caveat | Fig. 3a guidelines at 13.8 and 18.2 GPa against Fig. 2a; p. 8 claims an anomaly that becomes almost invisible |
| D-01 (Major) | Worded as "may"; the paper asks for work at higher pressure and notes homogeneity | no | verdict raised to Supported, severity removed, confidence Medium | Sec. 3, p. 12 ("may account"); Sec. 2, p. 9 (higher pressure expected, further diffraction and transport needed, homogeneity crucial). The claim is a possibility that the La–Pr trend supports; untested alternatives do not contradict it |
| D-02 (Major) | One sentence in a structural description; the conclusions hedge | no | severity lowered to Minor, verdict unchanged | Sec. 3, p. 12 and pp. 9–10; correcting the sentence leaves every conclusion standing |
| F-03 (Major) | "Suggest"; earlier work shows Tc rising with smaller ions | partly | answered with evidence; kept Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 finding overstated (see defence pass) | Supported; synthesis rewritten | group_C.md, 06_synthesis.md | C-03 | yes: Partially Supported/Major to Supported |
| 2 | D-01 finding did not allow for the hedge | Supported; synthesis rewritten | group_D.md, 06_synthesis.md | D-01 | yes: Partially Supported/Major to Supported |
| 3 | D-02 rated Major | Minor | group_D.md, 06_synthesis.md | D-02 | severity only |
| 4 | F-03 did not address the earlier Tc trend | Answer added | group_F.md, 06_synthesis.md | F-03 | no |
| 5 | B-02 omitted the 147.5 K Bmab La transition (range given as 135–140 K) | Added; range 135–148 K | group_B.md | B-02 | no |
| 6 | Norman's theory paper called "review-style" | Reworded | group_A.md | A-02 | no |
| 7 | C-009 and C-011 quotations did not state the point relied on | Replaced with passages from the same copies | citations.json | B-01, B-07 | no |
| 8 | [13], [14], two correction notices and the SSRN preprint were not in the citations table | Added as C-023 to C-027 | citations.json, 06_synthesis.md | B-07 | no |
| 9 | "68 of 69 reference records with identifiers" miscounted | 68 of 69 have identifiers; all 68 matched | 06_synthesis.md | none | no |
| 10 | Appendix B printed "et al. et al." and "A. L. Spek et al." | Rebuilt | 06_synthesis.md | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-013 ([47], A-02 and the reference list); C-015 ([54], the Nd angle in A-13 and in the B-03 estimate); C-022 (publication details); C-023 and C-024 ([13], [14], noted as not opened in B-07); C-025 and C-026 (correction notices on [22], [24]); C-027 (SSRN preprint). No Critical or Major finding rests on any of them.

Not verified: supplementary material, the published version, CSD 2479415, and the textbook free-ion moments used in B-08. The Sec. 2 statements on [22] and [24] were checked at record level only.
