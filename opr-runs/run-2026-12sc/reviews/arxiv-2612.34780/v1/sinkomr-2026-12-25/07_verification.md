# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open. Records: `verify_citations.py` reported 10 matches of 10 (C-009's title was compared by hand with the OpenAlex record; no retraction or correction was reported). Content: C-001, C-002 and C-009 read in preprint form (relevant passages); the other seven at abstract level (OpenAlex or arXiv abstract), fetched in this phase.

Valid: C-001 to C-010 (10 sources). C-009's quotation was replaced by one that states the edge behaviour it is cited for. C-003 supports only "good correspondence"; the review no longer draws a verdict from the difference between that and "one-to-one".

Reference [37] was not reached and no statement relies on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 slopes, residuals | -16.0, -10.8, -7.2, -4.3, -4.3 Oe/A; 1.8, 1.0, 0.7, 0.5, 1.1 Oe | same | least squares on points checked against an enlarged Fig. 4 | yes |
| D-02 reduced chi-square | about 6 and 3.5 | 6.3 and 3.5 | sum (r/0.5)^2 / (n-2) | yes |
| I-1, F-02 thresholds | 16 Oe at 1.5 A vs 22.6; 35 Oe at 1.0 A vs 49.1 | same | read from Fig. 4 | yes |
| B-03 | about 20 % | 19 % | (27 - 21.8)/27 | yes |
| D-04 | sheet current 4000 A/m, tens of Oe | 4000 A/m, about 50 Oe | 1 A / 0.25 mm; 4000 A/m x 4pi/1000 | yes |
| F-04 | about 1 Oe for 0.1-0.2 A | 0.4 to 2.6 Oe | Fig. 4: 49.1-48.7; 36.6-34; 29.2-28; 23.8-23 | no, corrected |
| E-05 | 25 Oe m(T) starts -6.3e-3 emu vs -9.6e-3 on m(H) | consistent | Fig. 5g and Fig. 2g inset, enlarged page | yes |

## 3. Quotations

`build_claims.py --paper`: all 34 claim texts found exactly. Quotations in the synthesis are single words or short terms from the figures and text ("Stable", "metastable").

## 4. Consistency

No mismatch before the changes below. After them `claims.json` was rebuilt from the blocks and the synthesis table updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | Nb-C2.0 already avalanches on the field ramp at 20 Oe, so that state is metastable for the sample pulsed; the Nb-I2.0 boundary is uncertain by several Oe | partly; the block noted the channel dendrites but judged against another sample's boundary | verdict Partially Supported to Supported; severity Major to none; confidence High to Medium | Fig. 3a, c (dendrites before any pulse); p. 5 (metastable region defined by avalanches during field sweeps). The claim is that a pulse can trigger avalanches in such a state, and Fig. 3b, d show it. The map's failure to cover Nb-C2.0 stays in I-1 |
| D-02 (Major) | The claim is only "approximately linear" over the range studied; R2 is 0.87 to 0.99 and residuals are at most about 6 % of the threshold | no | verdict Partially Supported to Supported; severity Major to none | p. 8 and Fig. 4. Excluding the zero-current points from the other samples leaves the linearity unchanged (R2 0.86 to 0.98). Single determinations and unexplained error bars are missing uncertainty, kept as a minor note |
| E-03 (Major) | Moment is flat from 2.5 K until the first step in all five runs; every event, in imaging and magnetometry, comes while warming at fixed set field | no; the block called only for an isothermal hold, and E-01, the same causal statement, was already Supported | verdict Partially Supported to Supported; severity Major to none | Fig. 5g and Fig. 5a-c, Sec. 3.3. A missing control is a note under the rubric. The flat parts are short (0.3 to 1.3 min), so confidence stays Medium and the hold is still listed |
| E-05 (Major) | The 25 Oe steps are on the drawn boundary within reading accuracy, imaging already has three dendrites at 25 Oe, and all curves are smooth above the region's temperature limit | no | verdict Partially Supported to Supported; severity Major to none | Fig. 2h (about 25 Oe at 3 K), Fig. 4 (22.6 Oe onset), Fig. 5a, Fig. 5g above 4 K. No run below the boundary is a missing control, kept as a note |
| F-01 (Major) | The threshold's dependence on current and width is stated (abstract, Fig. 4), so "stability" includes the perturbation | yes in part (block: that reading is circular) | kept; confidence High to Medium, since experts could weigh the wording differently | — |
| F-02 (Major) | "Stable region" means above Tth; p. 8 says current lets nucleation be reached at a lower field | partly | kept; confidence High to Medium; p. 8 passage added to the block. Fig. 2h draws the region below H1th as stable, and the pulse data give avalanches there | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 was Partially Supported although only the abstract was read and Phase 4 recorded "Could not access"; the source's title claims "equivalence" | Cannot Evaluate (Minor kept); title noted | group_B, ref_26, synthesis | B-04 | yes |
| 2 | Defence pass (section 5) | verdicts, summaries, I-1 to I-3, sections 1, 2, 4, 8, 9 and Appendix A revised; I-2 and I-3 became minor notes | group_C, group_D, group_E, group_F, synthesis | C-01, D-02, E-03, E-05, F-01, F-02 | yes (C-01, D-02, E-03, E-05) |
| 3 | B-06 called the 4 K limit of the 2008 study a "lower limit" | upper temperature limit | group_B | B-06 | no |
| 4 | F-04 figure "about 1 Oe" | 0.4 to 2.6 Oe | group_F | F-04 | no |
| 5 | The 30 % scatter was quoted without saying it was measured in MgB2 | material stated | group_D, ref_35 | D-02 | no |
| 6 | C-009 quotation did not state the point it was cited for | replaced; access full_text | sources.md, synthesis, citations.json | A-02 | no |

`05_methods.md` is left as the Phase 5 record; its "Gap" entries describe missing information and controls, which remain true.

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Seven of ten sources were read as abstracts only.
