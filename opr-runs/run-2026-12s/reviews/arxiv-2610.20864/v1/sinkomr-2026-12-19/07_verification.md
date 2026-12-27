# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the phase files but not the reasoning that produced them. The local copies of Refs. [9] and [10] (arXiv:2604.08961 v2 and arXiv:2510.13130) were reopened and read again for the Contradicted verdicts and the Major finding; the arXiv, Crossref, OpenAlex and Semantic Scholar records were fetched again by identifier.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Chase, NIST-JANAF Thermochemical Tables (paper's Ref. [25]) | none | could not open | none | kept as unverified; B-02 rests on the paper's own Fig. S1, not on this source |
| C-013 | Slack 1973 (Ref. [17]) | metadata | could not open beyond the record | none | added to the table (it was named in D-03's block and missing); record matches; unverified |
| C-014 | AlShaikhi and Srivastava 2008 (Ref. [18]) | metadata | could not open beyond the record | none | added as above; unverified |
| C-015 | Corrigendum to Vecchio et al. (Ref. [22]), doi:10.1016/j.actamat.2024.120309 | metadata | could not open beyond the record | none | added (named in file 01 and missing); the Crossref record confirms the erratum notice; unverified |
| C-016, C-017 | ASTM E1461 and ASTM F76 (cited by the paper) | none | could not open | none | added; no claim rests on them; unverified |

No source was found to be misattributed, unsupported or nonexistent.

Valid (record matches, source opened, recorded quotation found in the source): C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012 (11 sources). Notes on the checks:

- C-001 (Ref. [9], full text, the Ta and homogeneity statements behind A-05): reread. The quotation is in the abstract of the v2 PDF (31 Aug 2026); the arXiv listing words its abstract differently ("Elemental mapping showed a progressive reduction of Ta segregation with increasing sintering temperature") but says the same. The 12.9 and 9.6 at% Ta values, the 1.5 at% difference at 1950 °C, 4.2767 to 4.2806 Å, "nominally uniform", "a small residual compositional inhomogeneity remained, most evidently in Ta", the lower Cr at higher temperature and the unmeasured carbon and oxygen are all in the text. What the review attached to it was right in substance; its characterisation of the paper's use was too strong (see section 6, item 1).
- C-002 (Ref. [10], full text of the arXiv preprint, behind A-06): reread; the quotation is in the abstract and on p. 12 of the preprint; Table I gives specimen 4 as 1950 °C, -7.5 wt% C, 10.61 g/cm³, 0.1 vol% excess carbon; the preprint gives no grain size for it. The Fig. 4a coincidence was recomputed independently (section 2).
- C-003, C-004, C-006, C-007, C-008, C-009, C-012: the recorded quotations were found in the abstract records fetched again (Semantic Scholar, Crossref, OpenAlex). C-003 supports only "thin films" (the review says so).
- C-005 and C-010 were recorded as metadata only; their abstracts were reachable through OpenAlex and were read; both are now confirmed at abstract level (C-005: Supports in part, insulators; C-010: topic only, the boundary-resistance values in B-05 are the reviewer's assumptions).
- The record lookup (`verify_citations.py`) gives 14 matches and 3 entries without identifier (C-011, C-016, C-017). The paper's own listing on arXiv (journal reference J. Am. Ceram. Soc. 109(10), e71312; v1 only) agrees with the synthesis header.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, synthesis: lattice parameter | +0.09%; 25 to 130 times the uncertainties | +0.0912%; 26 and 130 | (4.2806 - 4.2767)/4.2767 = 9.12 × 10⁻⁴; 0.0039/0.00015 = 26, 0.0039/0.00003 = 130 (combined 25.5) | yes |
| A-05: Ta partition | 3.3 at% to 1.5 at%, factor about 2 | 3.3 and 1.5, ratio 2.2 | 12.9 - 9.6 = 3.3 (from Ref. [9] text); 3.3/1.5 = 2.2 | yes |
| A-06: S1950 against Ref. [10] specimen 4 | all eight points agree to 0.9 px in T and 0.46 px (0.02%) in D | 0.91 px in T, 0.74 px (about 0.035%) in D | I located marker centroids by colour in the embedded Fig. 4 (886 × 611 px, cyan squares) and in Ref. [10]'s Fig. 4a (1652 × 613 px, yellow circles), 8 each, and fitted scale and offset per axis (x: scale 1.282; y: scale 2.483, equal to the ratio of the axis scales). With approximate tick calibration the values read are 0.0252, 0.0251, 0.0257, 0.0257, 0.0267, 0.0278, 0.0281, 0.0288 cm²/s in both plots (differences 0.12-0.18%, a constant offset from my calibration, not scatter). The two images also look the same to the eye | yes (the pixel residual differs from the review's because of a different centroid method; the conclusion "coincide to better than 0.1% of D, to four digits" holds) |
| A-06, C-02, ref_10: resistivity difference | 160.7 against about 120 µΩ cm, 34% | 33.9% | (160.7 - 120)/120 = 0.339 | yes |
| C-02, B-04: κe = L T/ρ | 4.79, 4.11, 4.12, 4.54, 4.53 W/m K; shares 68, 58, 61, 64, 62% | 4.79, 4.11, 4.12 (ρ = 176.5), 4.54, 4.53 | 2.44 × 10⁻⁸ × 298.15/(ρ × 10⁻⁸): ρ = 151.9, 177.0, 160.3, 160.7 gives 4.79, 4.11, 4.54, 4.53; with the plotted κ (7.05, 7.07, 6.75, 7.10, 7.25) the shares are 68, 58, 61, 64, 62.5% | yes |
| B-02 and C-02: effect of Cp 12% higher | shares 52-61% | 51.7-60.7% | 4.11/(7.1 × 1.12) = 0.517; 4.79/(7.05 × 1.12) = 0.607 | yes |
| B-04: κ = D ρ Cp | 7.08, 7.13, 6.92, 7.12, 7.27 W/m K; S1850 plotted value 2.4% lower | 7.07, 7.12, 6.92, 7.12, 7.28; 2.5% | 0.0252 × 10⁻⁴ m²/s × 10 510 kg/m³ × 267 J/kg K = 7.07 (and so on, with Cp(22 °C) = 267 and Cp(38 °C) = 274 from the review); (6.916 - 6.75)/6.916 = 2.4% | yes (differences of 0.01) |
| B-01: Cp sanity | 33 J/mol K, Dulong-Petit 46.6 | 33.0; 46.6 | metals mean (52.00 + 95.95 + 180.95 + 50.94 + 183.84)/5 = 112.74 g/mol; plus 0.87 × 12.011 = 10.45 gives 123.2 g/mol; 0.2680 × 123.2 = 33.0; 1.87 × 3 × 8.314 = 46.6 | yes |
| D-01: Drude mean free path | 0.18-0.61 nm; 2.4-2.8 nm at 0.1 e per formula unit | 0.178-0.607 nm; 2.42-2.82 nm | l = ħ k_F/(ρ n e²), k_F = (3π²n)^(1/3), n = Z/V, V = a³/4 with a = 4.2767 Å: Z = 1, 5, 0.1 and ρ = 152, 177 µΩ cm gives 0.607, 0.521 (Z = 1); 0.208, 0.178 (Z = 5); 2.82, 2.42 (Z = 0.1) | yes |
| D-02: ratio of grain size to mean free path | at least 3 × 10³ | 3.3 × 10³ | 9.3 µm/2.82 nm = 3.3 × 10³ | yes |
| A-02: linear fit of grain size | slope 0.094 µm/K, R² = 0.98, largest residual 1.5 µm | 0.0944; 0.983; 1.54 (S1900) | least squares of (1750, 9.3), (1800, 13.3), (1850, 18.7), (1900, 21.5), (1950, 28.8) | yes |
| E-01, B-07: Table S1 | p = 0.0069 from R² = 0.937; exact p = 0.0167; other p values 0.07-0.43 | 0.0068; 0.0167; 0.0876, 0.1346, 0.1209, 0.0715, 0.4315 | n = 5, t = r√3/√(1 - R²) with 3 degrees of freedom, two-sided; 2/5! = 0.0167 for ρ = ±1. All six reported p values reproduce from the reported R² | yes |
| E-03, B-07: slopes as share of D over 19.5 µm | -1.3% to -4.6% | -1.3% to -4.5% | slope × 19.5 µm/D with D read from Fig. 4 (0.0258 to 0.0277 cm²/s): -2.5, -1.3, -4.5, -2.5, -3.5, -1.5% | yes |
| C-01, B-05: Spearman ρ | resistivity 0.1; κ +0.7 | 0.1; 0.7 | ranks of ρ (1, 5, 4, 2, 3) give 1 - 6 × 18/120 = 0.1; κ read as 7.05, 7.07, 6.75, 7.10, 7.25 has ranks 2, 3, 1, 4, 5 against grain-size ranks 1 to 5: d² sum = 1 + 1 + 4 + 0 + 0 = 6, 1 - 36/120 = 0.7 | yes |
| B-05: boundary effect | 0.9993, 0.9925, 0.93 (9.3 µm); 0.9998, 0.9976, 0.976 (29 µm) | 0.9992, 0.9925, 0.930; 0.9998, 0.9976, 0.976 | 1/(1 + κR/d), κ = 7 W/m K, R = 10⁻⁹, 10⁻⁸, 10⁻⁷ m² K/W | yes except one rounding: 0.9992 for 0.9993 (corrected in the block) |

The two Cp values and the Fig. 4, 5 and 6 values that the review read off figures were not read again, except the S1950/Ref. [10] comparison on which A-06 rests.

## 3. Quotations

All 28 claim texts were matched against the paper's text by `build_claims.py` and by a second normalised match (case, line-break hyphens and spacing ignored) against the layout text: 22 matched exactly in the raw text, and the other six warnings were checked by hand: C-02, C-04 and D-05 differ from the raw text only by a hyphen at a line break (room-/temperature, specimen-to-/specimen, grain-/boundary) and match in the layout text; B-04 matches apart from a line break in "6.8-/7.1", and D-01 and E-01 contain symbols (lₑ ≈, R², ρ) that the text extraction renders differently; both were read in the layout text and are verbatim. The claim text of D-05 (the only unmatched claim that belonged to a Major finding) is verbatim on p. 21. Locations were checked against the PDF pages: all agree; the location of D-04 listed "pp. 17, 21", while the sentence is in the abstract and the related statements are on pp. 16-17 and 22; corrected in the registry (cosmetic). The quotations from the paper used in the blocks for A-05, A-06, D-04 and D-05 (pp. 12, 13, 16, 17, 20, 21, 22) were checked by search and are verbatim.

## 4. Consistency

All 28 claims have the same verdict, severity, confidence and tier in the scrutiny blocks, the synthesis table (Appendix A) and `claims.json` after the repair (checked mechanically after the repair; the synthesis table was not compared with the blocks before the repair). `claims.json` was built from the registry and blocks with `build_claims.py --write`: 17 Supported, 8 Partially Supported, 2 Unsupported, 1 Contradicted; severities: 17 none, 11 Minor, 0 Major, 0 Critical; 6 headline claims. The counts in the group summaries and the synthesis were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 (Contradicted, Major): "homogeneous for all densification temperatures" [9] | The sentence means uniformity at the scale of the EDS maps, which is what the next sentences on p. 13 say ("no obvious large-scale elemental segregation detected at the spatial resolution of the EDS measurements"), and which Ref. [9] reports ("nominally uniform" maps for every specimen). The paper restricts its conclusions to this "specimen series" and to "sintering temperature", and already says defect chemistry "cannot be independently separated from the influence of grain size". | partly (the review notes that the next sentence is hedged, but still wrote "Contradicted") | verdict lowered to Partially Supported (the narrower statement is established); severity lowered to Major to Minor; confidence High to Medium | p. 13 (the two sentences after the cited one); p. 20 ("variations in defect chemistry cannot be excluded ... cannot be independently separated from the influence of grain size"); p. 21 ("within this near-fully dense, nominally single-phase specimen series, no clear systematic dependence of bulk transport on grain size was resolved", "no significant dependence on sintering temperature"). Every conclusion stands as written after a caveat on Ta, Cr and the lattice parameter, so the Minor test applies. The paper's silence on the lattice-parameter trend and on Ta partitioning stays in the finding |
| D-04 (headline, Partially Supported, Major): "may exert stronger influences" | It is a hedge, and the same idea is worded as a possibility on pp. 16, 17 and 22 ("may instead reflect", "consistent with", "may control"); the grain-size effect is below a few per cent, the specimen-to-specimen resistivity spread (16%) is larger, and Ref. [10] shows excess carbon changing ρ by about 14% in this system. | partly (the block says "the paper's hedge ('may') ... acknowledge"; it still rated Major) | verdict lowered to Supported (as hedged); severity none | p. 16 ("may instead reflect a stronger contribution from intrinsic disorder/defect scattering"), p. 17 ("consistent with a stronger contribution"), p. 20 (limitation stated), Abstract ("may"). The block's own strongest reading is the same hypothesis; a claim that holds as written is Supported. Rule 4 (headline, narrower form stands, Major) no longer applies |
| D-05 (Partially Supported, Major): "support the hypothesis that intrinsic disorder/defect scattering and electron heat transport dominated over grain-boundary-controlled effects" | The sentence is worded as a hypothesis; the contrast is with grain-boundary effects only; the next paragraph says "may control"; p. 20 states the limitation and confines the result to the investigated range. | partly (the block cites the p. 20 caveat but says it "sits uneasily" with the conclusion) | verdict kept Partially Supported; severity lowered Major to Minor | p. 20 (limitation and range), p. 21 ("hypothesis"; "in this processing window"), p. 22 ("The results suggest ... may control"). The established narrower form (electrons carry the majority of the heat; grain boundaries are not limiting) needs no other change; the untested "disorder/defect" label needs a caveat only |
| A-06 (Contradicted, Minor; not a Major finding, checked because a Contradicted verdict rests on it) | Only the specimen is separate; the diffusivity figure may reuse earlier data, or the same specimen was re-measured. | yes (alternatives a to c in the block) | none; kept Contradicted, Minor, Medium. I added to the block that bulk, theoretical and relative density of S1950 differ between the two papers (10.55 against 10.61 g/cm³; 10.8 against 10.51; 98 ± 2 against 100 ± 1%), which fits "different specimens, same diffusivity data" | p. 12 (the sentence itself), Fig. 4 and Ref. [10] Fig. 4a (recomputed, section 2). Severity: the finding is about which specimen each S1950 value belongs to; the null at the largest grain size then rests on a specimen whose provenance is unclear, but the four other specimens span a factor 2.3 in grain size and the S1950 resistivity and density are the paper's own measurements, so every conclusion stands with a clarification: Minor |

There are no Critical or Major findings left. The other Minor findings (B-02, B-04, B-06, C-02, C-04, D-03, E-03, E-04) were read against the rubric's tests: each calls for a caveat or clarification, none for narrowing a conclusion; no change.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 rated Contradicted, Major, High, and the citation verdict on Ref. [9] "Contradicts": the paper's sentence is hedged to map-scale uniformity in the next sentences, which Ref. [9] supports; the finding is a caveat | A-05 Partially Supported, Minor, Medium; Ref. [9] citation verdict Supports in part; defence passage added to the block; synthesis section 3.2 now "None", the finding moved to the head of section 4 | 03_scrutiny/group_A.md, 04_references/ref_9.md, 05_methods.md, 06_synthesis.md, claims.json | A-05 | yes (Contradicted to Partially Supported; Major to Minor) |
| 2 | D-04 rated Partially Supported, Major although the claim is hedged ("may") and the paper states the limitation | D-04 Supported, no severity; defence passage added | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-04 | yes (Partially Supported to Supported; Major to none) |
| 3 | D-05 rated Major although the paper words the conclusion as a hypothesis and states the limitation (pp. 20-22) | severity Minor; verdict kept | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-05 | severity only |
| 4 | Section 3.2, summary paragraph, section 8, headline table and Appendix A did not match the changes above | rewritten; counts updated (17 Supported, 8 Partially Supported, 2 Unsupported, 1 Contradicted) | 06_synthesis.md, group summaries | A-05, D-04, D-05 | no |
| 5 | Citation table incomplete: Refs. [17], [18], the Ref. [22] corrigendum and the two ASTM standards were named in phases 1-6 and had no entry | C-013 to C-017 added (all unverified) | citations.json, 06_synthesis.md (Appendix B) | none (background) | no |
| 6 | C-005 and C-010 recorded as metadata only, although their abstracts are reachable | abstracts read; both confirmed at abstract level, with quotations; text "was not opened" / "record only" changed accordingly; B-05's boundary-resistance values stated as assumptions not taken from Swartz and Pohl | citations.json, 03_scrutiny/group_B.md, group_D.md, 05_methods.md, 01_checklist_and_references.md, 04_references/ref_16.md, 06_synthesis.md | D-06 (citation), B-05 (text) | no |
| 7 | C-001 note did not say which version of Ref. [9] was read | arXiv v2 PDF (31 Aug 2026) noted; listing abstract wording noted | citations.json, ref_9.md, 06_synthesis.md | A-05 | no |
| 8 | Cosmetic: 0.9993 should be 0.9992 (B-05); location of D-04 listed pp. 17, 21 | corrected | 03_scrutiny/group_B.md, 02_claims_registry.md | B-05, D-04 | no |
| 9 | A-06's block did not mention that S1950's density and relative density differ from specimen 4 of Ref. [10] | note added | 03_scrutiny/group_A.md | A-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error) and no remaining "Major" rating or "Contradicts" wording for Ref. [9] outside this log and the explanatory sentences that record the change.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (NIST-JANAF; the paper's own Cp source; B-02 and B-04 rest on the paper's Fig. S1 and Fig. 3, and the review's statement that the Cp is uncertain does not depend on it); C-013 and C-014 (Refs. [17], [18]; only the statement in D-03's block that they concern nonmetallic crystals and AlN, taken from their titles); C-015 (the corrigendum of Ref. [22], background); C-016 and C-017 (ASTM standards, which the review says were not opened). No Contradicted verdict or Critical severity rests on an unverified source: the only Contradicted verdict (A-06) rests on the paper's Fig. 4 and on the confirmed C-002.
