# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Hedrick et al., arXiv:2603.13183 | full_text | error | other | patched: A-02 and I-2 now give all three AlOx values |
| C-009 | Zeng et al., arXiv:1407.0173 | full_text | error | other | patched: thickness spread corrected |
| C-011 | Ref. [11], manuscript in preparation | none | could not open | — | kept, marked unverified |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-010 (8 sources). Titles and first authors of C-001 to C-010 were matched against their arXiv listings (the bundled record script timed out at 180 s). Quotations for C-002 to C-010 match the source text mechanically; the C-001 quotation matches by eye (a math symbol defeats the match). The journal records of Martinis 2005 and O'Connell 2008 and the DOI of [16] were confirmed at Crossref. The absence of any silicon-oxide result in [26] rests on a text search.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | mean T1 1.03 ms | 1.033 ms | 12.39/12 | yes |
| B-02 | mean Qavg 1.57e7 | 1.573e7 | 18.87/12 e7 | yes |
| B-10 | 15 min 50 mbar, 20 min 10 mbar, as in [8] | same | paper p.11; source Methods | yes |
| A-11, I-1 | rate about 10 times below tunnelling | 10.9 at phi = 1 eV | 2 sqrt(2 m_e phi)/hbar = 10.25 nm^-1; /0.94 | yes |
| I-1 | R0A at 1.5-2 nm 3-5 times below AlOx band | 2.5-6 against band 0.53-0.72 | 0.12-0.22 read from Fig. 1e | yes, approximately |
| A-02 | ratios about 17, 27, 160 | 16.5, 27.2, 158 | 1.82e-3, 2.99e-3, 1.74e-2 over 1.1e-4 | yes |
| A-06 | linear rescaling 5.3e-4 | 5.30e-4 | (4.1e-3 - 1.13e-3) x 2.5/14 | yes |
| C-01, C-02 | 58.1 and about 18.5 TLS/GHz | 58.1, 18.53 (paper 18.6) | means of Table 5 | yes, rounding |
| C-08 | factors 3.3 and 1.5 | 3.33, 1.53 | 1.7/0.51, 5.8/3.8 | yes |
| D-01 | 29 of 45 HV | 29 HV, 16 UHV | count of Table 1 of [8] | yes |
| A-10 | 205, 347 nA/um^2 | 205, 347 | 62/0.3025, 105/0.3025 | yes |
| B-01 | Q = 2.8e7 | 2.81e7 | 2 pi x 1.31 GHz x 3.42 ms | yes |
| B-08 | r = -0.20 | -0.200 | EJ/EC from f and EC against T2R | yes |
| C-10 | 1.7, 2.2, 4.0 | 1.67, 2.18, 4.02 | Table 6 averages | yes |
| A-12 | R0A varies 3.6 times over a factor 25 | about 3 times over 15-fold in one series | 15^0.41 | no; corrected |

## 3. Quotations

All 46 claim texts were matched against the paper's text: 29 exactly, 15 as words only (symbols, superscripts), 2 not found (B-01, B-08), both checked by hand and verbatim. Page locations were checked page by page; 11 registry locations were wrong and several quoted page numbers in the blocks, mostly by one page, and were corrected.

## 4. Consistency

No difference was found between the blocks and the synthesis table before this phase. All changes below were applied to both, and claims.json was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Junctions at 1.5-2 nm SiO2 conduct better than the AlOx control, so no full AlOx barrier lies under the SiO2; the residual oxide is disclosed | no | answered with evidence: added to A-01 and I-1; Major kept, since the abstract states replacement and 1.1 nm Al oxide is measured | — |
| A-02 | Fig. 1a inset shows both oxides with uncertainty bands, using [16] | partly | answered; wording on uncertainty and AlOx values corrected; Major kept | — |
| A-07 | Fig. 1c shows no Al in the barrier | yes (projected map cannot resolve a sublayer) | none | — |
| A-09 | The text only attributes; the SI says the peak's nature is unknown | no | severity lowered to Minor | SI p.15: the intermediate peak's nature is unknown and "may arise" from the interface; replacement itself is judged in A-01, so no further conclusion changes |
| A-16 | p.2 presents the factor as the paper's own estimate using [16] | no | severity lowered to Minor | p.2: "Based on these measurements we estimate ... 30 times lower than that of Al2O3 [16]"; the value is judged in A-02, leaving a citation correction |
| B-10 | Oxygen is only used to close pinholes; the process stays compatible | partly | severity lowered to Minor | p.2 and Methods p.11 state the O2 steps openly; compatibility (B-09) stands once "replacing" is corrected to "adding" |
| B-11 | An outlook remark about deposited barriers in general | no | severity lowered to Minor | p.3 "More broadly ..." paragraph; no result or headline claim rests on it |
| C-01 | All SiO2 qubits are lower, also fixed-frequency; SiO2 chips with equally poor witnesses still show few TLSs | no; the review had called the Al2O3 chip among the worst | reasoning corrected; Major kept (one Al2O3 flux chip, areas unstated) | — |
| C-04 | Hedged ("suggest"), and locating the TLSs is named as future work (p.3) | partly | Major kept: the abstract places the difference in the junctions | — |
| C-08 | Medians in ED Fig. 11c, d are similar | partly | verdict changed to Partially Supported, confidence Medium | ED Fig. 11c, d (SI p.25-26): similar medians, so "comparable" holds for medians but not the means quoted in the SI |
| D-01 | [8] finds no HV/UHV difference in fluctuation span; reduced-AlOx data point the same way | partly | both added to D-01 and I-3; Major kept (historical, differently processed control) | — |
| D-05 | Reduced-AlOx qubits lack the tail although their barrier is AlOx on the leads | yes, unpublished and unmatched data | none; Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Al2O3 chip called among the worst although two SiO2 chips overlap it | stated the overlap | group_C, synthesis | C-01 | no |
| 2 | "40 % uncertainty alone gives 30 +/- 12" assumed which AlOx value was used; "no uncertainty attached" ignored the inset bands | all AlOx values given; wording fixed | group_A, ref_16, synthesis, citations | A-02 | no |
| 3 | Transport evidence against a thick AlOx layer omitted | added | group_A, synthesis | A-01 | no |
| 4 | Reduced-AlOx set described as matching SiO2 without the 1.5x excess | added | group_D, methods, synthesis | D-01, D-05 | no |
| 5 | HV/UHV confound stated without [8]'s null on fluctuation span | added | group_D, citations | D-01 | no |
| 6 | C-08 judged Contradicted although medians agree | lowered | group_C, synthesis | C-08 | yes |
| 7 | Four severities too high (see section 5) | Minor | group_A, group_B, synthesis | A-09, A-16, B-10, B-11 | severity only |
| 8 | Area factor and AlOx thickness spread | corrected | group_A | A-01, A-12 | no |
| 9 | Page numbers | corrected | registry, blocks, reference cards, extraction, checklist, synthesis | several | no |
| 10 | [11] had no citations entry | added as C-011, unverified | citations, ref_11, synthesis | D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref. [11], unpublished): the description of the reduced-Al2O3 qubit set in D-01, D-05 and I-3, taken from the paper's own ED Fig. 12 and SI p.26.
