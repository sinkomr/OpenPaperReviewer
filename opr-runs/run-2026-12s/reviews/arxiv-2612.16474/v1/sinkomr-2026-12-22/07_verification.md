# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001 to C-019, C-021, C-023 (21 sources; the ids C-020 and C-022 are not used anywhere in the review).

`verify_citations.py`: 17 records match; C-004, C-007, C-018 and C-023 differ in year only (the identifier is the arXiv preprint, the reference gives the journal year), with title and first author agreeing. The recorded quotations of C-001 to C-005, C-007 to C-010, C-013 and C-014 were matched in the saved source texts, and those of the abstract-only sources in abstracts fetched again from OpenAlex, Crossref and arXiv. The C-001 quotation concerned only the jetting criterion, although the Critical finding uses the source for ρ across B rising; a passage stating that was found in the same source and recorded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-10 | 88 % common | 88 % | (1784−1762)/(1784−1759) | yes; Fig. 2(a) C12 −1.4 % gives 1759 too |
| I-1 | C6 −0.46 % | −0.46 % | (3681−3698)/3698 | yes (parallel in Fig. 3(e): −0.96 %) |
| C-03 | ratio about 5 | 5.3 | 16/3, peak to peak, Fig. 3(a) | yes |
| C-02 | factor 10 | 10 | 3.4/0.34, Fig. 3(b) | yes |
| D-02 | about 2 at 25 K, 1 above 100 K | 2.1; 1.2 at 100 K, 0.9 at 200 K | 2 × Fig. 4(b) | yes |
| C-11, C-13 | 19 and 8; 68.2 and 68.05 | same | Fig. 3(e-g) | yes |
| B-05 | 3.0, 4.1; 3.1, 3.6, 3.3 (10⁻⁴ T⁻²) | same | C_W/σ0 from Fig. 3 and Fig. S1(d) | yes |
| B-06 | about 100 times | 70 to 170 | 0.030 to 0.051 over 3.0 to 4.1×10⁻⁴; ref. 41 applies C_W to its interference channel, about 86 to 94 % of σ0 | yes, order of magnitude |
| B-09 | 22, 40, 43° | 21, 40, 43° (two-term 26, 41, 43°) | interpolation of Fig. 2(f) | yes |
| C-04 | 0.30, 0.50, 0.45 % | same | 0.17/56.5, 18.5/3698, 8/1784 | yes |
| E-01, E-02, E-04 | 83 T; 101 T; 23 nm | same | Eq. (S15); 5/0.0495; √(2×30×9) | yes |

Figures 2, 3 and 4 were viewed again; the values behind the Critical and Major findings read as stated.

## 3. Quotations

All 58 claim texts were matched by script: 57 exact. D-01 was checked by hand and is verbatim; the sentence is split by the Fig. 4 page. Other quoted passages in the phase files were matched against the paper text and the source quotations; "same channel" in I-2 was a shortened paraphrase in quotation marks and was rewritten.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03, C-10 | Orthogonal enhancement is predicted from Berry curvature (ref. 8); SI-4.7 is already cautious | no | answered with evidence | — |
| C-03 | PHE dominance holds, more strongly | yes (equality required) | none | — |
| D-02, D-04 | The ratio still drops steeply at low T | partly | wording narrowed; verdicts kept | — |
| D-06 | Conclusions use orbit shapes only | no | severity Major to Minor | Results, p. 12-13: ellipse shapes do not depend on the origin |
| C-11 | Methods disclose the reconstruction | no | answered: mismatch with measured ρxx remains | — |
| C-13 | Separation is small beside the field rise | yes (3.4 is not negligible; same sign, larger than in alloys) | none | — |
| A-03 | Sn barely differs between C0, C6, C12 while transport changes | no | Unsupported (Major) to Supported | Table 1 (p. 15) and p. 4: the claim concerns Sn by itself, and these films answer it |
| A-06 | SI-4.6 treats doping | partly | wording corrected; verdict kept (covers impurity conduction only) | — |
| B-05 | C_W and net negative MR do increase | no | answered; confidence High to Medium | — |
| B-06 | Sheet units agree with ref. 35 | yes | none | — |
| B-09 | The in-plane coefficient triples | partly | answered: in relative terms it is flat | — |
| B-11 | Cd3As2 angle data not compared | yes (Na3Bi suffices) | none | — |
| B-12, F-07 | Wording is "consistent with"; phase not assigned | yes | none | — |
| C-04 | Orbital MR clearly falls with carbon (Fig. 2(c)) | no | Unsupported to Partially Supported | Fig. 2(c), p. 8: the suppression half is shown; the promotion half is not |
| C-05 | C12 range stated as insufficient | yes | none | — |
| E-06 | Doping trend also excludes impurity conduction | no | answered in part; confidence High to Medium | — |
| E-07 | NiTe2 field dependence differs | no | stated; confidence High to Medium | — |
| F-01 | "Essentially" allows isolated reports; ref. 14 is cited | yes (headline narrowed, not rejected) | none | — |
| F-04 | Negative MR, the core behaviour, is absent in C0 | partly | Contradicted to Partially Supported | Fig. 2(a,d), p. 8: absence of negative MR and positive C_W in C0 is shown; absence of PHE is not |
| F-05 | Negative MR only with carbon | yes | Sn alternative narrowed to C18 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 judged doping, which the claim does not address | Supported | group_A, synthesis | A-03, F-05 | yes |
| 2 | "SI-4 contains no analysis of the Fermi-level shift" overstated | limited to impurity conduction | group_A, synthesis | A-06 | no |
| 3 | Orbital-MR suppression (Fig. 2(c)) not weighed | Partially Supported | group_C, synthesis | C-04 | yes |
| 4 | F-04 rejected a claim whose negative-MR part holds | Partially Supported | group_F, synthesis | F-04 | yes |
| 5 | D-06 severity above its effect | Minor | group_D, synthesis | D-06 | severity only |
| 6 | B-09 did not say its conclusion holds in relative terms only | stated | group_B, synthesis | B-09 | no |
| 7 | Ref. 40 described as read only as abstract | corrected | group_B | B-06 | no |
| 8 | C-001 quotation did not cover the use in the Critical finding | replaced | citations.json, ref_48 | C-10, F-03 | no |
| 9 | Replies from the paper missing | added | groups B to F, synthesis | B-05, C-10, C-11, D-06, E-06, F-03 | no |
| 10 | "et al. et al." in Appendix B; a paraphrase in quotation marks | fixed | synthesis | D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read only as abstracts (see `citations.json`). Refs. 85 to 87 of the paper, mentioned in E-06, were not opened and nothing is concluded from them.
