# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run; source text checked against the copies fetched earlier in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Guo et al., Ceramics International (2020) | metadata | could not open | — | kept as unverified; no verdict rests on it (D-06 is Cannot Evaluate) |
| C-007 | Yan et al., Appl. Phys. Lett. (2012) | metadata | could not open | — | kept as unverified; E-01 rests on C-005 |
| C-009 | Shih et al., Appl. Surf. Sci. (1997) | none | could not open | — | kept as unverified; E-02 rests on C-008 |

Valid: C-001, C-002, C-003, C-005, C-006, C-008, C-010, C-011 (8 sources). The record lookup matched all 10 entries that carry an identifier; C-009 has none. Recorded quotations were found in the fetched text by mechanical match, except C-005 and C-011 (two-column layout), which were read in the text by hand. The statements attached to C-002, C-005 and C-008 were read in context.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | 6.8e14 Zn, 6.2e14 Mg per cm² per cycle; ratio 1.09 | 6.8e14, 6.2e14; 1.09 | GPC × density / molar mass × N_A | yes |
| A-03 | 52 %, 35 %, 6.4 % Zn at 1:1, 1:2, 1:16 | 52.2, 35.3, 6.4 | n_Zn z / (n_Zn z + n_Mg m) | yes |
| A-04 | Eq. 2 at 1:1: 57 % (55-59 %) | 56.9 (55.2-58.6) | 1.65/(1.65+1.25); range of stated rates | yes |
| A-04, synthesis | relative gap at 1:16 "about 80 %" | about 100 % | 6.4/3.2 − 1; Fig. 1b's 184 % implies a measured value near 3.2 % | no, corrected |
| F-09, I-1 | R ≈ 5.6/σ Ω; 0.06 Ω at 100; 6e-7 for 10 MΩ | 5.6/σ; 0.056; 5.6e-7 | L/(σ A f), L = 1.2 mm, f = 4t/d × 0.65 | yes |
| F-04 | 250-450 times | 250-440 | 15/0.06; 22/0.05 | yes |
| F-05 | 5.4 decades; 19-34 % | 5.4; 19-34 % | log10(1.5e4/0.06); (3.44, 3.88)/2.9 − 1 | yes |
| B-06 | strain about −0.7 % with x0 = 4.2506 Å | about −0.8 % | (4.215 − 4.2506)/4.2506 | no, corrected |

Figure readings behind Major findings and Contradicted verdicts were checked on the page images (Figs. 1, 3, 6, 7, 8, 10, 11, 12).

## 3. Quotations

All 65 claim texts were matched against the paper text: 63 exact. B-13 (split by the Fig. 6 block at pp. 9-10) and F-09 (hyphenated line break, p. 15) were checked by hand and are verbatim.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the defence pass. After the changes below, `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The deficit is claimed for MgO-rich films, and there it survives a molar recalculation | partly | severity lowered Major → Minor | p. 5: "in MgO-rich films, the growth rate of ZnO tends to decrease"; the conclusion stands as written, and the "≤ 80 %" sentence and Fig. 1 need correction |
| A-04 | The stated trend (small gap at high Zn, large in MgO-rich films) is still true with a corrected curve | no | verdict Contradicted → Partially Supported; severity Major → Minor | p. 5 and Fig. 1a measured points: the trend and the MgO-rich conclusion survive; only the plotted magnitude is wrong |
| C-09 | The claim is about thickness: 16 cycles of MgO lets contacts through, 32 does not | partly | answer added; severity lowered Major → Minor | p. 15 Conclusion states no optimum period and no 32-cycle result; its high-high regime rests on the 16-cycle films (Fig. 12) |
| D-14 | Strain is offered only tentatively ("appears to play a role") | no | severity lowered Major → Minor | p. 13 wording and p. 15 Conclusion, which rests on composition and layering, not strain; no conclusion changes if the mechanism is dropped |
| E-01, E-02, E-03 | These are a speculative discussion ("may be attributed", "may have wider band gap"); no conclusion uses them | no | severity lowered Major → Minor; verdicts unchanged | pp. 13-14 hedged wording; p. 15 Conclusion does not mention strain or band gap |
| F-01 | The paper also says "single-material coatings", meaning its two constituents (p. 15) | yes, in I-2 (abstract and Conclusion say single-phase; the 1:1 film is single-phase) | none | — |
| F-03 | 3.4-3.9 is "relatively low" within the studied range (p. 14) | yes, in F-03 and I-2 | none | — |
| F-04 | Similar yields occur with very different conductivities | yes, credited in F-04 | wrong sentence on yields above 4.1 corrected | — |
| F-08 | "Promising" is prospective; maxima are not the yield at 30-200 eV, and conditioned yields are not shown | no | verdict Contradicted → Unsupported; confidence High → Medium; severity stays Major | p. 2 (multipacting impacts at 30-200 eV) and Fig. 10 (maxima only): the data do not show benefit, but do not by themselves disprove it |
| F-09 | A thin emission layer could sit on a separate resistive layer | yes, in F-09 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 judged the qualitative sentence Contradicted | Partially Supported, Minor | group_A, synthesis, claims.json | A-03, A-04 | yes (A-04) |
| 2 | Secondary-discussion findings rated Major | Minor; issues I-3 to I-5 moved to section 4 | group_A, C, D, E, synthesis, claims.json | A-03, C-09, D-14, E-01, E-02, E-03 | no |
| 3 | F-08 said the data contradict the outlook and that the films would raise multipacting risk | Unsupported; wording limited to maximum yields | group_F, synthesis, ref_11 | F-08 | yes |
| 4 | F-04 said yields above 4.1 occur only at long periods; MgO-rich series 1 films also exceed it | sentence restricted by series | group_F | F-04 | no |
| 5 | 1:16 relative gap and B-06 strain figure | 100 % and −0.8 % | group_A, group_B, synthesis | A-03, A-04, B-06 | no |
| 6 | ref_11 omitted the review's use of the source for F-08 and F-03 | added | ref_11 | F-08 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (the paper's MgO value of 6.2, D-06), C-007 (the paper's strain and band-gap statement as sourced, E-01) and C-009 (the paper's escape-depth statement as sourced, E-02). The review's own judgements on E-01 and E-02 rest on C-005 and C-008. The paper's other imported values (listed in Appendix C of the synthesis) were not checked.
