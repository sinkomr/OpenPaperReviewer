# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py`: 14 records match; C-010 is not found because its DOI is not in Crossref, so the Zenodo record was opened instead (title, description quotation, CC BY 4.0 licence, file name agree). Two records first showed mismatches (C-009 name spelling and missing year; C-011 journal year against the arXiv record); the reference strings were corrected.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 to C-015 | Refs. [21], [28], [31], [32], [38] | metadata | could not open (full text not sought; only record details rest on them) | — | added to the table as unverified |

Valid: C-001 to C-010 (10 sources). Passages for C-001, C-002, C-005, C-006, C-007 to C-009 were re-searched in the text copies; C-002 figure pages (Fig. 2, S2, S3) were viewed. Two statements were stronger than the source text (rows 5 and 6 below).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | 1.0 and 55-60 meV/V | 1.0 and about 58 | 0.39 mV / 0.39 V; 1.05 mV / 0.018 V, from the .dat maps | yes |
| B-04 settings | 1 T, 3.35 V for Fig. 2b | same | settings file grid (251 bias, 181 gate points, ranges) matches b.dat, and the map matches the printed panel | yes |
| I-5 | about 1.8-fold | 1.8 | (498/137) / (40/20) = 3.6 / 2 | yes, as a parallel-plate estimate |
| D-04, I-3 | 45 x 25 and 25 x 13.5 nm | 44.6 x 25.0 and 24.9 x 13.4 | pixel extent over burnt-in scale bar, Fig. 4c and 4g | yes |
| B-04 | widths 220 and 110 nm | 223 x about 50 and 111 x 21 | same method, Fig. 2a and 2c | yes; thickness added |
| E-03 | about 5 nm above the facet | 5-6 nm | raised top 27 nm and right-hand top 21 nm above the wire bottom; 10 nm = 434 px | yes; reading changed, see below |
| C-08, C-09 | 95 nm; 26 and 240 nm | 95 (text); about 25 and 232 | paper Sec. II; Fig. 4g, 4h scale bars | yes |
| C-01 | 0.95-1.06 (2e2/h), ±4% per 500 ohm | 0.92-1.06; 3.9% | archived cut at gate -0.12 to -0.01 V; 500 / 12906 | yes |
| C-04 | g = 16.6 | 16.6 | 5.3 / (0.05788 x 5.5) | yes |

## 3. Quotations

All 34 claim texts were matched by `build_claims.py`: 33 exact. C-06 is split by the Fig. 4 page in the text extraction and was checked by hand (verbatim). The E-02 claim carried a line-break hyphen ("qual- ity"), now removed.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis appendix was updated for B-07 and B-08.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 Critical | A crystalline contact with no amorphous layer is what in-situ growth gives, and the claim says only that it "can be achieved" | partly | kept Unsupported and Critical; reply added to the block and I-1. No in-situ image or functional test is shown, and the structural part is already judged apart in E-03 | — |
| E-03 Major | An interface can be stepped and still atomically sharp; fading is projection; the raised part is the grown top layer | no | kept; block, I-2 and figure caption rewritten. The lattice above the line is probably the nominal top layer, so the finding is that the colouring hides it and the contact is stepped, not that material sits above the wire | — |
| E-02 Major | Fig. 5f shows a film covering wire and substrate | yes | none | — |
| E-05 Major | The paper is about fabrication; the structure is shown | yes | none | — |
| D-04 Major | No residue is visible and the lattice is intact to the surface; the thinner wire is another specimen | yes | kept; note on Fig. 5h added | — |
| B-04 Major | The oxide difference is stated, a thinner oxide follows from mask removal, and Fig. 7d compares one wire | partly | kept: supports direction and a few-fold, not the measured contrast; wire cross-section, layout and field differences are not stated | — |
| B-07 Major | The caption gives both thicknesses and the reason | partly | severity lowered to Minor | Fig. 7 caption (40 and 20 nm, "to ensure continuity across the mask") and Sec. II (oxide must be thick over mask edges). No conclusion quotes the 3.6 |
| B-08 Major | Fig. 2h-j show the mask-borne Pb and undercut gone | partly | verdict Unsupported to Partially Supported (the narrower statement is shown); severity kept | Figs. 2h-j and Sec. II: these causes are removed; restored gate control is still not shown |
| C-07 Major | The claim concerns mask removal only, and plateau, g and spacing agree with earlier work | yes | none: one 450 nm device cannot show disorder is unchanged | — |
| C-08 Major | 95 nm is under half the earlier width, and ref. [39] shows signatures at 30 nm | no | kept; reply added. The sentence rests on Fig. 3 and follows the 25 nm Te-processed wire | — |
| E-07 Major | A cap does allow ex-situ steps before Pb growth | yes | none: "pristine" depends on E-04 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Raised lattice in Fig. 5h read against a "flat facet", without noting it matches the nominal stack height | Reframed as stepped contact with semiconductor under the Pb colour | group_E, 05_methods, 06 (summary, I-2, caption) | E-03, D-04 | no |
| 2 | B-07 severity not proportionate to a disclosed condition | Minor | group_B, 06 | B-07 | severity |
| 3 | B-08 verdict did not match its own "strongest reading" | Partially Supported | group_B, 06 | B-08 | yes |
| 4 | B-06 argued from the measured 55-fold ratio, which mixes other differences | Rests on the mask gap and the simulation | group_B | B-06 | no |
| 5 | Mask presence in ref. [39] devices attributed to its text; "no Te step" asserted for its devices | Read from its images; Te step not stated | group_B, group_C, ref_39, 06 | B-04, C-08 | no |
| 6 | "Most 240-450 nm devices of an older recipe" (ref. [20]) | 26 of 28, intermediate recipe | group_C, ref_20 | C-07 | no |
| 7 | "Wide devices without a clear dip" in ref. [20] not checked | Limited to what its text discusses | group_C | C-06 | no |
| 8 | Wire comparison in Fig. 2 gave widths only | Thickness added (about 50 and 20 nm) | group_B, 06 | B-04 | no |
| 9 | Sources cited for record details had no table entry | C-011 to C-015 added | citations.json, 06 | C-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011, C-013 (record notes in Phase 1); C-012 (year of ref. [28]); C-014 (correction on ref. [32]); C-015 (ref. [38], one of two sources cited by the paper for C-05; the verdict does not rest on it). The record details were checked; the works were not read. No Critical or Major finding rests on them.
