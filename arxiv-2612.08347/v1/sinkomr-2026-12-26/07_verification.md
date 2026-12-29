# Verification log

Done in a fresh context: yes
Web access: yes, limited (hosts blocked by the network policy; sources were checked against copies read earlier in the run and records looked up again in Phase 7)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Mansfield et al. 1993 | abstract | error | unsupported | Patched: the review said the lens sits against the disc and at a designed spacing; the abstract says neither. A-04 and ref_21 rewritten; A-04 verdict rests on C-001 and Fig. 1a and stands |
| C-010 | Ref. [15], supplier page | none | could not open | — | Kept as unverified; lens data marked as the paper's |
| C-011 | Ref. [19], objective page | none | could not open | — | Kept as unverified; working distances marked as the paper's |
| C-012 | Ref. [6] | none | could not open | other | Sentence describing it dropped from D-01 |
| C-013 | Ref. [7] | none | could not open | other | Sentence describing it dropped from D-01 |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009 (8 sources).

- Records: `verify_citations.py` matched all DOI records. It flagged C-001, C-008 and C-009 only because the reference text had no year; the years were added.
- Quotations: those of C-001, C-004, C-007, C-008 and C-009 were matched mechanically against the saved full texts. Abstracts for C-002, C-003, C-005 and C-006 were fetched again from OpenAlex and contain the recorded quotations.
- C-007 (ref. [40]): the text of arXiv:2109.05158v2 has no ~20 µm separation; figures were not searched and the published text was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | 1190 nm, 783 nm, 34.2% | same | 0.61×546/0.28 = 1189.5; /1.519 = 783.1; 1 − 1/1.519 = 0.342 | yes |
| A-03, Topic 1 | m = 1/(1 − (n−1)s/R) | same | single convex surface, n/s' = (n−1)/R − 1/s, m = −s'/(ns); the flat exit face leaves lateral size unchanged | yes |
| Topic 1 table | m = 1.00, 1.04, 1.12, 1.26, 1.52, 2.08 | same | n = 1.519, R = 1.5 mm, s = 0, 0.1, 0.3, 0.6, 0.99, 1.5 mm; m = n exactly at s = R/n | yes |
| Topic 1 table | NA 0.280-0.582; 1190-572 nm | same | 0.28 m; 333.1/NA | yes |
| A-03, I-1: orientation | curved face toward flakes | same | Fig. 1a viewed at higher resolution: flat face against the slide | yes |
| B-01 | 59 attempts | 59 | 0.95^59 = 0.048; 0.95^58 = 0.051 | yes |
| B-03 | 149 attempts | 149 | 0.98^149 = 0.049; 0.98^148 = 0.050 | yes |
| A-03, I-1: Fig. 1b line width | 28 µm vs 34-42 µm, "horizontal" line | 25-28 µm vs 34-40 µm, vertical line | bars at 600 dpi: 205 px = 200 µm, 105 px = 72 µm; vertical line FWHM 26-29 px and 50-59 px | corrected |
| A-07: edge widths | no smaller with lens (15-23 vs 14-20 µm) | about 7-12 vs 13-17 µm | 10-90% across the vertical line in the embedded images | no; corrected |
| B-06, I-5: gaps in Fig. 4e-g | about 26, 3-10, 8-15 µm | about 25-31, 4-14, 11-16 µm | pixel distances against each 25 µm bar, read by eye | yes, within reading error |
| A-08 | 672, 814, 830 nm | 672, 814-815, 830 | 333.1/(0.28 n) | yes |
| A-05 | 76× | 75.95 | 50×1.519 | yes |

## 3. Quotations

