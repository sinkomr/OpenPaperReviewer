# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Mazza et al., Adv. Funct. Mater. 2022 | full_text | error | unsupported | The parity-dependent component sign is adopted there from Zhao et al., not found independently. C-01 and ref_20 reworded, quotation replaced; status corrected |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008 (7 sources). All eight records match by DOI (verify_citations.py). All recorded quotations were matched against the downloaded texts. C-001 was also checked on the Fig. 3 page image (loop directions, ordinary Hall slope). All are arXiv versions.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, synthesis I-2 | 3.8, 4.7, 6.2, 6.9 SL | 3.82, 4.71, 6.18, 6.91 | 52, 64, 84, 94 Å / 13.6 Å (13.5 Å gives 3.85, 4.74, 6.22, 6.96) | yes |
| B-02, B-18 | ratio about 9-18 | 8.7 to 18 | 87/10, 127/7 (Fig. 4c reading) | yes |
| B-05 | 0.56 and 0.95 kΩ, 60% | 0.59 | 0.56/0.95 (Fig. S3b,d) | yes |
| A-02 | n about 5e12 and 2e13 cm^-2, ratio 4 | 4.9e12, 1.9e13, 3.8 | n = B/(eR): 9 T, R = 1.7-0.56 = 1.14 kΩ and 1.25-0.95 = 0.30 kΩ | yes (single carrier; about 3-5 with reading error) |
| D-02, synthesis I-2 | soft part about 10-20% | 20%, 12% | (159-127)/159; (99-87)/99 (Fig. 4c, 2 K) | yes |
| A-06 | splitting about 2° | about 2° | 3 SL maxima near 11.8° and 13.8° (Fig. 2a, enlarged) | yes |
| C-01, C-02, C-03 | sign mapping | confirmed | [38] Fig. 3: blue decreasing, red increasing field; odd AH1 and AH2 are positive up-minus-down, even AH1 negative; ordinary Hall slope negative there and in Fig. S3 | yes |

## 3. Quotations

All 47 claim texts were compared mechanically with the paper's text: 41 exact, 1 as words only (C-11), 5 not found (A-07, A-11, B-16, B-18, D-02). The five were read by hand and are verbatim; page breaks, a figure caption and line-end hyphens defeated the match. The words-only one is verbatim apart from extraction spacing.

## 4. Consistency

claims.json was rebuilt from the blocks with build_claims.py; the synthesis table was updated to match. No mismatch remains. Group summary counts were updated.

## 5. Defence pass

Original Major findings: A-01, A-02, A-11, B-02, B-04, B-05, C-01, C-03, C-08, C-09, C-10, D-02.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Single 00l peaks and XRR fits with offsets excluded show what was controlled | partly | kept Major; confidence High to Medium | — |
| A-02 | "Self-doping" is defined as defect ferromagnetism, and Bi:Mn was tuned by XRD | no | Unsupported to Partially Supported; Major to Minor | p. 2 ("minimizes deleterious self-doping effects that give rise to ferromagnetism well below TN"), p. 5 and Fig. 2b: intergrowth splitting was removed; what is missing is a caveat on how far the defect signal or carriers changed, and A-01 carries the defect question |
| A-11 | The claim says "typical" roughness, and the offsets are stated as similar to the roughness | no | Contradicted to Partially Supported; Major to Minor; confidence High to Medium | p. 5 ("within 0.1-0.2 SL, similar to the roughness of 0.1 ... 0.3 SL"), Table 1: offsets are disclosed and comparable to the set's roughness, so a caveat suffices |
| B-02 | The dependence meant is the hysteresis named in the next sentence; it alternates over four thicknesses and matches [38] | no | Partially Supported (Major) to Supported; confidence High to Medium | Abstract sentences 4-5; Fig. 4a-c; p. 7-8 |
| B-04 | "Minimal response" stands against "large hysteresis" in the same sentence | no | Partially Supported (Major) to Supported; confidence High to Medium | Abstract sentence 5; Fig. 4c; p. 8 |
| B-05 | The paper analyses ΔR(H=0T), and Fig. 3a shows the field step openly | partly | kept Partially Supported, Major: the Conclusion sentence names the effect, not the hysteresis, and p. 6 defines Rxy,A to include the step | — |
| C-01, C-03 | Opposite-sign components are visible and the soft one agrees with [38] | yes | kept Major; [38] comparison strengthened from its Fig. 3 | — |
| C-08 | The Bi-rich film is about 6 SL and differs from the stoichiometric 6 SL film | no | kept Unsupported, Major (C-01 rests on it); reply answered in the block | — |
| C-09 | The paper gives two thickness scenarios, consistent with roughness, and names the test still needed, including interface properties | no (the review said surface effects were not considered) | Major to Minor | p. 9 ("Both scenarios are consistent with the RMS roughness ... An interesting future direction ... interface properties"): the open test is stated, the claim is not headline, and no headline statement depends on the explanation alone |
| C-10 | Parity contrast plus closure near 23 K, above the defect TC of [38]; the soft defect part is stated | no | Partially Supported (Major) to Supported; confidence High to Medium | Fig. 4c,d; p. 7 and p. 9 (two components) |
| D-02 | The claim is that factors are identified, not that the films are pure | partly | kept Major: the abstract says "pure" although p. 7 reports a soft part; confidence High to Medium | — |

Also re-rated: B-19 (not Major): Contradicted to Partially Supported, confidence High to Medium, because Fig. 4d and p. 8 ("around 25 K") make "near 23 K" loose rather than contrary.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Defence pass results above | Verdicts, severities, reasoning | group_A, group_B, group_C, group_D, synthesis, claims.json | A-01, A-02, A-11, B-02, B-04, B-05, B-19, C-09, C-10, D-02 | yes (A-02, A-11, B-02, B-04, B-19, C-10) |
| 2 | Parity sign presented as Mazza et al.'s own finding | Reattributed to Zhao et al. | group_C, ref_20, citations.json | C-01, C-03, C-07 | no |
| 3 | Sign comparison rested on a convention argument only | Loop directions of [38] Fig. 3 added | group_C, ref_38, synthesis, citations.json | C-01, C-02, C-03 | no |
| 4 | Review said surface asymmetry was not considered | The paper names interface properties; wording corrected | group_C, synthesis | C-09 | no |
| 5 | "Exceed the fitted roughness" stated for 5 SL only and without the set's range | Reworded for 4 and 5 SL | group_A, methods | A-01, A-11 | no |
| 6 | Relayed statements presented as the sources' own (C-007, C-008) | Marked as relayed | ref_31, group_B, citations.json | B-02, C-09 | no |
| 7 | Two presentation points in the synthesis traced to no phase file | Added to methods as presentation notes | methods, synthesis | none | no |
| 8 | Summary, Major findings, headline table and next steps | Rewritten to match | synthesis | all above | — |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-004 stays in use as corrected.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened.
