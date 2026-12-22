# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the review's scripts, without the writing context)
Web access: yes (some hosts blocked)

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). All five records matched in `verify_citations.py` (Crossref). C-002, C-004 and C-005 quotations were matched in the full texts fetched in this run. C-001 and C-003 quotations were matched against the abstracts from OpenAlex; full text was not reached (C-001 repository blocked; C-003 publisher HTTP 403, no open copy listed). The D-04 finding uses C-003 for a statement its abstract makes, and keeps Medium confidence.

The paper's references listed in `01_checklist_and_references.md` with a record check only have no citations-table entry: the review attaches no statement about their content to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, D-04, I-1 | row/bulk at 1.42 V: 1.4 (row 1), 1.4-1.6 | 1.43, 1.60, 1.51 | 53.2, 59.7, 56.5 / 37.3 pS (`dig.py` rerun, figure viewed) | yes |
| D-03, I-1 | row 1/bulk 0.9 (1.31 V), 1.6 (1.585 V) | 0.93, 1.62 | 31.0/33.2; 35.4/21.9 | yes |
| D-03 | edge minus bulk at 1.31, 1.42, 1.585 V | -2, 16, 13; 19, 22, 9; 6, 19, 2 pS | rows 1-3 minus bulk | added; the earlier "edge excess does not peak at 1.42 V" was true of the ratio only |
| D-04, I-1 | model ratio 1.9, 1.2, 1.1 | 1.91, 1.21, 1.08 | `run2.py` rerun | yes |
| D-04, I-1 | gap 0.06 eV | 0.059 | -2.142 - (-2.201) eV, `run.py` | yes |
| C-07, I-2 | in-gap state survives at U = 0, ±0.05 eV, not at ±0.10 eV | same; checked also for ky = 0.7π to 1.0π | `tb.py` sweep; at ±0.07 eV it survives over part of the range; at ky = π, U = +0.10 eV an edge state sits 0.002 eV above the gap | yes, wording added |
| D-10 | upper 1.39, 1.45 V; lower 0.93, 0.99 V; flat 0.88, 1.07 V | same | E + 3.59 V for -2.20, -2.14, -2.66, -2.60, -2.71, -2.52 eV | yes; but "off by about 0.1 V" assumed one pairing (see section 5) |
| E-02, I-4 | feature widths 0.1-0.3 V, gap 0.06 eV | consistent with Fig. 3(d) | read from figure | yes |
| A-02 | frame about 50 nm | about 51 nm | 10 nm bar about 0.195 of panel width | yes |
| A-04 | 1.949 nm, 51 deg | 1.949 nm, 51.05 deg | √31 × 0.350; 60 - atan(√3/11) | yes |
| C-01 | 0.423 against 0.41 eV | same | 3 × 0.141; -2.16 - (-2.57) | yes |
| C-04 | 97% and 73% on outermost column | 0.968, 0.73 | `run.py` | yes |

## 3. Quotations

All 34 claim texts were compared with the paper's text by `build_claims.py`: 31 exact, 2 matched as words only (A-02, B-06), 1 not found (B-03). The three were checked by hand and are verbatim; the differences are a superscript and page breaks. A-08 was mislocated (p. 8, is p. 7); corrected. Other page locations in `claims.json` agree with the PDF.

## 4. Consistency

Before this phase the citation-verification line and `run.json` said partial while `citations.json` held five confirmed sources; both set to all. After the changes below, `claims.json` was rebuilt from the registry and blocks; verdict, severity and confidence agree with Appendix A (validator).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 (Major) | The claim is made for the TB model, where the Zak phase range matches ES5 exactly; the paper calls it a generalisation without chiral symmetry. The edge shift needed is about as large as t1 | yes: the narrower statement is the ideal ribbon | none; ky sweep added | — |
| D-03 (Major, Unsupported) | Bias-dependent maps are in Fig. S4 and Movie S1; the absolute edge excess in Fig. 3(d) is largest near 1.42 V | no | verdict changed to Cannot Evaluate, severity lowered to Minor | p. 8 (Fig. S4, Movie S1) and Fig. 3(d): the evidence is in material not seen, and the spectra do not contradict the claim. The edge-state conclusion is still judged under D-04 |
| D-04 (Major) | Spectra, maps for both chiralities, TB and a wider-area profile (Fig. S3) agree; ES5 is predicted between the two bulk maxima, so a 30 mV separation is expected | partly | answered: two weak arguments removed (the bulk peak as counter-evidence; row intensities, since all rows lie on the outermost molecules); verdict and severity kept, since set point, off-bias maps and a control edge are not in the main text | — |
| D-05 (Major, Unsupported) | Fig. 3(b) and Fig. 4(b) are both confined to the edge molecules | no | verdict changed to Partially Supported; severity kept, as the headline assignment still needs a quantitative comparison | Figs. 3(a,b), 4(b) (pp. 7-10): confinement agrees; a site-by-site match is not shown |
| D-10 (Major) | p. 10 assigns 0.99 and 1.11 V to two vHS peaks and two flat bands together; each is within 0.04 V of one; only two visible, rows 2 and 3 "not straightforward" | no | severity lowered to Minor | p. 10: the limitation is stated; the 1.42 V assignment rests on the upper manifold, which matches to 0.03 V |
| D-11 (Major) | p. 10 says why only two of four peaks are seen | yes | none: the p. 4 sentence and the Fig. 3 caption still say the flat-band signatures are confirmed | — |
| E-02 (Major) | "Nearly ideal" refers to the upright moieties and simple orbital structure compared with layered inorganics (p. 12) | no | answered in I-4; severity kept: a headline claim that stands only in narrower form is Major | — |

No finding is Critical. C-05 is Contradicted (Minor): Hu et al. opened; the reply that "such states" means only the Type I/II states is already given in the block.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 judged Unsupported although its evidence is in the unavailable supplement | Cannot Evaluate, Minor | group_D, synthesis, claims.json | D-03 | yes |
| 2 | D-05 judged Unsupported although confinement agrees; argument from row intensities did not follow | Partially Supported, Major kept | group_D, synthesis, claims.json | D-05 | yes |
| 3 | D-10 severity and "off by 0.1 V" ignored the paper's four-feature assignment | Minor; wording corrected; removed from I-3 | group_D, 05_methods, synthesis, claims.json | D-10 | severity only |
| 4 | "Edge excess does not peak at 1.42 V" and the 30 mV bulk-peak argument overstated | restated | group_D, 05_methods, synthesis | D-03, D-04 | no |
| 5 | C-07 edge test given at ky = π only | ky range and edge-of-gap position added | group_C | C-07 | no |
| 6 | B-05 pointed to D-07 for energy offsets | D-10 | group_B | B-05 | no |
| 7 | A-08 location p. 8 | p. 7 | registry, group_A, ref_32, 00, 01 | A-08 | no |
| 8 | Citation verification partial; C-003 `used_for` lacked B-03 | all; added | synthesis, run.json, citations.json | — | no |

Final sweep: no source is marked as an error, so none is in use as one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-001 (B-04, B-05) and C-003 (B-03, D-02, D-04) were read as abstracts only.
