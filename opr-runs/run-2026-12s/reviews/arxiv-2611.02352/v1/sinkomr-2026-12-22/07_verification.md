# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Harwin et al., arXiv:1703.10494 | abstract | error | misattributed | synthesis table listed a fourth author who is not on the record; removed, journal added |
| C-008 | Clement et al., arXiv:1910.12929 | none | error | other | named as a checklist benchmark without being opened; mention removed |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). The quotations of C-001 to C-006 were matched mechanically against the downloaded texts; that of C-007 was compared with the arXiv abstract. Records: authors, venue and year checked by Crossref (C-002, C-003, C-006), OpenAlex (C-001, C-004, journal entry of C-007) and the arXiv listing (C-005, C-007).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | 4.9, 12, 44 %Rn | 4.9, 12.4, 44 %Rn | 0.180 (I_bias − I)/I mΩ, over 8.9 mΩ | yes |
| A-05 | 11, 39, 68 %Rn | 11.2, 39.4, 67.5 %Rn | same, over 6.4 mΩ | yes |
| A-11 | meander bands 0.52 mA; square 0.12 mA | 0.500 and 0.100 mA | vector rectangle width / tick spacing: 9.82/19.63; 2.02/20.22 | no; corrected, verdict stands |
| B-05, \|j\| maxima | 290, 95, 65, 54 A/m | 287, 94, 66, 54 A/m | tick positions on the colour bars of Fig. 2i–l | yes |
| B-05, ratios | I_TES 1 : 0.37 : 0.25 : 0.20; at 45 %Rn the ratio predicts 13 A/m | same | 287 × (0.22/5.0)/(1.0/1.0) ≈ 13; 54/13 ≈ 4 | yes |
| A-08 | corner current a quarter to a third of maximum | 0.3–0.4 (about 20–25 A/m) | colour matched against the colour bar, Fig. 2k, l | no; corrected |
| A-09 | AC ranges 1.4 to 0.1 and 4 to 0.2 mΦ0 | about 1.3 to 0.1 and 5 to 0.25 mΦ0 | colour-bar ends, Figs. S5a–d, S6a–d | no; corrected |

Also re-read: Fig. S7 caption says 10, 7, 5, 0 %Rn (A-10 confirmed). In Fig. 3a the central finger reaches the right bank, so there is no Mo there (D-03 confirmed). Fig. S5h shows organised loops from an image the caption calls mostly noise (B-09 confirmed).

## 3. Quotations

All 46 claim texts were matched by script: 40 exactly, 3 as words only (B-05, B-11, B-12), 3 not found (A-08, B-07, D-04). The six were compared by hand with the layout text and are verbatim; line breaks and two-column interleaving explain the misses.

## 4. Consistency

After the corrections, `claims.json` was rebuilt from the registry and blocks. The synthesis table rows for C-04, E-04 and E-09 were updated to match.

## 5. Defence pass

No finding is Critical or Major. The defence was therefore applied to the Partially Supported, Contradicted and Unsupported claims.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | the device is hysteretic, so the swing does not turn a superconducting device resistive | no | verdict raised to Supported | Fig. 3b up-sweep (superconducting to about 3.1 mA) and S4 (superconducting-branch sign at 0 %Rn): the path belongs to the zero-resistance state |
| E-09 | a hedged expectation that follows from the finite range of proximity coupling | no | verdict raised to Supported | p. 5 with Fig. 5; C-002, C-003 |
| E-04 | "largely" and "aspects of" hedge the sentence | partly | confidence lowered to Medium; verdict kept | — |
| D-02 | the edge line is narrow; weak screening gives a broad one (S11m–p) | no | answered in the block; wording corrected; verdict kept, no meander model | — |
| A-08 | the corner current is an inversion edge effect, not background | no | noted in the block; verdict kept, the claimed smallness is not shown either way | — |
| A-11 | the shading shows ± the value | yes | kept: S4 says the width indicates the peak-to-peak value | — |
| B-05 | "consistent with" refers to the monotonic fall | yes | none | — |
| B-09 | the AC flux shows the pinched shape, and the text notes limited signal-to-noise | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 assumed the AC swing reaches resistive states, ignoring hysteresis | Supported | group_C, synthesis, methods | C-04 | yes |
| 2 | E-09 judged untestable | Supported | group_E, synthesis | E-09 | yes |
| 3 | band widths read from raster (0.52, 0.12 mA) | 0.500, 0.100 mA | group_A, synthesis, extraction | A-11 | no |
| 4 | corner-current fraction; AC colour-bar ranges | 0.3–0.4; 1.3 to 0.1 and 5 to 0.25 mΦ0 | group_A, synthesis | A-08, A-09 | no |
| 5 | argument in D-02 did not address the narrowness of the edge line | rewritten | group_D | D-02 | no |
| 6 | E-04 confidence High for a judgement call | Medium | group_E, synthesis | E-04 | no |
| 7 | wrong author list for C-007 | corrected | citations, synthesis | E-04 | no |
| 8 | unopened benchmark source in P-9 | removed | checklist, citations, synthesis | none | no |
| 9 | verification line `partial` with every relied-on source opened | `all` | synthesis, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007 was read at abstract level. The paper's own background references are not sources of this review and were mostly checked by record only or not at all.
