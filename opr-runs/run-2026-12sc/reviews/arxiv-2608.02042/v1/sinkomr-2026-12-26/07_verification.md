# Verification log

Done in a fresh context: yes
Web access: yes

Mechanical checks: `verify_citations.py` on the citations table (10 of 10 records match, including C-010 added here; the titles of C-005 and C-008 differ only in markup and were compared by hand); `build_claims.py` with the paper's text.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found to be in error or could not be opened. Valid: C-001 to C-009 (9 sources). The quotations of C-001 and C-004 to C-009 were matched against the downloaded full texts; the abstracts behind C-002 and C-003 were fetched again from Europe PMC.

Two changes to the table:

- C-002: an open full text exists (accepted manuscript on OSTI), which Phase 4 had not found. It was read; the D-02 verdict, drawn from the abstract alone, did not hold.
- C-010 added: Ref. 13 (preprint arXiv:1901.10404v1) supplied a statement in the D-07 block but had no entry. Record matches; abstract and relevant passage read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1: residual resistance at 210 GPa | about 48% | 48% | 24.5/51 (174 GPa: 4/51 = 8%) | yes |
| B-03, I-2: onsets at 146–147 GPa (marker centres in Fig. 5) | S#2 73 K, S#3 69 K | 72.8 K, 69.1 K; S#1 74.7 K | 4.393 px/GPa, 4.478 px/K | yes; the text gives 72 K for S#2, now stated |
| B-04: slope below 60 GPa | 0.55 K/GPa | 0.55 | least squares, nine points plus (0, 16): 0.552; without: 0.553; (48 − 16)/58 = 0.55 | yes |
| C-03: midpoint at 146 GPa (Fig. 3) | about 53.5 K | 53.5–54 K | read from Fig. 3a–b | yes |
| C-05: linearised slopes | 110 and 45 T; 2.4 and 3.5 T/K | 111, 45 T; 2.44, 3.47 T/K | 7/(1 − 0.937); 7/(1 − 0.845); /45.5; /13 | yes |

## 3. Quotations

All 31 claim texts were compared with the paper's text: 29 matched exactly; C-05 matched as words only (the symbol μ0Hc2) and D-07 did not match (a line-break hyphen in "electron-doped" and the δ glyph). Both were checked by hand and are verbatim. Short quotations elsewhere in the files were matched mechanically; the synthesis quoted D-06 as "decrease monotonically above 7 GPa", omitting words, now restored.

## 4. Consistency

Before the changes below, `claims.json` agreed with the blocks. After them it was rebuilt from the registry and blocks, and the synthesis table was updated to match. The headline list in `00_extraction.md` (eight items, taken from the whole text) is wider than the five claims flagged headline in the registry (title and abstract). Treating C-05, E-02 or E-03 as headline would not change a severity of E-02 or E-03; C-05 is kept as not headline.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The drop is 92% complete at 174 GPa and evolves smoothly to 210 GPa | yes, in the block and I-1 | none (Major): no field or current test above 80 GPa | — |
| B-03 | The text says 74.5 K is S#1's value at its highest pressure, and calls the decline mild | partly | none (Major): the abstract gives it as the peak of the dome, and a narrower form (plateau) is what stands | — |
| D-05 | The sentence means the highest measured values | partly | verdict changed from Contradicted to Unsupported (no datum excludes a Nd maximum near 75 K; none shows one); Major kept | — |
| E-01 | Zero resistance at 165 GPa alone is far beyond every compared oxide, and the claim is about what has been observed | no | verdict raised to Supported; severity Major removed | p. 4 and Fig. 2d (zero resistance at 165 GPa); Fig. 5 (other series end far lower). The incomplete 210 GPa data and the unknown limits of other oxides do not affect a statement about what has been observed |
| E-02 | Both compounds show large enhancement, so f moments cannot matter much | yes, as the strongest reading | none (Major): "NiO2 planes govern" is not shown | — |
| E-03 | Onset at 210 GPa is still far above ambient, so pairing stays robust | partly, in the strongest reading | none (Major): transport onset does not measure pairing strength | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 judged Contradicted from the abstract of Ref. 1; the full text gives an onset of 14.9 K and shows films starting to fall near 17 K | Block, source note, synthesis and C-002 revised | group_D, ref_1, synthesis, citations, claims | D-02 | Contradicted to Partially Supported |
| 2 | D-05 rated Contradicted although the data only fail to show the common peak | Verdict and wording revised | group_D, synthesis, claims | D-05 | Contradicted to Unsupported |
| 3 | E-01 lowered for reasons that do not touch the claim | Block, I-1, strengths list and headline table revised | group_E, synthesis, claims | E-01 | Partially Supported to Supported |
| 4 | I-1 cited C-009 as if it were the search for comparable reports | Sentence removed; the E-01 block separates source and search | group_E, synthesis | E-01 | no |
| 5 | Ref. 13 used without a citation entry | C-010 and source note added; limits updated | group_D, ref_13, citations, synthesis | D-07 | no |
| 6 | Misquotation of D-06 in the synthesis; a shortened quotation in the extraction notes | Restored | synthesis, extraction | D-06 | no |
| 7 | S#2 value at 147 GPa given only as a figure reading | Text value added | synthesis | B-03 | no |

Final sweep: no source is marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Refs. 3–7, 9–11 and 14, plotted in Fig. 5, were not opened and have no entry; the review cites nothing to them, and its assessment of E-01 takes their pressure ranges as the paper plots them.
