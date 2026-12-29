# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-008 (8 sources). Records of C-001 to C-007 match (`verify_citations.py`). C-008 is a Zenodo (DataCite) identifier that the lookup cannot resolve; its title, creators and description were checked against the Zenodo record metadata. The quotations of C-001 to C-006 were found in the opened arXiv texts, and C-007's in the abstract fetched again from OpenAlex. C-007 was reached as an abstract only; no Major finding depends on it.

## 2. Numbers

Recomputed from the deposited spreadsheets.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | offsets 14, 43, 134 nK; 14 % | 14.4, 43.4, 133.6 nK; 14.2 % | mean of estimate minus TOF, Fig. 5 | yes |
| D-01, I-1 | 1499.9, 1500.0 nK | same | Fig. 5(c), baths 1345 and 1421 nK | yes |
| D-02 | chi-square 25 (10), 13.7 (8) | 25.0, 13.7 | residuals about the mean offset, TOF and probe errors in quadrature | yes |
| D-03 | 1.6 and 0.3 min per measurement | about 1.6 and 0.31 | Fig. 13 time over Fig. 6 number | yes |
| C-03 | 313/125 = 2.5; 2.3; 2.0 | 2.50, 2.33, 2.00 | Fig. 7 crossings; 246.1/105.5; 246.1/122.9 | yes |
| C-04 | 106(41); 175(91); 123 | 105.5(41.0); 175.1(90.5); 122.9 | Fig. 6 means, population s.d. | yes |
| C-05 | 3.0; 4.7 | 2.97; 4.70 | 496/167; 496/105.5 | yes |
| E-03, I-2 | 0.77-1.40; 0.97-1.02; 1.00-1.03 | 0.77-1.40; 0.97-1.02; 1.00-1.03 | Fig. 8(b) column ratio | yes |
| E-01 | ratios near 0.9-1.0 | 0.90-1.09 at k = 500-550 | Fig. 7 error over bound | yes |
| B-01 | 0.0875, 0.0812; K = 0.008 | same | Fig. 3(a) column maxima and first row | yes |
| B-03 | peaks 644, 1149 nK | same | last column of Fig. 11 | yes |
| A-07 | variance/mean 0.64, 30 shots | 0.64 (mean 25.6, variance 16.4) | Fig. 2(a) histogram inset | new in this phase |

## 3. Quotations

All 30 claim texts were matched against the paper's text: 27 exact, 3 not matched by the script. A-01 and E-01 differ only by hyphens lost in extraction. A-07 had dropped the word "the"; it was corrected in the registry, block and `claims.json`. A-07 and F-02 were located in Sec. III D; both are in Sec. IV. The other quotations used for Major findings (the push-out sentence, the adaptive-bias sentences, the asymptotic-regime caveat) are verbatim.

## 4. Consistency

After the changes, `build_claims.py` reports no difference between blocks and `claims.json`; the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 (Major) | The sentence is a short remark; the Fig. 2(a) histogram shows the count statistics. | no | answered with evidence: histogram shows no over-dispersion but is 30 shots at one setting; loss in the likelihood still undescribed; Major kept, since every posterior width rests on the model | — |
| B-01 (Major) | The speed comparison is measured, so a sub-optimal state cannot inflate the gain. | partly | severity lowered to Minor | Sec. III C, Figs. 6 and 7: thresholds are measured; a state with 7 % less computed gain only handicaps the optimised protocols |
| C-02 (Major) | Both are faster on average; the hot-bath exception is stated. | no | verdict raised to Supported | Sec. III C: hot-bath unoptimised numbers "comparable to that of the optimized protocols"; Figs. 6, 7 give lower averages for both |
| C-03 (Major) | 2.5 is defined on the averaged error curves and reproduces; Fig. 7 has nine adaptive datasets. | partly | verdict raised to Supported, with caveats in synthesis section 2 | Sec. III D 2 and Fig. 7 caption (313/125 = 2.50); Sec. III C states the temperature dependence. Fig. 8 lists nine adaptive datasets without the two edge-limited ones |
| C-04 (Major) | The ranking does not depend on the two runs. | no | severity lowered to Minor | Sec. III C ranking: 123 without them, still below 175 and 246 |
| D-01 (Major) | The adaptive bias of 136(12) nK is stated openly. | partly | none: the conclusion still calls it small and the two prior limits are not disclosed | — |
| D-02 (Major) | Without the two prior limits the adaptive set fits a parallel line; the slope is 1.00(5). | partly | verdict Contradicted to Partially Supported; severity lowered to Minor | Fig. 5(c) and Sec. III B: unclipped chi-square 13.7 for 8, so temperature independence stands; the clipping is carried by D-01 |
| D-03 (Major) | The cause is only called "likely". | yes | none: the next sentences state firmly that the strategy is not at fault | — |
| E-01 (Major) | The error is defined as the posterior quantity (Eq. 11) and the abstract calls the test one of consistency. | no | verdict raised to Supported | Sec. II B 2, Eq. 11, Eq. 27 and the abstract: with that definition the claim holds to about 10 % |
| E-03 (Major) | The unoptimised x-axis is a mesh average (Eq. 29) and asymptotics are not guaranteed. | partly | none: "tightly ... all three" still fails as plotted; headline rule gives Major | — |
| F-01 (Major) | The paper states the trade-off with overhead. | yes | none: accuracy of the recommended protocol is not established | — |
| F-02 (Major) | The statement concerns probes in general ("More generally"). | partly | none: the paper's own readout removes the bath (Sec. V A) and no other readout is shown | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 rated Major although no conclusion depends on it | Minor | group_B, synthesis, claims.json | B-01 | no |
| 2 | C-02, C-03, E-01 judged against a stronger reading than the paper's definitions | Supported, caveats kept | group_C, group_E, synthesis, claims.json | C-02, C-03, E-01 | yes |
| 3 | C-04 rated Major | Minor | group_C, synthesis, claims.json | C-04 | no |
| 4 | D-02 Contradicted rested on two values that are prior limits | Partially Supported, Minor | group_D, synthesis, claims.json | D-02 | yes |
| 5 | B-04 used interval-edge runs as evidence about prior shape | evidence removed from summary | group_B, claims.json | B-04 | no |
| 6 | C-05 omitted the reading against optimised runs | added; confidence Medium | group_C, synthesis, claims.json | C-05 | no |
| 7 | A-04 range and D-05 summary imprecise | 0.13-0.28; 32-96 nK below 1000 nK | group_A, group_D, synthesis, claims.json | A-04, D-05 | no |
| 8 | A-07 claim text missing a word; A-07 and F-02 mislocated | corrected | registry, group_A, group_F, claims.json | A-07, F-02 | no |
| 9 | Synthesis: main problems, headline table and source list ("et al. et al.") | rewritten to match | 06_synthesis | — | — |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007 was read as an abstract only.
