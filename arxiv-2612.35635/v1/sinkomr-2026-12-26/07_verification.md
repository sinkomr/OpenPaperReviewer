# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source ended as error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Records of C-001 to C-006 matched on identifier lookup. C-007 is reported "not found" by the lookup script, which is the finding it records; the Handle API returned responseCode 100 for both Zenodo DOIs again on 2026-12-26.

Notes, not citation errors in the synthesis:
- C-001: the note and `04_references/ref_24.md` said the published main text had been fetched from the PMC page. The saved file is an error page. The published text was read in this phase from Europe PMC full-text XML, and both records were corrected. The "no reference measurement" quotation is from arXiv v2 and was matched there.
- Saved copies for C-004 and C-005 under the work folder are also error responses. Both quotations were re-checked against live pages in this phase. The file saved for C-003 is a different article; its quotation was re-checked against the Europe PMC abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 threshold | 20.6 aJ | 20.7 | 4 x 0.3 x (270e-6)^2 x (19620 x 9e-17 x 134) | yes |
| D-01, as written | 690 aJ | 687 | 20.6/0.03 | yes |
| D-01, paper's drive | n_c W_tw/(phi_s zeta) | same | Eint = phi_gel n_c W_tw/phi_s, drive Eint/(phi_gel zeta) | new |
| D-01, neighbours kept | 69 aJ needed, about 35 reached | 68.7; 34.9 | 20.6/0.3; 58.2 x 0.18/0.3 | new |
| D-01, 3% data | about 13 aJ | 12.6 | 1.4 x 1.13 x (0.123 x 80 - 1.85) | new |
| D-01, local phi_0 | 69, 41 aJ | 68.7, 41.2 | 20.6/0.3, 20.6/0.5 | yes |
| D-01, "820 is close to 690" | close | not comparable | 820 aJ is on the closure scale (SI S1(vi)); compare with 20.6 | no, removed |
| D-03 solver G | 134 kg/m^4 | 133.5 | 2.67e-3/2e-5 | yes |
| D-03 IPS series G | 200 to 280 | 233 to 280 | 14 g/L over 6 or 5 cm | no for 200, corrected |
| D-03 hematocrit series G | not given | 160 | (1.097 - 1.089) g/mL over 5 cm | added |
| D-03 thresholds | 31 to 43 aJ | 36 to 43 | 20.6 x G/134 | corrected |
| B-06 3% neighbours at IPS 20% | not given | 0.34 | 4 pi x 0.03 x 80/90 | added |
| A-06 bond depths | 1.4, 4.9, 10.0 aJ | 1.38, 4.86, 10.0 | 1.13 x (0.123 IPS - 1.85) | yes |
| A-06 dextran energies | 250 to 1100 aJ | 251, 1105 | 5 and 22 uJ/m^2 x 50.24 um^2 | yes |
| D-04 E_buoy, phi_gel range | 19.8 aJ; 0.21 to 0.36 | 19.8; 0.21 to 0.36 | 19620 x 9e-17 x 4 x 2.8e-6; 19.6 x 0.3/28.2 and /16.2 | yes |
| D-05 flat spectrum | 1.94 mm | 1.94 | 2/(1/5 + 1/1.2) | yes |
| D-08 errors | 0.158, 0.154, 0.157 mm | same | Table S8 | yes |
| E-04 | about 4.4 | 1.4 to 2.9 for banding | 28.2/20.6, 60.7/20.6 | see defence pass |
| E-05 forces (figure re-read) | about 60 and 170 pN | about 63 and 170 | C-002 Fig. 4a | yes |

## 3. Quotations

All 38 claim texts were matched mechanically: 37 exact. A-06 was checked by hand; the only difference is a line-end hyphen ("optical-tweezers"). E-06 was extended to include the Zenodo clause, since its verdict rests on that clause. Citation quotations for C-001, C-002 and C-006 were matched against the downloaded PDFs, C-003 to C-005 as in section 1.

## 4. Consistency

