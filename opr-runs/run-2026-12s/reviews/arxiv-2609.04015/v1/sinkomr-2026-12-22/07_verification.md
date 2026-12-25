# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). `verify_citations.py`: 10 of 10 records match. C-001 and C-003 (behind Major findings or their checks) and C-009 were read in the source text; the others were checked against the abstract. The paper's own references listed only by number in the reference triage carry no statement of the review and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1 | decline in 99.5% of orders; as large as observed 43% | 99.52%; 43.3% | 100,000 permutations of the 13 rows of Table S10, nearest-earlier distance | yes |
| D-04 | first and last three 0.57, 0.12 | 0.569, 0.121 | same, observed order, loops 2-4 and 11-13 | yes (paper's 0.41 not reproduced, as stated) |
| D-03, I-1 | 14, 15, 24% of IQR | quoted | Note S1 | yes |
| D-05 | 63-81% of peak bias | 63.3-81.1% | larger coercive voltage / peak bias, Table S11 | yes |
| D-05 | Spearman 0.42 (p = 0.15); 0.03 among good loops | 0.42 (0.15); 0.03 | height/noise read from Fig. 8D against Table S11 confidence | yes, within reading accuracy |
| A-04, I-3 | r = 0.02 for combined score | 0.02 in Table S4 | value right, but it is not the map that drives the picks | corrected (no. 1) |
| E-04 | 0.82; Pearson -0.95; partial 0.73, -0.34 | 0.817; -0.946; 0.727, -0.340 | Tables S10, S11 | yes |
| E-04 | two sites about 0.5 um apart | 0.54 um | sqrt(6² + 7²) px × 58.6 nm | yes |
| E-05 | -0.16, p = 0.59 | -0.162, 0.594 | permutation test | yes |
| E-03 | 0.91 | 0.912 | Table S10 | yes |
| C-02 | 0.86 (n = 7) | 0.857 | Tables S6, S7 | yes |

## 3. Quotations

`build_claims.py --paper` matched 26 of 27 claim texts exactly. E-05 was not matched because of a line-break hyphen ("wall- proximity"); checked by hand in Sec. 3.5, verbatim. Passages quoted in the E-02, E-04, D-05 and C-04 blocks were read in the extracted text. C-001 and C-002 quotations match the source text.

## 4. Consistency

The synthesis header said citation verification "partial" while every entry of the citations table is confirmed; set to "all". No other difference between blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Major) | the digest calls the descriptor shifts "settled"; more loops could not supply the missing state; stopping validity is listed as future work | no | answered in the block and I-1; Major kept, the abstract states the claim unqualified | — |
| D-04 (Major) | the decline is coverage of criterion space, which the paper calls saturation | yes: any point set shows it under this measure | none; Major kept, D-03 rests on it | — |
| E-02 (Major) | Sec. 3.5 and Sec. 5 report that the agent recognized the dependence and retained the limitation | no | answered in the block and I-2 (authors' paraphrase, no agent output shown) | — |
| A-04 (Major) | "reproducibly" refers to the algorithms; repeated-run evaluation is listed as future work (Sec. 4) | partly | evidence corrected and reply answered; Major kept, the abstract is unqualified | — |
| C-04 (was Major) | labels are unanimous over repeats (Table S7); themes are said to count mentions, not strength | no | verdict lowered to Partially Supported, severity to Minor | S3.3 and Table S7: repeatability of labels stands; no conclusion rests on the Fig. 6D themes |
| D-05 (was Major) | off-field branch removes the electrostatic drive; fixed window for comparability; emphasis is not on the loop values | no | severity Major to Minor | S3.2; Sec. 3.5, p.15 last paragraph ("not only the set of acquired loops"); Abstract and Sec. 5 state no switching result, so a caveat leaves them standing |
| E-04 (was Major) | the paper says the trends are subject to descriptor coupling and that the two effects cannot be separated | no | severity Major to Minor (stated limitation) | Sec. 3.5 ("must be interpreted subject to the coupling between descriptors"), Fig. 9D colouring, Sec. 5; Abstract and Sec. 5 do not use the trend |
| E-05 (was Major) | Fig. 9E and its caption already report no significant trend | partly | severity Major to Minor; verdict stays Contradicted | Fig. 9E caption; the clause appears in neither Abstract nor Sec. 5, so deleting it leaves every other conclusion standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 and I-3 used the combined criterion score (r = 0.02) to argue a repeat would pick different sites; the run picks from single criterion maps and the validity map (Sec. 6.2) | replaced by the wall-criterion (0.42) and validity-map (0.13-0.26) agreement | 03 A, 06 | A-04 | no |
| 2 | E-02 and I-2 omitted that Sec. 3.5 reports the agent's recognition | added and answered; also noted that S4.1 refers to reasoning in Table S10 that is not there (D-09 block) | 03 D, 03 E, 06 | E-02, D-09 | no |
| 3 | Bias-window dependence of width stated without saying 3.5 and 4.0 V are one site each; "no clear flat saturation" read more from Fig. 8E than it shows | reworded | 03 D, 06 | D-05 | no |
| 4 | Offset correlations gave the stronger statistic for wall proximity only | both Pearson and Spearman stated | 03 E, 06 | E-04 | no |
| 5 | D-04 summary said "any ordering" | "almost any ordering" | 03 D | D-04 | no |
| 6 | Defence-pass lowering (section 5) | blocks, synthesis issues, minor points and table updated | 03 C, D, E, 06 | C-04, D-05, E-04, E-05 | C-04 only |
| 7 | C-008 quotation was little more than the title; C-009 cited for a baseline comparison its abstract does not state | better quotation; C-009 opened in full text | citations.json, 04 ref_49 | none | no |
| 8 | Verification line "partial" | "all" | 06, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The Zenodo deposit and the code repository were not read and support no statement; they are listed in the limits of the review.
