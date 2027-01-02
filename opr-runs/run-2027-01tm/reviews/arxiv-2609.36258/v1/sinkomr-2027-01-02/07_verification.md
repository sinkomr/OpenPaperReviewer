# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Zeng et al., PRB 109, 104412 | metadata | could not open | — | stays unverified; the 2.7 K value and other statements from [39] remain marked |
| C-014 | Ortiz et al., JACS 147, 5279 ([33]) | metadata | could not open (record check only) | — | added to the table as unverified; no finding rests on it |
| C-016 | Wilson and Ortiz, Nat. Rev. Mater. | metadata | could not open (record check only) | — | stays unverified; only the printed volume is remarked on |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-017 (13 sources). The DOI and arXiv records of all 16 entries matched (`verify_citations.py`). Every recorded quotation was matched against the text of the PDF held for that source. The values behind the Contradicted and Critical findings were looked up again in the source text: 2.5 K and no 3.71 K in [40]; 8.81 and 9.71 muB in [40]; 0.29 me at 12 T and no 0.19 me in [58]; the masses in [56], [59], [65]; the 150-300 K fit and 9.29 K, 10.41 muB in [51]. Versions read are preprints or an accepted manuscript, as noted in `citations.json`.

Collect step: references [33] and [34] appeared in the reference triage without an entry; added as C-014 and C-013.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | plot value at 300 K | 19.02 mol Oe/emu | (300 − 6.63)/15.427 | yes |
| A-05 | 11.11 muB, 4.7 % above 10.61 | 11.109; 4.7 % | sqrt(8 × 15.427) | yes |
| A-12 | 26 % below | 0.743 and 0.739 | 12.7/17.1; 3.4/4.6 | yes |
| B-02, I-3 | 775 T, 1.62 kT at 3 and 6 points | 2.85, 5.96 | F/272 T | yes |
| B-03 | at most 108 T; 36 T start | 108.3 T; 36.0 T | 1/(1/30 − 1/41.5); 1/(1/41.5 + 1/272) | yes |
| B-07 | ratio 1.97 | 1.968 | 17.61/8.95 | yes |
| B-09 | 2.97 | 2.97 (2.06 against 85 T) | 175/59; 175/85 | yes |
| B-10 | 0.68 at 5 K, 0.09 at 15 K | 0.68, 0.085 | X/sinh X, X = 14.69 m* T/H | yes |
| B-11 | 0.63; 0.73; 0.58-0.70 me | 0.629; 0.734; 0.576-0.703 | least-squares LK refit of the nine read points | yes |
| B-13 | 1.8 times the largest | 1.78 | 0.64/0.36 | yes |
| D-01 | 6.65 against 5.1 kT | 30 % above (23 % if taken relative to 6.65) | 6.65/5.1 | yes |
| D-03 | "almost any low measured value has a nearby point" | no calculated marker between about 30 and 90 T up to about 38 degrees | pixel positions in the figure image embedded on p. 28 | no; corrected |

## 3. Quotations

All 39 claim texts were compared with the paper's text. 22 matched exactly and 14 with numbers and symbols ignored; the numbers of those behind Critical and Major findings (A-07, D-01) and of the Contradicted ones were checked by eye. A-01, B-12 and C-04 were not matched because of hyphenation at line breaks ("temperaturedependent", "Fermisurface", "Vd"); checked by hand, verbatim.

## 4. Consistency

No differences after `claims.json` was rebuilt from the blocks. The synthesis appendix was updated for B-03, B-08 and B-13.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Critical) | The text claims only "further support"; Sec. IV says the FM c-axis cell is lower than the nonmagnetic one, consistent with neutrons | partly | answered with evidence: that comparison cannot choose FM over AFM or fix a direction | — |
| A-07 (Major) | Page 6 and Sec. IV say H∥ab does not saturate; only the abstract's wording is loose | yes, in I-2 | none: the abstract, a headline statement, does not carry the caveat, and the headline rule gives Major to a claim that stands in narrower form | — |
| B-02 (Major) | The components also appear in the 15-41.5 T window (p. 7, Fig. 3(d)) | no; the block said no second window was shown | corrected and answered: the bumps are weak, on the 48 T tail, near 0.9 rather than 0.775 kT, and background dependence is still not shown. Severity kept | — |
| B-05 (Major) | The peak is there at every angle, and a bump is seen in the wider window | partly | answered with evidence (no distinct 680 T peak in Fig. 5(b) at 32 degrees) | — |
| B-12 (Major) | One mass was determined, and p. 7 infers different geometries from the angle dependence | partly | answered: the inference is qualitative | — |
| D-01 (Major) | "Overall": the 9 kT branch matches and the text admits the 600 T failure | yes, in I-5 | none; the 6.65 kT, 54 T and 1.62 kT gaps are not admitted | — |
| D-02 (Major) | The lower branch follows the calculation at 17-27 degrees | no | reply added to the block and I-5; severity kept, since 0-8 degrees differ by about 30 % | — |
| D-03 (Major) | Band 93 gives small orbits of this order, and a Fermi-level offset could shift them | no; the stated reason was wrong for 54 T | reasoning corrected; verdict and severity kept (overlapping markers make a Contradicted reading less secure) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 said no second window was shown for 775 T and 1.62 kT | Fig. 3(d) evidence added; I-3 heading and text softened | group_B.md, 05_methods.md, 06_synthesis.md | B-02 | no |
| 2 | D-03 and I-5 said the calculated values are dense enough to lie near any low value | Gap near 54 T stated instead | group_D.md, 06_synthesis.md | D-01, D-03 | no |
| 3 | D-02 omitted the agreement at 17-27 degrees | Added | group_D.md, 06_synthesis.md | D-02 | no |
| 4 | B-13 was Contradicted although its list is introduced by "including" and [56] reports heavier masses (for much larger orbits) | Verdict to Unsupported, confidence to Medium | group_B.md, ref_56.md, 06_synthesis.md | B-13 | yes: Contradicted to Unsupported |
| 5 | B-03 rested on an assumption about the markers | Extent of the Fig. 3(c) trace added; confidence to High | group_B.md, 06_synthesis.md | B-03 | no |
| 6 | B-08 did not consider that the sentence may refer to the temperature-dependent data alone | Reply added; confidence to Medium | group_B.md, 06_synthesis.md | B-08 | no |
| 7 | B-09 did not note that 175 T is about twice the 85 T maximum at 5 and 7 K | Added | group_B.md, 06_synthesis.md | B-09 | no |
| 8 | C-011 quotation was a fragment | Replaced with the full clause | citations.json | E-03 | no |
| 9 | [33] and [34] had no table entry | C-014 and C-013 added | citations.json, 06_synthesis.md | — | no |
| 10 | Defences for C-02 and B-12 not answered in the text | Sentences added | 06_synthesis.md, group_B.md | C-02, B-12 | no |

Final sweep: no source was found to be in error, so none had to be removed.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-004 ([39]): the 2.7 K transition temperature in A-02 and any agreement with [39] claimed in A-04 and A-11.
- C-014 ([33]): the record check in the reference triage only.
- C-016 ([1]): the remark on the printed volume number.