`claims.json` was rebuilt from the blocks after the corrections; the build reports 0 problems. The synthesis appendix was updated for B-06, D-10 and E-04.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | Cells in a locally jammed aggregate keep their neighbours on dilution, so phi_0 cancels; the closure has no fitted factor | no | answered with evidence; finding restated (excess 1/phi_s, not 33); verdict and severity kept | p. 7 removes phi_0 only. Eqs. 6, 10, 11 and SI S12 show the rest is not covered |
| A-06 | The first peak alone is a stated working hypothesis; the integral is defined as work against the bond | yes | none | — |
| B-06 | The sentence says the shell is not produced by crowding; at 3% it is as strong or stronger | no | verdict lowered from Unsupported to Partially Supported; severity Major kept | SI S12: no peak at IPS 0, peak present at IPS 20 and 80. The neighbour count still does not carry over |
| C-02 | Athermal network; strong-adhesion HNC limit (SI S4) | yes | none | — |
| C-03 | Algebra follows from Eqs. 2, 8, 9 | yes | none | — |
| C-04 | SI S1(v): the simulations do not depend on phi_gel; the choice and its effect are disclosed | partly | answered; block and I-3 now say so; Major kept because Eq. 14 depends on it | — |
| D-03 | The solver gradient equals that of the hematocrit series (1.089, 1.097 g/mL) | no | answered with evidence; finding narrowed to the IPS series; Major kept | Fig. 6 caption answers it for the hematocrit series only |
| D-04 | Eq. 14 has no length and both sides are measured | yes | none | — |
| D-05 | The multi-peak spectrum and centroid stability are disclosed | yes | none; kept Major because l and its 7% uncertainty ignore the line width | — |
| D-06 | The Discussion says time-resolved data would decide | yes | none; the abstract states the frozen mode as fact | — |
| D-08 | The claim is literally true and the residuals equal the sample spread | partly | block states what the null comparison shows; Major kept because of the 1.6 drive factor | — |
| D-10 | The claim reports Table S6 runs; SI S13 explains that times depend on seeding | no | verdict changed from Contradicted to Partially Supported; severity lowered from Major to Minor | Table S6; SI S10 (times stand only as a comparison with spin duration); SI S13 and p. 8 (dependence and the late IPS 63% crossing). No headline claim rests on the times |
| D-12 | SI S8 calls orientation the least constrained link and cites direct observation | yes | none; the Discussion asserts it without that caveat | — |
| E-01, E-02 | The Discussion states the length needs a further mechanism | yes | none; the abstract does not carry the caveat | — |
| E-04 (Contradicted) | The preceding sentence restricts it to banding conditions | no | verdict changed to Partially Supported; Cosmetic kept | p. 9, previous sentence; threshold in SI S1(v) |
| E-06 (Contradicted) | Records may be reserved until publication | yes | claim text extended | — |
| B-07, E-05 (Contradicted) | Incomplete media list; method difference in forces | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 presented the whole factor of 33 as unsupported and did not test the neighbour-conservation reply | Restated as an excess of 1/phi_s (4 to 7); added the 3% data | group_D, 06, claims.json | D-01 | no |
| 2 | 820 aJ (closure scale) compared with 690 aJ (no closure) | Comparison removed | group_D, 06 | D-01 | no |
| 3 | Experimental gradient given as 200 to 280 without noting the hematocrit series at 160 | Corrected | group_D, 06, ref_24 | D-03 | no |
| 4 | B-06 judged a broader claim than the sentence makes | Re-judged | group_B, 06, claims.json | B-06 | Unsupported to Partially Supported |
| 5 | D-10 called Contradicted although Table S6 gives the quoted values | Re-judged and re-rated | group_D, 06, claims.json | D-10 | Contradicted Major to Partially Supported Minor |
| 6 | E-04 ignored the preceding sentence | Re-judged | group_E, 06, claims.json | E-04 | Contradicted to Partially Supported |
| 7 | E-06 quotation covered GitHub only, verdict rested on Zenodo | Quotation extended | group_E, 02, claims.json | E-06 | no |
| 8 | Published text of C-001 recorded as read when the fetch had failed | Read and recorded | citations.json, ref_24 | — | no |
| 9 | C-04 did not say the simulations are independent of phi_gel | Added | group_C, 06, claims.json | C-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003 and C-005 were read as abstracts, C-002 and C-006 as preprints.
