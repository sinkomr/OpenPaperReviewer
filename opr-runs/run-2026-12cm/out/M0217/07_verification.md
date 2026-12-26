# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Li et al., Phys. Rev. Fluids 11 (2026), [22] | metadata | could not open | other (the review's constructed DOI was wrong) | DOI replaced with doi:10.1103/59c8-zjj2; stays unverified; E-06 stays Cannot Evaluate |

Valid: C-001 to C-009, C-011 (10 sources). `verify_citations.py`: 10 matches, 1 not found (C-010, under the old DOI). The C-010 record was then confirmed through Crossref and OpenAlex. Quotations of the ten opened sources were matched as strings, ignoring case and punctuation, against abstracts or arXiv pages fetched in this phase; all were found. The bifurcation results of C-001 were read in the PMC full text (first 100,000 of 137,064 characters). Author lists of C-001 to C-003 and C-006 were compared by eye; for the others the script compares first author, year and title.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-02 widths | inlets 60, junction 95, outlet 85 µm | about 51–55, 100, 82 µm | edges and 100 µm bar in Fig. 4a | yes within ±10 µm; wording widened |
| I-1, MI0 | 14/(W − 10) | same | 2 × (12 − 5)/(W − 10) | yes |
| I-1, expected ratio | 1.5–1.8 for ±10 µm | 1.58–1.87 for a common shift; 1.25–2.4 for independent errors | (W_j − 10)/(W_in − 10) | no; corrected |
| I-1, observed ratio | 1.33–1.76, median 1.47 | same | mean inlet / junction, Fig. 7, 20 conditions | yes |
| I-1, D-02 other normalisation | not stated | junction below inlets at 19 of 20 | (MI − MI0)/(1 − MI0), MI0 at 60 and 95 µm | added |
| B-09 | conservation ratio 1.0–1.4 | 0.9–1.4 | 2 (W_in/W_out)² and 2 W_in/W_out | corrected |
| B-09, Fig. 6 ratio | 1.7–2.5 | 1.73–2.50 | outlet / mean inlet Vc | yes |
| B-10 | 14 of 20 equal | 14 of 20 | junction − upper inlet, within 0.02 mm/s; also seen on the native bitmap | yes |
| B-13 | 2.3–4.6 (2.9); 1.1–2.9 (1.8); one series rises | same | Vc/Vw from the tables in 00_extraction.md | yes |
| B-02 | 1.2 and 2.6 mm/s | 1.16 and 2.72 | 5.3 (1 − ((43 − d)/43)²) | 2.6 corrected to 2.7 |
| A-05 | 2.6, 12, ratio 4.6 | 2.63, 11.85, 4.51 | r⁵ [1 + (N − 5) q] | ratio corrected to 4.5 |

The Fig. 5 and 6 values were not re-digitised; they agree with the bitmaps by eye.

## 3. Quotations

All 39 claim texts were matched exactly by `build_claims.py`. Other quotations were checked only where a Major finding or Contradicted verdict rests on them (Fig. 6 sentences, p. 6 outlet profile, p. 10 'transient optical occlusions', 'venular bifurcation').

## 4. Consistency

No difference between scrutiny blocks and the synthesis table remained after the changes below; `claims.json` is built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Fragments matter for velocity, not necessarily for the index | yes (unstated in paper) | none | — |
| B-02 | The mechanism is established in the literature | yes | none | — |
| B-07 | Vw alone shows the geometry dependence | partly | answered; severity stays Major (headline claim, narrower form) | — |
| B-09 | Core speeds are not means; the outlet profile is more curved | no | verdict lowered, Contradicted to Unsupported; severity stays Major | p. 6, 'most curved profile': a ratio of 2 is then not excluded by conservation, but is not shown either |
| B-10 | Three panels share the trend whatever the junction holds | no | verdict lowered to Partially Supported; confidence Medium | Fig. 6, upper-inlet, lower-inlet and outlet panels: the fall holds in those three |
| B-13 | 4 and 1.5 lie within the data range and the direction holds | yes | none | — |
| B-14, C-04, D-03, D-04 | Explanations follow cited literature and are plausible | yes | none | — |
| C-01 | All 16 rows peak at 20 % | yes; illumination confound unanswered | none | — |
| D-01 | Same channels differ between flow directions (Fig. 8) | no | answered in block; verdict unchanged (no ΔP, cannot quantify) | — |
| D-02 | Excess over the uniform value still drops | no | answered with evidence; text narrowed; verdict unchanged | — |
| E-01 | Fig. 8 flow-direction difference shows history effects | no | answered in block and I-1; verdict unchanged (no matched single channel) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Width null presented as settling the confluence drop | Said that the result depends on the normalisation; range of expected ratio corrected | group_D, synthesis, 05_methods, 00_extraction | D-02, D-01, E-01 | no |
| 2 | Conservation argument assumed similar profile shapes without saying so strongly enough | Verdict lowered; assumption stated | group_B, synthesis, 05_methods | B-09 | Contradicted to Unsupported |
| 3 | Unsupported although a narrower statement holds | Verdict changed | group_B, synthesis | B-10 | Unsupported to Partially Supported |
| 4 | C-06: a tie counted as 'holds' (15) | 14, plus one tie | group_C, synthesis | C-06 | no |
| 5 | Arithmetic (2.6, 4.6) | 2.7, 4.5 | group_A, group_B, synthesis | B-02, A-05 | no |
| 6 | [22] DOI constructed and wrong | Real record added | citations.json, group_E, ref_22, synthesis | E-06 | no |
| 7 | C-008: simulation result not labelled as such; C-005, C-007 quotations did not carry the attached statement | Wording and quotations fixed | group_C, citations.json | C-01 | no |
| 8 | C-001 access understated | full_text | citations.json, ref_20, synthesis | E-04, C-07 | no |
| 9 | Added: Fig. 4 plateaus match no plotted Fig. 6 condition; paper's occlusion-resilience statement; 'venular bifurcation' wording | Added | group_A, group_B, group_E, synthesis | B-09, B-10, A-05, E-04 | no |
| 10 | Figure crop carried fragments of neighbouring panels | Re-cropped | figures/ | B-10 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the wrong DOI. No other source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 ([22]); only E-06 (Cannot Evaluate, Minor) and the References line that says it could not be read.