All 30 claim texts were matched against a non-layout extraction of the PDF: 30 exact, none missing. Locations of the Critical and Major claims were checked against the text. The quotation added to C-05 ("which introduces potential chemical contamination", p. 7) is verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks with `build_claims.py`; no problems. The synthesis table was updated for C-05 and B-08.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Critical) | Eqs. 1-8 are the standard diffraction limit for a SIL | yes, I-1 and A-04 | none | — |
| A-02 (Critical) | The curved stamp gives small contact while one sees through it | yes, no comparison on either axis | none | — |
| B-01 (Critical) | 6 µm/s was found optimal during sample fabrication (p. 6) | yes, I-2 | none | — |
| D-01 (Critical) | The conclusion speaks of potential, with motorized staging | yes, I-3; the abstract states an established platform | none | — |
| A-03 (Major) | Fig. 1b shows the enlargement | yes, height dependence and bar mismatch | none | — |
| A-04 (Major) | At s = R/n the paraxial gain is n | yes, Alternatives; linear scaling does not hold at contact | none | — |
| A-07 (Major) | Fig. 1b lens edges are crisp near the centre | now yes; edge reading corrected | evidence text corrected | — |
| B-03, B-04 (Major) | Values come from the authors' working experience | yes, no counts given | none | — |
| B-05 (Major) | Figs. 4e-g show isolated flakes | yes, already Partially Supported | none | — |
| B-06 (Major) | "Accuracy" means minimum separation (p. 7) | now yes | narrower statement already given; severity kept, as the abstract's wording must change | — |
| C-03 (Major) | Fig. 3d shows wrinkles after lateral motion | yes, one example | none | — |
| C-04 (Major) | "Clean" means no solvent residue | partly; the paper also calls the approach contamination-free and free of residue (p. 7) | none | — |
| C-05 (was Contradicted, Major) | "This contamination risk" is the chloroform and isopropanol risk of the previous sentence | no | verdict changed to Supported, severity removed | Sec. 2.2, p. 7: the dry PDMS route has no solvent step, so the named risk is absent; PDMS residue is judged under C-04 and D-02 |
| C-07 (Major) | Three substrate types were shown | yes | none | — |
| D-02 (Major) | Ref. [14] does get clean transfer from treated PDMS | yes, no such treatment described | none | — |

No other severity changed on re-rating.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 judged against a broader risk than the sentence names | Block rewritten; dependency on D-02 removed | group_C, 02, ref_14, 05, 06, claims.json | C-05 | Contradicted/Major to Supported |
| 2 | B-08 judged Unsupported although the published ref. [40] was not opened | Cannot Evaluate, as for an unreachable reference | group_B, ref_40, 06, claims.json | B-08 | Unsupported to Cannot Evaluate |
| 3 | A-07 said edges are no sharper with the lens; re-measurement does not show that | Statement replaced; figure cannot separate sharpness from enlargement | group_A, claims.json | A-07 | no |
| 4 | Fig. 1b widths given for the horizontal line | Vertical line and re-read values | group_A, 00, 06 | A-03 | no |
| 5 | Geometry attributed to the 1993 abstract (C-003) | Rewritten | group_A, ref_21, citations.json | A-04 | no |
| 6 | C-002 cited for the contact and sphere-centre condition and for "resolution targets" | Cited only for what the abstract says | group_A, 05, 06 | A-01, A-04 | no |
| 7 | D-01 described refs. [6, 7] without opening them | Sentence dropped | group_D | D-01 | no |
| 8 | D-03 and ref_14 omitted that ref. [14] reports residue amount depending on transfer temperature; "annealing" read as reducing residue by itself | Added; wording now says UV-ozone followed by annealing | group_D, ref_14, 06 | D-02, D-03 | no |
| 9 | Refs. [15], [19] had no citation entries | Added as unverified | citations.json, 06 | A-03, A-05 | no |
| 10 | B-06 did not mention the paper's own wording on separation | Added | group_B, 06 | B-06 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source marked removed, and no remaining use of the C-003 wording that was in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: ref. [15] (lens data and refractive-index data, as the paper states them) and ref. [19] (objective working distances, A-05). No Critical or Contradicted finding rests on either. Ref. [40] was read only as a preprint (B-08 is Cannot Evaluate; the 0.7 µm figure in I-5 is from the preprint). Refs. [12], [13], [17] and [21] were read as abstracts.
