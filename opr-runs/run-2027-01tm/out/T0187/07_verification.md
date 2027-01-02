# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Chen et al., PNAS 114, 816 (2017), read as arXiv:1701.07726v1 | full_text | error | unsupported | Statement that it leaves the topological nature of the edge states open removed (that is its introductory motivation; it reports band inversion supporting a topological insulator state). D-02 and I-1 rewritten; verdict unchanged. |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources).

Record lookup: all 11 DOI records match. Every recorded quotation was found in the downloaded text. The source text behind Critical, Major and Contradicted findings (C-001, C-003, C-004, C-008, C-009, C-010) was read at the relevant passages. One statement attributed to C-009 in C-04 and I-5 ("asymmetric contrast at large topographic structures") went further than the source and was reworded. The wrong DOIs of references [4], [5] and [15], and the DOI of the intended Eisele article, were confirmed by record lookup; they are record checks, not sources the review relies on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 110.1 meV | 110.1 | 1239.84 / 11262 | yes |
| A-02, I-1 | 116.4 meV | 116.4 | 1239.84 / 10652 | yes |
| B-02 | 12.4 and 6.9 layers | 12.4 and 6.9 | 9/0.725; 5/0.725 | yes |
| B-08 | 0.49; 6/11 = 0.545; step ratio 0.56 | 0.48–0.50; 0.545; 0.556 | pixel reading of Fig. 4d; 5/9 | yes |
| B-09, B-10, I-2, I-3 | FWHM 0.28→0.23 and 0.27→0.24 µm | 0.29→0.22 and 0.25→0.20 µm | colour-traced Fig. 4d, half of normalised peak, zero baseline | no, corrected |
| C-05, I-4 | STM relative 0.15, 0.5, 1 | 0.12, 0.29, 1 | means of the three branches of ref. [6] Fig. 3d: (2,3,0), (7.5,4.6,0), (13.5,16,11) meV | no, corrected |
| C-05 | Fig. 4a relative 0.55, 0.65, 1 and 0.4, 0.9, 1 | 0.55, 0.65; 0.38, 0.92 | 0.27/0.49, 0.32/0.49; 0.10/0.26, 0.24/0.26 | yes |
| C-05, I-4 | 3.5 kT = 18 meV at 60 K | 18.1 meV | 3.5 × 0.08617 × 60 | yes |
| D-06 | 66–110 nm | 66–110 nm | 2 × 329 meV nm / (10 or 6 meV) | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's plain text: 30 exact, 3 as words only (A-06, E-03, F-01) and 6 not found (A-03, B-10, C-05, E-01, E-02, F-05). The six were checked by hand and are verbatim; the misses come from page breaks, hyphenation and superscripts. A-04 was verbatim but cut the sentence before its qualifying words ("to probe nanoscale spin-polarized edge modes"); the quotation was extended. Two loose quotations in the synthesis (I-3, I-7) were replaced by the paper's words or removed.

## 4. Consistency

The synthesis appendices held placeholders in place of the verdict and source tables; both were generated from `claims.json` and `citations.json`. No verdict, severity or confidence differed between blocks and `claims.json`, which was rebuilt after the corrections. The synthesis and `run.json` gave citation verification as partial although no cited source was unverified.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | STM on this material shows split edge states at steps; the brightening sits at steps, is absent on Au and starts at a similar field | yes, I-1 | none; severity Critical on re-rating, since no narrower form identifies split, spin-polarised modes | — |
| A-03 | Heterodyne detection gives amplitude and phase, so a projected signal carries phase | yes: no phase image or current model is shown | none (Major) | — |
| A-05 | The Au maps at 0 and 3 T show no new lines by eye | yes | none (Major): it is the only control against an artefact | — |
| B-04 | An overall rise with field is shown; the sentence does not promise a strict rise everywhere | no | verdict raised to Supported, severity removed | Fig. 2i–k (p. 5: steps rise 0→3 T), Fig. 3h–k and Fig. 4a (p. 6, 8: ridge rises at 2, 3, 4 T); no conclusion depends on growth from 3 to 4 T at the steps |
| B-08 | "Nearly linearly" matches the measured ratio to within reading error | yes, I-2 | none (Major) | — |
| B-09 | The paper says only "slightly", and both steps narrow | partly | none (Major); widths corrected, "comparable to reading uncertainty" replaced | — |
| C-01 | AFM and Sobel images show a sharp boundary | yes | none (Major) | — |
| C-04 | The claim says only "consistent with" | yes | none (Major); C-009 wording narrowed | — |
| C-05 | The claim asserts only low-field weakness and emergence above about 2 T | added to block | none (Major): STM data not shown and Fig. 4a is already sizeable at 2 T | — |
| C-06 | The evidence is the correspondence of C-05 plus localisation at edges | yes | none (Major) | — |
| D-01 | The cancellation refers to two opposite-momentum flows | yes, derivation | none (Major) | — |
| E-04 | Worded "We anticipate" | partly | none (Major): p. 11 goes on to say the data reveal that conductance rises with layer number | — |
| E-06 | A gap of about 10 meV is far below 116 meV | yes | none (Major): per-layer preservation rests on B-08 | — |
| F-01 | The cited work does report suppression in DC and microwave transport | added to F-01 | none (Major): the contrast is across materials and observables | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-003 misdescribed | See section 1 | group_D.md, ref_5.md, citations.json, 06_synthesis.md | D-02 | no |
| 2 | STM splitting values misread (third branch is zero at 2 and 3 T) | Per-branch values and means given | group_C.md, 06_synthesis.md | C-05 | no |
| 3 | Fig. 4d peak widths inaccurate | Re-measured | group_B.md, 00_extraction.md, 06_synthesis.md | B-09, B-10 | no |
| 4 | C-009 overstated | Reworded | group_C.md, 06_synthesis.md | C-04 | no |
| 5 | A-04 judged on a truncated sentence | Full sentence quoted and re-judged; severity stays Minor | 02_claims_registry.md, group_A.md, 06_synthesis.md | A-04 | Contradicted → Partially Supported |
| 6 | B-04 severity did not survive the defence pass | See section 5 | group_B.md, 06_synthesis.md | B-04 | Partially Supported (Major) → Supported |
| 7 | F-01 omitted what ref. [3] says about DC transport | Added | group_F.md, 06_synthesis.md | F-01 | no |
| 8 | Appendices A and B were placeholders | Generated | 06_synthesis.md | — | no |
| 9 | Citation-verification line said partial | Set to all | 06_synthesis.md, run.json | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the statement marked as an error.

## 7. Outcome

Citation verification: all.

Sources still unverified and the statements that rest on them: none. Several were read as arXiv versions rather than the published text (see `citations.json`). The supplementary information of the later published article was not obtained (A-06), and checklist items P-17 to P-19 rest on judgement rather than a source.
