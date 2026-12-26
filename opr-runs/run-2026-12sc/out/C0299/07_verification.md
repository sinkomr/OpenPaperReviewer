# Verification log

Done in a fresh context: yes
Web access: yes (record lookup run in this phase; sources read from the copies downloaded in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Eremets et al., arXiv:2201.05137v1 | full_text | error (two attached wordings) | unsupported | patched: "stated noise floor" (B-02, checklist P-12) and "model-labelled" (methods Topic 2) removed; other uses hold |

Valid: C-001, C-002, C-003 (3 sources). The record lookup (`verify_citations.py`) matched all 4 records. For C-001, the text, Table S2, Table S4 and the fcc Te cell of Table S1 were compared with the review's statements. The recorded quotations of C-002 and C-003 were found in the copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-02 | residual 1.4 % | 1.4 % | 0.0015 / 0.105 | yes |
| I-1, B-03 | drop of 43 % by 80 K | 43 % | (0.105 - 0.060) / 0.105 | yes |
| I-1, B-04 | 4.5 K/T | 4.48 K/T | (91 - 69.5) / 4.8 | yes |
| I-2, C-02 | 3.5 % | 3.5 % | (0.487 - 0.470) / 0.487 | yes (3.2 % if taken from 0.4855 Ω at 82 K) |
| I-3, E-01 | reflections 13.46, 13.76, 19.29, 23.95°; (002) 27.1° | 13.46, 13.76, 19.29, 23.95, 27.11° | Bragg law, a = 2.9876, c = 2.6448 Å, λ = 0.6199 Å | yes |
| E-01 | d = 2.85, 1.98, 1.44 Å | 2.847, 1.981, 1.443 | λ / (2 sin θ) | yes |
| I-3, E-01 | I(100)/I(001) about 3 | 2.87 | 6 × LP(13.76°) / (2 × LP(13.46°)) | yes |
| E-03 | +1.5 %, -1.5 %, volume +1.4 % | +1.48 %, -1.53 %, +1.40 % | 20.444 / 20.161 Å³ | yes |
| D-01, D-06 | 0.22 and 0.315 T/K | 0.220, 0.315 | least squares on the points read | yes |
| D-02, D-03, D-05 | 13.8 T; 11.5 T; 169 T | 13.81; 11.52; 169.3 | as written in the blocks | yes |
| D-04 | 54 Å; 49 Å | 54.2; 48.8 | sqrt(Φ0 / 2πHc2) | yes |
| A-01 | 13.96 Å³; excess 6.5 Å³ | 13.96; 6.48 | 3.8226³ / 4; 20.44 - 13.96 | yes |

Figure values behind Major findings were checked on the images of Figs. 1, 2, 4 and 5.

## 3. Quotations

All 28 claim texts were matched mechanically with the paper's text (`build_claims.py --paper`): 28 exact. The short quotations "Based on structural predictions", "exclude", "preliminary", "likely" and "likely responsible" are in the paper where stated. The listing-abstract wording ("diacovery") is on the saved abstract page.

## 4. Consistency

No differences found before the changes below. `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | The claim rests on field suppression together with resistance falling almost to zero, not on field dependence alone; Cell #2 reaches zero | no: the block argued against field dependence alone | severity lowered to Minor; reasoning rewritten | Results, Fig. 1 ("approaches zero ... suppressed by applied magnetic field") and Fig. 2 lower inset: superconductivity in the drops survives; only "exclude" is too strong. The 91 K step is carried by B-04, still Major |
| B-04 (Major) | Steps are common in inhomogeneous samples and the onset then defines Tc [C-004]; field shift; theory expects about 91 K | partly | answered with evidence; verdict and severity kept | — |
| C-02 (Major) | An onset is read where superconductivity first emerges [C-004]; the feature moves with field (Fig. 4a) | partly | answered with evidence; severity kept (the pressure trend and slope discussion take 82 K as this sample's Tc); confidence High to Medium, as experts might weigh it differently | — |
| E-01 (Major) | Results call the XRD "preliminary"; four reflections match | no ("preliminary" was omitted) | answered: the Conclusion says the XRD "reveal[s] the presence" without the caveat; severity kept | — |
| E-04 (Major) | Body says "Based on structural predictions" for Fig. 5b | yes, in part | answered: the Abstract attributes the cages and H2 units to XRD; severity kept | — |
| E-05 (Major) | Results and Conclusion say "likely"; XRD "preliminary"; R-3m is still TeH4 | no (hedges omitted) | answered: the Abstract says "is assigned" without them, and XRD is on another cell at another pressure; severity kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 was judged to misstate ref. 38's stability range. The source has the three stoichiometries up to 250 GPa (HTe3 only above 260 GPa); the 234 GPa change keeps the TeH4 stoichiometry | E-06 rewritten; ref. 38 citation verdict "Supports in part" to "Supports"; synthesis sections 2, 4, 6 and Appendix A | group_E.md, ref_38.md, 06_synthesis.md, claims.json | E-06 | yes: Partially Supported (Minor) to Supported |
| 2 | B-03 rated Major on an objection to field dependence alone | Severity Minor; moved from I-1 to section 4 | group_B.md, 06_synthesis.md, claims.json | B-03 | no (severity only) |
| 3 | C-02 confidence High | Medium; authors' reply added | group_C.md, 06_synthesis.md, claims.json | C-02 | no |
| 4 | The paper's caveats ("preliminary", "likely") were not reported | Added with why they do not lower severity | group_E.md, 06_synthesis.md | E-01, E-04, E-05 | no |
| 5 | B-04 and I-1 did not answer the onset argument | Reply added | group_B.md, 06_synthesis.md | B-04 | no |
| 6 | Wording attributed to C-004 that it does not contain | Removed; citation status "corrected" | group_B.md, 05_methods.md, 01_checklist_and_references.md, citations.json, 06_synthesis.md | B-02 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the removed C-004 wordings.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the sources in `citations.json`. Refs. 13 and 18 of the paper were not read and the review rests no statement on their content. The priority statements (F-01, F-02) rest on a limited search.
