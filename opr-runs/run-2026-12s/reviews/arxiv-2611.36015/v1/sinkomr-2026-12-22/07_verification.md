# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Sung et al. (arXiv:1804.00116) | full_text | error | unsupported | The source calls its Sn-flux growth self flux, so the paper's 'Self-flux' label for [19] is not wrong. Statement removed from C-04 and the [19] note; verdict stands on the [14] label |
| C-003 | Li et al. (arXiv:1612.06128) | full_text | error | unsupported | Attribution in E-02 (AHE far exceeding magnetisation scaling) not found; removed from E-02, which now rests on the paper |
| C-008 | Nakatsuji et al., Nature 527, 212 | metadata | could not open | — | Stays unverified; no verdict rests on its content |

Valid: C-001, C-004, C-005, C-006, C-007 (5 sources). Records of all eight entries matched in the record lookup. C-005 and C-006 were checked against their abstracts.

Record checks on the paper's reference list were repeated by Crossref bibliographic search. The results for [23] and [29] are unrelated works; [29] resolves on arXiv. The wording in phase 1 was corrected to say this.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-13 | slopes -5.6, -1.9 muOhm cm/T; n = 1.1e20, 3.3e20 | -5.1, -1.8; 1.2e20, 3.5e20 | Fig. S7 fit lines; n = 1/(e slope) | no, corrected |
| C-13 | ordinary slope 0.031 at n = 2e22 | 0.031 | 1/(2e28 x 1.602e-19) ohm m/T | yes |
| C-13 | n ratio 2.9 (200 K to 100 K) | 2.9 | 3.528/1.218 | yes |
| C-01 | 6.0, 5.2, 3.6-7.7, 22 | 6.0, 5.2, 3.6-7.7, 22.5 | 504/84; 434/84; 300/84, 650/84; 450/20 | yes |
| A-01, B-03 | occupancy 102.7 % | 102.7 | 3.02/0.98/3 | yes |
| A-02 | B Cr difference 5.2 combined sigma | 5.2 | 1.258/0.240 | yes |
| A-02 | A Mn 1.50 vs 0.27; E Mn 1.95 vs 0.48 | same | quadrature of Tables S1, S2 errors | yes |
| C-10 | shift +0.015 T | +0.015 | (0.135-0.105)/2 | yes |

## 3. Quotations

All 41 claim texts were matched by script: 38 exact, 1 as words only (B-05), 2 not found (A-03, D-04). The three were checked by hand against the text and are verbatim apart from line-break hyphenation. Short quotations in D-02 were checked against pp. 2 and 6 and the Fig. 5 caption.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and claims.json after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | Fig. S5c shows a remanent c-axis moment at 5 K, not allowed in Cmc'm' | no | answered with evidence; verdict and severity kept | — (5 K is below TSG; p. 4 and p. 6 give the zero-field state at 125 K as IT-AFM) |
| A-01 | Body says 'near perfect'; exclusion rule disclosed | partly | answered in block; Major kept (headline rule: narrower form stands) | — |
| C-01 | 'x ≈ 0.04' covers both low-doped crystals; most literature is 300-700 Oe | partly | answered; Major kept | — |
| C-02 | 20 Oe is below every plotted value | yes | wording on x = 0.04 softened; Major kept | — |
| C-03 | 80 Oe is in Fig. 3c under [21]; only the citation is wrong | no | severity lowered Major to Minor | Fig. 3c (80 Oe at [21], 450 Oe at [14]): correcting the reference number leaves the smallest literature value and the record comparison as they were |
| C-13 | Note 4 states that the single-band model breaks down; the density is in neither abstract nor conclusion | partly | severity lowered Major to Minor; confidence High to Medium | Supplementary Note 4 (non-linearity implies breakdown of the single-band approximation) and the Conclusion, which does not use the density; the headline conclusions stand without it |
| D-03 | Fig. S5c shows a c-axis remanence | no | added to block; Major kept, since canting itself is not observed | — |
| E-01 | Doping changes Bc and rho_H | yes | reply added; Major kept | — |
| E-06 | Smaller switching fields favour low-power use | yes | none; no passage measures dissipation | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 5 K c-axis remanence (Fig. S5c) not considered | Added and weighed | group_D, synthesis | D-02, D-03, D-07 | no |
| 2 | [19] 'Self-flux' label called wrong | Removed | group_C, ref_19, citations.json | C-04 | no |
| 3 | Unsupported attribution to Li et al. | Removed | group_E, citations.json | E-02 | no |
| 4 | Fig. S7 slopes and resulting densities misread | Re-read and recomputed; noted that an M-proportional term of the observed sign does not give a negative slope | group_C, methods, synthesis | C-13 | no |
| 5 | C-13 and C-03 severities | Major to Minor; moved to section 4 of the synthesis | group_C, synthesis | C-03, C-13 | severity only |
| 6 | 'more than ten times below some benchmarks' understated and omitted the Bi-flux point | Reworded | group_C | C-01, C-02 | no |
| 7 | Source id C-009 in C-03 did not exist | C-008 | group_C | C-03 | no |
| 8 | Reference-check statement overclaimed | Reworded | 01_checklist_and_references, ref_29 | — | no |
| 9 | Authors' own hypotheses and replies not noted | Added | group_A, group_E | A-01, E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Nature 2015 article). No statement relies on its content; what it reports is taken from the paper's Fig. 3c and from C-002, and is marked as not opened.
