# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Kalinin et al. 2026 | abstract | could not open (full text); abstract does not address the point | none | kept as unverified; D-07 rests on C-006 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-010, C-011 (8 sources).

Records: `verify_citations.py` matched all nine (C-001 on a second try after HTTP 429). The C-011 record carries an addendum (doi:10.1038/s41597-019-0009-6), not opened. Quotations for C-001 to C-005 and C-010 were matched mechanically against the downloaded preprint texts; C-006 and C-007 rest on the abstract quotations recorded in Phase 4. C-011 principle F1 was read on PubMed Central (nature.com redirects to a login page). One arXiv title search for C-007 found nothing.

The record and quotation were valid but two statements attached to C-010 in the methods notes went beyond it (correction 7). C-010 itself stays in use.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | 41,747; 25.30 | 41,747; 25.30 | 27.85 x 1499; 37,921/1499 | yes |
| B-05, A-01 | Fig. 2b: 31,800 to 38,900 | 31,816 to 38,930 | bar heights times integer limits of each log bin, rerun from the image | yes |
| A-04 | 6,940; 6,600 to 7,040 | 6,940; 6,591 to 7,043 | 4.63 x 1499; Fig. 2c bins | yes |
| A-04 | Fig. 2f about 7,600 | 7,605 | sum of bars | yes |
| A-04 | 12,703 | 12,703 | 4,996 + 7,707 | yes |
| A-10 | 63.8% of 7,070 | 4,511/7,074 = 63.8% | bins above the one straddling 10^3; including it gives 5,126/7,074 = 72% | yes, with the condition now stated |
| A-02/I-1 | no derived number | none | none | n/a |
| A-08 (old) | 4/40, about 3 to 24% | 4.0 to 23.1% | Wilson interval | yes |
| A-01 (new) | 1/40, about 0.4 to 13% | 0.4 to 12.9% | Wilson interval | yes |
| A-09 | 9 of 40; about 6 x 10^-4 | 9 counted on the grid; 5.7 x 10^-4 | binomial tail, p = 0.061 | yes |
| A-03 | 65.51%; 34.49% | 65.51%; 34.49% | 982/1499; 517/1499 | yes |
| B-03 | 93.3%, 91-97%, 87-95% | 93.3%; 91.0-97.1; 87.5-94.8 | 406/435; Wilson | yes |
| B-04 | 93.7% | 93.7% | harmonic mean of 93.3 and 94.1 | yes |
| B-08 | 45,057 and 44,861 | 45,057 and 44,861 | 13.12 x 3191 + 3191; 37,921 + 6,940 | yes |

## 3. Quotations

All 35 claim texts were matched by `build_claims.py`: 32 exact, 3 (A-10, B-05, B-08) as words only because of superscripts and table layout; their numbers were checked by hand against pp. 3-4 and agree. Quoted strings in the scrutiny, synthesis, extraction, methods and registry files were also searched: the misses are two quotations of outside sources, the same table rows and superscript, and the registry's abbreviated coverage openings.

One omission was found: Sec. 3 (p.4) says survey images "are not included in the overall count of STEM images". The review had not used it and said in B-05 that the paper gave no such exclusion (correction 1).

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the registry and blocks. The synthesis appendix table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Major) | 37,921 is consistent in text, Table 1 and Fig. 2b; survey images are excluded on purpose; blank and aborted frames are still STEM scans | no | verdict lowered from Partially Supported to Supported, severity none | Sec. 3, p.4 (survey images not counted); Fig. 2b; Table 1. The Table 2 excess belongs to B-05 and only one of 40 panels is clearly not a micrograph, which does not change the count as stated |
| A-02 | Sec. 3 says the samples are inferred, with de-duplication; Fig. A.3 handles generic names | partly | answered with evidence in the synthesis; kept Major | The abstract states the count without that qualification and sample identity is not audited |
| A-04 (Major) | A spectrum image is a data cube; EDS and EELS can be recorded at once; Table 2 counts acquisitions, a different unit | partly | verdict lowered from Partially Supported to Supported, severity none; mapping kept as a caveat | Sec. 2, pp.2-3 (simultaneous collection; definition of a spectrum image); Table 2 row label; Fig. 2f. 12,703 cubes from about 6,940 acquisitions is consistent |
| A-05 (Major) | Two hosts, a code repository and CC BY 4.0 are given; the failure to open them is the reviewer's | partly | severity lowered to Minor | Sec. 5, p.5. A missing DOI is a correction; no finding shows the data are absent or different |
| A-06 (Major) | Scripts are released, with a code repository and a flow chart | partly | severity lowered to Minor | Sec. 3, p.5; Sec. 5; Fig. A.3. The gap is that the review did not open the code |
| A-08 (Major) | The files are raw and unprocessed; a few bad frames are expected; a caption label affects no result | no | severity lowered to Minor; verdict stays Contradicted | Sec. 2, p.2 ("free of post-session processing"). No conclusion claims a curated set; 36 of 40 panels are ordinary specimen images |
| B-05 (Major) | Table 2 may include survey images, which the total excludes | no (the review said the paper did not say) | severity lowered to Minor, confidence High to Medium; verdict stays Contradicted because Fig. 2b, the same quantity, excludes the mean | Sec. 3, p.4; Table 1; Fig. 2b. The headline total agrees with the figure, so correcting or labelling Table 2 leaves every conclusion standing |
| C-03 | Sec. 1 calls the trajectories partial and Sec. 3 states what is missing | yes, in part | answered with evidence; kept Major | Sec. 4 drops the qualification, so the stated limitation does not cap the severity |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The survey-image exclusion in Sec. 3 was missed | Added; B-05 and A-01 re-judged | group_A, group_B, 00_extraction, 05_methods, 06_synthesis | A-01, B-05 | A-01 to Supported; B-05 Major to Minor |
| 2 | Cubes and acquisitions were treated as a count conflict without weighing the paper's definitions | A-04 rewritten | group_A, group_D, 05_methods, 06_synthesis | A-04, D-01 | A-04 to Supported |
| 3 | Severities of A-05, A-06, A-08 above the rubric tests | Lowered to Minor | group_A, 06_synthesis | A-05, A-06, A-08 | severity only |
| 4 | A-07 summary said magnification was empty; formatted magnification "3Mx" is present | Reworded | group_A | A-07 | no |
| 5 | A-10 did not say the 63.8% depends on which side of 10^3 one bin falls | Condition added | group_A | A-10 | no |
| 6 | Sytwu's 407 was listed as unconfirmed; Channing et al. report it | Noted as secondary confirmation | ref_sytwu2023, citations.json, 06_synthesis | D-01, D-03 | no |
| 7 | Methods notes attributed "one unit per count" and "test against independent truth" to Gebru et al. | Attributed to reviewer judgement; C-010 quotation replaced | 05_methods, citations.json | A-02, A-04 | no |
| 8 | C-011 quotation (abstract) did not mention persistent identifiers | Principle F1 read and quoted; access full_text | citations.json, 06_synthesis | A-05 | no |
| 9 | Synthesis main problems, summary and headline table followed the old ratings | Rewritten | 06_synthesis | A-01, A-04, A-05, A-06, A-08, B-05 | follows 1-3 |

Final sweep: no source is marked as an error; the two over-attributed statements (correction 7) no longer appear.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Kalinin et al. 2026), cited by the paper for D-07 and D-02. D-07's verdict rests on C-006; no Critical or Contradicted finding uses C-007.
